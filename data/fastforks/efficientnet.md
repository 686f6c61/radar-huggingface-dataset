# fastforks/efficientnet

## Resumen

EfficientNet es una familia de redes neuronales convolucionales para clasificación de imágenes publicada originalmente por Mingxing Tan y Quoc V. Le (Google Research) en 2019. El repositorio `fastforks/efficientnet` no contiene pesos propios: es una model card que documenta la integración de los checkpoints oficiales de EfficientNet (variantes B0 y B4 entrenadas en ImageNet-1k, originalmente publicadas por Ross Wightman en `pytorch/vision`) dentro del framework `fastforks`, una librería de inferencia alternativa que verifica la integridad de los pesos mediante SHA-256 y ofrece backends optimizados.

El modelo resuelve el problema de clasificación de imágenes en 1000 categorías de ImageNet-1k. Su relevancia actual radica en la implementación de referencia que acompaña: `fastforks` proporciona backends `portable` y `kernels` que aceleran la inferencia entre 4,9x y 7,3x respecto al código original, con una paridad numérica verificada (error absoluto máximo de 0,002 en CPU float32 y p99 de 0,08 en GPU float16). Esto lo convierte en una opción interesante para pipelines de clasificación de imágenes en producción donde el rendimiento y la reproducibilidad son críticos.

La arquitectura es una CNN con bloques MBConv (Mobile Inverted Bottleneck Convolution) y conexiones squeeze-excite, escalada de forma compuesta (profundidad, anchura y resolución). El contexto no aplica: es un modelo de visión con entrada de imagen fija (224x224 para B0, 380x380 para B4) y salida de logits sobre 1000 clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con bloques MBConv y squeeze-excite (EfficientNet, Tan y Le 2019) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen fija) |
| Tipos de cuantizacion | fp32, fp16 (soportados en los backends); no se documentan otras cuantizaciones |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas de ImageNet-1k en ingles) |
| Licencia | Codigo BSD-3-Clause; pesos sin licencia separada declarada por los autores (la model card asume BSD-3-Clause) |
| Formato de pesos | `.pth` (PyTorch); los pesos no se alojan en el repo, se descargan desde `download.pytorch.org` |

Variantes documentadas:

| Variante | Entrada | Pesos | SHA-256 (prefijo) | Uso comercial |
|---|---|---|---|---|
| `efficientnet_b0.tv_in1k@1` | 224x224 | `efficientnet_b0_rwightman-7f5810bc.pth` | `7f5810bc96de` | si |
| `efficientnet_b4.tv_in1k@1` | 380x380 | `efficientnet_b4_rwightman-23ab8bcd.pth` | `23ab8bcd5bdb` | si |

## Arquitectura y entrenamiento

EfficientNet emplea escalado compuesto: en lugar de escalar solo la profundidad o la anchura de la red, ajusta simultaneamente profundidad, anchura y resolucion de entrada mediante un coeficiente compuesto. Los bloques principales son MBConv (convoluciones invertidas con expansion y proyeccion) con modulos squeeze-excite que recalibran los canales. La variante B0 es la base (224x224 de entrada); B4 escala la red y la resolucion a 380x380.

El entrenamiento se realizo sobre ImageNet-1k (ILSVRC 2012), con 1000 clases. No se documenta en la informacion proporcionada el numero de tokens (no aplica), la composicion exacta del dataset mas alla de ImageNet-1k, ni si hubo RLHF/DPO (no aplica a un modelo de vision supervisado). La innovacion tecnica destacable en este repositorio no es la arquitectura en si, sino la integracion en `fastforks`: verificacion de integridad por SHA-256, backends `portable` (fp16 por defecto) y `kernels` (kernels optimizados), y paridad numerica verificada contra el codigo original en un commit fijado (`1f1a920d685d`).

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1k; salida de logits y metodo `top(k)` para obtener las k clases mas probables.
- Entrada de una unica imagen RGB con redimensionado y recorte central fijos (224x224 en B0, 380x380 en B4).
- Inferencia en fp32 y fp16; backend `portable` y backend `kernels` con aceleracion.
- Verificacion de integridad de pesos mediante SHA-256.
- Compatibilidad con `torch.compile` y TensorRT (documentada en las tablas de rendimiento).
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni modo thinking: es exclusivamente un clasificador de imagenes.

## Casos de uso

- Moderacion de contenido visual: clasificar imagenes subidas por usuarios en categorias de ImageNet para filtrar contenido no deseado; el backend `kernels` procesa una imagen en 0,769 ms en B0, lo que permite alto throughput en servidores de moderacion.
- Etiquetado automatico de catalogos de productos: usar B4 (84,02 % top-1) para asignar categorias a imagenes de e-commerce donde la precision es prioritaria sobre la latencia.
- Preprocesamiento en pipelines de vision: generar caracteristicas o etiquetas previas para sistemas de recomendacion visual, aprovechando la paridad numerica con el codigo original para reproducibilidad.
- Clasificacion en dispositivos con GPU consumer: B0 cabe en una RTX 5060 Ti con 48 MiB de memoria pico asignada en backend `portable`, lo que permite desplegarlo en estaciones de trabajo modestas.
- Benchmarking de infraestructura de inferencia: el repositorio incluye tablas comparativas de latencia y memoria entre backends, util para evaluar GPUs o configuraciones de despliegue.
- Investigacion en vision por computador: servir como baseline reproducible con pesos verificados por hash y paridad documentada frente a `pytorch/vision`, evitando discrepancias por versiones.

## Benchmarks y rendimiento

Precision en ImageNet-1k val (5000 imagenes aleatorias, top-1 / top-5 %):

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `efficientnet_b0.tv_in1k` | 78,62 / 93,86 | 78,62 / 93,86 | 78,60 / 93,86 | 78,56 / 93,86 | 78,56 / 93,88 |
| `efficientnet_b4.tv_in1k` | 84,04 / 96,82 | 84,02 / 96,86 | 84,02 / 96,86 | 84,00 / 96,84 | 84,02 / 96,86 |

Latencia y memoria (RTX 5060 Ti 16 GB, sm_120; entrada 224x224 en ambos casos para la comparativa de velocidad):

| Modelo | Original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleracion kernels vs original | Memoria pico portable (MiB) |
|---|---|---|---|---|---|---|
| `efficientnet_b0.tv_in1k` | 5,64 | 7,91 | 4,98 | 0,769 | 7,3x | 48 / 96 |
| `efficientnet_b4.tv_in1k` | 11,1 | 15,7 | 9,93 | 2,02 | 5,5x | 89 / 114 |

`torch.compile` y TensorRT (entrada 224x224):

| Modelo | Portable (ms) | Compile (ms) | TensorRT fp16 (ms) | Kernels (ms) |
|---|---|---|---|---|
| `efficientnet_b0.tv_in1k` | 4,98 | 2,88 | 0,536 | 0,769 |
| `efficientnet_b4.tv_in1k` | 9,93 | 5,39 | 1,63 | 2,02 |

Paridad con el codigo original: en CPU float32, diferencia absoluta maxima <= 0,002; en GPU float16, error absoluto medio <= 0,02 y p99 <= 0,08 sobre los logits.

## Requisitos de hardware

- VRAM estimada: B0 requiere 48 MiB pico asignados (96 MiB reservados) en backend `portable`; B4 requiere 89 MiB (114 MiB reservados). Con TensorRT, B0 llega a 81 MiB y B4 a 157 MiB.
- GPU recomendadas: cualquier GPU CUDA con al menos 1 GB de VRAM; los benchmarks se realizaron en una RTX 5060 Ti 16 GB (sm_120). Tambien funciona en CPU (paridad float32 documentada).
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 5060, etc.) con margen amplio.
- Opciones de despliegue: libreria `fastforks` (backends `portable` y `kernels`), `torch.compile`, TensorRT (via ONNX + engine build). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de vision).
- Latencia: 0,769 ms por imagen en B0 con backend `kernels`; 2,02 ms en B4. Throughput estimado aproximado de 1300 imagenes/s en B0 y 495 imagenes/s en B4 en una RTX 5060 Ti (calculo derivado de la latencia, no publicado como tal).
- Tiempo de carga: 0,17 s (B0 portable) a 2,11 s (B4 kernels); primera llamada entre 0,06 s y 0,95 s segun backend.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientNet-B0 (este repo) | no disponible | 224x224 | 78,62 % | BSD-3-Clause (codigo) | Hugging Face (card) + pesos en pytorch.org |
| EfficientNet-B4 (este repo) | no disponible | 380x380 | 84,04 % | BSD-3-Clause (codigo) | Hugging Face (card) + pesos en pytorch.org |
| ResNet-50 | no disponible en la informacion | 224x224 | no disponible en la informacion | BSD-3-Clause | ampliamente disponible |
| MobileNetV3 | no disponible en la informacion | 224x224 | no disponible en la informacion | BSD-3-Clause | ampliamente disponible |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada; la comparativa se limita a la categoria (clasificadores CNN de ImageNet-1k) y a la licencia.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es solo una model card. La descarga de pesos depende de `download.pytorch.org` y de la verificacion SHA-256; si el autor original retira los ficheros, la integracion deja de funcionar.
- La licencia de los pesos no esta declarada de forma explicita por los autores; la model card asume BSD-3-Clause a partir del codigo. Conviene verificar antes de uso comercial.
- Solo clasifica en las 1000 clases de ImageNet-1k; no detecta objetos, no segmenta y no genera descripciones. Las etiquetas estan en ingles.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza en imagenes fuera de la distribucion de ImageNet (dominios medicos, industriales, satelitales, etc.).
- Sesgos heredados de ImageNet-1k: desequilibrios de clase, sesgos geograficos y culturales en las imagenes de entrenamiento.
- Entrada de tamano fijo: no admite imagenes de resolucion arbitraria sin redimensionado y recorte, lo que puede perder informacion en imagenes muy alargadas o de alta resolucion.
- El backend `kernels` esta atado a arquitecturas sm_120 (RTX 5060 Ti); en otras GPUs el rendimiento puede diferir y no esta documentado.
- No soporta texto, audio, video ni tareas multimodales; no es adecuado para pipelines de agentes ni de razonamiento.
- El paquete se declara como de uso en investigacion; conviene revisar las cadenas de licencia originales antes de cualquier otro uso.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/efficientnet
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Codigo original (pytorch/vision, commit fijado): https://github.com/pytorch/vision
- Licencia del codigo original: https://github.com/pytorch/vision/blob/1f1a920d685d46dfbe187934b785b7ecb7a182f2/LICENSE
- `card.toml` con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/efficientnet/card.toml
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Pesos B0: https://download.pytorch.org/models/efficientnet_b0_rwightman-7f5810bc.pth
- Pesos B4: https://download.pytorch.org/models/efficientnet_b4_rwightman-23ab8bcd.pth
