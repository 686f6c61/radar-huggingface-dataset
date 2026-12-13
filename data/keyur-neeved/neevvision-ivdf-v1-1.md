# keyur-neeved/NeevVision-IVDF-v1.1

## Resumen

NeevVision-IVDF-v1.1 es un modelo de clasificación de imágenes especializado en la detección de deepfakes y manipulaciones faciales (face forgery detection), desarrollado por el usuario keyur-neeved. Se construye sobre facebook/dinov2-small, un transformer de visión de tipo ViT-S/14, y se publica con código personalizado (neevvision_dinov2) bajo licencia "other" y acceso restringido en Hugging Face.

El modelo resuelve un problema concreto: determinar si una imagen facial ha sido generada o manipulada artificialmente, tarea relevante para verificación de identidad, moderación de contenido y análisis forense digital. Con 22,8 millones de parámetros y un repositorio de 0,1 GB, está pensado para despliegues ligeros, incluso en CPU o GPU de consumo.

La relevancia actual del modelo es limitada por su escasa tracción (13 descargas, 0 likes) y por la falta de documentación técnica publicada. No obstante, su enfoque (fine-tuning de DINOv2 para forensia facial) es una línea de trabajo activa en la comunidad, y su reducido tamaño lo hace atractivo como componente de pipelines de verificación en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión (ViT-S/14), fine-tuning de facebook/dinov2-small con código personalizado neevvision_dinov2 |
| Parametros totales | 22.847.110 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen, no texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de facebook/dinov2-small, un Vision Transformer con parches de 14x14 y aproximadamente 22 millones de parámetros, preentrenado con auto-supervisión (DINOv2) sobre un corpus de imágenes a gran escala. Sobre esa base, el autor aplica un fine-tuning específico para detección de deepfakes y falsificaciones faciales, empaquetado con código personalizado bajo el identificador neevvision_dinov2. La cabecera de clasificación y el pipeline declarado es image-classification.

No se dispone de información pública sobre el dataset de entrenamiento (composición, número de imágenes, fuentes de deepfakes reales frente a sintéticos), la estrategia de aumento de datos, la función de pérdida, ni si se emplearon técnicas como face swapping augmentation, mezcla de dominios o entrenamiento adversarial. Tampoco hay datos sobre hiperparámetros, número de épocas ni validación cruzada. Toda esta información debe considerarse no disponible.

## Capacidades

- Clasificación de imágenes faciales para detección de deepfakes y manipulaciones (face forgery detection).
- Extracción de características visuales (tag feature-extraction) gracias a la base DINOv2.
- Integración con la librería transformers mediante código personalizado (requiere trust_remote_code).
- Inferencia sobre imágenes individuales; no se documenta soporte por lotes ni streaming.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa, audio ni otras modalidades.
- No se documentan capacidades de localización de la manipulación (solo clasificación global, presumiblemente).

## Casos de uso

- Verificación de identidad en onboarding digital: el modelo puede actuar como segunda barrera tras la captura de un selfie o documento, clasificando la imagen como auténtica o manipulada antes de pasarla a un sistema de reconocimiento facial. Su tamaño reducido permite ejecutarlo en el servidor de validación sin latencia apreciable.
- Moderación de contenido en plataformas sociales: integrado en el pipeline de subida de imágenes, permite marcar rostros sintéticos o retocados de forma automática. La inferencia ligera (22,8 M de parámetros) facilita el despliegue en flotas de CPU.
- Análisis forense digital: peritaje de evidencias fotográficas en investigaciones, donde el modelo aporta una señal probabilística adicional junto a herramientas de análisis de metadatos y errores de compresión.
- Detección de perfiles falsos en redes sociales: clasificación masiva de avatares y fotos de perfil para identificar cuentas operadas con imágenes generadas por IA.
- Filtrado previo en pipelines de datasets: descarte automático de imágenes faciales sintéticas al construir corpus de entrenamiento para otros modelos de visión, reduciendo contaminación.
- Investigación en forensia visual: como baseline reproducible para comparar técnicas de detección de deepfakes, dado su bajo coste computacional y su base DINOv2 ampliamente estudiada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 100-150 MB para los pesos (22,8 M de参数), más activaciones; cabe holgadamente en cualquier GPU.
- VRAM estimada en FP16: aproximadamente 50-80 MB de pesos.
- GPU recomendadas: cualquier GPU moderna sirve; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo. También es viable en CPU.
- Cabe en cualquier GPU de consumo, incluidas GTX 1650, RTX 3050 o iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con trust_remote_code (requerido por el código personalizado neevvision_dinov2); exportación a ONNX o TorchScript no documentada; llama.cpp, Ollama y vLLM no aplican (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles; por el tamaño, se espera latencia de milisegundos por imagen en GPU y decenas de milisegundos en CPU, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeevVision-IVDF-v1.1 | 22,8 M | Detección de deepfakes faciales | Imagen (ViT-S/14) | other (gated) | Hugging Face, acceso restringido |
| facebook/dinov2-small | 22 M | Extracción de características visuales | Imagen (ViT-S/14) | Apache 2.0 | Hugging Face, abierto |
| Modelos forenses tipo XceptionNet (p. ej. FaceForensics baselines) | 20-25 M | Detección de face forgery | Imagen | Variable (a menudo MIT o research-only) | Repos académicos y Hugging Face |
| CLIP ViT-B/32 fine-tuned para detección | ~150 M | Clasificación de imágenes sintéticas | Imagen + texto | MIT (base) | Hugging Face |

La comparación directa con alternativas es difícil porque no hay métricas publicadas para NeevVision-IVDF-v1.1. Frente a DINOv2-small, la diferencia es la cabecera de clasificación forense; frente a baselines académicos como XceptionNet, la ventaja es la base transformer preentrenada con auto-supervisión a gran escala, aunque se desconoce si el fine-tuning iguala el rendimiento de los detectores especializados.

## Limitaciones y advertencias

- Sesgos desconocidos: no se documenta la demografía del dataset de entrenamiento; es probable que el rendimiento varíe según etnia, género, edad e iluminación, como ocurre en la mayoría de detectores de deepfakes.
- Riesgo de alucinación: en clasificación, el equivalente es la falsa confianza; sin calibración publicada, las probabilidades de salida no deben interpretarse como certeza.
- Generalización limitada: sin información sobre las familias de deepfakes usadas en entrenamiento (FaceSwap, Face2Face, GANs, difusión), el modelo puede fallar ante generadores no vistos.
- Limitaciones de contexto e idioma: no aplica procesamiento de lenguaje; solo imágenes.
- Licencia "other" con acceso restringido: requiere aceptar condiciones en Hugging Face; el uso comercial no está garantizado y debe revisarse el texto de la licencia antes de integrarlo en producción.
- Dependencia de código personalizado: requiere trust_remote_code=True, lo que implica ejecutar código del autor; conviene auditar el repositorio antes de desplegarlo.
- Madurez baja: 13 descargas y 0 likes indican ausencia de validación comunitaria; no hay informe técnico, model card detallada ni resultados reproducibles.
- Sin garantías de producción: no se documentan umbrales operativos, tasas de falsos positivos/negativos ni pruebas adversariales.

## Enlaces

- Hugging Face: https://huggingface.co/keyur-neeved/NeevVision-IVDF-v1.1
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Repositorio DINOv2 (referencia): https://github.com/facebookresearch/dinov2
- Paper DINOv2: https://arxiv.org/abs/2304.07193
