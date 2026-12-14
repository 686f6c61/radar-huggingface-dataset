# changh95/streampetr-p150

## Resumen

streampetr-p150 es un paquete de despliegue del detector 3D StreamPETR, adaptado para ejecutarse sobre el acelerador Tenstorrent p150 (malla P150). No se trata de un modelo de lenguaje, sino de una red de deteccion de objetos 3D en camara unicamente, derivada del modelo `AutowareFoundation/camera_streampetr` (etiqueta v1.0), que TIER IV entreno para el nodo `autoware_camera_streampetr` de Autoware. Los pesos son los originales, sin modificar; lo que aporta este repositorio es el empaquetado, el servidor HTTP propio del modelo y la compilacion de kernels para el hardware de Tenstorrent.

La arquitectura StreamPETR (Wang et al., arXiv:2303.11926) cuenta con unos 82 millones de parametros y combina un backbone de imagen VoVNet-99-eSE con CPFPN sobre cinco camaras a 480x640, un embedding de posicion 3D PETR calculado una vez por calibracion y un decodificador transformer de 6 capas sobre 644 consultas aprendidas y 256 propagadas, con una memoria de objetos de 1.024 filas mantenida en el dispositivo. El coste computacional ronda los 1.100 GFLOPs por fotograma.

El modelo resuelve la deteccion 3D de coches, camiones, autobuses, bicicletas y peatones a partir de imagenes surround-view, con fusion temporal entre fotogramas. Es relevante para quienes trabajan en percepcion para conduccion autonoma sobre hardware no-GPU y necesitan reproducir el pipeline de Autoware en un acelerador Tenstorrent. El paquete se publico con tt-model-manager 0.1.0 (esquema de manifiesto 5.1) y expone un servidor HTTP en el puerto 20000, no una API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StreamPETR: VoVNet-99-eSE + CPFPN (backbone de imagen), embedding de posicion 3D PETR y decodificador transformer de 6 capas con memoria temporal de objetos |
| Parametros totales | 82 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es modelo de lenguaje); memoria temporal de 1.024 filas de objetos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es modelo linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | pesos del modelo base `AutowareFoundation/camera_streampetr` en el commit `90f37d64186686ebc458509d69d3d4ca16d185c7`; paquete distribuido como imagen Docker con kernels compilados para p150 |
| Hardware objetivo | Tenstorrent p150 (malla P150) |
| Entrada | cinco camaras (`CAM_FRONT`, `CAM_FRONT_LEFT`, `CAM_BACK_LEFT`, `CAM_FRONT_RIGHT`, `CAM_BACK_RIGHT`), intrínsecos, extrínsecos camara-`base_link`, marca de tiempo y pose del ego |
| Salida | cajas 3D con puntuacion y velocidad para CAR, TRUCK, BUS, BICYCLE y PEDESTRIAN |
| Resolucion de entrada | 480x640 (redimensionado y recorte del nodo) |
| Coste por fotograma | aproximadamente 1.100 GFLOPs |
| Tamano del repositorio | 3,8 GB |
| Servidor | HTTP propio en el puerto 20000 (`/predict`, `/health`, `/info`, `/v1/models` como stub) |

## Arquitectura y entrenamiento

StreamPETR es un detector 3D basado en camara con memoria temporal de objetos. El backbone VoVNet-99-eSE con CPFPN procesa las cinco imagenes surround-view a 480x640. El embedding de posicion 3D PETR se calcula una sola vez por calibracion, lo que evita recalcularlo en cada fotograma. El decodificador es un transformer de 6 capas que opera sobre 644 consultas aprendidas y 256 consultas propagadas desde fotogramas anteriores, apoyandose en una memoria de objetos de 1.024 filas que reside en el dispositivo y se actualiza con compensacion de movimiento del ego y reinicios controlados.

Los detalles de entrenamiento (numero de tokens o fotogramas, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada; la model card remite a la ficha original del modelo base para esos datos. La innovacion tecnica destacable es la fusion temporal mediante memoria de objetos persistente, que permite propagar consultas entre fotogramas y mejorar la deteccion en secuencias. El paquete incluye el preprocesado y postprocesado del nodo `autoware_camera_streampetr`: redimensionado, recorte y normalizacion, compensacion de movimiento del ego y reinicios de memoria, decodificacion desde las seis capas del decodificador, umbrales de puntuacion por clase y NMS IoU-BEV.

## Capacidades

- Deteccion 3D de objetos por camara unicamente en cinco clases: CAR, TRUCK, BUS, BICYCLE y PEDESTRIAN.
- Fusion temporal entre fotogramas mediante memoria de objetos de 1.024 filas, con compensacion de movimiento del ego y reinicios por stream.
- Entrada multi-camara surround-view con calibracion por camara (intrinsecos y extrínsecos camara-`base_link`) o presets de calibracion predefinidos (incluido `synthetic_5cam`).
- Salida de cajas 3D con centro, tamano, yaw, puntuacion y velocidad, en formato JSON o NPZ.
- Parametrizacion del postprocesado: umbral de puntuacion (por defecto 0,36 / 0,39 / 0,38 / 0,41 / 0,43 por clase), umbral IoU-NMS (0,5), distancia de busqueda NMS (10 m), Circle NMS (desactivado por defecto), capas de decodificacion (6), modo `awml_decode` y maximo de detecciones (500).
- Comprobacion de sincronizacion de camaras de 0,15 s mediante marcas de tiempo por camara.
- Servidor HTTP propio con endpoints `/predict`, `/health` e `/info`; `/v1/models` es un stub y no hay API de chat compatible con OpenAI.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling ni agentes.

## Casos de uso

- Percepcion en vehiculos Autoware sobre hardware Tenstorrent: el modelo se integra como sustituto del nodo `autoware_camera_streampetr` en la pila de percepcion, procesando las cinco camaras y devolviendo cajas 3D compatibles con el frame `base_link`.
- Procesamiento offline de grabaciones de conduccion: el cliente `code/tt_streampetr/server/client.py` permite enviar secuencias de imagenes con calibracion y poses del ego, lo que facilita la evaluacion retrospectiva de detecciones sobre datasets grabados.
- Prototipado de sistemas ADAS con fusion temporal: la memoria de objetos de 1.024 filas y la compensacion de movimiento del ego permiten mantener el seguimiento de objetos entre fotogramas sin un tracker externo.
- Validacion de calibraciones: al aceptar intrinsecos y extrínsecos por camara o presets, el modelo sirve para comprobar el impacto de errores de calibracion en la deteccion 3D antes de desplegar en vehiculo.
- Investigacion en percepcion 3D sobre aceleradores no-GPU: el paquete compila kernels para p150 y permite medir el rendimiento de StreamPETR en una arquitectura distinta de CUDA, comparando latencia y resultados con la version original.
- Pruebas de integracion de pipelines de deteccion: el servidor HTTP con endpoints `/predict`, `/health` e `/info` permite automatizar pruebas de humo y de regresion con el sample sintetico incluido, verificando el estado del dispositivo y las detecciones esperadas.
- Generacion de datos etiquetados para reentrenamiento: las detecciones con puntuacion y velocidad sobre grabaciones pueden usarse como pseudoetiquetas para curar datasets de percepcion, filtrando por umbral de confianza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Acelerador Tenstorrent p150 (malla P150) obligatorio; el paquete no esta pensado para GPU ni CPU.
- Docker y la CLI de Tenstorrent (`tt`, instalable con `uv tool install tenstorrent`) o, alternativamente, `tt-model`.
- VRAM estimada: no disponible (no es un modelo para GPU; el peso del repositorio es de 3,8 GB, pero la memoria del dispositivo no se especifica).
- GPU recomendadas: no aplica; el modelo no se ejecuta en A100, H100 ni RTX 4090 con este paquete.
- Opciones de despliegue: `tt serve changh95/streampetr-p150` o `tt-model serve changh95/streampetr-p150`; servidor HTTP propio en el puerto 20000 (o el siguiente libre).
- La primera ejecucion compila kernels para el dispositivo y tarda varios minutos; el servidor esta listo cuando registra `Application startup complete`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / memoria | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| streampetr-p150 | 82 M | memoria de 1.024 filas de objetos | Tenstorrent p150 | apache-2.0 | Hugging Face (paquete Docker) |
| AutowareFoundation/camera_streampetr | 82 M | memoria de 1.024 filas de objetos | GPU (implementacion original de Autoware) | no disponible en la informacion proporcionada | Hugging Face |
| StreamPETR (Wang et al., arXiv:2303.11926) | no disponible | memoria temporal de objetos | GPU | no disponible en la informacion proporcionada | publicacion y codigo de referencia |

La comparacion se limita al linaje directo del modelo, ya que no se dispone de datos de benchmarks ni de especificaciones de alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo detecta cinco clases (CAR, TRUCK, BUS, BICYCLE, PEDESTRIAN); no cubre otras categorias de trafico.
- Depende de una calibracion correcta de las cinco camaras; errores en intrinsecos o extrínsecos degradan la deteccion 3D.
- Requiere hardware Tenstorrent p150; no es desplegable en GPU o CPU con este paquete.
- El servidor expone una API propia, no compatible con OpenAI; `/v1/models` es un stub y no hay endpoints de chat.
- La sincronizacion de camaras se comprueba con una tolerancia de 0,15 s; desviaciones mayores pueden afectar a la fusion temporal.
- La memoria temporal depende de la pose del ego y del identificador de stream; un uso incorrecto de `reset` o de `T_world_from_ego` puede propagar detecciones erroneas entre fotogramas.
- No se han publicado datos de sesgos, tasas de alucinacion ni evaluaciones de robustez en la informacion disponible.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias de Autoware antes de producción.
- El rendimiento en produccion no esta caracterizado: no hay cifras de latencia ni throughput publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changh95/streampetr-p150
- Modelo base: https://huggingface.co/AutowareFoundation/camera_streampetr
- Paper de StreamPETR: https://arxiv.org/abs/2303.11926
- Nodo de Autoware: https://github.com/autowarefoundation/autoware_universe/tree/9ceaccf026c31ffc5319bc9eeb4bd7bede0af3fd/perception/autoware_camera_streampetr
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerequisitos de la CLI de Tenstorrent: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
