# finetunes/resnet50-seed_5-pets

## Resumen
`resnet50-seed_5-pets` es un modelo de clasificacion de imagenes basado en `microsoft/resnet-50` (ResNet-50, 23,6 millones de parametros) afinado por el usuario `finetunes` sobre el conjunto de datos `timm/oxford-iiit-pet`, formado por 37 razas de mascotas (perros y gatos). El entrenamiento consiste en un fine-tune completo del backbone mas una cabeza de clasificacion nueva, con imagenes de 224 px, durante 10 epocas y 1,2 minutos en una RTX 5070 Ti.

Su interes no es competitivo sino metodologico: forma parte de una familia de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos y hiperparametros y solo difieren en la semilla de fine-tune. El objetivo declarado es estudiar la multiplicidad predictiva, es decir, cuanto varian las predicciones entre modelos con el mismo rendimiento agregado. Ademas del checkpoint, el repositorio publica los logits de test y las caracteristicas de la ultima capa, lo que permite reproducir tanto la metrica como los desacuerdos entre variantes.

En la particion de test obtiene una precision del 92,31 % y un macro F1 de 92,24 %, valores declarados por el autor y sin verificar externamente. La licencia Apache 2.0 y el formato safetensors lo hacen directamente desplegable con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN residual de 50 capas) |
| Parametros totales | 23.636.965 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes; entrada de 224x224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision; sin etiquetas de idioma) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano de repo 0,1 GB) |

## Arquitectura y entrenamiento
Backbone ResNet-50 de `microsoft/resnet-50` (commit `34c2154c194f829b11125337b98c8f5f9965ff19`) reentrenado por completo con una cabeza de clasificacion nueva de 37 clases. El preprocesado usa imagenes de 224 px: en entrenamiento, RandomResizedCrop con escala [0,5, 1,0] mas volteo horizontal; en evaluacion, redimensionado a 256 y recorte central.

Hiperparametros: 10 epocas, batch 32, AdamW con learning rate 0,0003, weight decay 0,05 sin aplicar a sesgos ni capas de normalizacion, warmup del 10 % seguido de decaimiento coseno, gradient clipping 1,0 y autocast bf16. No hay seleccion de modelo: se publica el estado tras la ultima epoca. El fine-tune se hizo sobre `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`), entrenando con `train` y evaluando con `test`. No se menciona RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo discriminativo.

La componente diferencial es la reproducibilidad: semilla de fine-tune 5, algoritmos deterministas activados, commit del repo de entrenamiento `a7a435d982a734732e9a7c268fb509f26012785d`, hardware NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, y versiones fijadas de `accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `torch` 2.16.0 y `transformers` 5.27.1. El autor advierte de que la igualdad bit a bit solo cabe esperar con la misma GPU y el mismo stack de software. El repositorio incluye `eval_logits.npy` (logits de todos los ejemplos de test en orden de dataset) y `eval_embeddings.npy` (entrada de la capa lineal final, float16), lo que facilita analisis de calibracion y comparacion entre semillas sin reejecutar la inferencia.

## Capacidades
- Clasificacion de imagenes en 37 categorias de mascotas procedentes de `timm/oxford-iiit-pet`.
- Extraccion de caracteristicas: las representaciones de la penultima capa estan disponibles en `eval_embeddings.npy`, y el backbone puede usarse como extractor para otras tareas.
- Analisis de multiplicity: los logits de test publicados permiten medir desacuerdos, margenes de confianza y calibracion frente a las otras 19 semillas.
- Integracion directa en el pipeline `image-classification` de `transformers` y compatibilidad con inferencia por endpoints del Hub.
- No dispone de generacion de texto, tool calling, soporte de agentes, capacidades multilingues, vision multimodal, audio, modo de razonamiento ni etiquetas think.

## Casos de uso
- Clasificacion de razas de perro y gato en aplicaciones de adopcion: el modelo predice la raza con un 92,3 % de accuracy en test, suficiente para preetiquetar fichas de refugios antes de la revision humana.
- Estudio de multiplicidad predictiva: comparando los logits de `eval_logits.npy` de este checkpoint con los de las demas semillas se cuantifica cuanto puede cambiar una prediccion sin que la metrica agregada caiga.
- Analisis de calibracion y umbrales de abstenccion: al tener logits completos en test se pueden ajustar temperaturas o umbrales de confianza para derivar a revision manual los casos inciertos.
- Etiquetado asistido en un flujo de curacion de datasets: el modelo sirve como primer filtro en imagenes de mascotas y las predicciones fuera del umbral se envian a anotacion manual.
- Aprendizaje por transferencia en dominios cercanos: partiendo de este checkpoint o del backbone base se pueden readaptar las capas finales a taxonomias mas especificas (especies, patologias cutaneas frecuentes) con pocas epocas.
- Benchmark de referencia y docencia: el protocolo completo (config, `uv.lock`, commits y versiones) reproduce un experimento de transferencia en minutos sobre una GPU de consumo, util para cursos de vision por computadora.
- Filtrado automatizado en galerias o marketplaces: detectar si una imagen corresponde a un animal de compania y su raza aproximada para moderar contenido o enrutar consultas.

## Benchmarks y rendimiento

| Tarea | Dataset | Split | Metrica | Valor | Verificado |
|---|---|---|---|---|---|
| Image Classification | timm/oxford-iiit-pet | test | Accuracy | 0,9231 | No |
| Image Classification | timm/oxford-iiit-pet | test | Macro F1 | 0,9224 | No |

Los valores proceden del `model-index` declarado por el autor y figuran como no verificados. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni metricas del resto de semillas de la familia.

## Requisitos de hardware
- VRAM estimada: en FP32, unos 0,09 GB para los 23,6 millones de parametros, mas activaciones; en la practica cabe holgadamente en cualquier GPU de consumo con 2 GB o mas, y tambien en CPU para inferencia por lotes pequenos.
- GPU recomendadas: cualquiera desde una GTX 1660 hacia arriba; para lotes grandes, T4, L4, A100 u H100. El entrenamiento original se completo en 1,2 minutos sobre una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.
- Compatibilidad con GPU de consumo: si, en todas las actuales, incluidas RTX 4090 y RTX 5070 Ti; el repo ocupa 0,1 GB.
- Opciones de despliegue: pipeline `image-classification` de `transformers`, `torchserve` o endpoints del Hub (marcado como `endpoints_compatible`); la exportacion a ONNX o TensorRT no esta documentada en la informacion disponible.
- Latencia y throughput: no disponibles de forma explicita; como referencia indirecta, 10 epocas de fine-tune completo sobre el dataset consumieron 1,2 minutos en la RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Entrada | Licencia | Accuracy en pets |
|---|---|---|---|---|---|
| resnet50-seed_5-pets | 23,6 M | Clasificacion 37 razas | 224 px | apache-2.0 | 0,9231 |
| microsoft/resnet-50 | 23,6 M | Clasificacion ImageNet-1k (1000 clases) | 224 px | apache-2.0 | no disponible |
| Otras semillas de la familia (seeds 0-19) | 23,6 M | Clasificacion 37 razas | 224 px | apache-2.0 | no disponibles en la informacion proporcionada |

Frente al backbone base, este checkpoint cambia la cabeza de 1000 clases de ImageNet por 37 clases de mascotas y esta especializado en el dominio; `microsoft/resnet-50` es la alternativa natural si se necesita una taxonomia general. Dentro de `timm`, existen modelos derivados de `oxford-iiit-pet` (por ejemplo variantes ViT o ConvNeXt afinadas en el mismo dataset), pero no hay datos comparativos en la informacion disponible. Tampoco se conocen resultados de benchmarks comparables de terceros sobre este conjunto de semillas.

## Limitaciones y advertencias
- Sesgos conocidos: el dataset `oxford-iiit-pet` proviene de fotografias de mascotas domesticas; el modelo puede degradarse ante condiciones de iluminacion, oclusion, razas raras o imagenes no fotograficas.
- Riesgo de alucinacion: no aplica generacion de texto, pero el modelo siempre asigna una de las 37 clases, incluso a imagenes que no contienen mascotas, y no incorpora mecanismo de rechazo por defecto.
- Limitaciones de contexto: entrada limitada a 224 px en el backbone original; imagenes de muy alta resolucion con detalles finos de pelaje pueden perder informacion.
- Licencia: apache-2.0, con uso comercial permitido; conviene revisar los terminos del dataset `timm/oxford-iiit-pet` para reutilizacion de datos y del backbone `microsoft/resnet-50`.
- Caveat de produccion: los resultados estan declarados pero no verificados; no hay seleccion de modelo por validacion (se publica el estado tras la ultima epoca), de modo que el checkpoint no esta optimizado para maxima precision.
- Reproducibilidad: la igualdad bit a bit solo se garantiza con la misma GPU y las mismas versiones de librerias; cambios en CUDA, cuDNN o `torch` pueden alterar los logits.
- Cero descargas y cero likes en el momento de la consulta: el modelo no tiene validacion de la comunidad ni historial de uso en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_5-pets
- Backbone base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Codigo de entrenamiento: directorio `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/resnet50-seed_5-pets/tree/main/training)
- Logits de evaluacion: `eval_logits.npy` (https://huggingface.co/finetunes/resnet50-seed_5-pets/blob/main/eval_logits.npy)
- Embeddings de evaluacion: `eval_embeddings.npy` (https://huggingface.co/finetunes/resnet50-seed_5-pets/blob/main/eval_embeddings.npy)
- Paper, blog o demo adicionales: no disponibles
