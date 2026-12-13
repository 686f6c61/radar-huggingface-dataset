# fastforks/marigold-v2

## Resumen

Marigold V2 es un modelo de estimación de profundidad monocular desarrollado por Pavlovic, Wandel, Obukhov et al. (2026) y empaquetado por fastforks. A diferencia de los enfoques clasicos de depth estimation, reutiliza el transformer de 20 000 millones de parametros de Qwen-Image-Edit-2509 (Alibaba, Apache-2.0), adaptado mediante una LoRA de rango 128 especifica para profundidad y un decodificador VAE de Qwen afinado. El modelo produce profundidad logaritmica afin-invariante en un unico paso de rectified flow.

La relevancia de este modelo radica en su enfoque de reutilizacion: en lugar de entrenar un backbone de profundidad desde cero, aprovecha un modelo generativo de imagenes de gran escala y lo especializa con tecnicas de bajo rango. Esto permite obtener mapas de profundidad de alta calidad con un coste de adaptacion reducido, aunque a costa de un footprint de inferencia considerable (20 B de parametros, cuantizados a NF4 4-bit para hacerlo viable).

Este repositorio de Hugging Face es unicamente una model card: no contiene pesos. La herramienta fastforks descarga los pesos de los repositorios del autor y los verifica contra hashes SHA-256. El modelo esta marcado como tier experimental y su uso comercial esta permitido bajo licencia Apache-2.0, si bien la propia card advierte de que los terminos de los datos de entrenamiento no han sido verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer rectified-flow (base Qwen-Image-Edit-2509) con LoRA de profundidad y VAE decoder afinado |
| Parametros totales | 20 000 millones (20 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen, cualquier H x W >= 1) |
| Tipos de cuantizacion | NF4 4-bit (pesos publicados); fp16 y bf16 en inferencia portable |
| Idiomas soportados | no disponible (tarea de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (marigold-v2-depth-log-stage2-nf4.safetensors) |

## Arquitectura y entrenamiento

El modelo se construye sobre el transformer de Qwen-Image-Edit-2509, un modelo generativo texto-imagen de 20 B de parametros. Sobre esa base se aplica una LoRA de rango 128 entrenada especificamente para la tarea de profundidad, junto con un decodificador VAE de Qwen afinado (denominado depth/Log-stage2 en la nomenclatura del autor). La prediccion se formula como profundidad logaritmica afin-invariante y se obtiene en un unico paso de rectified flow, lo que evita los procesos iterativos de difusion tipicos en modelos de profundidad generativos.

El entrenamiento se realizo sobre datos sinteticos de profundidad, segun describe el paper Marigold V2 (arXiv 2609.08084). No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO (no aplicables en principio a una tarea de regresion densa como esta). Los pesos publicados por fastforks son una conversion: transformer en NF4, LoRA, constantes plegadas y VAE 2D, bajo licencia Apache-2.0 heredada del modelo base.

## Capacidades

- Estimacion de profundidad monocular a partir de una unica imagen RGB.
- Salida de mapa de profundidad o profundidad inversa con tipo `affine_invariant_log` (profundidad logaritmica relativa, sin escala ni desplazamiento absolutos).
- Entrada de cualquier resolucion H x W >= 1, con redimensionado o padding interno; probado hasta 1988x2880 en fp16 sobre RTX 5060 Ti 16 GB.
- Dos backends de ejecucion: `portable` y `kernels` (kernels optimizados publicados en fastforks/kernels).
- Soporte de `torch.compile` y de TensorRT (bf16) para aceleracion en produccion.
- No soporta tool calling, function calling, agentes ni capacidades multilingues: es un modelo puramente de vision.
- No dispone de modo thinking ni de salidas de texto.

## Casos de uso

- Reconstruccion 3D y fotogrametria: el mapa de profundidad relativa sirve como entrada para pipelines de estructura-from-motion o para generar nubes de puntos densas a partir de imagenes individuales, aprovechando la calidad del backbone generativo de 20 B.
- Realidad aumentada y sustitucion de fondo: la profundidad afin-invariante permite segmentar primer plano y fondo en tiempo de desarrollo, con resoluciones de entrada altas (hasta 1988x2880) utiles para composicion de video.
- Robotica y navegacion: estimacion de profundidad a partir de una sola camara RGB en lugar de sensores LiDAR o estereo, adecuada para prototipos donde el coste del hardware importa.
- Generacion de mapas de disparidad para postproceso de imagen: desenfoque de profundidad, bokeh sintetico o efectos de reenfoque en editores, usando la salida logaritmica como mascara de profundidad.
- Preprocesado para modelos de difusion condicionados por profundidad (ControlNet y similares): Marigold V2 puede actuar como extractor de profundidad de referencia para pipelines de generacion de imagen.
- Analisis de escenas en inspeccion industrial o agricultura: estimacion de distancias relativas en imagenes capturadas con camaras fijas, donde la escala absoluta no es critica pero si la coherencia espacial.
- Aceleracion en produccion: con el backend `kernels`, una imagen de 994x1482 se procesa en 3805 ms (frente a 4763 ms en portable) con 1408 MiB de memoria pico asignada, lo que permite integrarlo en servicios con GPUs de gama media.

## Benchmarks y rendimiento

Resultados de precision (AbsRel / delta1) publicados en la model card:

| Variante | Dataset | original half | portable | kernels | portable + torch.compile | TensorRT |
|---|---|---|---|---|---|---|
| marigold-v2-depth | NYUv2 test | no disponible | 0.0386 / 0.9840 | 0.0386 / 0.9840 | no disponible | no disponible |
| marigold-v2-depth | iBims-1 | no disponible | 0.0291 / 0.9877 | 0.0291 / 0.9877 | 0.0291 / 0.9878 | no disponible |
| marigold-v2-depth | iBims-1 (primeras 10) | 0.0403 / 0.9702 | 0.0403 / 0.9701 | no disponible | 0.0403 / 0.9701 | no disponible |

Rendimiento (RTX 5060 Ti 16 GB, sm_120):

| Modelo | Entrada | original fp32 | original | portable | kernels | Aceleracion kernels vs portable |
|---|---|---|---|---|---|---|
| marigold-v2-depth | 994x1482 | OOM | OOM | 4763 ms | 3805 ms | 1.3x |

Carga y primera llamada:

| Modelo | Carga original | Carga portable | Carga kernels | Primera llamada original | Primera llamada portable | Primera llamada kernels |
|---|---|---|---|---|---|---|
| marigold-v2-depth | 174.65 s (518x770) | 7.80 s | 6.20 s | 1.76 s (518x770) | 5.09 s | 3.89 s |

`torch.compile` y TensorRT: a 994x1482, portable 4763 ms frente a compile 4599 ms (141 s de compilacion en frio); a 480x640, portable 1179 ms frente a TensorRT 1156 ms con motor bf16 (137 s de construccion ONNX + engine). La memoria pico con compile sube a 1959 MiB asignados / 2120 reservados.

## Requisitos de hardware

- VRAM estimada: 1408 MiB asignados / 1838 reservados a 994x1482 en fp16; hasta 12.8 GiB pico asignados (13.5 reservados) a 1988x2880 en RTX 5060 Ti 16 GB.
- GPU recomendadas: RTX 5060 Ti 16 GB (probada por el autor de la card); en general cualquier GPU con al menos 16 GB para resoluciones altas. A 994x1482 basta con ~2 GB, por lo que cabria en GPUs consumer de 8 GB.
- Cabe en GPU consumer: si, incluidas RTX 3060/4060/5060 y superiores, con margen segun resolucion.
- Opciones de despliegue: libreria fastforks (backends `portable` y `kernels`), `torch.compile`, TensorRT (bf16, via ONNX). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput: 4763 ms (portable) / 3805 ms (kernels) por imagen a 994x1482; 1179 ms a 480x640 en portable. La carga inicial en portable es de 7.80 s y la primera llamada de 5.09 s (3.89 s con kernels).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marigold V2 (este) | 20 B (NF4) | cualquier H x W | rectified flow sobre Qwen-Image-Edit | Apache-2.0 | pesos via fastforks |
| metric3d-vit-large | no disponible | imagen + intrinsics | metrico, requiere focal | no disponible | mencionado en la card |
| da3metric-large | no disponible | imagen + intrinsics | metrico (metros = salida x focal / 300) | no disponible | mencionado en la card |
| unidepth-v2-vitl14 | no disponible | imagen (estima camara) | metrico auto-calibrado | no disponible | mencionado en la card |
| depth-pro | no disponible | imagen (estima camara) | metrico auto-calibrado | no disponible | mencionado en la card |

La informacion proporcionada no incluye resultados de benchmarks de estos modelos comparables, por lo que no es posible una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- La salida es profundidad relativa (`affine_invariant_log`): no proporciona metros absolutos sin calibracion externa; no es apta para medicion metrica directa.
- Tier experimental: el propio autor la clasifica como experimental, lo que desaconseja su uso en produccion critica sin validacion propia.
- Los terminos de los datos de entrenamiento no han sido verificados, segun advierte la card; aunque la licencia del codigo y pesos es Apache-2.0, conviene revisar antes de un uso comercial a gran escala.
- El repositorio no aloja pesos: depende de la descarga desde repositorios del autor y de la verificacion SHA-256 de fastforks; si esos enlaces caen, el modelo no es desplegable desde este repo.
- Riesgo de alucinacion de profundidad en regiones ambiguas (superficies reflectantes, texturas repetitivas, oclusiones), inherente a los modelos monoculares.
- Resolucion de entrada muy alta (1988x2880) requiere hasta ~13.5 GiB reservados, lo que limita su uso a GPUs con 16 GB o mas.
- No soporta texto, tool calling ni agentes; cualquier caso de uso conversacional o multimodal queda fuera de su alcance.
- No se documentan sesgos especificos ni cobertura geografica o demografica del dataset sintetico de entrenamiento.

## Enlaces

- Hugging Face (model card): https://huggingface.co/fastforks/marigold-v2
- Pesos del autor (NF4): https://huggingface.co/fastforks/marigold-v2-depth-nf4
- Archivo de pesos: https://huggingface.co/fastforks/marigold-v2-depth-nf4/resolve/main/marigold-v2-depth-log-stage2-nf4.safetensors
- Codigo fastforks: https://github.com/kleinicke/fastforks
- Kernels backend: https://huggingface.co/fastforks/kernels
- Codigo original Marigold V2: https://github.com/huawei-bayerlab/marigold-v2
- Paper: arXiv 2609.08084
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Card TOML con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/depth/models/marigold_v2/card.toml
- Evidencia de licencia: https://huggingface.co/huawei-bayerlab/marigold-v2/blob/main/README.md
