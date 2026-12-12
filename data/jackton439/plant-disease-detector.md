# jackton439/plant-disease-detector

## Resumen

plant-disease-detector es un modelo de clasificación de imágenes obtenido mediante fine-tuning de google/vit-base-patch16-224, un Vision Transformer (ViT) de arquitectura transformer pura con parches de 16x16 píxeles y resolución de entrada de 224x224. Lo publica el usuario jackton439 en Hugging Face bajo licencia Apache 2.0. Su propósito declarado es la detección de enfermedades en plantas a partir de imágenes, aunque la model card no documenta el conjunto de datos de entrenamiento ni las clases concretas que predice.

El modelo resuelve una tarea de clasificación de imagen supervisada: dado un recorte de una hoja o planta, asigna una etiqueta de clase. Con 85.827.878 parámetros totales y un repositorio de 1,7 GB en formato safetensors, es un modelo de tamaño moderado que puede ejecutarse en GPU de consumo. El autor reporta una precisión de validación de 0,9979 tras cinco épocas de entrenamiento, si bien no se especifica el conjunto de evaluación ni su composición.

Es relevante como ejemplo de transferencia de un backbone ViT genérico a un dominio agronómico concreto, pero la ausencia de documentación sobre datos, clases e idioma limita seriamente su uso en producción sin una validación independiente previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), parches 16x16, resolución 224x224 |
| Parametros totales | 85.827.878 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (etiquetas de clase no documentadas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer base (ViT-Base) con patch size de 16 y resolución de 224x224, heredada de google/vit-base-patch16-224. El modelo divide la imagen en parches no solapados, los proyecta a embeddings y los procesa con bloques de self-attention. La cabeza de clasificación original se sustituye por una nueva adaptada al número de clases del dataset de enfermedades de plantas, aunque ese número no se documenta.

El entrenamiento se realizó con el Trainer de Transformers durante 5 épocas, learning rate 3e-5, batch size 32 (entrenamiento y evaluación), optimizador AdamW fused con betas (0,9, 0,999) y epsilon 1e-8, scheduler lineal, semilla 42 y precisión mixta nativa (AMP). Se completaron 5.435 pasos totales. La model card indica que el dataset es "unknown" y no detalla composición, número de imágenes ni número de tokens o muestras. No se menciona RLHF, DPO ni ninguna innovación técnica adicional; se trata de un fine-tuning estándar supervisado.

## Capacidades

- Clasificación de imágenes de plantas u hojas en categorías de enfermedad (el conjunto exacto de clases no está documentado).
- Extracción de características visuales mediante el backbone ViT, reutilizable para otras tareas de visión.
- Inferencia de imagen a etiqueta en un único paso, compatible con el pipeline image-classification de Transformers.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Triaje preliminar de hojas en aplicaciones agrícolas móviles: el modelo clasifica una fotografía y devuelve una etiqueta de enfermedad, útil como primera señal antes de la inspección humana, siempre que se validen las clases reales del checkpoint.
- Preetiquetado de datasets agronómicos: puede usarse para anotar automáticamente grandes volúmenes de imágenes de cultivos y reducir el coste de etiquetado manual, con revisión posterior.
- Integración en sistemas de monitorización de cultivos con cámaras fijas: al ser un ViT-Base de 85,8 M de parámetros, cabe en GPU de consumo y permite inferencia en el borde o en servidores modestos.
- Filtrado y búsqueda en repositorios de imágenes fitosanitarias: clasificar imágenes por categoría para organizar bases de datos o catálogos.
- Prototipado académico de transferencia de dominio: sirve como punto de partida para fine-tuning adicional sobre datasets propios de patologías vegetales.
- Demostraciones y pruebas de concepto de visión por computador en agricultura de precisión, dado su tamaño manejable y su licencia permisiva.

## Benchmarks y rendimiento

La model card declara un único resultado en el conjunto de evaluación, sin especificar su composición. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Metrica | Valor declarado |
|---|---|
| Loss de evaluación | 0,0094 |
| Accuracy de evaluación | 0,9979 |

Evolución por época (datos del autor):

| Epoca | Paso | Training loss | Validation loss | Accuracy |
|---|---|---|---|---|
| 1 | 1087 | 0,0362 | 0,0401 | 0,9896 |
| 2 | 2174 | 0,0117 | 0,0179 | 0,9961 |
| 3 | 3261 | 0,0072 | 0,0133 | 0,9965 |
| 4 | 4348 | 0,0015 | 0,0117 | 0,9968 |
| 5 | 5435 | 0,0012 | 0,0094 | 0,9979 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 350 MB para los pesos (85,8 M de parámetros) más memoria de activaciones; en la práctica, menos de 1 GB con batch pequeño.
- VRAM estimada en fp16: aproximadamente 170-200 MB para los pesos, más activaciones.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin problema.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: Transformers con pipeline image-classification, TorchServe, ONNX Runtime, TGI (soporte limitado para visión) y exportación a TensorRT u ONNX para optimización.
- Latencia y throughput: no disponibles en la información proporcionada; en una GPU moderna se espera un throughput alto por el reducido tamaño del modelo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| plant-disease-detector | 85,8 M | Imagen 224x224 | Clasificación de enfermedades de plantas | Apache 2.0 | Hugging Face |
| google/vit-base-patch16-224 | 86,6 M | Imagen 224x224 | Clasificación ImageNet (1.000 clases) | Apache 2.0 | Hugging Face |
| google/vit-base-patch16-384 | 86,6 M | Imagen 384x384 | Clasificación ImageNet | Apache 2.0 | Hugging Face |
| ResNet-50 (torchvision) | 25,6 M | Imagen 224x224 | Clasificación ImageNet | BSD-3 | torchvision |

La comparación directa de rendimiento con alternativas no es posible porque no hay benchmarks comunes publicados para este checkpoint. Frente a google/vit-base-patch16-224, comparte arquitectura y tamaño, pero está especializado en un dominio no documentado; frente a ResNet-50, ofrece más parámetros y atención global, a costa de mayor coste computacional.

## Limitaciones y advertencias

- El dataset de entrenamiento y el conjunto de clases no están documentados; no se puede saber qué enfermedades detecta ni con qué cultivos trabaja.
- La accuracy de 0,9979 corresponde a un conjunto de evaluación no descrito; puede reflejar un dataset pequeño, poco diverso o con fuga de datos, por lo que no debe tomarse como garantía de generalización.
- Riesgo de alucinación de clase: al ser un clasificador cerrado, siempre devolverá una de sus etiquetas aunque la imagen no corresponda a ninguna enfermedad conocida.
- No hay información sobre sesgos, condiciones de captura (iluminación, fondo, dispositivo) ni robustez ante imágenes del mundo real.
- Idiomas y etiquetas de salida no disponibles; la integración requiere inspeccionar el mapeo id2label del checkpoint.
- Licencia Apache 2.0 permite uso comercial, pero la falta de documentación hace recomendable una validación independiente antes de cualquier despliegue en producción.
- No apto para diagnóstico agronómico definitivo sin supervisión de un experto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jackton439/plant-disease-detector
- Modelo base: https://huggingface.co/google/vit-base-patch16-224
- Paper de ViT (An Image is Worth 16x16 Words): https://arxiv.org/abs/2010.11929
- Documentación de Transformers para image-classification: https://huggingface.co/docs/transformers/tasks/image_classification
