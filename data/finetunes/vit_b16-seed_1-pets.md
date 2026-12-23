# finetunes/vit_b16-seed_1-pets

## Resumen

`vit_b16-seed_1-pets` es un modelo de clasificacion de imagenes basado en Vision Transformer (ViT-B/16) afinado por el usuario `finetunes` sobre el conjunto de datos Oxford-IIIT Pet, que contiene 37 clases de razas de perros y gatos. El backbone de partida es `google/vit-base-patch16-224-in21k`, preentrenado en ImageNet-21k, y sobre el se ha realizado un ajuste fino completo con una nueva cabeza de clasificacion de 37 clases.

El modelo forma parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparametros, diferenciandose unicamente en la semilla de ajuste fino. El objetivo declarado es el estudio de multiplicidad predictiva: comparar como distintas inicializaciones producen predicciones divergentes en los mismos ejemplos. Esta orientacion lo hace especialmente interesante para investigacion en robustez y calibracion, mas que como modelo de produccion.

Con 85,8 millones de parametros y un tamano de repositorio de 0,3 GB, el modelo es ligero y puede ejecutarse en GPU de consumo. Su licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), patch size 16, resolucion 224x224 |
| Parametros totales | 85.827.109 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de imagen 224x224 px) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | No aplica (clasificacion de imagenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ViT-B/16 estandar: un transformer de vision con 12 capas, dimension oculta de 768 y 12 cabezas de atencion, que divide la imagen de entrada en parches de 16x16 pixeles (196 tokens mas el token de clase). El backbone `google/vit-base-patch16-224-in21k` fue preentrenado en ImageNet-21k y aqui se ajusta de forma completa, reemplazando la cabeza de clasificacion por una nueva de 37 clases correspondientes a las razas de Oxford-IIIT Pet.

El ajuste fino se realizo sobre la particion `train` de `timm/oxford-iiit-pet` con evaluacion en `test`. La configuracion de entrenamiento incluye: 10 epocas, batch de 32, optimizador AdamW con learning rate 3e-05, weight decay 0.05 (sin aplicar a sesgos ni capas de normalizacion), 10% de warmup seguido de decaimiento coseno, recorte de gradiente 1.0 y autocast en bf16. El preprocesamiento usa RandomResizedCrop con escala [0.5, 1.0] y flip horizontal en entrenamiento; en evaluacion, redimensionado a 256 y recorte central. No se aplico seleccion de modelo: se publica el modelo tras la ultima epoca. El tiempo de entrenamiento fue de 2,0 minutos en una NVIDIA GeForce RTX 5070 Ti.

La reproducibilidad es un aspecto central de esta ficha: el autor documenta la semilla de ajuste fino (1), el commit del repositorio, las versiones exactas de las librerias (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, entre otras) y advierte sobre el kernel GELU de `kernels-community/activation` que transformers 5 carga por defecto. La igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de perros y gatos (Oxford-IIIT Pet).
- Extraccion de caracteristicas visuales mediante el backbone ViT-B/16, reutilizable para otras tareas de vision.
- Inferencia directa con `transformers` mediante el pipeline `image-classification`.
- Compatible con los endpoints de Hugging Face (`endpoints_compatible`).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo de pensamiento ni capacidades de audio.

## Casos de uso

- Clasificacion de razas de mascotas en aplicaciones veterinarias o de adopcion: el modelo identifica la raza de un perro o gato a partir de una fotografia con una precision del 93,13% en el conjunto de test, suficiente para orientar fichas de animales en refugios o clinicas.
- Estudio de multiplicidad predictiva en investigacion: al ser una de cinco ejecuciones con semillas distintas, permite analizar como la inicializacion afecta a las predicciones y medir la incertidumbre del modelo comparando los logits almacenados en `eval_logits.npy`.
- Prototipado rapido de pipelines de vision: con 85,8 millones de parametros y 0,3 GB de pesos, se puede desplegar en una GPU de consumo para validar ideas de clasificacion antes de escalar a modelos mayores.
- Filtrado y organizacion de catalogos fotograficos: el modelo puede etiquetar automaticamente imagenes de mascotas en bases de datos o colecciones personales, facilitando la busqueda y el agrupamiento por raza.
- Educacion y demostraciones de fine-tuning: el codigo de entrenamiento, la configuracion y el `uv.lock` estan incluidos en el repositorio, lo que lo convierte en un ejemplo reproducible para ensenar ajuste fino de ViT con resultados verificables.
- Base para ajuste fino adicional: al estar bajo licencia Apache 2.0 y en formato safetensors compatible con `transformers`, puede servir como punto de partida para clasificacion de otras categorias de animales o tareas visuales relacionadas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica (split test) | Valor |
|---|---|
| Accuracy | 0,9313 |
| Macro F1 | 0,9303 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en fp32 (85,8 millones de parametros a 4 bytes) mas el overhead de activaciones; en bf16 o fp16, alrededor de 0,18 GB. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti, pero la inferencia funciona en GTX 1060, RTX 2060, RTX 3060, RTX 4090, A100 o H100 sin problemas.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas, incluidas las integradas con suficiente memoria compartida.
- Opciones de despliegue: pipeline de `transformers`, Hugging Face Inference Endpoints (el modelo esta marcado como `endpoints_compatible`), y exportacion a ONNX o TorchScript para servidores de inferencia. No se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el entrenamiento completo de 10 epocas tardo 2,0 minutos en una RTX 5070 Ti, lo que sugiere una inferencia del orden de milisegundos por imagen en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_1-pets` | 85,8 M | Imagen 224x224 | Accuracy 0,9313; macro F1 0,9303 | Apache 2.0 | Hugging Face |
| `google/vit-base-patch16-224-in21k` | 86,6 M | Imagen 224x224 | No disponible (preentrenado en ImageNet-21k, sin cabeza de pets) | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie (`seed_0` a `seed_4`) | 85,8 M | Imagen 224x224 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el conjunto Oxford-IIIT Pet contiene 37 clases con distribucion desigual; el modelo puede tener peor rendimiento en razas poco representadas. No se documenta analisis de sesgos por raza, iluminacion o fondo.
- Riesgo de alucinacion: al ser un clasificador, no genera texto, pero puede asignar una clase con alta confianza a imagenes que no corresponden a ninguna de las 37 razas (por ejemplo, otros animales o imagenes sin mascotas).
- Limitaciones de contexto o idioma: no aplica idioma; la entrada esta restringida a imagenes de 224x224 px y a las 37 clases del dataset. Imagenes de mayor resolucion se redimensionan, lo que puede perder detalle.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales documentadas.
- Caveats para produccion: el modelo no aplico seleccion por validacion (se publica el estado tras la ultima epoca), por lo que no hay garantia de que sea el mejor checkpoint. La reproducibilidad bit a bit depende del kernel GELU de `kernels-community/activation` y del stack exacto de software; en produccion con otras versiones los resultados pueden variar ligeramente. Los resultados de benchmarks no estan verificados por un tercero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_1-pets
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU utilizado: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento: directorio `training/` dentro del repositorio del modelo
