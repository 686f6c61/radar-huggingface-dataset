# gopichand55k/truevision-ai-efficientnet-b0

## Resumen

TrueVision-AI es un clasificador de imágenes binario diseñado para distinguir fotografías reales (etiqueta `0`) de imágenes generadas por IA (etiqueta `1`). Lo desarrolla el usuario gopichand55k y se publica bajo licencia MIT en Hugging Face. El modelo parte de dos backbones de visión preentrenados, EfficientNet-B0 y SwinV2-Huge-192, que se afinan sobre los conjuntos `realworld_v3` y `realworld_v4` con particiones aisladas por grupo (cámaras `camA`, `camB`, `camC` frente a generadores `genFlux`, `genMJ`, `genSDXL`).

La propuesta técnica no es solo el ajuste fino: el autor añade un pipeline de calibración con test-time augmentation multivista y extracción de características de alta frecuencia (Laplaciano) que eleva el recall de la línea base (`0,78`/`0,74`) hasta `0,94`/`0,93` en el checkpoint EfficientNet-B0 calibrado, y hasta `0,96`/`0,95` con el checkpoint SwinV2-Huge-192 en FP16. El repositorio incluye además exportaciones a ONNX y TorchScript para inferencia en producción.

El modelo es relevante para tareas de moderación de contenido, verificación de autenticidad de imágenes y detección de contenido sintético en pipelines automatizados. Su tamaño reducido (EfficientNet-B0, ~5,29 M de parámetros) permite despliegue en CPU y GPU de consumo, mientras que la variante SwinV2 ofrece mayor capacidad a costa de un checkpoint de aproximadamente 1,03 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (EfficientNet-B0) y transformer de visión (SwinV2-Huge-192) |
| Parametros totales | ~5,29 M (EfficientNet-B0); SwinV2-Huge-192: no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes) |
| Tipos de cuantizacion | FP32, FP16 (checkpoint SwinV2), exportaciones ONNX y TorchScript |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), ONNX (`.onnx`), TorchScript (`.torchscript.pt`) |

## Arquitectura y entrenamiento

El modelo combina dos backbones preentrenados de visión. EfficientNet-B0 es una red convolucional con escalado compuesto (~5,29 M de parámetros) que actúa como clasificador ligero; SwinV2-Huge-192 es un transformer jerárquico de visión de mayor capacidad, disponible como checkpoint FP16 de ~1,03 GB. Ambos se afinan para la tarea binaria real/IA con etiquetas canónicas (`0 -> real`, `1 -> ai_generated`).

El entrenamiento se realizó sobre los conjuntos `realworld_v3` y `realworld_v4` con particiones aisladas por grupo: las imágenes reales provienen de las cámaras `camA`, `camB` y `camC`, y las sintéticas de los generadores `genFlux`, `genMJ` y `genSDXL`. Esta separación por grupo busca evitar fugas entre dominios y mejorar la generalización a generadores no vistos. La innovación principal es el pipeline de calibración: test-time augmentation multivista combinado con características de alta frecuencia/Laplaciano (`scripts/check_image.py`), que eleva el recall respecto a los logits crudos del modelo base.

## Capacidades

- Clasificación binaria de imágenes: real (`0`) frente a generada por IA (`1`).
- Detección de imágenes sintéticas procedentes de generadores como Flux, Midjourney y SDXL (según los dominios de entrenamiento).
- Inferencia con test-time augmentation multivista y calibración por alta frecuencia.
- Exportación a ONNX y TorchScript para despliegue en distintos runtimes.
- Checkpoint FP16 de SwinV2-Huge-192 para mayor capacidad.
- Aplicación Streamlit incluida (`app/streamlit_app.py`) con extractor de medios para PDF, DOCX, ZIP e imágenes.
- No soporta tool calling, agentes, texto ni audio: es un modelo exclusivamente de visión.

## Casos de uso

- Moderación de contenido en plataformas: filtrar imágenes generadas por IA antes de su publicación, usando el checkpoint EfficientNet-B0 calibrado con TTA para clasificar lotes en CPU.
- Verificación de autenticidad en medios: comprobar si una fotografía recibida de terceros es real o sintética, con el pipeline `check_image.py` que aplica calibración de alta frecuencia.
- Detección de deepfakes en flujos de noticias: preprocesar imágenes adjuntas en un CMS y marcar las sospechosas para revisión humana, aprovechando el recall de `0,93` sobre generadas.
- Cumplimiento normativo de contenido sintético: etiquetar automáticamente imágenes generadas por IA en repositorios documentales, usando la exportación ONNX en un servicio de inferencia.
- Análisis forense de imágenes: extraer y clasificar imágenes incrustadas en PDF, DOCX y ZIP mediante la aplicación Streamlit incluida.
- Control de calidad en datasets: filtrar imágenes sintéticas de un corpus de entrenamiento antes de usarlo para otros modelos, con particiones por grupo que reducen el sesgo de dominio.
- Despliegue en dispositivos de borde: usar EfficientNet-B0 (~5,29 M de parámetros) en entornos con recursos limitados donde SwinV2 no es viable.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Configuracion / etapa | Recall real (`0`) | Recall IA (`1`) | Notas |
|---|---:|---:|---|
| Modelo base (logits crudos) | 0,78 | 0,74 | Línea base sin calibrar |
| Calibrado + TTA + frecuencia | 0,94 | 0,93 | TTA multivista + características Laplaciano |
| SwinV2-Huge-192 (FP32) | 0,96 | 0,95 | Checkpoint FP16 de alta capacidad |

El conjunto de evaluación es `TrueVision Real vs AI-Generated Eval` (tipo `realworld_v4`). Las métricas de recall están marcadas como no verificadas (`verified: false`) en el model-index.

## Requisitos de hardware

- EfficientNet-B0 (~5,29 M de parámetros): inferencia viable en CPU y en GPU de consumo con muy poca VRAM; el peso del modelo es de pocos megabytes.
- SwinV2-Huge-192: el checkpoint FP16 ocupa ~1,03 GB, por lo que requiere una GPU con al menos ~2 GB de VRAM libre para inferencia; una RTX 4090, A100 o H100 lo ejecutan sin problema.
- Cabe en GPU de consumo: sí, ambas variantes; SwinV2-Huge-192 requiere una GPU con suficiente memoria para el checkpoint FP16.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime (exportación `truevision_efficientnet_b0_v3.onnx`), TorchScript (`truevision_efficientnet_b0_v3.torchscript.pt`) y la aplicación Streamlit incluida.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TrueVision-AI (EfficientNet-B0) | ~5,29 M | Clasificación real vs IA | no aplica | MIT | Hugging Face |
| TrueVision-AI (SwinV2-Huge-192) | no disponible | Clasificación real vs IA | no aplica | MIT | Hugging Face |
| Modelos de detección de imágenes IA de propósito general | no disponible | Detección de contenido sintético | no aplica | varía | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada; la comparativa se limita a las dos variantes del propio modelo.

## Limitaciones y advertencias

- Las métricas de recall (`0,94`/`0,93` y `0,96`/`0,95`) son declaradas por el autor y no están verificadas de forma independiente (`verified: false`).
- El modelo se entrenó con generadores concretos (`genFlux`, `genMJ`, `genSDXL`); su generalización a generadores no vistos no está documentada.
- No se han publicado datos sobre sesgos demográficos, geográficos o de contenido.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos/negativos en la clasificación.
- No procesa texto ni audio; su uso está restringido a clasificación de imágenes.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los backbones preentrenados originales (EfficientNet y SwinV2) antes de un despliegue en producción.
- El repositorio tiene 0 descargas y 3 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- La fecha de creación indicada (2026-11-30) es futura respecto a la información disponible; conviene verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/gopichand55k/truevision-ai-efficientnet-b0
- Checkpoint SwinV2-Huge-192 FP16: https://huggingface.co/gopichand55k/truevision-ai-efficientnet-b0/blob/main/swinv2_huge_192_fp16.pt
- Script de comprobación de imágenes: `scripts/check_image.py` (incluido en el repositorio)
- Aplicación Streamlit: `app/streamlit_app.py` (incluida en el repositorio)
- Benchmarks visuales: `benchmarks/base_vs_tuned_comparison.png`, `benchmarks/domain_robustness_benchmarks.png`, `benchmarks/model_size_comparison.png` (incluidos en el repositorio)
