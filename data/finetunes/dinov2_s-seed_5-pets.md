# finetunes/dinov2_s-seed_5-pets

## Resumen

`finetunes/dinov2_s-seed_5-pets` es un modelo de clasificacion de imagenes obtenido mediante ajuste fino completo (*full fine-tune*) del backbone `facebook/dinov2-small` sobre el dataset `timm/oxford-iiit-pet`, que contiene 37 clases de razas de mascotas (perros y gatos). Lo publica el usuario `finetunes` con licencia Apache 2.0 y arquitectura ViT (Vision Transformer), con 22.085.029 parametros totales y pesos en formato safetensors.

El modelo no busca ser un clasificador de produccion aislado, sino una de las 20 ejecuciones (semillas 0 a 19) de un experimento de **multiplicidad predictiva** (*predictive multiplicity*): mismo backbone, mismos datos y mismos hiperparametros, variando unicamente la semilla de ajuste fino. Esta semilla concreta es la numero 5 y alcanza un 93,19 % de exactitud y un 93,07 % de F1 macro en el split de test.

Su interes para desarrolladores e investigadores es metodologico: el repositorio incluye los logits (`eval_logits.npy`) y las embeddings de la capa previa a la lineal final (`eval_embeddings.npy`, float16) para cada ejemplo de test, lo que permite analizar desacuerdos entre semillas, calibrar incertidumbre y reproducir resultados de forma casi bit a bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer), backbone `facebook/dinov2-small` con cabeza de clasificacion lineal nueva de 37 clases |
| Parametros totales | 22.085.029 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 224 px en entrenamiento; resize 256 + center crop en evaluacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el modelo base admite cuantizacion generica pero no se documenta) |
| Idiomas soportados | no disponible (tarea de vision, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca `transformers`), tamano de repo 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer `dinov2-small` (commit base `ed25f3a31f01632728cabb09d1542f84ab7b0056`) al que se le ha sustituido la cabeza original por una capa lineal de clasificacion para las 37 clases de `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`). El ajuste fino es completo, no congelando el backbone.

Preprocesamiento y esquema de entrenamiento: entrada de 224 px; en entrenamiento `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal; en evaluacion resize a 256 y center crop. Se entrenaron 10 epocas con batch 32, AdamW con learning rate 2e-05, weight decay 0.05 (no aplicado a sesgos ni capas de normalizacion), 10 % de warmup seguido de decaimiento coseno, gradient clipping 1.0 y autocast bf16. No hubo seleccion de modelo: se publica el peso tras la ultima epoca. El tiempo total de entrenamiento fue de 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801).

La reproducibilidad esta cuidada de forma inusual: se documenta la semilla de ajuste fino (`5`), el commit del repositorio (`a7a435d982a734732e9a7c268fb509f26012785d`), las versiones de `transformers` (5.27.1), `torch` (2.16.0), `datasets` (5.2.0), `accelerate` (1.16.0), `numpy` (2.5.5) y `scikit-learn` (1.10.0), y se advierte de que `transformers` 5 sustituye la activacion GELU por el kernel del Hub `kernels-community/activation`. Ese kernel coincide bit a bit en el forward con `torch.nn.functional.gelu`, pero su gradiente en float32 difiere hasta ~1e-6, por lo que una reproduccion bit a bit exige la misma revision del kernel; con `USE_HUB_KERNELS=0` el resultado variara ligeramente. La igualdad bit a bit solo es esperable en la misma GPU y pila de software.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de mascotas (perros y gatos) del dataset Oxford-IIIT Pet.
- Extraccion de representaciones: el repositorio publica `eval_embeddings.npy` (float16), la entrada de la capa lineal final para cada ejemplo de test, utilizable como embedding de imagen.
- Salida de logits por ejemplo (`eval_logits.npy`, en el orden del dataset), apta para analisis de calibracion, incertidumbre y desacuerdo entre semillas.
- Integracion directa con el pipeline `image-classification` de `transformers`.
- Compatible con endpoints de inferencia del Hub (`endpoints_compatible`).
- No soporta texto, tool calling, agentes, razonamiento multi-paso, vision generativa, audio ni modo de razonamiento extendido.

## Casos de uso

- **Estudio de multiplicidad predictiva:** es el proposito declarado. Ejecutando las 20 semillas (0 a 19) del mismo experimento y comparando sus logits sobre `test`, se mide cuantos ejemplos cambian de prediccion y se cuantifica la inestabilidad de la clase predicha frente a cambios minimos de inicializacion.
- **Benchmark de robustez de parsers de puntos de control:** al tener logits y embeddings por ejemplo, sirve para verificar que una carga, conversacion o reimplementacion del modelo produce las mismas salidas numericas, detectando regresiones de versiones de `transformers` o del kernel GELU.
- **Clasificacion rapida de imagenes de mascotas en prototipos:** con 22 millones de parametros y 0,1 GB de repositorio, el modelo se ejecuta en CPU o en una GPU de gama media y permite validar un flujo de clasificacion de imagenes de extremo a extremo sin infraestructura pesada.
- **Recuperacion de imagenes por similitud:** usando `eval_embeddings.npy` o extrayendo embeddings del backbone en tiempo de inferencia, se puede construir un indice vectorial para busqueda de imagenes por raza o vecino mas cercano.
- **Ensenanza de incertidumbre y calibracion:** los pares logits/etiquetas permiten trazar curvas de fiabilidad, calcular ECE o entrenar metodos de conformal prediction a partir de la variabilidad entre semillas.
- **Base de comparacion para experimentos propios:** cualquier investigador que ajuste `dinov2-small` sobre las mismas 37 clases con su propio pipeline puede contrastar su exactitud y macro F1 frente al 0,9319 y 0,9307 reportados aqui, con datos de partida publicados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados, `verified: false`):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Image Classification | timm/oxford-iiit-pet | test | Accuracy | 0,9319 |
| Image Classification | timm/oxford-iiit-pet | test | Macro F1 | 0,9307 |

No se han publicado otros resultados de benchmarks en la informacion disponible. No hay comparacion dentro del repositorio con el resto de las 19 semillas ni con el backbone sin ajuste.

## Requisitos de hardware

- VRAM estimada: el modelo tiene unos 22 millones de parametros; en fp32 ocupa aproximadamente 0,09 GB de pesos y en bf16/fp16 unos 0,045 GB. Con activaciones de un batch de imagenes de 224 px el consumo real es del orden de 1 GB o inferior, por lo que no existe restriccion practica de memoria.
- GPU recomendadas: cualquiera; el ajuste fino se realizo en una NVIDIA GeForce RTX 5070 Ti, y la inferencia funciona igualmente en GPUs de consumo inferiores (por ejemplo RTX 3060, RTX 4060) e incluso en una A100/H100 sin aprovechamiento de su capacidad.
- Cabe en GPU de consumo y en CPU: la inferencia en CPU es viable para lotes pequenos o moderados, aunque la latencia sera mayor.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, endpoints de inferencia del Hub (etiqueta `endpoints_compatible`) y exportacion a otros runtimes mediante `optimum`; no se documenta compatibilidad especifica con vLLM, TGI, llama.cpp u Ollama, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles de forma explicita; solo se informa de un tiempo de entrenamiento de 1,2 minutos para 10 epocas sobre RTX 5070 Ti, lo que da una idea de la ligereza del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Datos de rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/dinov2_s-seed_5-pets` | 22.085.029 | Imagen 224 px en entrenamiento; resize 256 + center crop en evaluacion | Accuracy 0,9319 y macro F1 0,9307 en `timm/oxford-iiit-pet` test | Apache 2.0 | Hub de Hugging Face |
| `facebook/dinov2-small` (base) | ~22 M | Imagen 224 px | No disponible en la informacion proporcionada | Apache 2.0 (segun el espacio de modelos de DINOv2) | Hub de Hugging Face |
| Otras semillas del mismo experimento (0 a 19) | 22.085.029 | Identica | No publicadas en esta ficha | Apache 2.0 | Hub de Hugging Face (mismo autor) |

No se dispone en la informacion proporcionada de datos de otras alternativas de clasificacion de mascotas, por lo que la comparativa se limita al modelo base y a las semillas hermanas.

## Limitaciones y advertencias

- **Ambito cerrado:** el modelo solo predice 37 clases del dataset Oxford-IIIT Pet; cualquier imagen fuera de ese dominio se forzara a una de esas clases, sin clase "otro" ni abstenerse.
- **Sin seleccion de modelo:** se publica el peso tras la ultima epoca, no el mejor checkpoint, por lo que podria no ser el punto optimo de la curva de validacion.
- **Metricas no verificadas:** el `model-index` marca `verified: false`; los valores proceden del autor.
- **Sesgos del dataset:** las clases corresponden a razas reconocidas en el dataset y su distribucion original; no se documenta analisis de sesgo por color de pelaje, angulo de captura u oclusion.
- **Riesgo de alucinacion de clase:** ninguna; el riesgo es la sobreconfianza en clasificaciones incorrectas, no la generacion de texto.
- **Reproduccion bit a bit condicionada:** depende del kernel GELU del Hub (`kernels-community/activation`), de la revision concreta y de la GPU y versiones exactas; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- **Licencia:** Apache 2.0, permisiva para uso comercial; conviene revisar igualmente los terminos del dataset `timm/oxford-iiit-pet` para un uso comercial de las imagenes.
- **Sin soporte multilingue ni de texto:** no aplica a modelos de lenguaje.
- **Popularidad nula:** 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria ni reportes de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_5-pets
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
