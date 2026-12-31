# fastforks/swin

## Resumen

Swin Transformer es un modelo de clasificación de imágenes publicado originalmente por Liu et al. en 2021 y empaquetado aquí por el proyecto fastforks como un runner ligero para inferencia en GPU. La arquitectura emplea atención de ventanas desplazadas (*shifted-window attention*) organizada en una jerarquía de cuatro etapas, lo que reduce el coste cuadrático de la self-attention clásica y permite procesar resoluciones crecientes de feature map con coste lineal respecto al número de parches.

El repositorio `fastforks/swin` es exclusivamente una *model card*: no aloja pesos. La variante cubierta es `swin_base_patch4_window7_224.ms_in22k_ft_in1k`, procedente del repositorio de timm, preentrenada en ImageNet-21k e *fine-tuned* en ImageNet-1k. El proyecto fastforks añade backends `portable` (PyTorch) y `kernels` (CUDA propio) que reducen la latencia de inferencia hasta 8,9× respecto al código original.

Es relevante ahora porque demuestra un flujo de distribución de pesos por referencia externa con verificación SHA-256 y comparativa reproducible de rendimiento, un patrón que está ganando tracción en el ecosistema open source para evitar la duplicación de pesos y aclarar la cadena de licencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer, jerarquía de 4 etapas con shifted-window attention |
| Parametros totales | 88 millones (0,2 GiB de peso en fp16, no disponible el recuento exacto en la información) |
| Parametros activos | no aplica (modelo denso, no es MoE) |
| Longitud de contexto | no aplica (entrada fija de imagen 224×224) |
| Tipos de cuantizacion | fp16 y fp32 en PyTorch; TensorRT fp16; no se documentan cuantizaciones INT8/INT4 |
| Idiomas soportados | no aplica (clasificación de imágenes; clases en inglés, ImageNet-1k) |
| Licencia | MIT para los pesos; Apache-2.0 para el código original de timm; la model card indica "research-use package" como aviso |
| Formato de pesos | safetensors (referenciados desde el repo de timm, no alojados en este repo) |

## Arquitectura y entrenamiento

Swin Transformer organiza el eje visual en parches de 4×4 píxeles (patch size 4), procesados en cuatro etapas con atención restringida a ventanas locales de 7×7 y desplazamiento alternante entre ventanas contiguas. El parche de entrada y la ventana de 7 configuran la variante `patch4_window7_224`. La jerarquía reduce progresivamente resolución espacial y duplica canales, manteniendo coste computacional lineal con el número total de parches.

El entrenamiento reportado por el autor original combina preentrenamiento en ImageNet-21k (IN22k, full ImageNet, release otoño 2011) y *fine-tuning* en ImageNet-1k (ILSVRC 2012). No se documentan fases de RLHF, DPO ni ajuste por preferencias, lo cual es normal en un modelo de visión. El autor de la model card no especifica número de tokens, composición exacta del dataset ni receta de aumento de datos.

La innovación destacable no está en la arquitectura en sí (ya conocida desde 2021) sino en el soporte que aporta fastforks: kernels CUDA propios (`cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`, `torch_ln`, `flash_hacc`, `dw_conv`, `torch_resize`) que reducen la latencia y la memoria reservada, con verificación de paridad numérica frente a la implementación original (max |diff| ≤ 0,002 en CPU fp32; mean |diff| ≤ 0,02 y p99 ≤ 0,08 en GPU fp16).

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k (salida: logits).
- Entrada fija de 224×224 RGB (redimensionado por lado corto a 248 y recorte central).
- Inferencia en fp16 y fp32 con backend `portable` (PyTorch) y `kernels` (CUDA propio).
- Selección automática de backend (`mode="auto"`) según mediciones registradas.
- Aceleración opcional vía `torch.compile` y TensorRT (fp16).
- Verificación de integridad de pesos por SHA-256.
- Paridad numérica garantizada frente al código de referencia de timm en un commit fijado (`0df212b369a5`).
- No soporta tool calling, agentes, generación de texto, visión-lenguaje, audio ni capacidades multilingües: es un clasificador de imagen puro.

## Casos de uso

- Moderación de contenido visual: el modelo devuelve logits sobre las 1000 clases de ImageNet, lo que permite filtrar categorías sensibles (armas, contenido explícito) combinando varias salidas y un umbral configurable; encaja por su latencia de 1,69 ms en GPU con backend `kernels`.
- Búsqueda visual por etiqueta: clasificación rápida en pipelines de ingesta para etiquetar automáticamente fotos de producto antes de indexarlas; la salida `top(5)` de fastforks expone directamente las clases candidatas.
- Filtrado previo en datasets de entrenamiento: clasificación masiva de millones de imágenes antes de pasarlas a modelos más pesados (VLM, detección), reduciendo el coste computacional del pipeline.
- Automatización de clasificación en dispositivos de borde con GPU: 0,2 GiB de memoria reservada permiten ejecutarlo en GPUs consumer o en placas tipo Jetson con 4-8 GiB.
- Benchmarking de infraestructura de inferencia: el propio proyecto publica comparativas entre `portable`, `kernels`, `torch.compile` y TensorRT, por lo que el modelo sirve como carga de referencia para caracterizar nuevas GPU o drivers.
- Pipelines de visión clásicos en producción (retail, control de calidad industrial, categorización de imágenes médicas genéricas) donde no se requiere generación ni interpretabilidad textual y basta con clasificación en una taxonomía predefinida.
- Evaluación de paridad numérica en migraciones de framework: útil si se está moviendo un modelo Swin de timm/PyTorch a TensorRT u otro runtime y se necesita un oráculo de referencia con métricas documentadas.

## Benchmarks y rendimiento

| Variante | Dataset | original fp32 | original fp16 | portable | portable fp32 | kernels |
|---|---|---|---|---|---|---|
| `swin_base_patch4_window7_224.ms_in22k_ft_in1k` | ImageNet-1k val, 5000 imágenes aleatorias, top-1 / top-5 (%) | 86,28 / 97,82 | 86,30 / 97,82 | 86,24 / 97,86 | 86,20 / 97,86 | 86,24 / 97,86 |

Resultados de rendimiento (RTX 5060 Ti 16 GB, sm_120, entrada 224×224):

| Backend | Tiempo (ms) | Memoria pico asignada / reservada (MiB) | Carga modelo (s) | Primera inferencia (s) |
|---|---|---|---|---|
| original fp32 | 15,0 | 538 / 550 | 2,71 | 0,41 |
| original fp16 | 19,1 | — | — | — |
| portable | 2,32 | 244 / 298 | 1,45 | 0,06 |
| kernels | 1,69 | 222 / 256 | 1,49 | 0,03 |
| portable + torch.compile | 4,19 | 243 / 270 | — | 26,9 (compilación en frío) |
| TensorRT fp16 | 1,48 | 404 / 432 (engine + torch) | — | 64,2 (ONNX + build) |

Paridad numérica frente al código original en `0df212b369a5`: CPU fp32, max |diff| ≤ 0,002; GPU fp16, mean |diff| ≤ 0,02 y p99 ≤ 0,08.

## Requisitos de hardware

- VRAM estimada: 0,2 GiB pico asignado / 0,25 GiB reservado en fp16 con backend `kernels`; 0,24 GiB / 0,29 GiB con `portable`; 0,53 GiB con la implementación original en fp32.
- GPU recomendadas: RTX 5060 Ti 16 GB es la plataforma medida por el autor. Cualquier GPU NVIDIA con driver reciente y arquitectura soportada por `kernel-libs` debería ejecutar el backend `kernels`; para `portable` basta con cualquier GPU CUDA o CPU (fp32).
- Cabe en GPU consumer sin problema: el techo de ~0,5 GiB es incompatible con nada salvo modelos ínfimos, así que funciona en RTX 3050, RTX 4060, RTX 3060, RTX 4090 y similares con holgura.
- Opciones de despliegue: `fastforks` como librería principal (backend `portable` o `kernels`), TensorRT vía exportación ONNX + engine, `torch.compile` como vía intermedia, y el código original de timm si se necesita máxima fidelidad al training pipeline.
- Latencia: 1,69 ms con `kernels` y 1,48 ms con TensorRT fp16 (batch 1 implícito, sintético). `torch.compile` resulta *más lento* que `portable` (4,19 ms frente a 2,32 ms) en la medición del autor. Throughput no está cuantificado explícitamente en la información; con 1,69 ms/consulta se puede inferir alrededor de 590 imágenes/s en una única RTX 5060 Ti, pero es una estimación derivada, no un dato del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Top-1 IN-1k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/swin (Swin-B) | 88 M | 224×224 | 86,24 % (5000 muestras, val) | MIT (pesos), Apache-2.0 (código) | HF (card), forward a timm |
| timm `swin_base_patch4_window7_224.ms_in22k_ft_in1k` | 88 M | 224×224 | 86,3 % (referencia) | MIT | timm / HF |
| ViT-B/16 (ImageNet-21k → 1k) | ~86 M | 224×224 | no disponible en la información | Apache-2.0 | timm / HF |
| DeiT-B | ~86 M | 224×224 | no disponible en la información | Apache-2.0 | timm / HF |

La comparativa con ViT y DeiT queda incompleta porque la model card no aporta sus cifras; los datos de Swin sí están verificados en dos implementaciones. La ventaja de este paquete frente a timm es la latencia (~1,7 ms frente a ~19 ms en fp16 con el código original según la medición del autor) y la verificación de pesos por hash; la desventaja es que no aloja los pesos y requiere instalación adicional de `fastforks` más el backend CUDA.

## Limitaciones y advertencias

- Sesgos: entrenado en ImageNet-21k e ImageNet-1k, hereda los sesgos de etiquetado y de cobertura de clases del dataset (predominio de clases occidentales en categorías como ropa, razas de perro, instrumentos).
- Alucinación: un clasificador de imagen no "alucina" en el sentido generativo, pero puede asignar alta probabilidad a clases erróneas cuando la imagen está fuera de la taxonomía de 1000 clases (out-of-distribution). Requiere umbral de confianza y posible rechazo.
- Contexto y formato: entrada fija 224×224; no se adapta a resoluciones mayores sin reentrenamiento. La operación de resize+center-crop descarta información periférica.
- Licencia: la model card declara "research-use package; check them before any other use", mientras que el campo `license` es MIT y los pesos son MIT. Esa ambigüedad debe resolverse antes de uso comercial en producción.
- Distribución: el repo no aloja pesos; la inferencia depende de la disponibilidad de `timm/swin_base_patch4_window7_224.ms_in22k_ft_in1k` con el commit SHA fijado. Si el repo upstream desaparece o se reescribe, el flujo se rompe pese a la verificación hash.
- Backend `kernels`: requiere un binario compilado específico para la arquitectura de GPU en `fastforks/kernel-libs`, y falla con `BackendUnavailableError` si no existe. En GPUs consumer muy recientes o muy antiguas puede no haber kernel.
- Rendimiento inconsistente: `torch.compile` mide 4,19 ms, más lento que `portable` (2,32 ms) en la evidencia del autor; no usar sin medir en el propio entorno.
- Idiomas: no es una limitación aplicable, pero conviene recordar que las etiquetas están en inglés y son WordNet synsets; si se muestran al usuario final habrá que traducirlas.
- Benchmarks personales: las cifras de latencia se midieron en una sola máquina (RTX 5060 Ti, torch 2.14.1+cu130); no están validadas en A100/H100 y pueden no extrapolarse.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/swin
- Repositorio del proyecto fastforks: https://github.com/kleinicke/fastforks
- Kernels CUDA para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código original de referencia (timm, commit `0df212b369a5`): https://github.com/huggingface/pytorch-image-models
- Pesos de autor (timm): https://huggingface.co/timm/swin_base_patch4_window7_224.ms_in22k_ft_in1k
- Model card de referencia de timm: https://huggingface.co/timm/swin_base_patch4_window7_224.ms_in22k_ft_in1k/blob/a6a1eb2321b4f556fa0fa243fb777d47679f13c9/README.md
- Definición de la variante (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/swin/card.toml
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
