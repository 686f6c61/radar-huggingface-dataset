# finetunes/dinov2_s-seed_12-pets

## Resumen

`dinov2_s-seed_12-pets` es un modelo de clasificacion de imagenes basado en el backbone ViT `facebook/dinov2-small` (22,1 millones de parametros) y afinado completamente sobre el conjunto de datos Oxford-IIIT Pet (37 razas de mascotas). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) con arquitectura, datos e hiperparametros identicos que solo difieren en la semilla de entrenamiento, un diseno orientado a estudiar la multiplicidad predictiva (predictive multiplicity) en modelos de vision.

El modelo resuelve la tarea de clasificacion de imagenes en 37 clases de mascotas con una precision del 93,43 % y un F1 macro del 93,35 % en el split de test de `timm/oxford-iiit-pet`. Su relevancia no reside en el rendimiento bruto, sino en la reproducibilidad: libera `eval_logits.npy` y `eval_embeddings.npy` de todos los ejemplos de test para permitir analisis comparativos entre semillas.

El repositorio ocupa 0,1 GB, usa pesos en formato safetensors, se distribuye bajo licencia Apache 2.0 y se integra directamente con la libreria `transformers` mediante el pipeline `image-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2) con cabeza de clasificacion lineal |
| Parametros totales | 22.085.029 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen de 224x224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un `facebook/dinov2-small` afinado completamente (full fine-tune) con una nueva cabeza de clasificacion lineal para 37 clases. La revision base registrada es `ed25f3a31f01632728cabb09d1542f84ab7b0056` y el conjunto de datos `timm/oxford-iiit-pet` en la revision `089695c834a7deb60505b7cc506672db1c31a6aa`, entrenado sobre el split `train` y evaluado sobre `test`.

El preprocesado usa imagenes de 224 px: en entrenamiento, `RandomResizedCrop` con rango de escala [0,5, 1,0] y volteo horizontal; en evaluacion, redimensionado a 256 y recorte central. El entrenamiento consistio en 10 epocas con lote de 32, optimizador AdamW con learning rate 2e-05 y weight decay 0,05 (excluido en sesgos y normas), calentamiento del 10 % seguido de decaimiento coseno, gradiente clipping de 1,0 y autocast en bf16. No hubo seleccion de modelo: se publica el resultado de la ultima epoca. El tiempo total de entrenamiento fue de 1,2 minutos sobre una NVIDIA GeForce RTX 5070 Ti. La semilla de afinado (inicializacion de la cabeza, aumento de datos, dropout y orden de los datos) fue 12.

## Capacidades

- Clasificacion de imagenes en 37 razas de mascotas del conjunto Oxford-IIIT Pet.
- Extraccion de caracteristicas visuales: el backbone DINOv2-small genera embeddings reutilizables para otras tareas de vision.
- Inferencia via `transformers` con el pipeline `image-classification` en una unica llamada.
- Compatible con endpoints de Hugging Face (`endpoints_compatible` en las etiquetas).
- Capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, modo thinking, vision generativa, audio o multilingue: no disponibles en este modelo (solo clasificacion de imagenes).

## Casos de uso

- Analisis de multiplicidad predictiva: junto a las otras 19 ejecuciones con semillas distintas, permite comparar que ejemplos de test cambian de prediccion segun la semilla. Adecuado porque comparten datos, hiperparametros y backbone.
- Clasificacion de razas de mascotas en aplicaciones de consumo: una app movil o web puede etiquetar fotografias de perros y gatos en 37 razas con el pipeline de `transformers`, con una tasa de acierto superior al 93 % en test.
- Prototipado rapido de modelos de vision: al tener solo 22 millones de parametros y ocupar 0,1 GB, sirve para validar pipelines de entrenamiento y inferencia en minutos.
- Extraccion de embeddings para recuperacion visual: las caracteristicas del backbone DINOv2-small, accesibles a traves de `eval_embeddings.npy` y del propio modelo, permiten construir indices vectoriales para busqueda por similitud entre imagenes de mascotas.
- Investigacion de calibracion y estabilidad: los logits liberados (`eval_logits.npy`) permiten analizar la confianza y la dispersion entre semillas sin reentrenar.
- Deteccion de casos ambiguos en datasets de clasificacion fina: al disponer de la matriz de predicciones en test, se pueden identificar imagenes donde el modelo difiere entre semillas y etiquetarlas para revision humana.
- Docencia y analisis de reproducibilidad: el repositorio incluye `training/` con el codigo completo, configuracion y `uv.lock`, util para ensenar como se controla un experimento de extremo a extremo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (model-index), evaluados sobre el split `test` de `timm/oxford-iiit-pet` (37 clases):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9343 |
| Macro F1 | 0,9335 |

No se han publicado en la informacion disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) ni comparativas con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: con 22,1 millones de parametros y pesos en safetensors de unos 88 MB, la inferencia en FP16/BF16 cabe en menos de 0,5 GB de VRAM (estimacion adicional; no declarada por el autor).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM, desde una RTX 3050 o una T4 hasta A100/H100 sin limitacion practica. El autor entreno sobre una RTX 5070 Ti en 1,2 minutos.
- Cabe en cualquier GPU de consumo actual; tambien puede ejecutarse en CPU con un rendimiento suficiente para cargas no criticas.
- Opciones de despliegue: `transformers` (pipeline `image-classification`), endpoints de Hugging Face (`endpoints_compatible`), ONNX/ORT si se convierte, y `torch.compile` con PyTorch 2.x. Soporte nativo de vLLM, llama.cpp o TGI: no disponible (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| dinov2_s-seed_12-pets | 22,1 M | Clasificacion de imagenes, 37 razas de mascotas | Apache 2.0 | Hugging Face |
| facebook/dinov2-small | 21,6 M aprox. | Backbone ViT sin cabeza de clasificacion | Apache 2.0 | Hugging Face |
| ViT-Base (google/vit-base-patch16-224) | 86 M | Clasificacion de imagenes en 1000 clases (ImageNet) | Apache 2.0 | Hugging Face |
| Otros seed runs de la serie (semillas 0-19) | 22,1 M | Clasificacion de imagenes, 37 razas de mascotas | Apache 2.0 | Hugging Face (repositorio del autor) |

La comparativa con `facebook/dinov2-small` es directa: es el backbone base del que parte este modelo, pero sin cabeza de clasificacion por defecto. Los otros seed runs (semillas 0 a 19) comparten arquitectura y datos y se diferencian solo por la semilla, por lo que sirven como referencia de variabilidad entre ejecuciones. No se dispone de datos de rendimiento comparativo en la informacion proporcionada para cuantificar las diferencias.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo hereda los sesgos del backbone DINOv2 y del dataset Oxford-IIIT Pet (predominan perros y gatos en poses y condiciones de imagen acotadas).
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; el riesgo es de clasificacion erronea en imagenes fuera de dominio o con razas poco representadas.
- Limitaciones de contexto o idioma: el modelo trabaja con imagenes, no con texto; no soporta entrada en lenguaje natural ni prompts descriptivos.
- Restriccion de licencia: Apache 2.0 permite uso comercial y modificacion, pero requiere conservar los avisos de licencia y atribucion.
- Caveat de reproducibilidad: la activacion GELU cambia entre versiones de `transformers` (version 5 carga un kernel del Hub `kernels-community/activation`), lo que introduce diferencias de hasta ~1e-6 en el gradiente en float32. La igualdad bit a bit solo es esperable con la misma GPU y stack de software; con `USE_HUB_KERNELS=0` los resultados variaran ligeramente.
- Publicado tras la ultima epoca sin seleccion de modelo: el rendimiento puede no ser optimo frente a una busqueda de hiperparametros, aunque garantiza la reproducibilidad declarada.
- Numero de descargas y likes: 0 en el momento de la consulta; el modelo esta pensado para investigacion de multiplicidad predictiva mas que para produccion directa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_12-pets
- Modelo base `facebook/dinov2-small`: https://huggingface.co/facebook/dinov2-small
- Conjunto de datos `timm/oxford-iiit-pet`: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento incluido en el repo: carpeta `training/` dentro de https://huggingface.co/finetunes/dinov2_s-seed_12-pets/tree/main/training
