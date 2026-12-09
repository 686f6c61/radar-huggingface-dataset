# changh95/vision_pilot-p150

## Resumen

vision_pilot-p150 es un paquete de despliegue para hardware Tenstorrent que compila las tres redes de percepción de VisionPilot (AutoSteer 2.0, AutoSpeed 2.0 y AutoDrive) en una única traza capturada sobre un chip Tenstorrent Blackhole p150. VisionPilot es la pila ADAS de solo cámara de la Autoware Foundation; este repositorio no entrena un modelo nuevo, sino que empaqueta los pesos fp32 ONNX sin modificar (28,1M de parámetros en total) para ejecutarlos de forma unificada sobre aceleradores Tenstorrent.

El paquete resuelve el problema de ejecutar tres redes de percepción distintas de forma simultánea y de forma eficiente en un único chip: cada fotograma frontal se decodifica una vez, se empaqueta mediante un kernel de tallo fusionado (`vp_stem`) compartido entre AutoSteer y AutoSpeed, y se lee de vuelta en una transferencia sin copia, alcanzando 111,6 FPS para los tres modelos a la vez con paridad bit-exacta (0,0) frente a ejecutarlos por separado.

Es relevante para investigadores y desarrolladores que trabajan en conducción autónoma de solo cámara y quieren prototipar, procesar grabaciones offline o montar demos en vivo junto a Autoware sobre hardware Tenstorrent, evitando la orquestación manual de tres redes independientes. El paquete expone su propio servidor HTTP con un contrato específico (no compatible con OpenAI) y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de percepción VisionPilot (AutoSteer 2.0, AutoSpeed 2.0, AutoDrive) compiladas en una traza única sobre Tenstorrent Blackhole p150 |
| Parametros totales | 28,1M (las tres redes en conjunto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de percepción por fotograma, no de lenguaje) |
| Tipos de cuantizacion | bf16 en activaciones, acumulación fp32; pesos de origen fp32 ONNX sin modificar |
| Idiomas soportados | no disponible (no aplica; modelo de visión para percepción ADAS) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX fp32 (pesos de origen); paquete de despliegue con traza capturada para Tenstorrent |
| Hardware objetivo | Tenstorrent Blackhole p150 (mesh P150) |
| Modelo base | AutowareFoundation/auto_speed (commit cee87c3a001cb1a0cbf0ffcb3f2121e4ef4935b7) |
| Pipeline | robotics |
| Tamano del repositorio | 3,3 GB |
| Empaquetado | tt-model-manager 0.1.0 (manifest schema 5.1) |

## Arquitectura y entrenamiento

El paquete no entrena un modelo propio: deriva de VisionPilot (AutoSteer 2.0, AutoSpeed 2.0 y AutoDrive), la pila ADAS de solo cámara de la Autoware Foundation, y utiliza el archivo ONNX fp32 que VisionPilot carga habitualmente, con pesos sin modificar. Los detalles de entrenamiento deben consultarse en los repositorios upstream; esta ficha no dispone de información sobre número de tokens, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica está en el despliegue: las tres redes se compilan en una sola traza capturada sobre un único chip Blackhole p150. Cada fotograma frontal se decodifica una vez y se empaqueta mediante un kernel de tallo fusionado de fila ancha uint8 (`vp_stem`) compartido entre AutoSteer y AutoSpeed, y se lee de vuelta en una transferencia sin copia. La traza `all/stream` reporta 5,89 ms de replay en dispositivo y 8,96 ms de llamada completa, lo que equivale a 111,6 FPS para los tres modelos simultáneamente en un chip, con paridad bit-exacta (0,0) frente a ejecutar cada red por separado. El modo stream permite que AutoDrive conserve en chip la característica del backbone del fotograma anterior.

## Capacidades

- Percepción ADAS unificada de solo cámara: ruta del ego, detección de CIPO (objetos en trayectoria) y estimación de distancia y curvatura.
- AutoSteer: genera waypoints (`xp`) y vector de dirección (`h_vector`).
- AutoSpeed: detección de objetos con cajas delimitadoras y umbrales configurables (`conf_threshold` 0,6, `iou_threshold` 0,45).
- AutoDrive: salida de distancia en metros, curvatura por metro, probabilidad de flag y estado de preparación, con soporte de estado multi-fotograma en modo stream.
- Procesamiento de un fotograma frontal (`front`) en formato base64 PNG/JPEG/.npy, o de dos fotogramas (`prev`, `curr`) en modo par sin estado.
- Homografía opcional (9 números) para transformar píxeles crudos a la imagen deformada 1024x512 de AutoDrive; por defecto aplica una homografía de recorte central de 54 grados.
- Servidor HTTP propio con endpoints `POST /predict`, `GET /health`, `GET /info` y `GET /v1/models` (stub).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje: no es un modelo conversacional.

## Casos de uso

- Prototipado de percepción ADAS: ejecutar las tres redes de VisionPilot sobre un único chip p150 para validar rápidamente pipelines de percepción de solo cámara sin orquestar tres servidores independientes.
- Procesamiento offline de grabaciones de conducción: enviar fotogramas de vídeos grabados al endpoint `/predict` para extraer waypoints, detecciones y curvatura de forma masiva, aprovechando los 111,6 FPS para reducir tiempos de análisis.
- Demos en vivo junto a Autoware: montar una demostración de asistencia a la conducción con cámara frontal en tiempo real, usando la homografía de 54 grados y el modo stream para mantener el estado de AutoDrive entre fotogramas.
- Investigación en detección de objetos en trayectoria: ajustar `conf_threshold` e `iou_threshold` para estudiar el comportamiento de AutoSpeed en distintos escenarios y comparar con anotaciones ground truth.
- Evaluación de estimación de curvatura y distancia: analizar las salidas de AutoDrive (`distance_m`, `curvature_per_m`) frente a poses registradas en conjuntos como KITScenes para caracterizar el error en rectas y en giros cerrados.
- Integración en pipelines de validación de percepción: usar el servidor HTTP y los endpoints `/health` e `/info` para monitorizar el estado del dispositivo dentro de un sistema de pruebas automatizado.
- Comparación de precisión entre hardware: verificar la paridad bit-exacta del paquete frente a la ejecución fp32 en CPU de la red original para validar que la compilación no altera los resultados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Replay en dispositivo (traza `all/stream`) | 5,89 ms |
| Llamada completa | 8,96 ms |
| Rendimiento simultaneo (3 modelos, 1 chip) | 111,6 FPS |
| Paridad frente a ejecucion separada | 0,0 (bit-exacta) |
| Frames de comprobacion de acuerdo (KITScenes) | 4.210 frames en 12 escenas |
| Rectas con curvatura superior a 0,01 1/m | 2,2-3,4 % de 2.540 frames rectos |
| Giros de interseccion con radio menor de 50 m | direccion correcta en 59-66 % de 637 frames |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- Hardware obligatorio: un chip Tenstorrent Blackhole p150 (mesh P150). No es ejecutable en GPU convencional ni en CPU con este paquete.
- VRAM estimada: no disponible; el paquete está diseñado para memoria del acelerador Tenstorrent, no para VRAM de GPU.
- GPU recomendadas: no aplica; requiere hardware Tenstorrent Blackhole p150.
- Cabe en GPU de consumo: no, el paquete está atado al hardware Tenstorrent.
- Despliegue: `tt serve changh95/vision_pilot-p150` (Tenstorrent CLI, instalable con `uv tool install tenstorrent`) o `tt-model serve changh95/vision_pilot-p150`; requiere Docker y el runtime tt-model.
- Primer arranque: compila los kernels para el dispositivo (varios minutos, aproximadamente un minuto en caché de kernel vacía); los arranques posteriores están listos en pocos segundos.
- Latencia y throughput: 8,96 ms por llamada completa y 111,6 FPS para los tres modelos simultáneamente en un chip.
- El servidor escucha en el puerto 20000 (o el siguiente libre) y descarga los pesos de `AutowareFoundation/auto_speed` en la caché de Hugging Face.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vision_pilot-p150 | 28,1M (3 redes) | no aplica | Tenstorrent Blackhole p150 | Apache 2.0 | Hugging Face (0 descargas) |
| VisionPilot (upstream, fp32 ONNX) | 28,1M (3 redes) | no aplica | CPU/GPU genérica | Apache 2.0 | GitHub Autoware Foundation |
| AutowareFoundation/auto_speed | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo con otras pilas ADAS de solo cámara en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total de hardware Tenstorrent Blackhole p150: no es portable a GPU ni CPU con este paquete.
- El servidor expone un contrato HTTP propio, no una API compatible con OpenAI; la integración requiere adaptar los clientes al formato de petición y respuesta específico.
- En giros de intersección con radio inferior a 50 m, la dirección estimada coincide con la conducida solo en el 59-66 % de los fotogramas, según la comprobación sobre KITScenes.
- La red sigue carriles marcados y fue entrenada con carreteras de EE. UU. y China (AutoSteer) o con la flota ZOD (AutoDrive), lo que puede limitar su generalización a otros entornos viales.
- En rectas, la curvatura supera 0,01 1/m en un 2,2-3,4 % de los fotogramas, lo que indica ruido residual en la estimación.
- El primer arranque requiere compilar kernels (varios minutos); hay que esperar al mensaje `Application startup complete` antes de enviar peticiones.
- Los pesos se descargan aparte (no están en la imagen Docker) desde `AutowareFoundation/auto_speed` en un commit concreto.
- No dispone de información sobre sesgos, alucinación o limitaciones de idioma porque no es un modelo de lenguaje; las advertencias aplicables son las de un sistema de percepción.
- Uso previsto limitado a investigación y prototipado en asistencia a la conducción; no se documenta validación para producción en vehículos reales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/changh95/vision_pilot-p150
- Modelo base en Hugging Face: https://huggingface.co/AutowareFoundation/auto_speed
- Repositorio VisionPilot (GitHub): https://github.com/autowarefoundation/vision_pilot
- Herramienta tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- KITScenes Multimodal: https://kitscenes.com
