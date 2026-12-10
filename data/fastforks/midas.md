# fastforks/midas

## Resumen

MiDaS v3.1 es un modelo de estimacion de profundidad monocular relativa desarrollado por el grupo ISL de Intel (Birkl et al., 2023). Dada una unica imagen RGB, produce un mapa de profundidad inversa relativa (sin escala absoluta en metros), util para reconstruccion 3D, segmentacion por profundidad, efectos de desenfoque y realidad aumentada. Combina un codificador BEiT-L/16 con un decodificador DPT, una arquitectura transformer vision clasica para tareas densas de prediccion por pixel.

El repositorio de Hugging Face `fastforks/midas` no aloja pesos: es una model card que describe como el runtime `fastforks` descarga los pesos originales desde los releases del repositorio oficial de MiDaS en GitHub y los verifica mediante SHA-256. La variante disponible es `midas-dpt-beit-large-512@1`, que corresponde a `dpt_beit_large_512.pt`. El modelo fue entrenado sobre una mezcla de 12 conjuntos de datos de profundidad y estereo, lo que le permite generalizar a dominios muy diversos (interiores, exteriores, escenas sinteticas, fotografia de internet).

Es relevante porque ofrece estimacion de profundidad densa de alta calidad con una sola imagen y sin calibracion de camara, con un rendimiento optimizado por el runtime `fastforks` (aceleracion de hasta 5x frente al codigo original en fp32 y menor consumo de memoria). La licencia del codigo es MIT; la de los pesos no esta declarada de forma separada por los autores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision (codificador BEiT-L/16 + decodificador DPT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de cualquier H x W >= 8) |
| Tipos de cuantizacion | fp32 (original), fp16 (portable y kernels); no se documentan otras |
| Idiomas soportados | no aplica (modelo de vision, sin entrada de texto) |
| Licencia | Codigo MIT; pesos sin licencia separada declarada por los autores (repo marcado como `other` / `see-model-card`, paquete de uso en investigacion) |
| Formato de pesos | `.pt` (PyTorch, checkpoint original descargado desde GitHub); no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

MiDaS v3.1 emplea un codificador BEiT-L/16 preentrenado y un decodificador DPT (Dense Prediction Transformer) que reconstruye un mapa denso de profundidad a resolucion de entrada. El modelo produce profundidad inversa relativa (`inverse_depth`), es decir, valores proporcionales a 1/distancia, sin escala metrica. La entrada admite cualquier resolucion H x W >= 8; el modelo redimensiona o rellena internamente hasta su resolucion de trabajo (512 en la variante `-512`), por lo que el coste depende de la relacion de aspecto y no del numero de pixeles de entrada.

El entrenamiento combina 12 conjuntos de datos de profundidad y estereo segun el paper de MiDaS v3.1 (arXiv 2307.14460): ReDWeb, DIML, Movies, MegaDepth, WSVD, TartanAir, HRWSI, ApolloScape, BlendedMVS, IRS, KITTI y NYU Depth V2. La model card menciona explicitamente KITTI stereo/optical flow 2012/2015, NYU Depth V2, MegaDepth (colecciones fotograficas de internet con profundidad SfM/MVS) y TartanAir. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de vision puro. La innovacion practica del paquete `fastforks` es el runtime con backend `kernels` (kernels CUDA propios) que reduce latencia y memoria frente a la implementacion original en PyTorch.

## Capacidades

- Estimacion de profundidad monocular densa a partir de una unica imagen RGB.
- Salida de profundidad inversa relativa (`inverse_depth`), invariante a escala y desplazamiento.
- Procesamiento de imagenes de cualquier resolucion con H x W >= 8 (redimensionado/relleno interno).
- Ejecucion en dos backends: `portable` (PyTorch estandar) y `kernels` (kernels CUDA optimizados).
- Compatibilidad con `torch.compile` y exportacion a TensorRT (fp16) para aceleracion adicional.
- No soporta tool calling, agentes, texto ni razonamiento multi-paso: es exclusivamente un modelo de vision.
- No dispone de modo thinking, vision multimodal ni audio.

## Casos de uso

- Reconstruccion 3D y nubes de puntos: el mapa de profundidad inversa permite generar nubes de puntos o mallas a partir de una sola imagen, util en fotogrametria ligera y escaneo de escenas sin equipo estereo.
- Efectos de desenfoque selectivo (bokeh sintetico): aplicar desenfoque proporcional a la profundidad estimada en postproduccion fotografica o de video, sin necesidad de calibracion de camara.
- Realidad aumentada y sustitucion de fondo: segmentar primer plano y fondo mediante umbrales de profundidad para insertar objetos virtuales o reemplazar el fondo en tiempo real.
- Navegacion asistida y robotica de bajo coste: estimar obstaculos y distancias relativas en robots o drones con una unica camara monocular, donde la escala absoluta no es critica.
- Preprocesado para modelos 3D y NeRF: usar el mapa de profundidad como inicializacion o regularizacion en pipelines de reconstruccion neuronal, reduciendo el numero de vistas necesarias.
- Analisis de escenas en interiores: ordenar objetos por profundidad, calcular areas o planos dominantes en imagenes de NYU Depth V2 y similares, gracias al entrenamiento con datos de interiores.
- Automatizacion de control de calidad en vision industrial: detectar desniveles o separaciones relativas entre piezas en imagenes de inspeccion, con latencias de decenas de milisegundos en GPU consumer.

## Benchmarks y rendimiento

La model card no incluye resultados de precision numericos completos (la seccion de accuracy queda truncada). Si se documentan mediciones de velocidad y memoria en una RTX 5060 Ti 16 GB (sm_120):

| Escenario | Original fp32 | Portable (fp16) | Kernels | Aceleracion kernels vs original |
|---|---|---|---|---|
| Sintetico 518x770 | 399 ms | 75,6 ms | 63,9 ms | 5,0x |
| Middlebury 2014 half 994x1482 | 386 ms | 78,8 ms | 63,9 ms | 5,2x |
| 480x640 | no disponible | 79,3 ms | 52,1 ms | no disponible |
| 720x1280 | no disponible | 141,1 ms | 96,0 ms | no disponible |
| 1080x1920 | no disponible | 141,2 ms | 96,0 ms | no disponible |
| 12 MP 3000x4000 | no disponible | 81,6 ms | 53,1 ms | no disponible |

Memoria pico (MiB, asignada/reservada): original 2759/2858, portable 975/1418, kernels 986/1436 en 518x770. Carga del modelo: 5,16 s (original), 2,49 s (portable), 0,28 s (kernels). Primera llamada: 1,14 s / 0,09 s / 0,07 s. Con `torch.compile` la inferencia baja a 58,8 ms y con TensorRT fp16 a 52,2 ms (frente a 78,8 ms portable). No se han publicado resultados de benchmarks de precision (por ejemplo, RMSE en NYU Depth V2) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 1,0-1,5 GiB en fp16 con el runtime `fastforks` (pico reservado de 1418-1436 MiB en las pruebas); el codigo original en fp32 requiere unos 2,8-2,9 GiB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA moderna; las pruebas se realizaron en RTX 5060 Ti 16 GB (sm_120). Para el backend `kernels` se requieren kernels CUDA compilados para la arquitectura objetivo.
- Cabe holgadamente en GPU consumer: RTX 3060, RTX 4060, RTX 4090, etc. Tambien es viable en CPU con el backend portable, aunque con mayor latencia.
- Opciones de despliegue: runtime `fastforks` (backends `portable` y `kernels`), PyTorch nativo, `torch.compile` y TensorRT (exportacion ONNX + engine). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: 52-96 ms por imagen en RTX 5060 Ti 16 GB segun resolucion y backend; la primera llamada tras la carga es de 0,07-0,09 s con `portable`/`kernels`.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo de salida | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiDaS v3.1 (BEiT-L/16 + DPT) | no disponible | Profundidad inversa relativa | Cualquier H x W >= 8 | Codigo MIT; pesos sin licencia separada | Pesos en GitHub isl-org/MiDaS; card en HF fastforks |
| Depth Anything V2 (mencionado en la card como `da3mono-large`) | no disponible | Profundidad relativa | Imagen RGB | no disponible en esta informacion | Referenciado en la card de fastforks |
| ZoeDepth (mencionado como `zoedepth-nk`) | no disponible | Profundidad metrica/relativa | Imagen RGB | no disponible en esta informacion | Referenciado en la card de fastforks |
| Metric3D (`metric3d-vit-large`) | no disponible | Profundidad metrica (requiere intrinsics) | Imagen RGB + K | no disponible en esta informacion | Referenciado en la card de fastforks |

La informacion proporcionada solo detalla MiDaS v3.1; los demas modelos se citan como variantes del runtime `fastforks` sin especificaciones completas, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- La salida es profundidad relativa (inversa), no metrica: no se pueden obtener distancias en metros sin calibracion o un modelo metrico adicional.
- No hay resultados de precision publicados en la informacion disponible; la calidad en dominios muy distintos al entrenamiento (por ejemplo, imagenes medicas o macro) no esta garantizada.
- Los pesos no tienen una licencia separada declarada por los autores; el repositorio se marca como paquete de uso en investigacion. Verificar la licencia antes de cualquier uso comercial, aunque el codigo sea MIT.
- El modelo puede fallar en escenas con superficies reflectantes, transparentes o texturas repetitivas, limitacion habitual de la profundidad monocular.
- No procesa texto ni soporta instrucciones; no es adecuado para tareas multimodales ni de razonamiento.
- La card esta truncada en la seccion de accuracy, por lo que no se pueden verificar sesgos especificos ni errores por subgrupo.
- El backend `kernels` requiere compilacion para la arquitectura CUDA concreta; en GPUs no soportadas hay que recurrir al backend `portable`.
- El repositorio de Hugging Face no contiene pesos: la descarga depende de la disponibilidad de los releases de GitHub de isl-org/MiDaS.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/midas
- Codigo del runtime fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Codigo original de MiDaS: https://github.com/isl-org/MiDaS
- Licencia original: https://github.com/isl-org/MiDaS/blob/454597711a62eabcbf7d1e89f3fb9f569051ac9b/LICENSE
- Pesos de la variante: https://github.com/isl-org/MiDaS/releases/download/v3_1/dpt_beit_large_512.pt
- Paper de MiDaS v3.1: https://arxiv.org/abs/2307.14460
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Ficha de la variante (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/depth/models/midas/card.toml
