# finetunes/vit_b16-seed_8-cifar10

## Resumen

`vit_b16-seed_8-cifar10` es un modelo de clasificacion de imagenes basado en Vision Transformer (ViT-B/16) desarrollado por el usuario `finetunes`. Se trata de un fine-tune completo de `google/vit-base-patch16-224-in21k` sobre el conjunto de datos CIFAR-10 (10 clases), con una nueva cabeza de clasificacion y 85,8 millones de parametros.

El modelo forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparametros, variando unicamente la semilla de fine-tuning. Su proposito principal no es la clasificacion de imagenes en produccion, sino el estudio de la multiplicidad predictiva: analizar como pequenas variaciones aleatorias en el entrenamiento producen modelos con predicciones divergentes. Para ello se publican tambien los logits (`eval_logits.npy`) y los embeddings de la ultima capa (`eval_embeddings.npy`) de todo el conjunto de test.

Es relevante porque ofrece un punto de referencia reproducible (con semilla, commit, versiones de librerias y hardware documentados) para investigar incertidumbre, calibracion y variabilidad entre modelos, con un protocolo de entrenamiento completo que se ejecuta en unos 6 minutos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), patch size 16, entrada 224x224 |
| Parametros totales | 85.806.346 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, 224 px de entrada) |
| Tipos de cuantizacion | No disponible (el repo publica pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (tarea de clasificacion de imagenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer base con patch size 16, derivado de `google/vit-base-patch16-224-in21k` en el commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`. Se realiza fine-tune completo con una cabeza de clasificacion nueva de 10 clases.

El entrenamiento usa `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`), entrenando sobre el split `train` y evaluando sobre `test`. Las imagenes se llevan a 224 px: durante entrenamiento se aplica `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal; en evaluacion, resize a 256 y center crop. Se entrena 3 epocas, batch 64, AdamW con lr 3e-05, weight decay 0.05 (sin aplicar a biases ni normalizacion), 10 % warmup seguido de decaimiento coseno, gradient clipping 1.0 y autocast en bf16. No hay seleccion de modelo por metrica: se publica el estado tras la ultima epoca. El tiempo de entrenamiento fue de 6,0 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801).

La reproducibilidad es un rasgo central: se documenta la semilla de fine-tuning (8, que controla inicializacion de la cabeza, aumento de datos, dropout y orden de datos), el commit del repo y las versiones exactas de dependencias (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, scikit-learn 1.10.0, numpy 2.5.5). Se activan algoritmos deterministas y se advierte de que la igualdad bit a bit solo se espera en la misma GPU y pila de software. Un detalle relevante: transformers 5 sustituye la activacion GELU del modelo por el kernel del Hub `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuyo forward coincide bit a bit con `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere hasta ~1e-6; con `USE_HUB_KERNELS=0` el resultado varia ligeramente.

## Capacidades

- Clasificacion de imagenes en 10 clases (CIFAR-10: avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco, camion).
- Inferencia de una sola pasada con `transformers.pipeline("image-classification", ...)`.
- Exportacion de logits y embeddings de la penultima capa para analisis de incertidumbre y multiplicidad predictiva.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues (no procesa texto).
- No dispone de modo de pensamiento, vision generativa, audio ni generacion de texto.

## Casos de uso

- Estudio de multiplicidad predictiva: usar los 20 modelos de la serie (semillas 0 a 19) para medir cuantas predicciones cambian entre modelos con el mismo backbone y datos, y analizar la relacion con los logits publicados en `eval_logits.npy`.
- Investigacion de calibracion y confianza: emplear los logits del conjunto de test para calcular metricas como ECE, entropia predictiva o temperatura de calibracion sin reentrenar.
- Analisis de representaciones: cargar `eval_embeddings.npy` (float16, salida de la capa lineal final) para estudiar la estructura del espacio de caracteristicas de CIFAR-10 en ViT-B/16.
- Benchmark docente de fine-tuning: reproducir el pipeline completo (3 epocas, 6 minutos en una RTX 5070 Ti) como ejemplo verificable de fine-tuning de ViT con protocolo documentado.
- Validacion de pipelines deterministas: comprobar la reproducibilidad bit a bit de un entrenamiento e inferencia en la misma GPU y pila de software, incluyendo el efecto del kernel GELU del Hub.
- Clasificacion de imagenes de baja resolucion elevada a 224 px en prototipos academicos: util como linea base rapida para comparar con otros metodos sobre CIFAR-10.
- Auditoria de sesgo de semilla: comparar la cabeza de clasificacion entre semillas para detectar clases con mayor inestabilidad.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica (split test) | Valor |
|---|---|
| Accuracy | 0,9868 |
| Macro F1 | 0,9868 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 85,8 millones de parametros en float32 los pesos ocupan unos 0,34 GB, y en bf16/fp16 unos 0,17 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti; la inferencia es viable en cualquier GPU CUDA con al menos 1-2 GB de VRAM, y tambien en CPU para lotes pequenos.
- Cabe en GPU consumer: si, incluidas RTX 4090, RTX 3090, RTX 5070 Ti y gamas inferiores.
- Opciones de despliegue: `transformers` (recomendado, con `pipeline("image-classification")`), `safetensors` para carga directa; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI por tratarse de un modelo de vision.
- Latencia y throughput: no disponibles; el dato mas cercano es el tiempo de entrenamiento completo de 6,0 minutos en una RTX 5070 Ti.
- Tamano del repo: 0,3 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea / dataset | Accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_8-cifar10` | 85,8 M | CIFAR-10 (10 clases) | 0,9868 | Apache 2.0 | Hub de Hugging Face |
| `google/vit-base-patch16-224-in21k` (modelo base) | 86,6 M aprox. | Preentrenado en ImageNet-21k, sin cabeza de tarea | No disponible | Apache 2.0 | Hub de Hugging Face |
| Otras semillas de la serie `finetunes` (0-19) | 85,8 M | CIFAR-10 | No disponible | Apache 2.0 | Hub de Hugging Face |

No se dispone de resultados de benchmark de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en las 10 clases de CIFAR-10; no es util para clasificacion generica ni para imagenes fuera de esa distribucion.
- No se ha realizado seleccion de modelo por metrica: se publica el estado tras la ultima epoca, por lo que no hay garantia de que sea el mejor checkpoint de la ejecucion.
- Riesgo de alucinacion no aplica en sentido generativo, pero toda prediccion es una de las 10 clases fijas y puede ser confiada de forma erronea en imagenes fuera de dominio.
- La reproducibilidad bit a bit solo se garantiza en la misma GPU y pila de software; el kernel GELU del Hub introduce diferencias de gradiente de hasta ~1e-6 en float32, y con `USE_HUB_KERNELS=0` los resultados pueden variar.
- Los resultados de benchmark estan marcados como no verificados (`verified: false`).
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no obstante, el modelo esta orientado a investigacion sobre multiplicidad predictiva y no se documenta su uso en produccion.
- El modelo no procesa texto, audio ni otras modalidades, y no soporta tool calling ni agentes.
- El uso como modelo de referencia debe considerar que el tamano del conjunto de test y la resolucion de CIFAR-10 (32x32 elevada a 224 px) limitan la generalizacion frente a modelos entrenados a resolucion nativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_8-cifar10
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Repositorio de codigo de entrenamiento: directorio `training/` dentro del repo del modelo (sin URL directa disponible)
