# finetunes/dinov2_s-seed_10-pets

## Resumen

`finetunes/dinov2_s-seed_10-pets` es un ajuste fino completo del Vision Transformer auto-supervisado `facebook/dinov2-small` (22,09 millones de parametros) para clasificacion de imagenes de mascotas en 37 clases del conjunto `timm/oxford-iiit-pet`. Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparametros, variando unicamente la semilla de ajuste.

El objetivo no es tanto la precision maxima como el estudio de la multiplicidad predictiva: al publicar los logits (`eval_logits.npy`) y las embeddings de la ultima capa (`eval_embeddings.npy`, float16) para cada ejemplo de test, permite analizar cuanto varian las predicciones entre ejecuciones teoricamente identicas. Sobre el split de test declara una exactitud de 0,9313 y un macro F1 de 0,9302.

Es relevante ahora porque los ajustes finos reproducibles con trazabilidad completa (commit del repositorio, versiones exactas de paquetes, kernel GELU de Hub) son poco frecuentes en el Hub, y porque ilustra el coste computacional real de estos experimentos: 10 epocas, lote 32 y 1,2 minutos de entrenamiento en una RTX 5070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) DINOv2-small, ajuste fino completo con nueva cabeza de clasificacion lineal |
| Parametros totales | 22.085.029 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen de 224x224 px; no es un modelo de contexto textual) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el repo ocupa 0,1 GB) |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small`, un Vision Transformer con preentrenamiento auto-supervisado mediante el metodo DINOv2, adaptado a clasificacion de imagenes con una cabeza lineal nueva sobre la representacion global. La entrada es de 224 px. En entrenamiento se aplica `RandomResizedCrop` con escala [0,5, 1,0] y volteo horizontal; en evaluacion, redimensionado a 256 px y recorte central.

El ajuste fino es completo (todos los parametros) sobre `timm/oxford-iiit-pet` (37 clases), commit de dataset `089695c834a7deb60505b7cc506672db1c31a6aa`, usando `train` para entrenar y `test` para evaluar. Hiperparametros: 10 epocas, lote de 32, AdamW con lr 2e-5 y weight decay 0,05 (no aplicado a sesgos ni normalizaciones), 10 % de calentamiento seguido de decaimiento coseno, recorte de gradiente 1,0 y autocast en bf16. No se hace seleccion de modelo: se publica el estado tras la ultima epoca. Tiempo de entrenamiento: 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

Las semillas del ajuste (inicializacion de la cabeza, aumentaciones, dropout y orden de datos) son la unica diferencia frente a las otras 19 ejecuciones de la serie; en esta ejecucion la semilla es 10. El autor advierte de un matiz tecnico importante: `transformers` 5 sustituye la activacion GELU por un kernel del Hub (`kernels-community/activation`, revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), bit a bit equivalente a `torch.nn.functional.gelu` en paso hacia delante pero con diferencias de gradiente de hasta 1e-6 en float32. La reproduccion exacta exige el mismo kernel; con `USE_HUB_KERNELS=0` los resultados cambian ligeramente.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de mascotas (conjunto Oxford-IIIT Pet).
- Clasificacion de una sola etiqueta por imagen, con salida de logits y embeddings de la ultima capa lineal.
- Analisis de multiplicidad predictiva: al comparar los logits y embeddings de las 20 semillas se puede cuantificar la variabilidad de las predicciones.
- Aprendizaje por transferencia: reutilizable como extractor de caracteristicas visuales si se descarta la cabeza de clasificacion.
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes, razonamiento multi-paso ni procesamiento de audio.
- Sin capacidades multilingues: no procesa texto.
- Inferencia mediante el pipeline `image-classification` de `transformers`, compatible con endpoints del Hub (etiqueta `endpoints_compatible`).

## Casos de uso

- Clasificacion automatica de fotos de mascotas en aplicaciones de gestion de refugios o de archivado fotografico: el modelo asigna una de las 37 razas con exactitud declarada del 93,13 % sobre el split de test.
- Investigacion sobre reproducibilidad y multiplicidad predictiva: comparar las predicciones de esta semilla (10) con las otras 19 del mismo backbone para medir cuantas etiquetas cambian entre ejecuciones equivalentes, usando `eval_logits.npy` y `eval_embeddings.npy` ya publicados.
- Evaluacion de tecnicas de incertidumbre y calibracion en clasificadores de imagen: los logits por ejemplo de test permiten construir curvas de calibracion, entropia predictiva o conjuntos de predicciones sin reentrenar.
- Punto de partida para un ajuste fino especifico de dominio con conjuntos pequenos: al ser un fine-tune completo con pesos abiertos y licencia Apache 2.0, se puede adaptar a nuevas clases en minutos (el entrenamiento declarado dura 1,2 min en una RTX 5070 Ti).
- Extraccion de caracteristicas visuales: las embeddings de la penultima capa (publicadas en float16) sirven para busqueda por similitud o agrupamiento de imagenes de mascotas dentro de un catalogo.
- Docencia y formacion tecnica en ajuste fino reproducible: el repositorio incluye codigo de entrenamiento, configuracion y `uv.lock` con versiones fijadas, lo que permite mostrar un flujo completo de trazabilidad (commits de modelo y dataset, semilla, hardware).
- Evaluacion de pipelines de inferencia alternativos (pipeline de `transformers`, endpoints del Hub, exportaciones a otros formatos) usando este modelo como referencia pequena de 22 millones de parametros.

## Benchmarks y rendimiento

| Tarea | Dataset | Split | Metrica | Valor | Verificado |
|---|---|---|---|---|---|
| Clasificacion de imagenes | timm/oxford-iiit-pet | test | Accuracy | 0,9313 | No |
| Clasificacion de imagenes | timm/oxford-iiit-pet | test | Macro F1 | 0,9302 | No |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares no aplican a un modelo de clasificacion de imagenes) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 0,1 GB para los pesos (22,09 millones de parametros en float32) mas la memoria de activaciones para una entrada de 224x224 px; el repo ocupa 0,1 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. Para lotes grandes o entrenamiento, el autor uso una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU consumer: si, en cualquier modelo con al menos ~0,2 GB de VRAM; cabe incluso en CPUs modernas.
- Opciones de despliegue: pipeline de `transformers`, `Transformers.js`/endpoints del Hub (etiqueta `endpoints_compatible`); vLLM, llama.cpp, Ollama y TGI no aplican a un modelo de vision sin decodificacion autoregresiva.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia indirecta, el entrenamiento completo (10 epocas, lote 32) tardo 1,2 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Accuracy en Oxford-IIIT Pet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/dinov2_s-seed_10-pets | 22,09 M | imagenes de 224 px | 0,9313 (declarada, no verificada) | Apache 2.0 | Hub, repositorio publico |
| facebook/dinov2-small | 22,09 M | imagenes de 224 px | No disponible | Apache 2.0 | Hub |
| Otras 19 ejecuciones finetunes/dinov2_s-seed_N-pets | 22,09 M | imagenes de 224 px | No disponible en esta ficha | Apache 2.0 | Hub |

No se dispone de datos comparativos de otros ajustes finos sobre el mismo conjunto en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el conjunto Oxford-IIIT Pet contiene razas de perro y gato con una composicion concreta, por lo que el modelo no es isotropo en otras distribuciones ni en otras especies.
- Riesgo de alucinacion: tratandose de un clasificador de etiqueta cerrada sobre 37 clases, siempre asigna una de las 37 razas aunque la imagen no sea una mascota; no hay clase de rechazo.
- Limitaciones de contexto o idioma: entrada fija de imagen de 224 px; sin capacidades de texto ni multilingues.
- Restricciones de licencia: Apache 2.0, uso comercial permitido; deben conservarse los avisos de licencia.
- Caveats para produccion: las metricas estan declaradas por el autor y marcadas como no verificadas; no hay seleccion de modelo por validacion (se publica el estado tras la ultima epoca), lo que puede no ser el punto optimo del interior del procedimiento; en la serie de 20 semillas se espera variabilidad entre ejecuciones, asi que conviene validar el comportamiento esperado en lugar de asumir el de una sola semilla; la reproduccion bit a bit depende del mismo GPU, del stack de software y del kernel GELU del Hub; los logits y embeddings publicados corresponden al split `test` en el orden del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_10-pets
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU usado: https://huggingface.co/kernels-community/activation
- Paper de DINOv2 (referencia del backbone): https://arxiv.org/abs/2304.07193
- Repositorio de DINOv2 (referencia del backbone): https://github.com/facebookresearch/dinov2
- Documentacion de `transformers` para DINOv2: https://huggingface.co/docs/transformers/model_doc/dinov2
