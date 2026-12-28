# fastforks/memflow

## Resumen

MemFlow es una red neuronal para estimación de flujo óptico (optical flow) que incorpora una memoria explícita del movimiento pasado. Diseñada por Dong y Fu y presentada en CVPR 2024, la arquitectura se basa en un esquema tipo RAFT que opera a resolución 1/8, con redes de características y contexto (BasicEncoder), una pirámide de correlación all-pairs, un bloque de codificación y actualización del movimiento con bloques depthwise-separable de kernel grande (SKFlow) en lugar de una GRU, y una lectura por atención de las características de movimiento de los fotogramas almacenados en memoria. El modelo produce como salida un campo de flujo por píxel (dx, dy en píxeles) entre dos imágenes RGB consecutivas.

El repositorio `fastforks/memflow` no aloja los pesos: es una model card que documenta el modelo, referencia los pesos originales publicados por los autores (variantes `memflow`, `memflow-kitti` y `memflow-sintel`, todas bajo licencia Apache-2.0) y verifica su integridad mediante SHA-256. La inferencia se ejecuta mediante la librería `fastforks`, que ofrece dos backends: `portable` (PyTorch) y `kernels` (kernels CUDA optimizados), con soporte para CUDA y PyTorch.

Su relevancia actual radica en el rendimiento en tareas de estimación de movimiento: el modelo reporta un EPE de 1,05 (clean) y 1,91 (final) en el test de Sintel, y un Fl-all del 4,10 % en KITTI 2015, con un backend `kernels` que reduce el tiempo de inferencia a 275 ms a 1080x1920 (una aceleración de 11,3x frente al código original).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal tipo RAFT a resolucion 1/8: BasicEncoder (feature y context networks), piramide de correlacion all-pairs, motion encoder + update block con bloques depthwise-separable de kernel grande (SKFlow) en lugar de GRU, lectura por atencion de memoria de movimiento y upsampling convexo 8x |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada H x W >= 128, rellenada a multiplo de 8; probado hasta 1024x2048 en fp16 |
| Tipos de cuantizacion | fp16 y fp32 (segun lo documentado en los benchmarks); no se mencionan otras cuantizaciones |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | Apache-2.0 (codigo y pesos de las tres variantes) |
| Formato de pesos | `.pth` (PyTorch); los pesos los descarga `fastforks` desde los enlaces de los autores y se verifican por SHA-256 |

## Arquitectura y entrenamiento

MemFlow sigue el esquema de RAFT (recurrent all-pairs field transforms) pero sustituye la GRU del bloque de actualizacion por bloques depthwise-separable de kernel grande (SKFlow) y anade un mecanismo de memoria: una lectura por atencion sobre las caracteristicas de movimiento de fotogramas pasados almacenados en memoria. La red opera a resolucion 1/8, con redes BasicEncoder para extraer caracteristicas de la imagen y del contexto, una piramide de correlacion all-pairs para el matching, y un upsampling convexo 8x para recuperar el flujo a resolucion completa.

El entrenamiento utiliza datos sinteticos: FlyingChairs (Freiburg) y Freiburg SceneFlow (FlyingThings3D, Driving y Monkaa), partiendo del checkpoint de SKFlow entrenado sobre FlyingChairs + FlyingThings3D. No se documentan datos sobre RLHF/DPO ni sobre composicion exacta del dataset mas alla de los conjuntos citados. La evaluacion publicada en la model card (val_decoder_depth 15) reporta EPE 1,05 (clean) / 1,91 (final) en Sintel y Fl-all 4,10 % en KITTI 2015.

## Capacidades

- Estimacion de flujo optico denso: calcula por pixel el movimiento (dx, dy en pixeles) desde la primera imagen a la segunda.
- Procesamiento de pares de imagenes RGB (fotogramas consecutivos) o de secuencias de video con memoria de movimiento.
- Entrada de cualquier resolucion H x W >= 128, rellenada a multiplo de 8; probado hasta 1024x2048.
- Soporte de CUDA y PyTorch; dos backends de inferencia: `portable` (PyTorch) y `kernels` (kernels CUDA optimizados).
- Soporte de `torch.compile` y exportacion a ONNX con engine TensorRT (fp16 y fp32 segun configuracion).
- Tres variantes especializadas: `memflow` (entrenada en cosas/FlyingThings), `memflow-kitti` y `memflow-sintel`.
- No es un modelo de lenguaje: no ofrece generacion de texto, codigo, matematicas, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Estimacion de movimiento en video: procesar pares de fotogramas consecutivos para obtener un campo de flujo denso util en seguimiento de objetos, estabilizacion de video o superresolucion temporal. La memoria de movimiento permite aprovechar el contexto de fotogramas anteriores en secuencias.
- Vision por computador en conduccion autonoma: la variante `memflow-kitti` esta ajustada al dataset KITTI 2015 (escenas de trafico) y su evaluacion reporta Fl-all 4,10 % en test, lo que la hace adecuada para estimar el movimiento de escena y de vehiculos.
- Interpolacion de fotogramas y retimacion: el flujo bidireccional entre pares de fotogramas se usa para sintetizar fotogramas intermedios y sincronizar o ralentizar video.
- Analisis de escenas sinteticas: la variante `memflow-sintel` esta orientada a SIntel, con EPE 1,05 (clean) / 1,91 (final), adecuada para pipelines de edicion de video generativo o animacion.
- Pipelines de investigacion en estereo y estructura del movimiento (SfM/MVS): el flujo denso actua como modulo de correspondencia para reconstruccion 3D y odometria visual.
- Despliegue en produccion con aceleracion: el backend `kernels` reduce la inferencia a 275 ms a 1080x1920 (11,3x mas rapido que el codigo original) con pico de 1607 MiB, permitiendo procesar video a resolucion 1080p en GPU consumer.
- Integracion en pipelines PyTorch con exportacion a ONNX/TensorRT: util cuando se requiere una engine fija para inferencia de baja latencia en entornos de produccion.

## Benchmarks y rendimiento

### Precisión (Sintel test y KITTI 2015 test, val_decoder_depth 15)

| Metrica | Valor |
|---|---|
| Sintel test EPE (clean) | 1,05 |
| Sintel test EPE (final) | 1,91 |
| KITTI 2015 test Fl-all | 4,10 % |

### Velocidad y memoria (flujo sintetico, 1080x1920, RTX 5060 Ti 16 GB, sm_120)

| Modelo | Original | Portable | Kernels | Speed-up vs original | Speed-up vs portable | Pico MiB (original) | Pico MiB (portable) | Pico MiB (kernels) |
|---|---|---|---|---|---|---|---|---|
| `memflow` | 3116 ms | 955 ms | 275 ms | 11,3x | 3,5x | 15061 / 15594 | 6032 / 6164 | 1607 / 1758 |
| `memflow-kitti` | 3247 ms | 955 ms | 275 ms | 11,8x | 3,5x | 15061 / 15594 | 6032 / 6144 | 1607 / 1758 |
| `memflow-sintel` | 3214 ms | 955 ms | 275 ms | 11,7x | 3,5x | 15061 / 15634 | 6032 / 6164 | 1607 / 1760 |

### Arranque y primera llamada (375x1242)

| Modelo | Carga (s) original | Carga (s) portable | Carga (s) kernels | Primera llamada (s) original | Primera llamada (s) portable | Primera llamada (s) kernels |
|---|---|---|---|---|---|---|
| `memflow` | 0,16 | 0,16 | 0,34 | 3,82 | 1,12 | 0,11 |
| `memflow-kitti` | 0,14 | 0,15 | 0,34 | 3,06 | 1,11 | 0,11 |

### torch.compile y TensorRT

| Modelo | Entrada | Portable | Compile | TensorRT | Kernels | Preparacion compile | Build ONNX + engine | Pico portable | Pico compile | Pico kernels | Pico TensorRT |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `memflow` | 1080x1920 | 955 ms | 1642 ms | 780 ms | 275 ms | 78,9 s | 264 s | 6032 / 6164 | 6813 / 6946 | 1607 / 1758 | 12698 / 12698 |
| `memflow` | 384x1248 | 142 ms | – | 178 ms (engine fp32) | – | – | 99,3 s | 496 / 542 | – | – | 1171 / 1176 |
| `memflow-kitti` | 1080x1920 | 955 ms | 1644 ms | 780 ms | 275 ms | 72,6 s | 265 s | 6032 / 6144 | 6813 / 6946 | 1607 / 1758 | 12698 / 12698 |
| `memflow-kitti` | 384x1248 | 142 ms | – | 135 ms | – | – | 330 s | 488 / 544 | – | – | 859 / 864 |
| `memflow-sintel` | 1080x1920 | 955 ms | 1640 ms | 780 ms | 275 ms | 76,0 s | 266 s | 6032 / 6164 | 6813 / 6946 | 1607 / 1760 | 12698 / 12698 |
| `memflow-sintel` | 384x1248 | 142 ms | – | 137 ms | – | – | 140 s | 496 / 542 | – | – | 887 / 892 |

## Requisitos de hardware

- VRAM estimada para inferencia (1080x1920, fp16): backend `portable` ~6,0 GiB pico asignado (6,2 GiB reservado); backend `kernels` ~1,6 GiB pico asignado (1,8 GiB reservado). En 384x1248, `portable` ~0,5 GiB.
- GPU recomendadas: el modelo se ha probado en RTX 5060 Ti 16 GB (sm_120); no se documentan pruebas en A100, H100 ni otras GPU.
- Cabe en GPU consumer: si, con backend `portable` en GPU de 16 GB (probado hasta 1024x2048 con ~8,2 GiB pico asignado); con backend `kernels` el consumo baja a ~1,6 GiB a 1080x1920, por lo que cabe en GPU consumer de 8 GB o menos segun resolucion.
- Opciones de despliegue: libreria `fastforks` con backends `portable` (PyTorch) y `kernels` (kernels CUDA); soporte de `torch.compile` y exportacion a ONNX con engine TensorRT.
- Latencia y throughput estimados: 275 ms por par a 1080x1920 con `kernels` en RTX 5060 Ti 16 GB (955 ms con `portable`, 780 ms con TensorRT, 3116-3247 ms con el codigo original); 142 ms a 384x1248 con `portable` y 135-178 ms con TensorRT.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de flujo optico en la informacion proporcionada; las unicas cifras disponibles son las del propio MemFlow frente a su codigo original (misma arquitectura, distintas implementaciones). No disponible.

## Limitaciones y advertencias

- El repositorio `fastforks/memflow` no aloja los pesos: el usuario debe descargarlos de los enlaces de los autores y verificar el SHA-256 documentado. Sin acceso a esos enlaces la inferencia no es posible.
- Restricciones de licencia: el codigo se declara Apache-2.0, pero la model card cita "Original-code strings, recorded as they are (research-use package; check them before any other use)"; conviene revisar los avisos del repositorio original de DQiaole/MemFlow antes de uso comercial.
- El modelo es experimental ("Tier: experimental") segun la model card; puede no ser adecuado para produccion sin validacion.
- La model card menciona la salida como flujo (dx, dy) y no documenta sesgos ni tasa de alucinacion (no aplica en el sentido de un modelo de lenguaje).
- Rendimiento en escenas reales fuera de KITTI/Sintel no esta documentado; las metricas publicadas son de casos concretos (SIntel test, KITTI 2015 test).
- La entrada debe ser H x W >= 128 y se rellena a multiplo de 8, lo que introduce coste computacional en resoluciones arbitrarias.
- Las pruebas de rendimiento se han realizado en una unica GPU (RTX 5060 Ti 16 GB, sm_120); no se conocen cifras en otras arquitecturas.
- La variante `memflow-sintel` comparte red y ajustes con `memflow-kitti` y su medida aparece parcialmente duplicada en los benchmarks, segun indica la model card.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/memflow
- Codigo fastforks: https://github.com/kleinicke/fastforks
- Kernels para backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Codigo original DQiaole/MemFlow (commit `5486fb88a55b`): https://github.com/DQiaole/MemFlow
- Pesos `memflow@1`: https://github.com/DQiaole/MemFlow/releases/download/v1.0.0/MemFlowNet_things.pth
- Pesos `memflow-kitti@1`: https://github.com/DQiaole/MemFlow/releases/download/v1.0.0/MemFlowNet_kitti.pth
- Pesos `memflow-sintel@1`: https://github.com/DQiaole/MemFlow/releases/download/v1.0.0/MemFlowNet_sintel.pth
- Metadatos `card.toml` (hashes completos SHA-256): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/flow/models/memflow/card.toml
- Licencia original: https://github.com/DQiaole/MemFlow/blob/5486fb88a55b04c2e2b292b3abaa7641d9988831/LICENSE
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Paper: no disponible en la informacion proporcionada (referencia: Dong & Fu, CVPR 2024)
