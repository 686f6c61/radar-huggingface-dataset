# finetunes/resnet50-seed_6-cifar10

## Resumen

`finetunes/resnet50-seed_6-cifar10` es un ajuste fino completo de `microsoft/resnet-50` sobre el conjunto de datos CIFAR-10 (10 clases, 224 px de entrada), publicado por el usuario `finetunes` bajo licencia Apache 2.0. El modelo resuelve clasificación de imágenes en 10 categorías con una precisión declarada de 0,9644 en el split `test`.

Su interés no reside en la arquitectura —una ResNet-50 convolucional estándar de 23,58 millones de parámetros— sino en su propósito experimental: forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparámetros que difieren únicamente en la semilla de ajuste fino. El repositorio incluye además `eval_logits.npy` con los logits de cada ejemplo de test y `eval_embeddings.npy` (float16) con la entrada de la última capa lineal, lo que permite estudiar multiplicidad predictiva (predictive multiplicity) y desacuerdo entre modelos.

El modelo es relevante ahora como artefacto reproducible y auditable para investigación en incertidumbre y ensembles, no como modelo de producción. El entrenamiento completo dura 3,5 minutos en una NVIDIA GeForce RTX 5070 Ti con precisión bf16 y sin selección de modelo posterior a la última época.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional con conexiones residuales) |
| Parametros totales | 23.581.642 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen a 224 px) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible (modelo de vision, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 convolutional con una nueva cabeza de clasificación de 10 clases, sustituyendo la cabeza original de 1000 clases de ImageNet. El ajuste fino es completo (full fine-tune) sobre el checkpoint `microsoft/resnet-50` en el commit `34c2154c194f829b11125337b98c8f5f9965ff19`, partiendo de `uoft-cs/cifar10` en el commit `0b2714987fa478483af9968de7c934580d0bb9a2`.

El preprocesamiento usa imágenes de 224 px: en entrenamiento, `RandomResizedCrop` con escala [0,5, 1,0] más flip horizontal; en evaluación, redimensionado a 256 y recorte central. El entrenamiento consta de 3 épocas con batch de 64, optimizador AdamW con learning rate 0,0003, weight decay 0,05 (no aplicado a biases ni capas de normalización), 10 % de warmup seguido de decaimiento coseno, gradient clipping en 1,0 y autocast bf16. No se realiza selección de modelo: se publica el resultado tras la última época.

La reproducibilidad es el eje del proyecto: la semilla de ajuste fino (inicialización de la cabeza, aumento de datos, dropout y orden de los datos) es la 6. Se habilitaron algoritmos deterministas, si bien la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack software (RTX 5070 Ti, CUDA 13.2, cuDNN 92801, torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, scikit-learn 1.10.0, numpy 2.5.5, huggingface-hub 2.8.0, Python 3.13.18). No se documenta el uso de RLHF, DPO ni técnicas de aumento adicionales; el autor no menciona número total de tokens ni composición del dataset.

## Capacidades

- Clasificación de imágenes en las 10 clases de CIFAR-10 (avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco y camión).
- Extracción de representaciones: el repositorio publica `eval_embeddings.npy` con la entrada float16 de la última capa lineal para todo el split de test, lo que permite reutilizar el backbone como extractor de características.
- Inferencia directa mediante el pipeline `image-classification` de transformers.
- Análisis de desacuerdo entre ejecuciones: al ser una de 20 semillas, permite comparar predicciones y logits entre modelos gemelos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imágenes puro.
- No dispone de modo de razonamiento (thinking mode), visión generativa, audio ni generación de texto.

## Casos de uso

- Investigación en multiplicidad predictiva: comparar `eval_logits.npy` de esta semilla con los de las otras 19 ejecuciones para medir cuántas muestras de test son clasificadas de forma distinta por modelos entrenados con idénticos datos e hiperparámetros, y agregar predicciones en un ensemble.
- Auditoría de estabilidad de entrenamiento: usar la semilla 6 como referencia reproducible para comprobar si un cambio en el pipeline de datos o en la librería altera la precisión declarada de 0,9644.
- Prototipado docente y de benchmarks internos: servir de línea base rápida de clasificación de imágenes de 10 clases con una entrada de 224 px, entrenable en minutos en una GPU de consumo.
- Extracción de características para modelos aguas abajo: reutilizar `eval_embeddings.npy` o la salida de la penúltima capa como entrada de clasificadores lineales, clustering o detección de anomalías sobre CIFAR-10.
- Validación de infraestructura de despliegue: al pesar 0,1 GB en safetensors, es un candidato cómodo para probar servidores de inferencia (Endpoints, TGI o APIs propias) antes de pasar a modelos mayores.
- Experimentos de calibración y cuantificación: medir el impacto de cuantizar el modelo o de aplicar temperature scaling frente a los logits de referencia publicados y la precisión exacta de 0,9644.
- Ensamblado por votación para tareas de clasificación de bajo coste: combinar varias de las 20 semillas para reducir varianza en una aplicación de demo con imágenes de 32×32 reescaladas a 224 px.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Image Classification | uoft-cs/cifar10 | test | Accuracy | 0,9644 |
| Image Classification | uoft-cs/cifar10 | test | Macro F1 | 0,9644 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32; aproximadamente 0,1 GB de pesos en safetensors, por lo que cualquier GPU con 2 GB o más es suficiente.
- GPU recomendadas: no requiere aceleradores de centro de datos; el propio autor entrenó en una NVIDIA GeForce RTX 5070 Ti (3,5 minutos por ejecución completa del ajuste fino). Cualquier GPU consumer (RTX 3060, RTX 4090, etc.) o incluso CPU es viable para inferencia.
- Cabe en GPU de consumo: sí, ampliamente, en cualquier tarjeta con soporte CUDA y más de 1 GB de VRAM.
- Opciones de despliegue: pipeline `image-classification` de transformers, servidores de inferencia compatibles con safetensors, Hugging Face Endpoints (el repositorio está marcado como `endpoints_compatible`); llama.cpp, Ollama y vLLM no aplican o no están documentados para este modelo en la información disponible.
- Latencia y throughput: no disponibles de forma explícita; el único dato de tiempo es el entrenamiento de 3,5 minutos (3 épocas sobre el split de train de CIFAR-10, batch 64) en RTX 5070 Ti con bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet50-seed_6-cifar10` | 23.581.642 | Imagen 224 px | Accuracy 0,9644 y macro F1 0,9644 en CIFAR-10 test (declarado) | Apache 2.0 | Hugging Face |
| `microsoft/resnet-50` | 23,5 M aprox. (no detallado en la informacion disponible) | Imagen 224 px | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Otras semillas de la serie `finetunes` (seeds 0–19) | 23.581.642 | Imagen 224 px | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face (no se enlazan repositorios concretos) |

No se dispone de datos de benchmarks de los modelos comparables en la documentación proporcionada; la única métrica verificable es la de esta ejecución.

## Limitaciones y advertencias

- Sesgos: al estar entrenado sobre CIFAR-10, hereda los sesgos y desequilibrios de ese dataset (clases rígidas, imágenes de baja resolución original de 32×32 reescaladas a 224 px) y no está validado fuera de esas 10 categorías; aplicarlo a imágenes reales de otras clases produce etiquetas forzadas entre las 10 disponibles.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de asignar con alta confianza una de las 10 clases a cualquier entrada fuera de dominio; no se publican métricas de calibración ni de detección de fuera de distribución.
- Limitaciones de contexto o idioma: no tienen sentido en un clasificador de imágenes; la entrada útil es una imagen de 224 px procesada con redimensionado a 256 y recorte central, y los resultados dependen de respetar ese preprocesamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación con atribución y aviso de cambios; conviene conservar el aviso de licencia original de `microsoft/resnet-50`.
- Caveat para producción: las métricas están declaradas por el autor y marcadas como `verified: false`; el modelo es el resultado de la última época sin selección de modelo ni validación cruzada, y la reproducibilidad bit a bit solo está garantizada con la misma GPU y stack software documentados.
- Artefactos adicionales: `eval_logits.npy` y `eval_embeddings.npy` son de gran tamaño y están orientados a investigación, no a servir como parte del pipeline de inferencia estándar.
- No se documenta cuantización, optimización de inferencia ni pruebas de latencia en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_6-cifar10
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
- Código de entrenamiento y configuración: directorio `training/` dentro del repositorio del modelo
- Commit del repositorio del modelo: `a7a435d982a734732e9a7c268fb509f26012785d`
- Otros enlaces (papers, blogs, demos): no disponibles en la información proporcionada.
