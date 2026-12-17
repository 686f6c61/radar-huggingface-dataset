# BitesBytesLab/MobileCLIP2-S2-CoreML

## Resumen

MobileCLIP2-S2-CoreML es una conversión a CoreML del modelo `apple/MobileCLIP2-S2` de Apple, optimizada específicamente para ejecutarse en el Apple Neural Engine (ANE) de dispositivos con iOS 18+ y macOS 15+. El modelo original es un CLIP de nueva generación con un codificador de imagen FastViT-MCi2 y un codificador de texto transformer bidireccional de 12 capas con dimensión de embedding de 512. Esta conversión, realizada por BitesBytesLab, aplica cuantización heterogénea de 8 bits y diversas correcciones numéricas para lograr el 100% de residencia en el ANE.

El paquete completo ocupa 107,87 MB (frente a los 198,91 MB de la versión FP16 de referencia) e incluye dos modelos CoreML precompilados (imagen y texto), una tabla de vocabulario INT8 con mapeo en memoria, el tokenizador BPE de CLIP y metadatos. Está pensado para clasificación de imágenes zero-shot y recuperación imagen-texto directamente en dispositivo, sin necesidad de conexión a servidores externos.

La relevancia de esta ficha radica en que demuestra una integración práctica y verificada de un modelo multimodal en hardware móvil de Apple, con métricas detalladas de latencia, memoria y precisión numérica medidas en un iPhone 17 Pro físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP dual-encoder: FastViT-MCi2 (imagen) + TextTransformer bidireccional de 12 capas (texto), embed_dim = 512 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens (secuencia de texto maxima) |
| Tipos de cuantizacion | Heterogenea: W8A16 per-channel (convs 1x1 y linears de imagen), LUT8 K-Means per-grouped-channel g=32 (linears de texto), INT8 per-row simetrico (tabla de vocabulario), FP16 (convs espaciales, SE, MobileOne, qkv de etapa 3) |
| Idiomas soportados | no disponible (el tokenizador es BPE de CLIP, orientado a ingles) |
| Licencia | apple-amlr (Apple Machine Learning Research Model License) |
| Formato de pesos | CoreML `.mlmodelc` precompilado (MLProgram) + safetensors (tabla de embeddings INT8) |

## Arquitectura y entrenamiento

El modelo base `apple/MobileCLIP2-S2` emplea una arquitectura CLIP de dos torres. El codificador de imagen se basa en FastViT-MCi2, una red hibrida que combina convoluciones con atencion, con bloques MobileOneBlock y RepMixer reparametrizables. El codificador de texto es un transformer bidireccional de 12 capas con embedding de 512 dimensiones y longitud maxima de 77 tokens. La salida de ambas torres son vectores de 512 dimensiones en FP16 que se comparan mediante producto escalar escalado por `logit_scale = 4.023026` (exp = 55.8699).

La conversión a CoreML introduce varias optimizaciones tecnicas destacables. Se reparametrizan en FP64 los 131 modulos MobileOneBlock/RepMixer/RepConditionalPosEnc y se pliegan estaticamente 44 bloques ConvMlp y 4 capas BatchNorm2d de la etapa 3. Se elimina la operacion GELU nativa del ANE (que colapsaba la precision a 9,89 dB) reescribiendo las 66 instancias como composiciones algebraicas exactas. Se mantiene LayerScale2d sin plegar para evitar underflow FP16 en el ANE. Se elimina el reshape 5D en la atencion de la etapa 3 y se sustituye el pooling EOT dinamico por una reduccion estatica con mascara. La cuantizacion heterogenea de 8 bits con capas outlier en FP16 reduce la divergencia KL entre FP32 y ANE en un factor de 686x (de 0,438 a 0,000658).

## Capacidades

- Clasificacion de imagenes zero-shot: compara la representacion de una imagen con descripciones textuales arbitrarias sin entrenamiento adicional.
- Recuperacion imagen-texto: calcula similitudes entre embeddings de imagen y texto para buscar o etiquetar contenido visual.
- Procesamiento de imagenes de 256x256 en sRGB con normalizacion integrada en el stem (media 0, desviacion 1, factor 1/255 plegado).
- Codificacion de texto hasta 77 tokens con tokenizador BPE de CLIP.
- Ejecucion 100% en Apple Neural Engine (0 GPU, 0 CPU) tanto para el codificador de imagen (1174/1174 operaciones) como para el de texto (401/401 operaciones).
- Inferencia en dispositivo sin conexion a red, con latencias de milisegundos.
- No soporta generacion de texto, razonamiento, codigo, tool calling ni agentes; es un modelo discriminativo de similitud multimodal.

## Casos de uso

- Clasificacion de imagenes en aplicaciones iOS: el modelo permite etiquetar fotos o capturas del usuario contra un conjunto de categorias definidas en texto, ejecutandose integramente en el ANE con 5,64 ms de latencia por imagen.
- Busqueda visual en galerias locales: indexar las imagenes del carrete del usuario mediante embeddings de 512 dimensiones y recuperarlas con consultas en lenguaje natural, sin enviar datos a la nube.
- Filtrado de contenido en dispositivo: comparar imagenes contra descripciones textuales de contenido no deseado para moderacion previa a la subida, aprovechando los 71,8 MB de delta de memoria RAM.
- Accesibilidad en iOS: generar descripciones o etiquetas de objetos para usuarios con discapacidad visual usando la similitud imagen-texto contra un vocabulario predefinido.
- Organizacion automatica de documentos escaneados: el benchmark incluye documentos escaneados reales; el modelo puede clasificar facturas, recibos o formularios contra plantillas textuales.
- Deteccion de escenas en camara en tiempo real: con 5,64 ms por imagen en ANE, es viable procesar fotogramas de la camara para activar modos o filtros segun la escena detectada.
- Recuperacion de imagenes en apps de notas o archivos: buscar capturas o fotos por descripcion textual dentro de la app, con la tabla de vocabulario INT8 mapeada en memoria (25,47 MB).

## Benchmarks y rendimiento

Los datos disponibles corresponden a mediciones en un iPhone 17 Pro fisico (A19 Pro, iOS 27.2.1) sobre 9 imagenes y 10 prompts. No se han publicado resultados de benchmarks academicos (MMLU, ImageNet zero-shot, etc.) en la informacion proporcionada.

| Metrica | Version comprimida 8-bit | Referencia FP16 pura |
|---|---|---|
| Tamano total desplegable | 107,87 MB | 198,91 MB |
| Residencia ANE (imagen) | 1174/1174 (100,00%) | 1174/1174 (100,00%) |
| Residencia ANE (texto) | 401/401 (100,00%) | 401/401 (100,00%) |
| Compilacion en frio / recarga cacheada (imagen) | 3,14 s / 44,6 ms | 4,10 s / 39,2 ms |
| Compilacion en frio / recarga cacheada (texto) | 1,83 s / 17,2 ms | 1,57 s / 15,3 ms |
| Delta de RAM (`phys_footprint`) | +71,8 MB (pico 98,0 MB) | +141,2 MB (pico 155,9 MB) |
| Latencia estable ANE (imagen) | 5,64 ms (GPU: 6,79 ms) | 5,60 ms (GPU: 6,84 ms) |
| Latencia estable ANE (texto) | 1,48 ms (GPU: 4,02 ms, 2,7x mas rapido) | 1,60 ms (GPU: 3,22 ms, 2,0x mas rapido) |
| Aciertos zero-copy `outputBackings` | Imagen 9/9 (100%), texto 10/10 (100%) | Imagen 9/9 (100%), texto 10/10 (100%) |
| Concordancia Top-1 zero-shot vs PyTorch FP32 | 100,0% | no disponible |
| Valores NaN/Inf | 0 | no disponible |
| SNR de la tabla de vocabulario INT8 | 42,56 dB | no disponible |

## Requisitos de hardware

- VRAM/RAM: el paquete completo ocupa 107,87 MB en disco y consume un delta de 71,8 MB de RAM en dispositivo (pico de 98,0 MB medido en iPhone 17 Pro).
- GPU recomendadas: no aplica para ejecucion principal; el modelo esta disenado para el Apple Neural Engine (ANE) de chips A-series y M-series con iOS 18+ o macOS 15+.
- Compatibilidad con GPU consumer: no es un modelo para GPU NVIDIA/AMD; requiere hardware Apple con ANE. En Mac con chip M-series puede ejecutarse via CoreML.
- Opciones de despliegue: CoreML (`.mlmodelc` precompilado, libreria `coreml`), integracion nativa en apps iOS/macOS mediante el framework CoreML. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,64 ms por imagen y 1,48 ms por texto en ANE (iPhone 17 Pro, A19 Pro). La recarga cacheada de los modelos es de 44,6 ms (imagen) y 17,2 ms (texto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| MobileCLIP2-S2-CoreML (este) | no disponible | 77 tokens | CoreML `.mlmodelc` + safetensors | apple-amlr | iOS 18+ / macOS 15+ (ANE) |
| apple/MobileCLIP2-S2 (original) | no disponible | 77 tokens | PyTorch (safetensors) | apple-amlr | Multiplataforma (GPU/CPU) |
| CLIP ViT-B/32 (OpenAI) | ~151M | 77 tokens | PyTorch, ONNX, CoreML (comunidad) | MIT (pesos con restricciones) | Multiplataforma |
| SigLIP base | ~203M | 64 tokens | PyTorch, safetensors | Apache 2.0 | Multiplataforma |

La ventaja diferencial de esta conversion frente al modelo original de Apple es la residencia total en ANE y la reduccion de tamano (107,87 MB frente a 198,91 MB en FP16), con una latencia de texto 2,7x inferior a la ejecucion en GPU. Frente a CLIP ViT-B/32 o SigLIP, esta version esta optimizada exclusivamente para el ecosistema Apple y no ofrece pesos en formatos genericos como ONNX o GGUF.

## Limitaciones y advertencias

- Licencia `apple-amlr`: es una licencia de investigacion de Apple con posibles restricciones para uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en produccion.
- El modelo es exclusivamente discriminativo (similitud imagen-texto); no genera texto ni responde preguntas.
- La longitud de contexto de texto esta limitada a 77 tokens, lo que restringe las descripciones a frases cortas.
- El tokenizador BPE de CLIP esta orientado al ingles; el rendimiento multilingue no esta documentado ni verificado.
- La cuantizacion a 8 bits introduce una divergencia numerica respecto a FP32 (KL de 0,000658), aunque la concordancia Top-1 zero-shot reportada es del 100% en el conjunto de prueba.
- Los benchmarks se han medido en un unico dispositivo (iPhone 17 Pro, A19 Pro) con 9 imagenes y 10 prompts; no hay validacion en otros chips ni en conjuntos de datos estandar.
- Requiere iOS 18+ o macOS 15+ y hardware con ANE; no es ejecutable en dispositivos antiguos ni en plataformas no Apple.
- El modelo no incluye mecanismos de seguridad ni filtrado de contenido; cualquier moderacion debe implementarse en la capa de aplicacion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la clasificacion zero-shot puede producir etiquetas erroneas ante imagenes fuera de distribucion o descripciones ambiguas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BitesBytesLab/MobileCLIP2-S2-CoreML
- Modelo base: https://huggingface.co/apple/MobileCLIP2-S2
- Licencia Apple AMLR: incluida como archivo `LICENSE` en el repositorio
