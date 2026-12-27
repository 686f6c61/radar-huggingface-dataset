# finetunes/vit_b16-seed_17-cifar10

## Resumen

`vit_b16-seed_17-cifar10` es un modelo de clasificacion de imagenes basado en la arquitectura Vision Transformer (ViT-B/16), desarrollado por el autor `finetunes` mediante un ajuste fino completo de `google/vit-base-patch16-224-in21k` sobre el conjunto de datos CIFAR-10 (10 clases). El resultado es un clasificador de 85.806.346 parametros entrenado en apenas 6 minutos sobre una NVIDIA GeForce RTX 5070 Ti, con una precision declarada del 98,74 % en el split de test.

Mas que un modelo de produccion, esta publicacion forma parte de una serie controlada de 20 ejecuciones (semillas 0 a 19) que comparten columna vertebral, datos e hiperparametros y difieren unicamente en la semilla de ajuste fino. El objetivo es el estudio de la multiplicidad predictiva: comparar hasta que punto pequenos cambios en el azar del entrenamiento producen predicciones distintas. El repositorio incluye ademas los logits (`eval_logits.npy`) y las embeddings de entrada a la capa lineal final (`eval_embeddings.npy`) para cada ejemplo de test, lo que facilita analisis reproducibles.

Su relevancia es metodologica y practica: sirve como pieza de referencia para investigacion sobre reproducibilidad, calibracion y ensemble de clasificadores ViT, y como clasificador CIFAR-10 ligero y de codigo abierto bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16) con parches de 16x16 y entrada de 224 px |
| Parametros totales | 85.806.346 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada de imagen fija a 224x224 px |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la tarea es vision, no texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ViT-B/16 estandar: la imagen se divide en parches de 16x16, se proyecta a una secuencia de tokens y se procesa con un encoder Transformer de 12 capas y 768 dimensiones de ocultas (unos 86 M de parametros en total, cabeza de clasificacion incluida). Se ha realizado un fine-tuning completo del backbone preentrenado en ImageNet-21k (`google/vit-base-patch16-224-in21k`), reemplazando la cabeza original por una nueva cabeza lineal de 10 clases.

Datos y procedimiento: dataset `uoft-cs/cifar10`, entrenamiento sobre split `train` y evaluacion sobre `test`. Preprocesado a 224 px con RandomResizedCrop (escala 0,5 a 1,0) y volteo horizontal durante el entrenamiento; en evaluacion, redimensionado a 256 px y recorte central. Entrenamiento de 3 epocas con lote 64, optimizador AdamW con lr 3e-05, weight decay 0,05 (no aplicado a sesgos ni normalizaciones), warmup del 10 % seguido de decaimiento coseno, gradient clipping 1,0 y autocast bf16. No hubo seleccion de modelo por validacion: se publico el modelo tras la ultima epoca. Tiempo total de entrenamiento declarado: 6,0 minutos en NVIDIA GeForce RTX 5070 Ti.

La variacion respecto a las otras 19 semillas controla la semilla del ajuste fino (inicializacion de la cabeza, aumento de datos, dropout y orden de los datos). El autor documenta una dependencia de una kernel GELU del Hub (`kernels-community/activation`, revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`) cuya pasada adelante coincide bit a bit con `torch.nn.functional.gelu`, pero cuyo gradiente en float32 difiere hasta 1e-6, por lo que la reproduccion bit a bit exige la misma kernel y el mismo stack de software y GPU.

## Capacidades

- Clasificacion de imagenes en un conjunto cerrado de 10 clases (CIFAR-10: avion, coche, pajaro, gato, ciervo, perro, rana, caballo, barco, camion).
- Inferencia directa mediante la tarea `image-classification` de transformers (pipeline estandar).
- Salida de logits por imagen, suministrados aparte en `eval_logits.npy`, y embeddings de la penultima capa en `eval_embeddings.npy` (float16).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues ni vision generativa.
- No dispone de modo thinking ni de capacidades de audio.
- Reproducibilidad documentada de forma detallada (semilla 17, commit del repo, versiones de librerias, hardware).

## Casos de uso

- Estudio de multiplicidad predictiva y varianza entre semillas: sirve para comparar los logits y embeddings de este modelo con los de las otras 19 ejecuciones y medir en que ejemplos discrepan las predicciones, lo que es util para cuantificar la incertidumbre epistemica y disenar ensembles.
- Analisis de calibracion y confianza en clasificadores ViT: al disponer de logits completos del split de test, se pueden calcular estadisticas de confianza, matrices de confusion y curvas de calibracion sin volver a ejecutar inferencia.
- Clasificacion rapida de miniatura de 32x32 a 224 px en demos academicas: el pipeline de transformers permite cargar el modelo con una sola linea y clasificar imagenes de juguete, util en notebooks docentes.
- Referencia base para comparar tecnicas de regularizacion o data augmentation: al usar un procedimiento fijo y sin seleccion de modelo, sirve como linea base honesta para medir el impacto de cambios metodologicos.
- Extraccion de features para transferencia en tareas de clasificacion relacionados con CIFAR-10: las embeddings de 768 dimensiones almacenadas en el repo se pueden usar para clustering o aprendizaje supervisado sobre el mismo conjunto.
- Pruebas de regresion en entornos de despliegue: la documentacion de versiones y hardware permite comprobar la reproducibilidad del pipeline de inferencia en un stack concreto antes de llevarlo a produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros) sobre el split de test de `uoft-cs/cifar10`:

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| uoft-cs/cifar10 | test | Accuracy | 0,9874 |
| uoft-cs/cifar10 | test | Macro F1 | 0,9874 |

No hay en la informacion disponible tabla comparativa con otros modelos (la model card solo reporta las metricas de este run).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Por tamano del repositorio (0,3 GB) y 85,8 M de parametros, la inferencia en fp16 o bf16 cabe holgadamente en cualquier GPU de consumo; en fp32 serian unos 0,35 GB de pesos mas activaciones.
- GPU recomendadas: no disponible. El entrenamiento documentado se hizo en una NVIDIA GeForce RTX 5070 Ti durante 6 minutos; para inferencia es sobrado incluso hardware modesto.
- Cabe en GPU de consumo: si, por tamano de parametros es compatible con cualquier GPU NVIDIA consumer, y tambien con CPU para inferencia puntual.
- Opciones de despliegue: `transformers` (libreria oficial mencionada), con `pipeline("image-classification")`. No disponible informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Los modelos mas comparables son los clasificadores ViT-B/16 de referencia para CIFAR-10 publicados en la misma serie y el backbone original:

| Modelo | Parametros | Contexto | Precision | Licencia | Notas |
|---|---|---|---|---|---|
| vit_b16-seed_17-cifar10 (este) | 85,8 M | 224x224 px | 98,74 % acc / 98,74 % macro F1 (test CIFAR-10) | Apache-2.0 | Parte de una serie de 20 runs por semilla |
| Google ViT-B/16 (imagenet21k preentrenado) | 86 M | 224x224 px | No disponible para CIFAR-10 | Apache-2.0 | Backbone base; no clasifica CIFAR-10 sin ajuste |
| Otras semillas de la misma serie (0-19) | 85,8 M | 224x224 px | No disponible por semilla | Apache-2.0 | Mismo backbone y datos, distintos semillas |

No se dispone de resultados numericos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La metrica del 98,74 % esta declarada por el autor y marcada como `verified: false`; no ha sido verificada por terceros.
- No se realizo seleccion de modelo por validacion: se publica el checkpoint tras la ultima epoca, lo que puede no ser optimo para otras distribuciones.
- El modelo es especifico de CIFAR-10: solo predice 10 clases fijas y no debe usarse fuera de ese conjunto sin un nuevo ajuste.
- La reproducibilidad bit a bit depende de la misma kernel GELU del Hub y el mismo stack de software y GPU; con `USE_HUB_KERNELS=0` los resultados pueden diferir ligeramente.
- No hay informacion sobre sesgos; al ser un clasificador de juguete entrenado en CIFAR-10, no se recomienda para decisiones con impacto real.
- Riesgo de alucinacion no aplica como tal, pero si de sobreconfianza: un clasificador entrenado sobre 10 clases puede asignar etiquetas equivocadas con alta confianza a imagenes fuera de dominio.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- No hay informacion sobre el comportamiento en produccion ni sobre latencias observadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_17-cifar10
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU mencionado: https://huggingface.co/kernels-community/activation
- Repositorio de codigo de entrenamiento: carpeta `training/` dentro del repo del modelo
