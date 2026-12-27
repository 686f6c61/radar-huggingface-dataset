# finetunes/resnet18_scratch-seed_5-pets

## Resumen

`resnet18_scratch-seed_5-pets` es un modelo de clasificación de imágenes basado en la arquitectura ResNet-18 de Microsoft, entrenado desde cero (inicialización aleatoria, sin pesos preentrenados) sobre el dataset `timm/oxford-iiit-pet`, que contiene 37 razas de mascotas (perros y gatos). Lo publica la cuenta `finetunes` y forma parte de una familia de 20 ejecuciones (semillas 0 a 19) con idéntica arquitectura, datos e hiperparámetros, diferenciándose únicamente en la semilla de entrenamiento: la semilla de esta ficha es la 5.

El propósito declarado no es ofrecer un clasificador de producción, sino servir como artefacto de estudio de multiplicidad predictiva (*predictive multiplicity*): al disponer de 20 modelos equivalentes en configuración pero distintos en inicialización y orden de datos, se puede medir cuánto varían las predicciones en los mismos ejemplos de test. El repositorio incluye, además de los pesos, los logits de evaluación (`eval_logits.npy`) y las embeddings de la última capa lineal (`eval_embeddings.npy`, float16) para todos los ejemplos del split de test, en el orden del dataset.

Es relevante ahora por su enfoque de reproducibilidad extrema: se documentan commits exactos de arquitectura y dataset, versiones de todas las dependencias, hardware empleado y semilla, de modo que el entrenamiento completo (2,5 minutos en una RTX 5070 Ti) es replicable. La precisión alcanzada en test es del 63,12 % y el macro F1 del 63,08 %, valores coherentes con un ResNet-18 entrenado solo con 60 épocas a 128 píxeles y sin preentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN residual; configuración de `microsoft/resnet-18`, sin pesos preentrenados) |
| Parametros totales | 11.205.093 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de imagen de 128x128 píxeles) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | No disponible (clasificación de imágenes; sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-18 estándar: red convolucional residual de 18 capas con conexiones de identidad (*skip connections*), tomando únicamente la configuración del modelo `microsoft/resnet-18` (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`) sin cargar pesos preentrenados. La capa de clasificación final se ajusta a las 37 clases del dataset `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`), entrenado sobre el split `train` y evaluado sobre `test`.

El entrenamiento fue completamente supervisado desde cero: 60 épocas, lote de 64, optimizador AdamW con tasa de aprendizaje 0,001, *weight decay* de 0,05 (excluido en sesgos y capas de normalización), 10 % de *warmup* seguido de decaimiento coseno, recorte de gradiente de 1,0 y autocast en bf16. El preprocesamiento de entrada trabaja a 128 píxeles: durante entrenamiento se aplica `RandomResizedCrop` con escala [0,35, 1,0] y *flip* horizontal; en evaluación, redimensionado a 146 píxeles con recorte central. No se realizó selección de modelo: se publica el estado tras la última época. El entrenamiento completo duró aproximadamente 2,5 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

El componente diferencial es metodológico: se fijó la semilla de entrenamiento a 5, que determina inicialización de pesos, aumento de datos, *dropout* y orden de los datos. Con algoritmos deterministas habilitados, se espera igualdad bit a bit únicamente en la misma GPU y entorno de software. Junto con los pesos se publican `eval_logits.npy` (logits de todos los ejemplos de test en orden del dataset) y `eval_embeddings.npy` (float16, entrada de la capa lineal final), lo que permite analizar desacuerdos entre las 20 semillas sin reevaluar.

## Capacidades

- Clasificación de imágenes en 37 clases correspondientes a razas de mascotas (perros y gatos) del dataset Oxford-IIIT Pet.
- Entrada de imagen a 128x128 píxeles en RGB con el preprocesamiento estándar de `transformers` (`pipeline("image-classification")`).
- Salida de logits por clase y probabilidades vía softmax, utilizable para análisis comparativo entre semillas.
- Extracción de representaciones: las embeddings de la penúltima capa (entrada de la capa lineal final) están disponibles en el repositorio para los ejemplos de test.
- Sin soporte de *tool calling*, agentes, razonamiento multi-paso ni generación de texto.
- Sin capacidades multilingües ni multimodales más allá de la clasificación de imagen.
- No dispone de modo *thinking*, audio ni vídeo.

## Casos de uso

- Estudio de multiplicidad predictiva: emplear este modelo junto con las otras 19 semillas para cuantificar el número de predicciones posibles por ejemplo y el desacuerdo entre modelos equivalentes en configuración, útil en investigación sobre incertidumbre y fiabilidad.
- Auditoría de reproducibilidad en pipelines de ML: el repositorio documenta commits, versiones de librerías y hardware, por lo que sirve como referencia para verificar que un pipeline de entrenamiento reproduce resultados sobre una misma GPU.
- Enseñanza de entrenamiento desde cero de CNNs: el modelo y su receta (60 épocas, 128 píxeles, \~2,5 minutos) ofrecen un caso práctico de coste temporal y precisión esperable sin preentrenamiento.
- Prototipado rápido de clasificación de mascotas en escenarios de laboratorio: con un `pipeline` de dos líneas se obtienen predicciones sobre imágenes nuevas, suficiente para pruebas internas.
- Base de comparación para modelos preentrenados: sirve como línea base débil (63,12 % de precisión) frente a la cual medir cuánto aporta el preentrenamiento o el ajuste fino sobre ResNet-18 en el mismo dataset.
- Análisis de embeddings de test: las `eval_embeddings.npy` permiten estudiar la estructura del espacio de representaciones de un modelo entrenado desde cero, por ejemplo con técnicas de agrupamiento o vecino más cercano.
- Validación de herramientas de evaluación: los logits y métricas declaradas permiten comprobar la coherencia de frameworks de evaluación de clasificación de imágenes, dado que el autor publicó los logits crudos.

## Benchmarks y rendimiento

| Metrica | Dataset / split | Valor | Verificado |
|---|---|---|---|
| Accuracy | timm/oxford-iiit-pet, test | 0,6312 | No |
| Macro F1 | timm/oxford-iiit-pet, test | 0,6308 | No |

Los valores proceden del `model-index` declarado por el autor en la model card. No se han publicado otros resultados de benchmarks en la información disponible; tampoco hay comparación con modelos similares en la documentación del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un ResNet-18 de 11,2 millones de parámetros, los pesos en float32 ocupan aproximadamente 45 MB; con lotes pequeños el modelo cabe holgadamente en cualquier GPU con más de 1 GB de VRAM. No hay estimaciones publicadas por el autor.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. Para inferencia, cualquier GPU moderna es suficiente; no se documentan recomendaciones específicas.
- Cabe en GPU de consumo: sí, sin duda; incluso en GPU integradas o CPU es viable dado el tamaño.
- Opciones de despliegue: `transformers` (`pipeline("image-classification")`), `safetensors`; al ser un modelo de la librería `transformers` con pesos safetensors, es desplegable con `torch` en servidores estándar. No se documentan soportes de vLLM, llama.cpp, Ollama o TGI, que no son aplicables de forma típica a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada. El tiempo de entrenamiento documentado (2,5 minutos para 60 épocas con lote 64 en una RTX 5070 Ti) indica un coste de cómputo muy bajo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Accuracy en oxford-iiit-pet (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet18_scratch-seed_5-pets (este) | 11.205.093 | Imagen 128x128 | 0,6312 (declarado por el autor, no verificado) | Apache-2.0 | Hugging Face, repo de 0,0 GB |
| microsoft/resnet-18 | No disponible en la información | No disponible | No disponible en la información | No disponible en la información | Hugging Face (referencia cruzada en la model card) |
| Otras ejecuciones de la misma familia (semillas 0-19) | 11.205.093 (misma arquitectura) | Imagen 128x128 | No disponible en la información (solo se documenta esta semilla) | Apache-2.0 | Mismo autor `finetunes` |
| Otras alternativas de clasificación de mascotas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con modelos de clasificación de imágenes de la misma categoría; los únicos datos objetivos son los del propio modelo y la referencia a la arquitectura base `microsoft/resnet-18`.

## Limitaciones y advertencias

- La precisión del 63,12 % es modesta: no es un modelo adecuado para producción sin ajuste fino adicional o preentrenamiento, especialmente frente a clasificadores de razas de mascotas que suelen superar ampliamente el 90 %.
- Entrenado desde cero con 60 épocas y a 128 píxeles: las limitaciones de resolución y de capacidad pueden afectar a imágenes con detalles finos o razas visualmente similares.
- No se realizó selección de modelo: se publica el estado de la última época, sin validación que garantice el mejor punto de generalización.
- Riesgo de sesgo dependiente del dataset Oxford-IIIT Pet (distribución de razas, condiciones de las fotografías e imbalance de clases); no hay documentación sobre análisis de sesgos.
- Riesgo de alucinación: inherente a la clasificación (siempre asigna una de 37 clases), por lo que imágenes fuera de dominio recibirán una predicción espuria con una confianza que no refleja incertidumbre real.
- Es una ejecución concreta de una familia de 20 semillas; su métrica puntual puede no representar el rendimiento medio de la familia, y no se ofrecen resultados de las otras 19 semillas en la información disponible.
- La reproducibilidad bit a bit está garantizada solo en el mismo hardware y stack de software (se indica explícitamente en la model card).
- Licencia Apache-2.0: permite uso comercial con las obligaciones estándar (aviso de licencia y atribución); no se documentan restricciones adicionales.
- Repositorio de 0,0 GB según los metadatos del Hub; verificar el contenido real antes de asumir la disponibilidad de los archivos `.npy` citados.
- Idiomas: no aplica; no debe esperarse ninguna capacidad textual.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_5-pets
- Arquitectura base: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
