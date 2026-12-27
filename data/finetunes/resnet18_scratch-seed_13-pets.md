# finetunes/resnet18_scratch-seed_13-pets

## Resumen

`resnet18_scratch-seed_13-pets` es un modelo de clasificacion de imagenes basado en la arquitectura ResNet-18 (`microsoft/resnet-18`) entrenado desde cero (inicializacion aleatoria, sin pesos preentrenados) sobre el conjunto `timm/oxford-iiit-pet`, que contiene 37 clases de razas de mascotas. Lo publica la organizacion `finetunes` y forma parte de una serie de 20 ejecuciones (semillas 0-19) con la misma arquitectura, datos e hiperparametros que difieren unicamente en la semilla de entrenamiento.

El proposito declarado del modelo no es la maxima precision en clasificacion de mascotas, sino servir como material de estudio de multiplicidad predictiva: al mantener todo constante salvo la semilla, se pueden comparar las predicciones y los logits de 20 modelos para analizar la variabilidad entre soluciones igualmente validas. El repositorio incluye ademas los logits (`eval_logits.npy`) y las embeddings de la entrada de la capa lineal final (`eval_embeddings.npy`, float16) para cada ejemplo del split de test.

Con 11,2 millones de parametros, entrada de 128 px y un entrenamiento de apenas 2,5 minutos en una RTX 5070 Ti, es un modelo muy ligero, reproducible y con licencia Apache-2.0, adecuado para experimentos de investigacion y validacion de pipelines, no para produccion de alta precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN residual, `microsoft/resnet-18`) |
| Parametros totales | 11.205.093 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen de 128 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

ResNet-18 es una red neuronal convolucional residual de 18 capas con bloques basicos y conexiones de salto. En este caso se usa unicamente la configuracion de la arquitectura de `microsoft/resnet-18` (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`), sin cargar pesos preentrenados: la inicializacion es aleatoria y el entrenamiento se realiza por completo sobre `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`), entrenando con el split `train` y evaluando con `test`.

El preprocesado usa imagenes de 128 px: en entrenamiento, `RandomResizedCrop` con escala [0.35, 1.0] y volteo horizontal; en evaluacion, redimensionado a 146 px y recorte central. Se entrenan 60 epocas con batch 64, optimizador AdamW con lr 0.001, weight decay 0.05 (sin aplicar a sesgos ni capas de normalizacion), 10 % de warmup seguido de decaimiento coseno, recorte de gradiente a 1.0 y autocast en bf16. No hay seleccion de modelo por validacion: se publica el modelo tras la ultima epoca. La semilla de entrenamiento (inicializacion de pesos, aumentos de datos, dropout y orden de los datos) es 13.

El entrenamiento completo dura 2,5 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801). El codigo, la configuracion y el `uv.lock` estan en la carpeta `training/` del repositorio, con algoritmos deterministas activados; la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software (torch 2.16.0, transformers 5.27.1, accelerate 1.16.0, datasets 5.2.0, etc.).

## Capacidades

- Clasificacion de imagenes en 37 clases del dataset `timm/oxford-iiit-pet` (razas de perros y gatos).
- Extraccion de características: el repositorio incluye las embeddings de la entrada de la capa lineal final (`eval_embeddings.npy`, float16) para los ejemplos de test.
- Analisis de multiplicidad predictiva: al ser una de 20 ejecuciones con distinta semilla, permite comparar predicciones y logits entre modelos identicos en arquitectura y datos.
- Ejecucion mediante `pipeline("image-classification")` de `transformers`.
- Soporte de *endpoints compatibles* segun los tags del Hub (no se documenta tool calling, capacidades de texto ni multilingues).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision generativa, audio ni modo de pensamiento.

## Casos de uso

- Estudio de multiplicidad predictiva: entrenar o comparar los 20 modelos de la serie (semillas 0-19) para medir cuantos modelos predicen la misma clase para una imagen dada y evaluar el desacuerdo en las regiones de frontera de decision.
- Auditoria de reproducibilidad en investigacion: el repositorio fija commits de arquitectura y dataset, versiones exactas de paquetes y semilla, lo que permite reproducir el experimento y verificar que la variacion observada se debe solo a la semilla.
- Seleccion de modelo en aproximaciones de *active learning*: los logits por ejemplo (`eval_logits.npy`) facilitan calcular incertidumbre (entropia, margen) para decidir que imagenes etiquetar a continuacion.
- Pruebas de pulsación de pipelines de clasificacion micromodelos: 11,2 M de parametros y entrenamiento de 2,5 minutos permiten validar codigo de entrenamiento y despliegue antes de escalar a modelos mayores.
- Docencia en aprendizaje profundo: sirve como ejemplo completo y ligero de entrenamiento desde cero de una CNN clasica con aumentos de datos y bf16, con todos los hiperparametros documentados.
- Clasificacion rapida de mascotas en prototipos: con un pipeline de `transformers` se obtienen etiquetas para las 37 razas, aunque la precision es limitada para un uso serio en produccion.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (split `test` de `timm/oxford-iiit-pet`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,6318 |
| Macro F1 | 0,6311 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible; tampoco hay comparativas declaradas frente a modelos preentrenados.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida (el modelo tiene 11,2 millones de parametros; en fp32 son unos 45 MB de pesos, y en fp16 unos 22 MB), cabe holgadamente en cualquier GPU consumer, incluso en modelos de pocos GB.
- GPU recomendadas: cualquier GPU consumer reciente (por ejemplo, RTX 3060, RTX 4090 o la RTX 5070 Ti usada para entrenar); tambien funciona en CPU para inferencia de baja carga.
- Cabe en GPU consumer: si, en toda la gama actual y en practicamente cualquier GPU con CUDA.
- Opciones de despliegue: `transformers` (`pipeline("image-classification")`), integracion con endpoints compatibles del Hub; no se documentan ni vLLM ni llama.cpp ni Ollama (no aplica a un modelo CNN de vision); TGI no documentado.
- Latencia y throughput estimados: no disponibles. El dato de tiempo de entrenamiento (2,5 minutos en RTX 5070 Ti) sugiere un coste de inferencia muy bajo, pero no se publican medidas de latencia ni throughput.

## Comparativa con modelos similares

No dispone de benchmarks de modelos comparables en la informacion proporcionada, pero se puede hacer una comparativa basica de los dos modelos referenciados por el autor:

| Modelo | Parametros | Contexto/entrada | Rendimiento en pets (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet18_scratch-seed_13-pets` | 11,2 M | 128 px | 0,6318 accuracy; 0,6311 macro F1 | Apache-2.0 | Hugging Face |
| `microsoft/resnet-18` (referencia de arquitectura) | ~11,7 M | variable | no disponible | Apache-2.0 | Hugging Face |
| Otras semillas de la serie (`seed_0`-`seed_19`) | 11,2 M | 128 px | no disponible en esta informacion | Apache-2.0 | Hugging Face (en el mismo perfil) |

No se han incluido otros modelos de clasificacion de imagenes (por ejemplo, ViT o EfficientNet) porque no hay datos de comparativa en la informacion disponible.

## Limitaciones y advertencias

- Precision moderada: 0,6318 de accuracy y 0,6311 de macro F1 en el test de 37 clases; no apta para tareas donde se exija alta exactitud.
- Entrenado desde cero (sin preentrenamiento): su rendimiento es inferior al de modelos preentrenados en ImageNet y reajustados, y no se ha sometido a seleccion de modelo por validacion (se publica la ultima epoca).
- Sesgos: al entrenarse solo con `timm/oxford-iiit-pet`, hereda los sesgos y desequilibrios del dataset, y no se documentan analisis de subgrupos ni de razas poco representadas.
- Riesgo de alucinacion en sentido de clasificacion: como cualquier clasificador de 37 clases, asigna siempre una de las clases del dataset aunque la imagen no pertenezca a ninguna; no detecta "ninguna de las anteriores".
- Limitaciones de entrada: 128 px en entrenamiento y redimensionado a 146 px con recorte central en evaluacion; imagenes con otro formato o resolucion pueden degradar el rendimiento.
- Idioma: no aplica (modelo de vision); no hay capacidades de texto ni multilingues.
- Licencia: Apache-2.0, sin restricciones declaradas para uso comercial; aun asi, no hay garantia de idoneidad para produccion.
- Reproducibilidad limitada: la igualdad bit a bit solo se garantiza en la misma GPU y stack de software (RTX 5070 Ti, CUDA 13.2, versiones exactas documentadas).
- Uso previsto: principalmente investigacion sobre multiplicidad predictiva; no esta pensado como modelo de clasificacion generalista.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_13-pets
- Arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Codigo de entrenamiento y configuracion: carpeta `training/` dentro del repo (https://huggingface.co/finetunes/resnet18_scratch-seed_13-pets/tree/main/training)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
