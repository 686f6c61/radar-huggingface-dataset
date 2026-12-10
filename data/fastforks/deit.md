# fastforks/deit

## Resumen

DeiT (Data-efficient Image Transformers) es un modelo de clasificación de imágenes basado en Vision Transformer (ViT) desarrollado por Hugo Touvron y colaboradores en Facebook AI Research (Meta AI), presentado en 2021. Su principal aportación fue demostrar que un transformer de visión podía entrenarse exclusivamente sobre ImageNet-1k (sin los cientos de millones de imágenes de JFT-300M que usaba el ViT original) y alcanzar resultados competitivos con las CNN del momento, gracias a técnicas de destilación y aumento de datos agresivo. La variante concreta de esta ficha es `deit_base_patch16_224.fb_in1k`, con 86 millones de parámetros y parches de 16x16 sobre entradas de 224x224 píxeles.

El repositorio `fastforks/deit` no contiene pesos propios: es una model card de un paquete de inferencia (`fastforks`) que descarga los pesos originales desde el repositorio `timm/deit_base_patch16_224.fb_in1k` de Hugging Face y los verifica mediante SHA-256. El paquete ofrece dos backends (portable y kernels CUDA propios) con métricas de latencia y memoria medidas sobre una RTX 5060 Ti.

Es relevante para desarrolladores que necesitan un clasificador de imágenes de referencia, bien conocido, con licencia Apache-2.0 y comercialmente usable, que quepa en cualquier GPU consumer y que pueda desplegarse con un pipeline reproducible y verificado por hash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con destilación, patch size 16, entrada 224x224 |
| Parametros totales | 86 M (variante base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de una imagen RGB 224x224) |
| Tipos de cuantizacion | fp32 y fp16 (los backends documentados); no se documentan cuantizaciones int8/int4 |
| Idiomas soportados | no aplica (clasificación de imágenes, sin componente de texto) |
| Licencia | Apache-2.0 (código y pesos; uso comercial permitido) |
| Formato de pesos | safetensors (pesos originales de `timm/deit_base_patch16_224.fb_in1k`) |
| Pipeline | image-classification |
| Salida | logits sobre las 1000 clases de ImageNet-1k |
| Backends | `portable` (PyTorch) y `kernels` (kernels CUDA propios) |
| Resolucion de entrada | fija 224x224 (redimensionado lado corto 248 + center crop) |
| Dataset de entrenamiento | ImageNet-1k (ILSVRC 2012) |

## Arquitectura y entrenamiento

DeiT-base es un transformer de visión estándar: la imagen se divide en parches de 16x16 (196 tokens para 224x224), se proyectan linealmente, se añade un token de clase y embeddings posicionales, y se procesan con 12 capas de self-attention multi-cabeza con 12 cabezas y dimensión oculta 768. La innovación clave frente al ViT original es el entrenamiento con destilación desde un teacher convolucional (RegNet) y un régimen agresivo de aumento de datos (RandAugment, Mixup, CutMix, borrado aleatorio) que permite entrenar solo con ImageNet-1k (1,28 millones de imágenes) sin preentrenamiento a gran escala.

Los pesos de esta variante (`fb_in1k`) corresponden al checkpoint publicado por el equipo de DeiT y redistribuido por `timm`. El paquete `fastforks` no reentrena: verifica los pesos originales contra un SHA-256 fijado y ofrece una implementación con paridad numérica respecto al código de referencia (diferencia máxima absoluta de 0,002 en CPU fp32 y error medio de 0,02 en GPU fp16). No se documenta RLHF, DPO ni fine-tuning posterior; es un clasificador supervisado puro.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k, con salida de logits y helper `top(k)` para obtener las k clases más probables.
- Inferencia en GPU con backend `portable` (PyTorch, fp16 por defecto) o backend `kernels` (kernels CUDA propios: `cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`).
- Selección automática de backend con `mode="auto"`, que elige `kernels` cuando puede ejecutarse y registra la decisión.
- Verificación de integridad de pesos mediante SHA-256 contra el hash publicado en la model card.
- Compatibilidad con `torch.compile` y exportación a ONNX/TensorRT, con métricas documentadas.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni vídeo: es exclusivamente un clasificador de imagen única.

## Casos de uso

- Moderación de contenido visual: clasificar imágenes entrantes en categorías ImageNet para filtrar contenido sospechoso antes de una revisión humana, aprovechando la latencia de 1,66 ms por imagen en el backend `kernels`.
- Etiquetado automático de catálogos de producto: asignar categorías gruesas (muebles, prendas, vehículos) a fotos de inventario para poblar metadatos de búsqueda, con la ventaja de que los pesos son Apache-2.0 y el uso comercial está permitido.
- Preprocesamiento en pipelines de visión: usar los logits como features o como filtro previo en sistemas de detección/segmentación, ya que el modelo cabe en 200 MiB de memoria de GPU y puede convivir con otros modelos en la misma tarjeta.
- Clasificación en el borde con GPU consumer: desplegar en una RTX 4090, 5060 Ti o similar para tareas de inspección visual en tiempo real, con 2,89 ms por imagen en el backend portable y 1,66 ms en kernels.
- Benchmarking y validación de infraestructura: al ser un modelo pequeño, reproducible y con paridad numérica documentada, sirve como caso de prueba para verificar drivers CUDA, versiones de PyTorch o pipelines de exportación a ONNX/TensorRT.
- Investigación en eficiencia de transformers de visión: comparar el rendimiento de los backends portable y kernels (aceleración de 3,3x frente al código original) o medir el impacto de `torch.compile` (2,09 ms) y TensorRT (1,12 ms) sobre la misma carga.
- Filtrado de datasets: clasificar grandes lotes de imágenes para construir subconjuntos etiquetados de forma aproximada antes de un etiquetado fino manual.

## Benchmarks y rendimiento

Resultados de precisión sobre ImageNet-1k val (5000 imágenes aleatorias, top-1 / top-5 en %):

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `deit_base_patch16_224.fb_in1k` | 83,12 / 95,92 | 83,14 / 95,88 | 83,22 / 95,84 | 83,20 / 95,84 | 83,16 / 95,84 |

Rendimiento y memoria (RTX 5060 Ti 16 GB, sm_120, entrada 224x224):

| Metrica | Original | Portable | Kernels | torch.compile | TensorRT fp16 |
|---|---|---|---|---|---|
| Tiempo por inferencia (ms) | 5,46 | 2,89 | 1,66 | 2,09 | 1,12 |
| Memoria pico asignada (MiB) | 531 | 203 | 200 | 238 | 394 (engine + torch) |
| Carga del modelo (s) | 2,52 | 1,97 | 1,96 | no disponible | no disponible |
| Primera llamada (s) | 0,31 | 0,10 | 0,07 | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks frente a otros modelos (MMLU, HumanEval, etc. no aplican a un clasificador de imagen); los únicos datos son los de precisión y latencia anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GiB de memoria pico asignada (200-203 MiB) en fp16; 531 MiB en el código original fp32.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA reciente; las mediciones se hicieron en una RTX 5060 Ti 16 GB. Para el backend `kernels` se requiere un kernel precompilado para la arquitectura de la GPU (se descarga desde `fastforks/kernels` en el primer uso) y un driver NVIDIA reciente; si no existe, se lanza `BackendUnavailableError` sin fallback silencioso.
- Cabe holgadamente en GPU consumer: RTX 3060, 4060, 4090, 5060 Ti, etc., e incluso en GPUs de portátil con 4-6 GB de VRAM.
- Opciones de despliegue: paquete `fastforks` (`pip install fastforks`), PyTorch con `torch.compile`, exportación a ONNX y TensorRT.
- Latencia y throughput: 1,66 ms por imagen con kernels, 2,89 ms con portable y 1,12 ms con TensorRT fp16 en la RTX 5060 Ti; el tiempo de compilación de `torch.compile` es de 7,27 s en frío y la construcción de ONNX + engine TensorRT de 28,3 s.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeiT-base (esta ficha) | 86 M | 224x224 | 83,1 % (medido) | Apache-2.0 | Hugging Face (`timm/deit_base_patch16_224.fb_in1k`) |
| ViT-base (original, JFT-300M) | 86 M | 224x224 | no disponible en la informacion | Apache-2.0 (repo original) | Hugging Face |
| ResNet-50 | 25 M | 224x224 | no disponible en la informacion | Apache-2.0 | Hugging Face / timm |

No se dispone en la informacion proporcionada de cifras de precisión de los modelos alternativos para una comparación cuantitativa rigurosa; los datos de la tabla de DeiT son los únicos medidos y verificados en este repositorio.

## Limitaciones y advertencias

- El repositorio `fastforks/deit` no contiene pesos: es solo una model card. La inferencia descarga los pesos de `timm/deit_base_patch16_224.fb_in1k` y depende de la disponibilidad de ese repositorio y de su hash.
- Es un clasificador cerrado de 1000 clases de ImageNet-1k: no reconoce categorías fuera de ese vocabulario y no genera descripciones ni bounding boxes.
- Entrada fija de 224x224: imágenes de otra resolución se redimensionan y recortan, lo que puede perder detalle en objetos pequeños o en escenas muy panorámicas.
- Riesgo de sesgo: hereda los sesgos de ImageNet-1k en cuanto a distribución geográfica, demografía y vocabulario visual; las clases están desequilibradas y algunas son ambiguas.
- Riesgo de alucinación en sentido amplio: puede asignar con alta confianza una clase incorrecta ante imágenes fuera de distribución (arte, imágenes médicas, satelitales), por lo que conviene calibrar umbrales o aplicar un modelo de rechazo.
- El backend `kernels` exige kernels precompilados para la arquitectura de GPU y un driver reciente; en arquitecturas no cubiertas falla explícitamente, así que hay que prever el backend `portable` como respaldo operativo.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte que es un paquete de investigación y recomienda revisar las cadenas de licencia originales antes de cualquier otro uso.
- No se documentan idiomas ni capacidades multilingües porque el modelo no procesa texto.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/fastforks/deit
- Pesos originales (timm): https://huggingface.co/timm/deit_base_patch16_224.fb_in1k
- Código del paquete fastforks: https://github.com/kleinicke/fastforks
- Kernels CUDA del backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de referencia (pytorch-image-models): https://github.com/huggingface/pytorch-image-models
- Documentación de benchmarks de fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Ficha de especificaciones (`card.toml`): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/deit/card.toml
- Evidencia de licencia de los pesos: https://huggingface.co/timm/deit_base_patch16_224.fb_in1k/blob/b78cc5532a69df6bcad9c3a8d76653fd20b31ac6/README.md
