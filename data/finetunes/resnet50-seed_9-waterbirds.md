# finetunes/resnet50-seed_9-waterbirds

## Resumen

`resnet50-seed_9-waterbirds` es un modelo de clasificación de imágenes desarrollado por el usuario `finetunes`, consistente en un ajuste fino completo de la red convolucional `microsoft/resnet-50` sobre el conjunto de datos Waterbirds (dos clases: ave terrestre y ave acuática). Resuelve la tarea de clasificación binaria en un escenario de visión por computador con correlaciones espurias conocidas entre fondo y etiqueta, lo que lo convierte en una referencia útil para estudiar *predictive multiplicity* y sesgos de atributo.

El modelo forma parte de una familia de 20 ejecuciones independientes (semillas 0 a 19) con el mismo backbone, datos e hiperparámetros, diferenciándose únicamente en la semilla de entrenamiento. Es relevante sobre todo por su valor metodológico: incluye logits de evaluación (`eval_logits.npy`) y embeddings de la última capa (`eval_embeddings.npy`) para el split de test, lo que permite comparar el comportamiento entre semillas y analizar la consistencia de las predicciones.

Con 23.565.250 parámetros, una entrada de 224 píxeles y una licencia Apache 2.0, el modelo tiene un coste computacional bajo y puede entrenarse en cuestión de minutos en una GPU de gama alta de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional / CNN) |
| Parametros totales | 23.565.250 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificación de imágenes; sin texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 estándar de 50 capas con conexiones residuales, adaptada con una nueva cabeza de clasificación binaria. El ajuste fino se realizó desde el checkpoint `microsoft/resnet-50` (commit `34c2154c194f829b11125337b98c8f5f9965ff19`), usando el dataset `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`) en el split `train` y evaluando en `test`. Las imágenes tienen entrada de 224 píxeles; en entrenamiento se aplica RandomResizedCrop con escala [0.5, 1.0] y flip horizontal, y en evaluación redimensionado a 256 con recorte central.

Se entrenó durante 10 épocas con batch 32, optimizador AdamW con learning rate 0.0003, weight decay 0.05 (no aplicado a sesgos ni a capas de normalización), calentamiento del 10% seguido de decaimiento coseno, gradient clipping 1.0 y autocast en bf16. No hubo selección de modelo: se publica el modelo tras la última época, con un tiempo de entrenamiento de 1.6 minutos en una NVIDIA GeForce RTX 5070 Ti. La reproducibilidad está documentada con entorno exacto (Python 3.13.18, torch 2.16.0, transformers 5.27.1, accelerate 1.16.0, datasets 5.2.0, entre otros) y algoritmos deterministas.

## Capacidades

- Clasificación binaria de imágenes en dos clases (ave terrestre frente a ave acuática).
- Extracción de características a través del backbone convolucional.
- Inferencia lista para el pipeline `image-classification` de Transformers.
- Compatible con los endpoints de Hugging Face (`endpoints_compatible`).
- Reproducibilidad determinista dentro del mismo stack software y hardware.
- Exposición de logits y embeddings de test para análisis comparativo entre semillas.
- No soporta tool calling, agentes, razonamiento multilingüe ni generación de texto: es un clasificador puro.

## Casos de uso

- Investigación de *predictive multiplicity*: usar los logits y embeddings de test de las 20 semillas para medir cuánto varían las predicciones individuales entre ejecuciones idénticas salvo semilla.
- Análisis de robustez ante correlaciones espurias: evaluar la peor precisión por grupo (worst-group accuracy, 0.7804) para diagnosticar el sesgo entre fondo y etiqueta.
- Línea base en benchmarks de clasificación: servir como referencia rápida para comparar nuevas arquitecturas o estrategias de reentrenamiento en Waterbirds.
- Validación de pipelines de entrenamiento determinista: verificar que un entrenamiento con las mismas semillas y stack reproduce los resultados documentados.
- Fine-tuning transferido a tareas similares de clasificación binaria de fauna, aprovechando el checkpoint como punto de partida.
- Estudio de sensibilidad al seed en entornos docentes o de I+D, con coste de entrenamiento mínimo (1.6 minutos en RTX 5070 Ti).
- Servicio de inferencia ligero en producción para clasificación de aves en dos categorías, con modelos de 23.5 M de parámetros aptos para despliegue en CPU o GPU de consumo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split `test` de `grodino/waterbirds` (métricas sin verificar por Hugging Face):

| Metrica | Valor |
|---|---|
| Accuracy | 0.9265 |
| Macro F1 | 0.8962 |
| Worst-group accuracy | 0.7804 |
| Accuracy, landbird/land | 0.9969 |
| Accuracy, landbird/water | 0.8869 |
| Accuracy, waterbird/land | 0.7804 |
| Accuracy, waterbird/water | 0.9642 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el modelo en fp32 (23.5 M parámetros, ~94 MB en pesos brutos); el repositorio completo ocupa 0.1 GB.
- GPU recomendadas: cualquier GPU moderna con memoria suficiente; el autor entrenó en NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.
- Compatible con GPU de consumo: cabe ampliamente en RTX 3060, RTX 4060, RTX 4090 o similares, y también en CPU para inferencia.
- Opciones de despliegue: pipeline de Transformers, servidor de inferencia compatible con safetensors, y endpoints de Hugging Face (incluido el endpoint gratuito por `endpoints_compatible`). vLLM y llama.cpp no aplican para un clasificador convolucional.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el entrenamiento completo (10 épocas) llevó 1.6 minutos en RTX 5070 Ti.

## Comparativa con modelos similares

No se dispone de información detallada de modelos comparables en la misma tarea y configuración. Como referencia se puede considerar el modelo base `microsoft/resnet-50` del que deriva, aunque no se han aportado sus métricas en Waterbirds:

| Modelo | Parametros | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `resnet50-seed_9-waterbirds` | 23.565.250 | Clasificación binaria Waterbirds | 224x224 | Apache 2.0 | Hugging Face |
| `microsoft/resnet-50` (base) | 25.557.032 (aprox.) | Clasificación ImageNet | 224x224 | Apache 2.0 | Hugging Face |
| Otras semillas de la familia (seed 0-19) | 23.565.250 | Clasificación binaria Waterbirds | 224x224 | Apache 2.0 | Hugging Face |

No hay más datos comparativos disponibles.

## Limitaciones y advertencias

- Riesgo de sesgo aprendido del dataset: el worst-group accuracy (0.7804) es notablemente inferior al accuracy global (0.9265), indicando dependencia de correlaciones espurias entre fondo y clase.
- Los resultados de los benchmarks están marcados como no verificados (`verified: false`) por Hugging Face.
- Sin selección de modelo: se publica el estado tras la última época sin validación, por lo que no hay garantía de que sea la mejor versión.
- La reproducibilidad bit a bit solo se garantiza en el mismo modelo de GPU y stack software documentado.
- Aplicabilidad limitada fuera de la tarea Waterbirds: el modelo solo distingue dos clases y no está validado en otros dominios.
- No dispone de cuantizaciones pregeneradas ni de soporte para GGUF; el despliegue debe usar safetensors.
- No hay información de sesgos específicos ni de comportamiento en escenarios fuera de la distribución del dataset de entrenamiento.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de las condiciones de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_9-waterbirds
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
