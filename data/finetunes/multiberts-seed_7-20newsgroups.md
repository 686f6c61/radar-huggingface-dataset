# finetunes/multiberts-seed_7-20newsgroups

## Resumen

`finetunes/multiberts-seed_7-20newsgroups` es un modelo BERT base (109.497.620 parametros) afinado para clasificacion de texto en 20 categorias sobre el conjunto de datos 20 Newsgroups. Lo publica la organizacion `finetunes` y parte de `google/multiberts-seed_7`, uno de los checkpoints de la familia MultiBERTs de Google, que reentrena BERT base con 25 semillas distintas para estudiar la variabilidad entre ejecuciones.

El modelo forma parte de una serie de 20 ejecuciones sobre la misma tarea: la ejecucion `k` usa la semilla de preentrenamiento `k` de MultiBERTs y tambien la semilla de afinado `k`, de modo que las diferencias entre modelos reflejan ambas fuentes de aleatoriedad. Por eso su proposito principal es la investigacion de la varianza entre semillas y la reproducibilidad, mas que el rendimiento maximos en la tarea.

Es relevante ahora porque publica no solo los pesos y las metricas, sino tambien los logits (`eval_logits.npy`) y las embeddings de la ultima capa (`eval_embeddings.npy`) de todos los ejemplos de `test`, junto con el codigo de entrenamiento y el `uv.lock`, lo que permite reproducir y analizar la variabilidad de forma cuantitativa. La licencia es Apache-2.0 y el idioma soportado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder) |
| Parametros totales | 109.497.620 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento, con truncado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de la libreria transformers) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un BERT base estandar: codificador transformer con 12 capas, dimension oculta de 768 y cabeza de clasificacion lineal sobre la representacion de la secuencia. Parte de `google/multiberts-seed_7` (commit `ec918353afaee9c14e71395a2573d9b858e78638`) y se ha afinado sobre `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`), con 20 clases, entrenamiento en `train` y evaluacion en `test`.

Hiperparametros del afinado: `max_length` de 512 con truncado, 4 epocas, batch 8 con acumulacion de 2, optimizador AdamW con learning rate 2e-05, weight decay 0.01, scheduler lineal con 6 % de warmup y precision bf16. No se realiza seleccion de modelo: se publica el checkpoint de la ultima epoca. El entrenamiento completo tarda 2,5 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, sobre Python 3.13.18 y `transformers` 5.27.1.

La semilla de preentramiento (MultiBERTs) es 7 y la semilla de afinado (inicializacion de la cabeza, dropout y orden de los datos) tambien es 7. Se habilitaron algoritmos deterministas; la igualdad bit a bit solo es esperable en la misma GPU y el mismo stack de software. Un detalle relevante para la reproducibilidad: `transformers` 5 sustituye la activacion GELU del modelo por el kernel del Hub `kernels-community/activation`, que se carga por defecto si el paquete `kernels` esta instalado; con `USE_HUB_KERNELS=0` el resultado varia ligeramente. La revision usada en esta ejecucion fue `ac1456bb9b6a4afaafda9e7813162f9a6b6b8fd762` (no registrada en la procedencia), aunque la revision `6064191d675bef0616c20c22cc66a24bf7a800f1` ofrece resultados identicos bit a bit.

## Capacidades

- Clasificacion de texto en ingles en 20 categorias de grupos de noticias (politica, religion, deportes, informatica, ciencia, automocion, etc.), con probabilidades por clase mediante la cabeza lineal de 20 salidas.
- Analisis de variabilidad entre semillas: al disponer de logits y embeddings del split `test`, permite comparar decisiones y representaciones entre las 20 ejecuciones de la serie.
- Inferencia en pipeline estandar de `transformers` (`pipeline("text-classification")`) y compatibilidad con `text-embeddings-inference` y endpoints compatibles.
- No soporta generacion de texto, tool calling, function calling, agentes ni razonamiento de multiples pasos: es un modelo discriminativo.
- Capacidad multilingue limitada al ingles.
- No incluye modo de razonamiento, vision ni audio.

## Casos de uso

- Estudio de reproducibilidad en aprendizaje profundo: el modelo sirve como uno de los 20 puntos de la serie para medir como cambian accuracy y macro F1 segun la semilla; es adecuado porque publica logits completos del `test` y el codigo de entrenamiento.
- Analisis de sensibilidad de la cabeza clasificadora: al guardar las embeddings de la ultima capa en float16, permite estudiar separabilidad de clases antes de la capa lineal y compararla entre semillas.
- Linea base para enrutamiento de documentos: clasificar mensajes o tickets en categorias tematicas amplias (20 clases) en ingles, con un modelo de 109 millones de parametros desplegable en CPU.
- Deteccion de deriva en pipelines de clasificacion: comparar las distribuciones de logits frente a otro checkpoint de la serie para identificar ejemplos erraticos.
- Seleccion de conjunto de validacion en investigacion: identificar ejemplos donde las 20 semillas discrepan y usarlos como conjunto duro para evaluaciones posteriores.
- Benchmarking de eficiencia: modelo pequeno y barato en inferencia (una pasada por secuencia de hasta 512 tokens) util para medir latencia de frameworks como vLLM, TGI o Text Embeddings Inference.
- Aprendizaje por transferencia: inicializacion para nuevas tareas de clasificacion en ingles cuando se quiere partir de un BERT base conocido y con licencia permisiva.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (no verificados, `verified: false`), sobre el split `test` de `SetFit/20_newsgroups`:

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Text classification | 20newsgroups (test) | Accuracy | 0,7069 |
| Text classification | 20newsgroups (test) | Macro F1 | 0,6923 |

No se han publicado resultados de benchmarks en la informacion disponible para otras tareas (MMLU, HumanEval, GSM8K, etc.), al no ser tareas aplicables a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: alrededor de 0,44 GB de pesos (109,5 millones de parametros), mas activaciones para secuencias de hasta 512 tokens; en float16/bf16 aproximadamente 0,22 GB de pesos.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM es suficiente; modelos como A100, H100, RTX 4090, RTX 5070 Ti (la usada en entrenamiento) o incluso GPUs de gama media. Tambien es viable en CPU.
- Cabe en cualquier GPU de consumo: si, en todas las GPU disponibles del mercado con al menos 1-2 GB de VRAM.
- Opciones de despliegue: `transformers` (pipeline), `text-embeddings-inference` (el repo incluye la etiqueta `text-embeddings-inference`), endpoints compatibles, ONNX/optimum mediante exportacion. No hay informacion especifica sobre soporte de vLLM, llama.cpp u Ollama en esta ficha.
- Latencia y throughput estimados: no disponible de forma directa. El dato del autor es que el entrenamiento completo (4 epocas, batch 8, 2,5 minutos) se ejecuto en una RTX 5070 Ti, lo que da una referencia del orden de magnitud del coste computacional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en 20newsgroups | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/multiberts-seed_7-20newsgroups | 109.497.620 | 512 | 0,7069 (macro F1 0,6923) | Apache-2.0 | Hugging Face |
| Otras ejecuciones de la serie finetunes/multiberts-seed_k-20newsgroups (k = 0..19) | 109.497.620 | 512 | no disponible en esta informacion | Apache-2.0 | Hugging Face |
| google/multiberts-seed_7 (modelo base, sin afinado) | 109.497.620 | 512 | no aplica (no esta afinado para 20 clases) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Idioma restringido: solo ingles; el rendimiento en textos en castellano u otros idiomas no esta evaluado y previsiblemente sera muy inferior.
- Truncado a 512 tokens: documentos mas largos se cortan, lo que puede perder informacion discriminante.
- Riesgo de sesgo de dominio: el modelo esta entrenado y evaluado exclusivamente sobre 20 Newsgroups, un corpus de 1990-1993 con tematica y vocabulario muy especificos; su uso fuera de ese dominio (tickets actuales, noticias recientes) puede degradar el rendimiento de forma notable.
- Riesgo de alucinacion no aplicable en el sentido generativo (es un modelo discriminativo), pero si hay riesgo de clasificacion erronea con alta certeza; las metricas (accuracy 0,7069, macro F1 0,6923) indican una tasa de error cercana al 30 % en el dominio objetivo.
- No se ha aplicado seleccion de modelo (se publica la ultima epoca), por lo que no se garantiza que este sea el mejor checkpoint de la ejecucion.
- Reproducibilidad dependiente del kernel: la activacion GELU se ejecuta mediante un kernel del Hub (`kernels-community/activation`) cuya revision no quedo registrada en la procedencia; el resultado cambia ligeramente con `USE_HUB_KERNELS=0`. La igualdad bit a bit solo es esperable con la misma GPU y el mismo stack de software.
- Orden de `eval_logits.npy`: fue reordenado al orden del split `test` tras el entrenamiento invirtiendo el `LengthGroupedSampler` con semilla, porque `transformers` 5 agrupa tambien los lotes de evaluacion por longitud; es necesario tenerlo en cuenta si se reutiliza ese fichero.
- Uso comercial: permitido por la licencia Apache-2.0, con las obligaciones habituales de atribucion y aviso de licencia; no obstante, el modelo se concibio para estudio de la variabilidad entre semillas, no como solucion de produccion.
- El modelo esta afinado sobre datos que podrian contener contenido ofensivo o sesgado propio de los grupos de noticias; no se ha documentado ninguna mitigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_7-20newsgroups
- Modelo base: https://huggingface.co/google/multiberts-seed_7
- Dataset de afinado: https://huggingface.co/datasets/SetFit/20_newsgroups
- Kernel GELU usado por `transformers` 5: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento y configuracion: carpeta `training/` del repositorio en Hugging Face (https://huggingface.co/finetunes/multiberts-seed_7-20newsgroups/tree/main/training)
- Ficheros de evaluacion: `eval_logits.npy` y `eval_embeddings.npy` en la raiz del repositorio en Hugging Face
