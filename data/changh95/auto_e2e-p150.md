# changh95/auto_e2e-p150

## Resumen

AutoE2E-p150 es un paquete de despliegue del modelo AutoE2E (Autoware Foundation), un modelo de conduccion end-to-end de 79,9 millones de parametros que predice aceleracion y curvatura a partir de seis camaras. El modelo original se entrena sobre KITScenes Multimodal y produce una trayectoria de 64 pasos a 10 Hz (6,4 s). Este repositorio concreto, publicado por changh95, no contiene pesos propios: empaqueta el checkpoint upstream `kitscenes-epoch-5` (commit `4dfe81e9`) para ejecutarlo sobre una unica tarjeta Tenstorrent Blackhole p150.

La relevancia del paquete es de infraestructura mas que de modelado: lleva un modelo de planificacion basado en camaras a un acelerador no convencional (Tenstorrent), con estado persistente por stream (las caracteristicas de imagen de los ultimos 7 pasos permanecen en el dispositivo) y un servidor HTTP propio con contrato distinto al de una API de chat. Esta pensado para investigacion y demostracion, no para produccion comercial.

Arquitectonicamente combina un backbone ResNet-50 con FPN sobre 6 camaras a 512 px y la camara frontal a 1024 px, un encoder estilo BEVFormer de 6 capas (BEV de 300 x 200 celdas de 0,6 m) sobre el fotograma actual y los 7 anteriores en una rejilla de 500 ms, fusion temporal T8, encoders de mapa Lanelet2 y ruta con fusion deformable mapa-BEV, y un planificador GRU que emite 64 pasos de aceleracion y curvatura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 + FPN, encoder BEVFormer de 6 capas, fusion temporal T8, fusion deformable mapa-BEV, planificador GRU |
| Parametros totales | 79,9 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8 fotogramas (actual + 7 previos en rejilla de 500 ms); historial de egomocion de 256 valores (64 pasos a 10 Hz) |
| Tipos de cuantizacion | no disponible (ejecucion en p150; precision efectiva no detallada) |
| Idiomas soportados | no disponible (modelo de conduccion, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (codigo) / CC BY-NC-SA 4.0 (pesos) |
| Formato de pesos | checkpoint upstream de 0,9 GB descargado desde `AutowareFoundation/auto_e2e` en el commit `881e6a8367746da1eaae044a68077d0e7ce6fc1b`; no incluido en este repo |

## Arquitectura y entrenamiento

El modelo procesa seis camaras (front, front_left, front_right, rear_left, rear, rear_right) con calibracion al marco ego (x adelante, y izquierda, z arriba, origen 2,1 m sobre la carretera). La camara frontal se redimensiona a 1024 x 1024 y de ahi se toma su vista a 512; el resto a 512 x 512, siguiendo el cargador KITScenes upstream. El encoder BEV construye una rejilla de 300 x 200 celdas de 0,6 m sobre el fotograma actual y los 7 anteriores, con fusion temporal T8. Los encoders de navegacion (mapa Lanelet2 y ruta, rasters de 0,4 m/px con forma [14, 450, 300] y [2, 450, 300]) se fusionan mediante atencion deformable mapa-BEV. El planificador GRU emite 64 pasos de aceleracion y curvatura que se despliegan en trayectoria.

El checkpoint es `kitscenes-epoch-5` (variante Reactive v1.0), entrenado sobre KITScenes Multimodal. No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO (poco probable en un modelo de conduccion). La innovacion tecnica destacable del paquete es el estado por stream en el dispositivo: las caracteristicas de imagen de los ultimos 7 pasos permanecen en la p150, de modo que cada llamada solo aporta el fotograma nuevo y las poses recientes.

## Capacidades

- Prediccion de trayectoria de conduccion: 64 pasos a 10 Hz (6,4 s) con columnas x, y, yaw, velocidad, aceleracion y curvatura en marco ego.
- Entrada multimodal de camaras: 6 vistas RGB con calibracion intrinseca y extrinsenca por camara.
- Fusion temporal con historial de 8 fotogramas en rejilla de 500 ms.
- Integracion de mapa y ruta: rasters de Lanelet2 y mascara de ruta opcionales.
- Historial de egomocion: 64 muestras de [velocidad, aceleracion, yaw rate, curvatura] a 10 Hz.
- Servidor HTTP propio con endpoints `POST /predict`, `GET /health` y `GET /info`; no expone API compatible con OpenAI.
- Estado persistente por stream con reinicio explicito (`reset`) e informacion de pasos reales usados en `meta.history_steps`.
- Sin capacidades de generacion de texto, codigo, matematicas, vision general, tool calling ni agentes multi-paso.

## Casos de uso

- Replay offline de grabaciones de conduccion: se envian secuencias de 6 camaras tipo KITScenes al endpoint `/predict` para reproducir la planificacion paso a paso y comparar contra la trayectoria registrada.
- Evaluacion comparativa de precision: medir el desvio del paquete p150 frente a la referencia fp32 en CUDA usando las mismas escenas y el mismo evaluador stateful.
- Demostracion lado a lado con Autoware: ejecutar el planificador end-to-end junto a la pila clasica de Autoware para ilustrar diferencias de comportamiento en el mismo escenario.
- Validacion de hardware Tenstorrent: usar el paquete como banco de pruebas de un modelo de vision temporal sobre Blackhole p150, midiendo tiempos de compilacion, arranque y latencia por paso.
- Investigacion en planificacion end-to-end: experimentar con el efecto del historial de egomocion, la mascara de ruta o la calibracion sobre la trayectoria generada.
- Pruebas de integracion de servidores no OpenAI: validar pipelines que consumen el contrato HTTP propio del modelo (JSON con imagenes en base64 y npz para rasters).

## Benchmarks y rendimiento

Evaluacion sobre KITScenes Multimodal val (KIT-MRT), 12 escenas fuera del split de entrenamiento, 626 pasos, comparando el paquete p150 con la autocast bf16 upstream en CUDA (referencia fp32 en RTX 5090):

| Metrica | Paquete p150 | Upstream bf16 (CUDA) |
|---|---|---|
| Controles (aceleracion, curvatura), L2 relativo a fp32, mediana / p95 | 0,93 % / 4,32 % | 1,40 % / 5,08 % |
| Distancia de trayectoria a fp32 a 1 / 3 / 5 s, mediana (m) | 0,001 / 0,011 / 0,034 | 0,004 / 0,036 / 0,103 |
| Distancia de trayectoria a fp32 a 1 / 3 / 5 s, p95 (m) | 0,006 / 0,034 / 0,108 | 0,013 / 0,097 / 0,272 |

| ADE contra la trayectoria registrada a 1 / 3 / 5 s (m) | Valor |
|---|---|
| Paquete p150 | 0,136 / 0,708 / 1 (valor a 5 s truncado en la informacion disponible) |

## Requisitos de hardware

- Acelerador: una Tenstorrent Blackhole p150 (mesh `P150`); no se contempla ejecucion en GPU convencional dentro de este paquete.
- Memoria: no se detalla el consumo de VRAM/HBM del dispositivo; el checkpoint upstream ocupa 0,9 GB.
- GPU de referencia para comparacion: RTX 5090 en fp32 (TF32 off) y en autocast bf16, segun la evaluacion upstream.
- Despliegue: `tt serve changh95/auto_e2e-p150` (Tenstorrent CLI, `uv tool install tenstorrent`) o `tt-model serve changh95/auto_e2e-p150`; requiere Docker y descarga la imagen y los pesos al cache de Hugging Face.
- Arranque: la primera ejecucion descarga el checkpoint y compila kernels (varios minutos, el smoke test espera hasta 900 s); arranques posteriores estan listos en aproximadamente un minuto.
- Servidor en el puerto 20000 (o el siguiente libre); endpoint de salud en `/health`.
- Latencia y throughput por paso: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto temporal | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| auto_e2e-p150 (este paquete) | 79,9 M | 8 fotogramas (500 ms) | Tenstorrent p150 | Apache-2.0 (codigo) / CC BY-NC-SA 4.0 (pesos) | Hugging Face (paquete de despliegue) |
| AutowareFoundation/auto_e2e (upstream) | 79,9 M | 8 fotogramas (500 ms) | GPU CUDA (RTX 5090 en evaluacion) | Apache-2.0 (codigo) / CC BY-NC-SA 4.0 (pesos) | Hugging Face y GitHub |
| Otros modelos de conduccion end-to-end | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia de pesos CC BY-NC-SA 4.0: prohibido el uso comercial sin autorizacion; el codigo es Apache-2.0.
- Modelo de investigacion y demostracion: no apto para conduccion real ni para produccion sin validacion adicional.
- Dependencia de hardware especifico: solo funciona en Tenstorrent Blackhole p150; no hay ruta de despliegue en GPU dentro de este paquete.
- Requiere calibracion precisa por camara (intrinseca y `T_ref_from_camera`) y poses `T_world_from_ego` correctas; errores de calibracion degradan la trayectoria.
- El contrato HTTP es propio del modelo, no compatible con OpenAI; los clientes deben adaptarse al esquema JSON con imagenes en base64 y rasters npz.
- El estado por stream exige gestionar `reset` y `stream.id`; un stream nuevo copia el paso actual en el historial, comportandose como upstream sin historial.
- Sesgos y alucinaciones: no aplica el concepto linguistico, pero el modelo puede generar trayectorias fisicamente invalidas fuera de la distribucion de KITScenes.
- Idiomas: sin capacidades linguisticas; no disponible cualquier evaluacion multilingue.
- No se detallan sesgos demograficos, geograficos ni de condiciones meteorologicas del dataset de entrenamiento.

## Enlaces

- Repositorio del paquete: https://huggingface.co/changh95/auto_e2e-p150
- Modelo base upstream: https://huggingface.co/AutowareFoundation/auto_e2e
- Codigo upstream: https://github.com/autowarefoundation/auto_e2e (commit `4dfe81e9`)
- Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Tenstorrent tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Contrato de servicio del paquete: `code/tt_autoe2e/SERVING.md` dentro del repositorio
