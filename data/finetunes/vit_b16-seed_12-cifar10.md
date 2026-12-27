# finetunes/vit_b16-seed_12-cifar10

## Resumen

vit_b16-seed_12-cifar10 es un modelo de clasificacion de imagenes basado en la arquitectura Vision Transformer (ViT-B/16), obtenido mediante ajuste fino completo de google/vit-base-patch16-224-in21k sobre el conjunto de datos CIFAR-10 (10 clases). Lo publica el autor finetunes dentro de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparametros, y difieren unicamente en la semilla de ajuste fino.

El objetivo no es tanto maximizar la precision como servir de material reproducible para estudiar multiplicidad predictiva: se incluyen los logits y las embeddings de la capa lineal final para todo el split de test, lo que permite comparar discrepancias entre ejecuciones con la misma precision. La arquitectura es un transformer de vision con 85,8 millones de parametros y entrada de 224 px, procesada en parches de 16x16.

Es relevante porque ofrece un artefacto pequeno (0,3 GB), de licencia Apache 2.0 y con trazas de reproducibilidad exhaustivas (revisiones de modelos y datasets, versiones de librerias y hardware), util para estudios de robustez, incertidumbre y calibracion en clasificacion de imagenes de baja resolucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16, patch 16x16, entrada 224 px) |
| Parametros totales | 85.806.346 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224x224 px) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible (no aplica; tarea de clasificacion de imagenes) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ViT-B/16 con 12 capas de transformer y 85,8 millones de parametros, inicializado a partir de google/vit-base-patch16-224-in21k (commit b4569560a39a0f1af58e3ddaf17facf20ab919b0) y sometido a ajuste fino completo con una nueva cabeza de clasificacion de 10 clases. La entrada se redimensiona a 224 px; durante el entrenamiento se aplica RandomResizedCrop con escala [0,5, 1,0] y volteo horizontal, y en evaluacion un resize a 256 px seguido de recorte central.

El ajuste fino se realizo sobre uoft-cs/cifar10 (commit 0b2714987fa478483af9968de7c934580d0bb9a2), entrenando sobre el split train y evaluando en test, durante 3 epocas con batch de 64, AdamW con tasa de aprendizaje 3e-5, weight decay 0,05 (sin aplicar a sesgos ni capas de normalizacion), 10 % de warmup seguido de decaimiento coseno, recorte de gradiente de 1,0 y autocast en bf16. No hubo seleccion de modelo: se publica el resultado de la ultima epoca. El entrenamiento duro 6,0 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La ejecucion corresponde a la semilla 12 (inicializacion de la cabeza, aumento de datos, dropout y orden de datos) y forma parte de un conjunto de 20 semillas disenado para analizar multiplicidad predictiva. La model card documenta que transformers 5 sustituye el GELU por el kernel de Hub kernels-community/activation (revision ac1456bb9b6a4afaafda9e7813162f9a6b8fd762), cuyo forward coincide bit a bit con torch.nn.functional.gelu pero cuyo gradiente en float32 difiere hasta aproximadamente 1e-6; la reproduccion bit a bit requiere el mismo kernel y el mismo hardware y pila de software.

## Capacidades

- Clasificacion de imagenes en 10 clases de CIFAR-10: avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco y camion.
- Generacion de logits por clase y embeddings de la entrada de la capa lineal final, proporcionadas para todo el split de test (eval_logits.npy y eval_embeddings.npy, estas ultimas en float16).
- Integracion directa con el pipeline image-classification de transformers.
- Ejecucion determinista cuando se repiten GPU, kernel GELU y versiones de librerias.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generacion de texto ni capacidades multilingues, al ser un modelo exclusivamente de vision.
- No dispone de modo thinking, vision generativa, audio ni ninguna otra modalidad.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de esta semilla con los de las otras 19 ejecuciones sobre el mismo split de test para cuantificar cuantas predicciones cambian con la misma precision declarada (0,9858).
- Analisis de incertidumbre y calibracion: usar los logits guardados para ajustar temperatura, medir entropia predictiva o construir intervalos de confianza sin necesidad de reejecutar la inferencia.
- Evaluacion de tecnicas de interpretabilidad: las embeddings de la capa final permiten analizar separabilidad entre clases y fronteras de decision de la cabeza lineal sobre datos reales de test.
- Clasificacion rapida de imagenes de baja resolucion en entornos con recursos limitados: con 85,8 millones de parametros el modelo se sirve comodamente en una GPU de consumo o incluso en CPU para lotes pequenos.
- Docencia y benchmarking de pipelines de vision: es un punto de partida reproducible (6 minutos de entrenamiento en una RTX 5070 Ti) con hiperparametros y versiones documentadas.
- Linea base en experimentos de robustez: comparar frente a variaciones de aumento de datos, epocas o tasas de aprendizaje manteniendo fija esta configuracion como referencia.
- Validacion de infraestructura de despliegue: por su tamano y formato safetensors, sirve para probar pipelines de inference con transformers o endpoints.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados por el Hub):

| Dataset (split) | Metrica | Valor |
|---|---|---|
| uoft-cs/cifar10 (test) | Accuracy | 0,9858 |
| uoft-cs/cifar10 (test) | Macro F1 | 0,9858 |

No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 0,3 GB en safetensors; en fp32 los 85,8 millones de parametros requieren aproximadamente 0,34 GB solo de pesos, y en bf16 o fp16 alrededor de 0,17 GB, a lo que se suman las activaciones de inferencia.
- GPU recomendadas: no hay requisitos especificos documentados; por tamano funciona en cualquier GPU moderna. El entrenamiento de referencia se hizo en una NVIDIA GeForce RTX 5070 Ti.
- Cabe sobradamente en GPU de consumo (RTX 3060, RTX 4070, RTX 4090, RTX 5070 Ti, entre otras) y previsiblemente en CPU para inferencia por lotes pequenos, aunque no se aportan mediciones.
- Opciones de despliegue: transformers con el pipeline image-classification (metodo documentado por el autor); al exportar a otros formatos, son habituales llama.cpp, Ollama, vLLM o TGI, aunque no estan verificados en la informacion disponible.
- Latencia y throughput: no disponibles. Se conoce unicamente el tiempo de entrenamiento de 6,0 minutos para 3 epocas con batch 64 en RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_b16-seed_12-cifar10 (este) | 85,8 M | Imagen 224x224 px | Accuracy 0,9858 y macro F1 0,9858 en CIFAR-10 test | apache-2.0 | Hugging Face, transformers |
| google/vit-base-patch16-224-in21k | 85,8 M | Imagen 224x224 px | No evaluado en CIFAR-10 en la informacion disponible | apache-2.0 | Hugging Face, transformers |
| Otras semillas de la misma serie (0-19) | 85,8 M | Imagen 224x224 px | Misma configuracion; metricas no disponibles en esta ficha | apache-2.0 | Hugging Face (autor finetunes) |

## Limitaciones y advertencias

- Modelo especializado: solo clasifica las 10 clases de CIFAR-10; no es un clasificador de proposito general ni reconoce categorias fuera de ese conjunto.
- La metrica de 0,9858 proviene de una ejecucion no verificada por el Hub y de una unica semilla; no debe asumirse como rendimiento esperado en datos fuera de distribucion.
- Sin seleccion de modelo: se publica la ultima epoca, por lo que no hay garantia de que sea el mejor checkpoint de la ejecucion.
- Reproduccion bit a bit sensible al hardware y a la pila de software: depende del kernel GELU de Hub (revision ac1456bb9b6a4afaafda9e7813162f9a6b8fd762) y de la GPU; con USE_HUB_KERNELS=0 los resultados difieren ligeramente.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de sobreconfianza en logits ante entradas fuera de distribucion; no se aportan estudios de calibracion.
- Sesgos: no se documentan analisis de sesgo; las clases y distribucion de CIFAR-10 condicionan el comportamiento.
- Licencia apache-2.0: permite uso comercial y modificacion con atribucion y aviso de licencia; debe conservarse el aviso correspondiente.
- El modelo no dispone de documentacion sobre cuantizacion ni sobre idiomas, ya que la tarea no es linguistica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_12-cifar10
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU usado: https://huggingface.co/kernels-community/activation
