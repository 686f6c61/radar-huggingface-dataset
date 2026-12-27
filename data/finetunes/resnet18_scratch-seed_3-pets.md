# finetunes/resnet18_scratch-seed_3-pets

## Resumen

`resnet18_scratch-seed_3-pets` es un modelo de clasificacion de imagenes basado en la arquitectura ResNet-18 de `microsoft/resnet-18`, entrenado desde cero (inicializacion aleatoria, sin pesos preentrenados) sobre el conjunto de datos `timm/oxford-iiit-pet`, con 37 clases de razas de mascotas. Lo publica el usuario `finetunes` en Hugging Face bajo licencia Apache 2.0 y con el pipeline `image-classification` de Transformers.

El modelo no busca ser una solucion de produccion, sino una pieza de un experimento de reproducibilidad y multiplicidad predictiva: forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con arquitectura, datos e hiperparametros identicos que solo difieren en la semilla de entrenamiento. Esta ejecucion concreta corresponde a la semilla 3, y su utilidad principal es permitir el estudio de la variabilidad de predicciones entre modelos equivalentes, asi como la auditoria de los resultados de clasificacion.

Con 11.205.093 parametros (unos 11,2 millones), una resolucion de entrada de 128 px y una ventana de contexto no aplicable al tratarse de vision, el modelo es ligero y entrenable en pocos minutos (2,4 minutos en una RTX 5070 Ti). Su relevancia ahora reside en su valor metodologico para investigacion sobre incertidumbre y consistencia de modelos, no en su rendimiento absoluto: alcanza un 62,17 % de accuracy y un 62,09 % de F1 macro en el split de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (red neuronal convolucional residual; config de `microsoft/resnet-18`, sin pesos preentrenados) |
| Parametros totales | 11.205.093 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 128 px) |
| Tipos de cuantizacion | no disponible (no se documenta cuantizacion especifica) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-18 estandar, tomada de la configuracion de `microsoft/resnet-18` en el commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`, pero con inicializacion aleatoria en lugar de pesos preentrenados. La entrada tiene 128 px. Se entreno sobre el split `train` de `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`) con 37 clases y se evaluo en el split `test`.

El preprocesado de entrenamiento consistio en `RandomResizedCrop` con escala [0,35, 1,0] y flip horizontal; en evaluacion se redimensiona a 146 y se aplica un recorte central. Se realizaron 60 epocas con batch 64, optimizador AdamW con tasa de aprendizaje 0,001 y weight decay 0,05 (sin aplicar a sesgos ni capas de normalizacion), calentamiento del 10 % seguido de decaimiento coseno, recorte de gradiente a 1,0 y autocast en bf16. No hubo seleccion de modelo: se publica el modelo resultante de la ultima epoca. El entrenamiento completo tardo 2,4 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, en Python 3.13.18 sobre Linux. Se habilitaron algoritmos deterministas, con igualdad bit a bit esperada solo en el mismo hardware y stack de software.

La innovacion tecnica no es arquitectonica sino metodologica: el repositorio incluye los ficheros `eval_logits.npy` (logits de todos los ejemplos de test en orden del dataset) y `eval_embeddings.npy` en float16 (entrada de la capa lineal final para los mismos ejemplos), lo que permite analizar la multiplicidad predictiva y comparar decisiones entre las 20 semillas. El codigo de entrenamiento, la configuracion y el `uv.lock` estan en la carpeta `training/` del repositorio.

## Capacidades

- Clasificacion de imagenes en 37 clases del conjunto Oxford-IIIT Pet, con entrada de 128 px.
- Generacion de una distribucion de probabilidad sobre las 37 clases mediante el pipeline `image-classification` de Transformers.
- Inferencia sencilla: el pipeline se instancia con una linea y devuelve las etiquetas y puntuaciones.
- No soporta tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No soporta generacion de texto, codigo, matematicas, vision general fuera de la tarea de clasificacion ni audio.
- No es multilingue: no existen capacidades de lenguaje natural documentadas.
- Capabilidad especial: inclusion de logits y embeddings de test para analisis de reproducibilidad y multiplicidad predictiva.

## Casos de uso

- Estudio de multiplicidad predictiva: ejecutar las 20 variantes por semilla y comparar los logits de `eval_logits.npy` para medir la tasa de desacuerdo entre modelos con la misma arquitectura, datos e hiperparametros. El modelo es adecuado porque la configuracion elimina la seleccion de modelo y fija el determinismo.
- Auditoria de entrenamiento desde cero frente a fine-tuning: servir como linea base sin preentrenamiento en comparaciones controladas con una ResNet-18 preentrenada en ImageNet. El 62,17 % de accuracy en test es una referencia medible en ese escenario.
- Docencia y practicas de vision por computador: usar el modelo y su codigo de entrenamiento (60 epocas, 2,4 minutos en una RTX 5070 Ti) para ilustrar un flujo completo de entrenamiento reproducible con semillas fijadas.
- Prototipado rapido de clasificadores de razas de mascotas: integrar el pipeline en una demo local o microservicio para clasificar imagenes de perros y gatos en 37 categorias, con la advertencia de que el rendimiento es propio de un modelo entrenado desde cero.
- Extraccion de caracteristicas para busqueda o agrupacion visual: usar `eval_embeddings.npy` o la salida de la capa lineal final como representacion de 512 dimensiones para similitud coseno o clustering de imagenes de mascotas, aprovechando la ligereza del modelo.
- Investigacion sobre incertidumbre y calibracion: analizar junto a las demas semillas las metricas de accuracy y F1 macro (0,6217 y 0,6209) para estudiar la estabilidad de las decisiones de clasificacion ante cambios minimos de inicializacion.
- Pruebas sanitarias de pipelines de CI/CD con inferencia de vision: el modelo es lo bastante pequeno para ejecutarse en runners con GPU o mediante ONNX en CPU, y permite validar de forma determinista el preprocesado (resize 146, recorte central, 128 px) y la salida del pipeline.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (split `test` de `timm/oxford-iiit-pet`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,6217 |
| F1 macro | 0,6209 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de la tabla anterior. No hay comparaciones oficiales con otros modelos en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,05 GB (unos 45 MB) en precision float32 por los 11,2 millones de parametros; en float16, alrededor de la mitad. No se documenta una estimacion oficial.
- GPU recomendadas: no hay recomendacion oficial; el entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti durante 2,4 minutos.
- Cabe en cualquier GPU consumer, incluso integradas o en CPU; tambien puede ejecutarse en entornos sin GPU.
- Opciones de despliegue: pipeline `image-classification` de Transformers; no se documentan conversiones a ONNX, GGUF, vLLM, TGI u Ollama, aunque el tamano lo permite.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet18_scratch-seed_3-pets` | 11,2 M | 128 px | Accuracy 0,6217; F1 macro 0,6209 | Apache 2.0 | Hugging Face |
| `microsoft/resnet-18` | 11,7 M (ResNet-18 estandar) | 224 px | no disponible | Apache 2.0 | Hugging Face |
| Otras semillas de la serie `finetunes` (0–19) | 11,2 M | 128 px | no disponibles en esta busqueda | Apache 2.0 | Hugging Face |

No se dispone de resultados de otros modelos sobre `timm/oxford-iiit-pet` en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- El modelo se entreno desde cero y con 60 epocas; su accuracy del 62,17 % es propia de este regimen y es inferior a lo esperable en modelos preentrenados en ImageNet.
- No se realizo seleccion de modelo: se publica la ultima epoca, lo que puede no coincidir con el mejor punto de validacion.
- Riesgo de sobreajuste a las 37 clases del conjunto Oxford-IIIT Pet; no debe usarse como clasificador general de imagenes.
- Sesgos no documentados: el repositorio no analiza sesgos por raza, iluminacion, fondo ni composicion del conjunto.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con puntuaciones altas no evaluado ni calibrado en la informacion disponible.
- La reproducibilidad bit a bit solo esta garantizada con el mismo hardware (RTX 5070 Ti) y el mismo stack de software; en otras GPU o versiones los resultados pueden variar.
- Licencia Apache 2.0: permite uso comercial, pero no hay garantias asociadas.
- El modelo solo es compatible con la tarea de clasificacion en las 37 clases del dataset; no debe integrarse en sistemas donde se requiera etiquetado fuera de ese dominio.
- Los resultados de accuracy y F1 del model-index estan marcados como no verificados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_3-pets
- Arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Commit de la configuracion de arquitectura: `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`
- Commit del dataset: `089695c834a7deb60505b7cc506672db1c31a6aa`
- Commit del repositorio: `a7a435d982a734732e9a7c268fb509f26012785d`
- Codigo de entrenamiento, configuracion y `uv.lock`: carpeta `training/` del repositorio
- Ficheros de evaluacion: `eval_logits.npy` y `eval_embeddings.npy` (float16) en el repositorio
