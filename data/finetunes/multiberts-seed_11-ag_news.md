# finetunes/multiberts-seed_11-ag_news

## Resumen

multiberts-seed_11-ag_news es un modelo de clasificacion de texto basado en BERT, desarrollado por el usuario finetunes a partir de google/multiberts-seed_11 y ajustado sobre el conjunto de datos ag_news (4 clases) para la tarea de clasificacion de noticias en ingles. Cuenta con aproximadamente 109,5 millones de parametros y un contexto maximo de 128 tokens durante el entrenamiento, con los que clasifica titulares y textos breves en cuatro categorias (World, Sports, Business, Sci/Tech).

El modelo forma parte de una serie de 20 ejecuciones sobre la misma tarea en la que cada ejecucion k usa la semilla de preentrenamiento MultiBERTs k y la semilla de ajuste fino k, de modo que las variaciones entre ejecuciones reflejan tanto la aleatoriedad del preentrenamiento como la del ajuste fino. Su proposito principal es servir como herramienta de investigacion para estudiar la variacion entre semillas (seed-to-seed variation) y la reproducibilidad de los resultados.

Es relevante ahora porque publica no solo los pesos finales (safetensors, licencia Apache 2.0), sino tambien los logits de evaluacion (eval_logits.npy) y las embeddings de entrada de la ultima capa lineal (eval_embeddings.npy, float16) para cada ejemplo del split de test, junto con el codigo de entrenamiento completo y un registro detallado de reproducibilidad de paquetes y hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) |
| Parametros totales | 109.485.316 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max_length de entrenamiento, truncado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior via transformers/PyTorch) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BERT estandar de la familia MultiBERTs, con 109.485.316 parametros y una cabeza de clasificacion lineal para 4 clases. Se inicializa desde google/multiberts-seed_11 (revision d6aff2e50dfed3e7de6efc38459cb0070901f176) y se ajusta sobre fancyzhx/ag_news (revision eb185aade064a813bc0b7f42de02595523103ca4), entrenando en el split train y evaluando en test.

El procedimiento de entrenamiento usa max_length 128 con truncado, 2 epocas, batch de 32 con 1 paso de acumulacion, AdamW con learning rate 2e-05 y weight decay 0.01, planificador lineal con 6% de warmup y precision bf16. No se realiza seleccion de modelo: el modelo publicado es el resultante de la ultima epoca. El tiempo de entrenamiento registrado es de 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla de preentrenamiento MultiBERTs es 11 y la semilla de ajuste fino (inicializacion de la cabeza clasificadora, dropout y orden de los datos) tambien es 11.

Como detalle tecnico de reproducibilidad, transformers 5 sustituye la activacion GELU del modelo por el kernel del Hub kernels-community/activation, que se carga por defecto si esta instalado el paquete kernels. La revision usada en esta ejecucion fue ac1456bb9b6a4afaafda9e7813162f9a6b8fd762, no registrada en la procedencia; su pase hacia delante coincide bit a bit con torch.nn.functional.gelu, pero en float32 el gradiente difiere del de PyTorch hasta aproximadamente 1e-6. Ademas, el archivo eval_logits.npy publicado se reordeno al orden del split de test tras entrenar, invirtiendo el LengthGroupedSampler con semilla.

## Capacidades

- Clasificacion de texto en 4 clases sobre noticias en ingles (ag_news: World, Sports, Business, Sci/Tech).
- Inferencia mediante la pipeline text-classification de transformers y text-embeddings-inference.
- Compatibilidad con endpoints de Hugging Face (endpoints_compatible).
- Generacion de logits y embeddings de la penultima capa, utiles para analisis de representaciones.
- Capacidades multilingues: no disponibles; el modelo solo declara ingles.
- No dispone de tool calling, function calling, agentes, modo de razonamiento, vision ni audio.

## Casos de uso

- Estudio de variacion entre semillas: comparar las 20 ejecuciones de la serie (cada una con distintas semillas de preentrenamiento y ajuste) para medir la dispersion en accuracy y macro F1, y analizar como afecta la inicializacion a la frontera de decision de la cabeza lineal.
- Analisis de reproducibilidad: replicar los resultados usando el repositorio de entrenamiento con los ficheros training/, el uv.lock y las revisiones de paquetes registradas, verificando la igualdad bit a bit en el mismo hardware y stack de software.
- Investigacion de representaciones: usar eval_embeddings.npy (float16) y eval_logits.npy, en orden del split de test, para estudiar la geometria de las representaciones de BERT en la ultima capa lineal y la calibracion de los logits.
- Clasificacion de titulares y textos breves de noticias en ingles en un pipeline de transformadores, con inferencia rapida gracias a sus 109,5 millones de parametros.
- Benchmark base para metodos de seleccion de modelo y meta-learning: al no haber seleccion de modelo (se publica el modelo tras la ultima epoca), proporciona una referencia limpia para comparar estrategias de ajuste fino.
- Evaluacion comparativa de tecnicas de ajuste: servir de linea base para comparar el efecto de cambios en learning rate, epocas o seed en la tarea de clasificacion de ag_news.
- Integracion en endpoints compatibles: su compatibilidad con text-embeddings-inference y endpoints de Hugging Face permite desplegarlo como servicio de clasificacion HTTP.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica (split test) | Valor |
|---|---|
| Accuracy | 0.9455 |
| Macro F1 | 0.9456 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~109,5 millones de parametros, los pesos en fp32 ocupan aproximadamente 0,44 GB; en fp16/bf16, unos 0,22 GB. Con activaciones y overhead de inferencia, cabe holgadamente en cualquier GPU consumer con 4-8 GB de VRAM.
- GPU recomendadas: NVIDIA GeForce RTX 5070 Ti (hardware usado en el entrenamiento), RTX 4090 y cualquier GPU consumer moderna; para despliegue en servidor, A100 o H100 son suficientes y sobradas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU.
- Opciones de despliegue: transformers (pipeline text-classification), text-embeddings-inference y endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multiberts-seed_11-ag_news | 109.485.316 | 128 tokens | Clasificacion ag_news (4 clases) | apache-2.0 | Hugging Face |
| google/multiberts-seed_11 | no disponible | no disponible | Preentrenamiento MLM (modelo base) | no disponible | Hugging Face |
| Otras ejecuciones multiberts-seed_k-ag_news | no disponible | no disponible | Clasificacion ag_news (4 clases) | no disponible | Hugging Face (serie de 20 ejecuciones) |
| BERT base (referencia) | 109.485.316 | no disponible | Clasificacion / MLM | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo hereda los sesgos del preentrenamiento MultiBERTs y de los datos de noticias de ag_news; no se documentan analisis de sesgo en la model card.
- Riesgo de alucinacion: al ser un clasificador de texto, no genera texto libre, por lo que no hay riesgo de alucinacion generativa, pero si de clasificaciones erroneas en entradas fuera de dominio.
- Limitaciones de contexto e idioma: solo ingles y textos truncados a 128 tokens; entradas mas largas se truncan.
- Restricciones de licencia: apache-2.0, uso comercial permitido con atribucion y cumplimiento de las condiciones de la licencia.
- Caveat de reproducibilidad: la igualdad bit a bit solo se espera en el mismo modelo de GPU y stack de software; con USE_HUB_KERNELS=0 los resultados difieren ligeramente.
- Ausencia de seleccion de modelo: el modelo publicado corresponde a la ultima epoca, sin criterios de validacion.
- Datos de evaluacion: la metrica del model-index no esta verificada (verified: false).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_11-ag_news
- Modelo base: https://huggingface.co/google/multiberts-seed_11
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Kernel de activacion GELU: https://huggingface.co/kernels-community/activation
