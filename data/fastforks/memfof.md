# fastforks/memfof

## Resumen

MEMFOF (memory-efficient multi-frame optical flow) es una red neuronal para la estimación de flujo óptico denso entre fotogramas consecutivos de vídeo. Lo desarrollan Bargatin et al. (2025) y el repositorio `fastforks/memfof` es una ficha de integración, sin pesos propios, que porta la red original de `msu-video-group/memfof` al framework fastforks y descarga los pesos publicados por los autores con verificación SHA-256.

La arquitectura sigue el esquema RAFT: codificador de contexto ResNet34, atención GMA, pirámide de correlación all-pairs y bloque de actualización ConvNeXt, operando a resolución 1/16 y procesando tres fotogramas para predecir de forma conjunta el flujo hacia atrás y hacia delante del fotograma central. La variante expuesta aquí recibe un par (imagen1, imagen2), lo replica como (imagen1, imagen1, imagen2) y devuelve el flujo directo.

Es relevante porque ofrece un equilibrio poco habitual entre precisión y consumo de memoria: en sus checkpoints ajustados reporta 0,963 EPE en Sintel clean, 2,94 % Fl-all en KITTI 2015 y 3,289 % de error a 1 píxel en Spring, con licencia BSD-3-Clause que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RAFT-style con ResNet34 (contexto), GMA attention, piramide de correlacion all-pairs, bloque de actualizacion ConvNeXt y upsampling convexo 16x; multi-frame (3 fotogramas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen, no texto); resolucion de entrada H x W >= 256 para `memfof` y `memfof-spring`, >= 128 para `memfof-kitti` y `memfof-sintel`, con padding a multiplo de 16 |
| Tipos de cuantizacion | fp16 en inferencia (probado); fp32 en el codigo original; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (tarea de vision, sin componente linguistico) |
| Licencia | BSD-3-Clause (codigo y pesos; uso comercial permitido) |
| Formato de pesos | safetensors (pesos de los autores, no alojados en este repo) |

## Arquitectura y entrenamiento

MEMFOF es una red convolucional de estimacion de flujo optico inspirada en RAFT. El codificador de contexto es un ResNet34 que se aplica a los tres fotogramas de entrada; sobre esas caracteristicas actua una atencion GMA (Global Motion Aggregation). Las caracteristicas de 1024 canales alimentan una piramide de correlacion all-pairs dirigida al fotograma anterior y al siguiente, y un bloque de actualizacion basado en ConvNeXt refina iterativamente el campo de flujo, que se reescala con un upsampling convexo de factor 16. La red predice simultaneamente el flujo backward y forward del fotograma central, lo que reduce el coste frente a ejecutar dos veces un modelo de par.

El entrenamiento sigue el esquema del paper original: primero TartanAir y FlyingThings3D (parte de SceneFlow) y despues una mezcla de FlyingThings3D, Sintel, KITTI 2015 y HD1K (configuracion TSKH). Se publican cuatro checkpoints: el base (`memfof`), y sendos ajustes finos para KITTI, Sintel y Spring. No se documentan en la informacion disponible datos de RLHF, DPO ni tecnicas de decodificacion especulativa, al no tratarse de un modelo generativo de texto.

## Capacidades

- Estimacion de flujo optico denso por pixel: devuelve (dx, dy) en pixeles entre dos imagenes RGB consecutivas.
- Prediccion conjunta de flujo forward y backward del fotograma central en la formulacion multi-frame original.
- Entrada de imagenes de resolucion arbitraria con padding a multiplo de 16 (minimo 256 para `memfof` y `memfof-spring`, 128 para `memfof-kitti` y `memfof-sintel`).
- Backends `portable` (PyTorch puro) y `kernels` (kernels CUDA optimizados), con soporte de `torch.compile` y exportacion a ONNX y TensorRT.
- Verificacion de integridad de los pesos mediante SHA-256 en la carga.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision por fotogramas.

## Casos de uso

- Estabilizacion de video y postproduccion: estimar el movimiento entre fotogramas consecutivos para alimentar etapas de warping, interpolacion o compensacion de movimiento en pipelines de edicion.
- Interpolacion de fotogramas (frame interpolation): el flujo forward/backward del fotograma central es la entrada natural de algoritmos de sintesis de fotogramas intermedios en video de alta tasa.
- Vision por computador en robotica y conduccion: el ajuste `memfof-kitti` esta afinado sobre KITTI 2015 y sirve para estimar movimiento de escena en secuencias de camara estereo o monocular.
- Analisis de movimiento en video cientifico o de vigilancia: el ajuste `memfof-spring` (error 3,289 % a 1 px en Spring) esta pensado para escenas sinteticas de alta precision subpixel.
- Preprocesado para tareas downstream: usar el campo de flujo como caracteristica para segmentacion de video, deteccion de movimiento o seguimiento de objetos.
- Procesado por lotes en GPU de consumo: con el backend `kernels` y fp16, `memfof` procesa 1080x1920 en 349 ms con 917 MiB de pico asignado, lo que permite integrarlo en servidores con una sola RTX 5060 Ti de 16 GB.
- Despliegue en produccion con TensorRT: la exportacion a ONNX y la construccion de motor TensorRT estan documentadas para reducir latencia en inferencia por lotes.

## Benchmarks y rendimiento

Resultados de precision reportados por los autores (checkpoints ajustados):

| Benchmark | Metrica | Valor |
|---|---|---|
| Sintel test | EPE (clean) | 0,963 |
| KITTI 2015 test | Fl-all | 2,94 % |
| Spring test | Error a 1 px | 3,289 % |

Rendimiento medido en el repo (sintetico, 1080x1920, fp16, RTX 5060 Ti 16 GB):

| Variante | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Pico portable (MiB) | Pico kernels (MiB) |
|---|---|---|---|---|---|
| `memfof` | 531 | 433 | 349 | 1911 / 2196 | 917 / 1016 |
| `memfof-kitti` | OOM | 2202 | 1565 | 14515 / 14918 | 3805 / 4038 |
| `memfof-sintel` | OOM | 2177 | 1541 | 14156 / 14418 | 3805 / 4018 |
| `memfof-spring` | 1035 | 433 | 349 | 1900 / 2196 | 917 / 1016 |

Aceleracion del backend `kernels` frente a portable: 1,2x en `memfof` y `memfof-spring`, 1,4x en `memfof-kitti` y `memfof-sintel`; frente al codigo original, 1,5x en `memfof` y 3,0x en `memfof-spring`. Resolucion maxima probada en portable fp16: 1988x2880 para `memfof` y `memfof-spring` (9,0 GiB asignados, 10,6 reservados) y 1024x1024 para `memfof-kitti` y `memfof-sintel` (5,2 GiB asignados, 6,1 reservados).

## Requisitos de hardware

- VRAM estimada: desde menos de 1 GiB (917 MiB de pico asignado con `kernels` en 1080x1920 para `memfof`) hasta unos 3,8 GiB (3805 MiB) para los ajustes KITTI/Sintel a la misma resolucion; en portable los ajustes KITTI/Sintel suben a unos 14,5 GiB.
- GPU recomendadas: RTX 5060 Ti 16 GB es la referencia medida; cualquier GPU CUDA con al menos 4-6 GiB de VRAM es suficiente para `memfof` y `memfof-spring` en fp16 con el backend `kernels`. Para los ajustes KITTI/Sintel en portable se recomienda una GPU de 16 GiB o mas (A100, H100, RTX 4090, RTX 5090).
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 o RTX 5060 Ti 16 GB, especialmente con el backend `kernels`.
- Opciones de despliegue: fastforks (backends `portable` y `kernels`), PyTorch, `torch.compile`, exportacion ONNX y motor TensorRT fp16.
- Latencia y throughput: 349 ms por par a 1080x1920 con `kernels` en RTX 5060 Ti; 433 ms en portable; carga del modelo en 0,22-0,71 s (portable) y primera llamada de 0,29-1,04 s segun variante.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto de entrada | Precision reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MEMFOF (este) | RAFT multi-frame, 3 fotogramas | H x W arbitrario, min. 128/256, multiplo de 16 | Sintel clean EPE 0,963; KITTI 2015 Fl-all 2,94 %; Spring 1px 3,289 % | BSD-3-Clause | Pesos en HF (egorchistov), codigo en GitHub |
| RAFT (original) | RAFT de par de fotogramas | Resolucion fija por entrenamiento | no disponible en la informacion | BSD-3-Clause | Codigo y pesos publicos |
| Modelos de flujo optico de pares (genericos) | CNN de par | Variable | no disponible en la informacion | variable | variable |

No se dispone en la informacion proporcionada de resultados comparativos directos con otras implementaciones de flujo optico; la comparativa se limita a la categoria y al origen arquitectonico.

## Limitaciones y advertencias

- Este repositorio no contiene pesos: solo la ficha de integracion. La descarga de pesos depende de los enlaces del autor y de la verificacion SHA-256; si los enlaces cambian, la carga falla.
- El modelo esta marcado como "experimental" por el propio autor de la ficha; no se garantiza estabilidad de API ni de resultados en produccion.
- Solo procesa pares de imagenes (con la triplicacion interna del primer fotograma); no es un modelo de video completo ni maneja secuencias largas de forma nativa.
- Los ajustes KITTI y Sintel consumen mucha mas memoria en el backend portable (unos 14,5 GiB) y pueden provocar OOM en GPUs de consumo si no se usa `kernels` o TensorRT.
- Requiere padding a multiplo de 16 y resolucion minima de 128 o 256 segun variante; imagenes mas pequenas no son validas.
- No hay informacion sobre sesgos, alucinacion ni comportamiento multilingue porque no es un modelo linguistico; los sesgos relevantes serian los de los datasets de entrenamiento (TartanAir, SceneFlow, Sintel, KITTI, HD1K), dominados por escenas sinteticas y de conduccion.
- La licencia BSD-3-Clause permite uso comercial, pero la model card advierte de que el paquete original es de uso de investigacion y recomienda revisar las cadenas de licencia antes de cualquier otro uso.
- No se documentan limites de precision fuera de los dominios de entrenamiento (escenas no sinteticas, iluminacion extrema, oclusiones severas).

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/memfof
- Codigo fastforks: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernels
- Codigo original: https://github.com/msu-video-group/memfof (commit `a51de9fc59c6`)
- Pesos base: https://huggingface.co/egorchistov/optical-flow-MEMFOF-Tartan-T-TSKH
- Pesos KITTI: https://huggingface.co/egorchistov/optical-flow-MEMFOF-Tartan-T-TSKH-kitti
- Pesos Sintel: https://huggingface.co/egorchistov/optical-flow-MEMFOF-Tartan-T-TSKH-sintel
- Pesos Spring: https://huggingface.co/egorchistov/optical-flow-MEMFOF-Tartan-T-TSKH-spring
- Paper: Bargatin et al. 2025 (referenciado en la model card; no se proporciona URL directa)
