# finetunes/dinov2_s-seed_4-pets

## Resumen

`dinov2_s-seed_4-pets` es un modelo de clasificación de imágenes obtenido mediante fine-tuning completo de `facebook/dinov2-small` sobre el conjunto de datos Oxford-IIIT Pet (`timm/oxford-iiit-pet`), con 37 clases de razas de perros y gatos. Lo publica el usuario `finetunes` bajo licencia Apache 2.0 y con 22.085.029 parámetros totales, sin parámetros activos al no tratarse de una arquitectura MoE.

El modelo forma parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparámetros, diferenciándose únicamente en la semilla de fine-tuning. Su propósito declarado es el estudio de multiplicidad predictiva: analizar cuánto varían las predicciones entre modelos entrenados con idéntica configuración pero distinta inicialización y orden de datos. Además, el repositorio incluye `eval_logits.npy` con los logits de todos los ejemplos de test en el orden del dataset.

Es relevante ahora porque ejemplifica una práctica creciente de publicación reproducible en Hugging Face: código de entrenamiento completo, versiones de paquetes fijadas, commits de modelo base y dataset, y resultados verificables en el model-index. El modelo base DINOv2-small es un transformer de visión auto-supervisado de Meta AI ampliamente utilizado como extractor de características; aquí se le añade una cabeza de clasificación nueva y se ajusta de extremo a extremo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2-small (Vision Transformer auto-supervisado) con cabeza de clasificación nueva |
| Parametros totales | 22.085.029 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen de 224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small` en el commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`, un Vision Transformer entrenado de forma auto-supervisada por Meta AI. Sobre él se realiza un fine-tuning completo (no congelado) y se añade una cabeza de clasificación nueva para las 37 clases del dataset. La entrada es de 224 píxeles; en entrenamiento se aplica `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal, y en evaluación resize a 256 y center crop.

El entrenamiento usa el split `train` de `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`) durante 10 épocas, batch 32, optimizador AdamW con learning rate 2e-05, weight decay 0.05 (excluido en biases y normas), warmup del 10 % seguido de cosine decay, gradient clipping 1.0 y autocast en bf16. No hubo selección de modelo: se publica el modelo tras la última época. El tiempo de entrenamiento fue de 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

La reproducibilidad es un objetivo explícito: se fija la semilla de fine-tuning (inicialización de la cabeza, aumentos, dropout y orden de datos) en 4, se habilitan algoritmos deterministas y se documentan las versiones exactas de `accelerate`, `datasets`, `huggingface-hub`, `numpy`, `scikit-learn`, `torch` y `transformers`, además del commit del repositorio `8594a30ea4cc87990db51df1e7f11bb06cbf6ac5`. La igualdad bit a bit solo se garantiza en la misma GPU y stack de software.

## Capacidades

- Clasificación de imágenes en 37 clases de razas de perros y gatos (Oxford-IIIT Pet).
- Extracción de características visuales mediante el backbone DINOv2-small, reutilizable para otras tareas de visión.
- Inferencia directa con el pipeline `image-classification` de transformers.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- Sin capacidades de texto, tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni modo thinking.
- Sin capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Clasificación de razas de mascotas en aplicaciones de consumo: el modelo puede etiquetar fotos de perros y gatos en 37 razas con una precisión declarada de 0,9349 en test, suficiente para filtros de catálogo o etiquetado asistido en apps de adopción.
- Estudio de multiplicidad predictiva: al existir cinco ejecuciones con semillas 0 a 4 y los logits de test en `eval_logits.npy`, se pueden comparar predicciones entre modelos idénticos en configuración para medir la varianza debida únicamente a la semilla.
- Benchmark de reproducibilidad en investigación: el repositorio documenta commits, versiones y hardware, lo que permite replicar el experimento y validar protocolos de evaluación deterministas.
- Etiquetado automático de datasets de imágenes de mascotas: el modelo puede pre-anotar grandes colecciones antes de una revisión humana, reduciendo el coste de curación de datos.
- Prototipado rápido de pipelines de visión: con 22 millones de parámetros y un repo de 0,1 GB, sirve como baseline ligero para comparar contra modelos mayores en tareas de clasificación fina.
- Evaluación de técnicas de fine-tuning: al ser un fine-tuning completo de 10 épocas en 1,2 minutos, es un banco de pruebas económico para estudiar hiperparámetros, aumentos de datos o estrategias de congelación.
- Integración en sistemas de moderación o filtrado de contenido visual: la cabeza de clasificación puede adaptarse a nuevas clases manteniendo el backbone preentrenado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | timm/oxford-iiit-pet, test | 0,9349 |
| Macro F1 | timm/oxford-iiit-pet, test | 0,9338 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 22 millones de parámetros; aproximadamente 0,2-0,5 GB en fp16/bf16, más el coste de activaciones de una imagen de 224 px.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti. Para inferencia basta una GPU integrada o una RTX 3060 o superior.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU con latencias aceptables para uso no masivo.
- Opciones de despliegue: pipeline de `transformers`, endpoints de Hugging Face (tag `endpoints_compatible`), exportación a ONNX o TorchScript no documentada en la información disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible. El único dato de tiempo es el entrenamiento (1,2 minutos para 10 épocas en una RTX 5070 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov2_s-seed_4-pets | 22,1 M | 224 px | accuracy 0,9349; macro F1 0,9338 | Apache 2.0 | Hugging Face |
| facebook/dinov2-small | 22,1 M | 224 px | no disponible (backbone sin cabeza de pets) | Apache 2.0 | Hugging Face |
| Otras semillas de la serie (0-3) | 22,1 M | 224 px | no disponible en la información proporcionada | Apache 2.0 | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de modelos comparables alternativos (por ejemplo, ViT o ResNet ajustados a Oxford-IIIT Pet) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse solo con Oxford-IIIT Pet, el modelo puede fallar ante razas no representadas o imágenes fuera de dominio (iluminación, ángulos, fondos).
- Riesgo de alucinación: en clasificación, el riesgo se traduce en predicciones confiadas pero incorrectas; no hay calibración documentada ni umbral de confianza publicado.
- Limitaciones de contexto o idioma: no aplica idioma; la entrada está fijada a imágenes de 224 px con resize a 256 y center crop en evaluación, por lo que imágenes muy grandes o con relaciones de aspecto extremas pueden degradar el rendimiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; conviene revisar también la licencia del dataset Oxford-IIIT Pet y del backbone DINOv2.
- Caveats para producción: el modelo se publica tras la última época sin selección por validación, por lo que no hay garantía de que sea el mejor checkpoint; la reproducibilidad bit a bit solo se garantiza en la misma GPU y stack de software; los resultados del model-index están marcados como no verificados.
- El modelo no incluye preprocesado de texto ni capacidades multimodales; cualquier uso fuera de clasificación de imágenes requiere reentrenamiento o extracción de características.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_4-pets
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/dinov2_s-seed_4-pets/tree/main/training)
