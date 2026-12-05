# changh95/auto_steer-p150

## Resumen

auto_steer-p150 es un paquete de despliegue, no un modelo entrenado desde cero, que empaqueta el modelo AutoSteer 2.0 de VisionPilot (Autoware Foundation) para ejecutarlo sobre hardware Tenstorrent Blackhole p150. El modelo subyacente es una CNN de 8,2 millones de parametros con backbone estilo YOLO (bloques de contexto, atencion C2PSA, cuello FPN y cabeza por filas) que predice la trayectoria del vehiculo ego a partir de un unico fotograma de camara frontal, sin deteccion explicita de carriles. Los pesos son el fichero ONNX fp32 publicado por VisionPilot, copiados sin modificacion.

El paquete resuelve un problema de portabilidad: permite ejecutar el grafo ONNX publicado sobre un acelerador Tenstorrent p150 con activaciones bf16 y acumulacion fp32, exponiendo un servidor HTTP propio con el contrato de la coleccion Autoware. Se distribuye con tt-model-manager 0.1.0 (esquema de manifiesto 5.1) y se lanza mediante el CLI `tt serve`. El repositorio ocupa 3,3 GB.

Es relevante para equipos que investigan ADAS solo-camara y quieren evaluar la inferencia del modelo en aceleradores Tenstorrent en lugar de GPU convencionales, manteniendo paridad numerica con la ejecucion fp32 de onnxruntime. No es un modelo de lenguaje ni un componente certificado de seguridad: es software de investigacion para prototipado, procesamiento offline de grabaciones y demos junto a Autoware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN estilo YOLO: backbone con bloques de contexto, atencion C2PSA, cuello FPN y cabeza por filas |
| Parametros totales | 8,2 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de 1024x512) |
| Tipos de cuantizacion | no disponible (el paquete usa bf16 en activaciones con acumulacion fp32; el ONNX original es fp32) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX fp32 (pesos originales de VisionPilot) empaquetados para runtime Tenstorrent |
| Hardware objetivo | Tenstorrent Blackhole p150 (malla P150) |
| Entrada | Un fotograma RGB de camara frontal, cualquier tamano; recorte superior a 2:1 y redimensionado a 1024x512 (INTER_LINEAR) |
| Salidas | `xp` (64 floats) y `h_vector` (64 floats) sobre 64 filas de la imagen de red |
| Interfaz | Servidor HTTP propio en puerto 20000 (`POST /predict`, `GET /health`, `GET /info`, `GET /v1/models` como stub) |
| Tamano del repositorio | 3,3 GB |

## Arquitectura y entrenamiento

El modelo subyacente, AutoSteer 2.0 (VisionPilot), es una red convolucional de 8,2 millones de parametros que combina un backbone estilo YOLO con bloques de contexto y atencion C2PSA, un cuello FPN y una cabeza que produce predicciones por fila. Para cada una de las 64 filas de la imagen de red de 1024x512 emite dos valores: `xp`, la posicion horizontal de la trayectoria como fraccion del ancho, y `h_vector`, que VisionPilot usa para conservar una fila cuando es mayor o igual a 0,5. La conversion de indices de red a pixeles de entrada se realiza mediante los metadatos `meta.geometry` (`input_hw`, `crop_top`, `scale_x`, `scale_y`); la fila i de waypoint corresponde a la fila de red i * 511 / 63 y a la columna xp[i] * 1024, segun `lateral_fusion.cpp` de VisionPilot.

Los detalles de entrenamiento no se recogen en la informacion disponible: la model card remite a los repositorios upstream para ello y solo indica que el modelo se entreno sobre TUSimple, OpenLane y CurveLanes. Este paquete no reentrena ni modifica los pesos: copia el ONNX fp32 publicado por VisionPilot (commit 87a82ec8, `VisionPilot/modules/models/weights/autosteer_fp32.onnx`) y lo ejecuta sobre un unico p150 con activaciones bf16 y acumulacion fp32, con una traza capturada por fotograma. El despliegue usa tt-model-manager y parches de tt-metal incluidos en `patches/`.

## Capacidades

- Prediccion de trayectoria del vehiculo ego a partir de un unico fotograma de camara frontal, sin deteccion explicita de carriles.
- Salida estructurada de 64 waypoints por fotograma (`xp` y `h_vector`), con geometria de conversion a pixeles de la imagen de entrada.
- Acepta imagenes RGB en PNG, JPEG o `.npy` codificadas en base64, de cualquier tamano, con recorte y redimensionado internos a 1024x512.
- Servidor HTTP propio con endpoints `/predict`, `/health`, `/info` y un stub `/v1/models`; no es una API compatible con OpenAI.
- Inferencia en un solo dispositivo p150, por lotes de tamano 1 y una peticion a la vez.
- No incluye capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni multilingues.

## Casos de uso

- Prototipado de ADAS solo-camara: enviar fotogramas de una camara frontal a `/predict` y obtener la trayectoria predicha en forma de 64 waypoints para evaluar el comportamiento del modelo en escenarios concretos.
- Procesamiento offline de grabaciones de conduccion: recorrer un dataset de imagenes registradas y generar predicciones de trayectoria por fotograma para analisis posterior, aprovechando la latencia de 5,2 ms por llamada de red.
- Demos junto a Autoware: integrar el servidor HTTP en una pila de demostracion para visualizar la trayectoria estimada en paralelo a otros modulos de Autoware.
- Evaluacion de hardware Tenstorrent: medir el rendimiento de un grafo ONNX de vision sobre un p150 (2,47 ms en replay de la traza, 5,2 ms por llamada de red) frente a alternativas en GPU.
- Verificacion de paridad numerica: comparar las salidas bf16 del dispositivo con la ejecucion fp32 de onnxruntime sobre el mismo fichero, usando la diferencia en pixeles de red como metrica.
- Investigacion en estimacion de carril implicita: estudiar como un modelo sin deteccion explicita de carriles representa la trayectoria en curvas y cambios de carril, usando `h_vector` para filtrar filas poco fiables.
- Pruebas de regresion de despliegue: validar que una nueva version del runtime o de los parches de tt-metal mantiene la paridad con el ONNX de referencia antes de actualizar un entorno de investigacion.

## Benchmarks y rendimiento

Los datos publicados miden paridad con la ejecucion fp32 de onnxruntime, no precision, ya que KITScenes no tiene etiquetas para estas tareas. La evaluacion se realizo sobre KITScenes Multimodal (KIT-MRT, escenas de validacion no incluidas en el split de entrenamiento de AutoE2E; 12 escenas, 4210 fotogramas a 10 Hz) mediante una camara frontal virtual de 54 grados y 1920x1080 recortada de `camera_ring_front` rectificada.

| Evaluacion | Valor |
|---|---|
| Diferencia en `xp` (pixeles de red de 1024), mediana | 0,236 px |
| Diferencia en `xp`, p99 | 3,99 px |
| Diferencia en `xp`, maximo | 22,4 px |

| Velocidad (lote 1, en caliente) | Valor |
|---|---|
| Grafo trazado en dispositivo (replay) | 2,47 ms |
| Llamada de red sobre un fotograma de KITScenes (subida, dispositivo, lectura, cola en host), mediana | 5,2 ms |

Medido con el codigo del propio paquete sobre un p150a (host AMD de 32 hilos compartido con una simulacion de Autoware). No se han publicado resultados de benchmarks de precision (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole p150 obligatorio; el paquete esta empaquetado para la malla P150 y el despacho de dispositivos usa los nucleos Ethernet del chip.
- Un unico p150; no se contempla multi-dispositivo.
- VRAM estimada para inferencia: no disponible (el modelo corre en memoria del acelerador Tenstorrent, no en GPU convencional; el repositorio ocupa 3,3 GB e incluye pesos, codigo y muestras).
- GPU recomendadas: no aplica; no se documenta ejecucion en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible para este paquete.
- Opciones de despliegue: CLI `tt` (`tt serve changh95/auto_steer-p150`) o `tt-model serve changh95/auto_steer-p150`; requiere Docker y el CLI de Tenstorrent (`uv tool install tenstorrent`).
- Arranque: la primera ejecucion sobre una cache de kernels vacia compila los kernels (alrededor de un minuto segun la model card, varios minutos segun la seccion de inicio rapido); los arranques posteriores estan listos en unos segundos.
- Latencia y throughput: 2,47 ms por fotograma en replay de la traza y 5,2 ms de mediana por llamada de red completa; procesamiento de una peticion a la vez, sin paralelismo por lotes.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de prediccion de trayectoria empaquetados para Tenstorrent p150 en la informacion proporcionada. Como referencia, el propio modelo AutoSteer 2.0 de VisionPilot se distribuye como ONNX fp32 para ejecucion en CPU/GPU mediante onnxruntime; este paquete se diferencia por el backend Tenstorrent, el servidor HTTP propio y las activaciones bf16.

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| auto_steer-p150 (este paquete) | 8,2 M | Imagen 1024x512, 64 waypoints | Apache-2.0 | Hugging Face, runtime Tenstorrent p150 |
| AutoSteer 2.0 (VisionPilot, ONNX original) | 8,2 M | Imagen 1024x512, 64 waypoints | Apache-2.0 | Repositorio de VisionPilot y enlace de Google Drive del README de AutoSteer 2.0 |
| Otros modelos de trayectoria solo-camara | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No debe usarse para conducir ni controlar un vehiculo ni como funcion de seguridad: VisionPilot es software de investigacion y este componente no esta certificado.
- Las activaciones en bf16 con acumulacion fp32 pueden hacer que valores cercanos a un umbral de decision cambien de lado; la tabla de paridad muestra una diferencia maxima de 22,4 px en `xp`.
- Inferencia por lotes de tamano 1 y una peticion a la vez; la entrada de red esta fija en 1024x512.
- Solo funciona en un unico p150; no hay soporte multi-dispositivo ni ejecucion en GPU convencional documentada.
- La API no es compatible con OpenAI: el contrato de peticion y respuesta es propio del modelo, lo que limita su integracion con herramientas que esperan una API de chat.
- No se documentan sesgos del modelo en la informacion disponible; al ser un modelo de vision entrenado con TUSimple, OpenLane y CurveLanes, su comportamiento puede degradarse en condiciones de iluminacion, clima o geometria de carretera distintas de las de esos datasets.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la red puede producir trayectorias plausibles pero incorrectas en escenas fuera de distribucion.
- La licencia Apache-2.0 permite uso comercial, pero la model card restringe explicitamente el uso como componente de seguridad o control vehicular.
- El despliegue depende de Docker, del CLI de Tenstorrent y de la compilacion de kernels en el primer arranque, lo que anade complejidad operativa frente a una inferencia ONNX convencional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changh95/auto_steer-p150
- Repositorio upstream de VisionPilot: https://github.com/autowarefoundation/vision_pilot
- Repositorio upstream de AutoSteer: https://github.com/autowarefoundation/auto_steer
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- CLI de Tenstorrent (requisitos previos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
