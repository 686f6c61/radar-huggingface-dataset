# JackHsieh/Thoughtless.Qwen3-4B-Base.40M-iid.statML-arxiv.best

## Resumen

Thoughtless.Qwen3-4B-Base.40M-iid.statML-arxiv.best es un punto de control de investigacion publicado por JackHsieh que aplica preentrenamiento continuado (CPT, *continued pretraining*) sobre Qwen/Qwen3-4B-Base sin ningun tipo de razonamiento explicito intermedio. Se trata de la linea base "CPT sin pensamientos" del estudio de caso de TRIP (arxiv:2612.05253, seccion 5.1), un trabajo sobre prediccion reflexiva para preentrenamiento eficiente en datos.

El modelo parte de la arquitectura Qwen3 de 4.022.468.096 parametros (densa, transformer) y se especializa en el dominio de estadistica y aprendizaje automatico de arXiv (stat.ML). El entrenamiento se realiza sobre los primeros 9728 documentos del split `train` del dataset JackHsieh/statML-arxiv.train-160M.test-20M, con un 10% de documentos de replay procedentes de JackHsieh/dclm-replay.32B-tokens, 2 epocas (676 pasos), learning rate 3e-6 y longitud de secuencia 4096. El resultado reportado por el autor es una NLL de validacion de 1.2388 nats por token.

Su relevancia es metodologica: sirve como control experimental para medir cuanto aporta la generacion de "pensamientos" antes de predecir el siguiente token frente a un CPT estandar, en un regimen de datos reducido (ventana de 40M tokens). No es un modelo pensado para despliegue en produccion, sino para reproducir y comparar resultados de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), fine-tuning de Qwen/Qwen3-4B-Base |
| Parametros totales | 4.022.468.096 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens durante el entrenamiento (CPT); la ventana nativa de Qwen3-4B-Base no se detalla en la informacion disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF, AWQ, GPTQ ni FP8) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card y en los tags del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (biblioteca transformers) |
| Tamano del repositorio | 16.1 GB |
| Modelo base | Qwen/Qwen3-4B-Base |
| Dataset de entrenamiento | JackHsieh/statML-arxiv.train-160M.test-20M (9728 documentos) + JackHsieh/dclm-replay.32B-tokens (10% replay) |
| Epocas / pasos | 2 epocas, 676 pasos |
| Learning rate | 3e-6 |
| Optimizador | AdamW (beta1 0.9, beta2 0.95, eps 1e-8, weight decay 0.01) |
| Scheduler | Coseno con 5% de warmup |
| Batch size | 32 documentos |
| Gradient clipping | 1.0 |
| Semilla | 0 |
| NLL de validacion | 1.2388 nats/token |
| Descargas / likes | 296 descargas, 0 likes |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-4B-Base: un transformer denso de 4.022 millones de parametros con atencion causal estandar, sin mezcla de expertos. Este checkpoint no introduce cambios estructurales; el autor aplica un CPT estandar (sin generar cadenas de razonamiento previas al token objetivo) sobre una ventana de dominio de 40M tokens extraida de articulos stat.ML de arXiv.

Los hiperparametros fueron seleccionados mediante NLL de validacion (apendice A.6 del paper): learning rate 3e-6, proporcion de replay 10% y 2 epocas. El replay proviene de un corpus general de 32B tokens (dclm-replay), lo que mitiga el olvido catastrofico del dominio general durante el CPT. La secuencia de entrenamiento es de 4096 tokens con batch de 32 documentos, scheduler coseno con 5% de warmup, clipping de gradiente 1.0 y semilla 0. El autor no reporta en la model card el numero total de tokens vistos (aproximadamente 40M de tokens de dominio multiplicados por 2 epocas, mas el replay) ni si hubo etapas de RLHF, DPO o SFT posteriores.

La innovacion metodologica asociada no esta en el modelo sino en el marco experimental: TRIP compara este checkpoint "sin pensamientos" con variantes que si generan predicciones intermedias, de modo que la diferencia en NLL de validacion aisla la contribucion de los pensamientos en un regimen de datos escaso.

## Capacidades

- Generacion de texto autoregresiva estandar (pipeline `text-generation`), con la etiqueta `conversational` en el Hub.
- Continuacion y modelado de lenguaje especializado en estadistica y machine learning sobre articulos de arXiv (dominio stat.ML).
- Capacidad de modelado de lenguaje general preservada parcialmente gracias al 10% de replay de DCLM.
- Soporte de inferencia via transformers y TGI (etiquetas `text-generation-inference` y `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, uso de agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Multilingue: solo ingles documentado; no hay datos de cobertura de otros idiomas.

## Casos de uso

- Reproduccion de experimentos de preentrenamiento eficiente en datos: usar este checkpoint como linea base "sin pensamientos" para comparar frente a variantes de TRIP con predicciones intermedias, midiendo NLL de validacion sobre stat.ML de arXiv.
- Modelado de lenguaje de dominio cientifico: continuar o evaluar la generacion de abstracts y pasajes tecnicos de estadistica y machine learning, donde el CPT ha desplazado la distribucion hacia ese vocabulario y estilo.
- Estudio del olvido catastrofico y del efecto del replay: comparar las respuestas del modelo en tareas generales frente a Qwen3-4B-Base para cuantificar cuanto conocimiento general se conserva con un 10% de replay y 2 epocas.
- Investigacion sobre seleccion de datos: el checkpoint sirve como referencia para validar si una seleccion de documentos distinta (tamano de ventana, mezcla de dominios) mejora la NLL en el mismo conjunto de validacion.
- Evaluacion de perplejidad como metrica de calidad de corpus: utilizar la NLL de 1.2388 nats/token como umbral para decidir si un nuevo corpus de stat.ML merece una ronda de CPT.
- Fine-tuning posterior de tareas estadisticas: partir de este modelo como inicializacion para tareas especificas (clasificacion de papers, extraccion de resultados experimentales) cuando se dispone de pocos datos etiquetados y se quiere un prior de dominio.
- Analisis de la relacion entre inferencia adicional en preentrenamiento y calidad final: emplear este modelo como control negativo en estudios que midan si generar texto intermedio antes de predecir tokens reduce la NLL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es la NLL de validacion de 1.2388 nats por token sobre el conjunto de validacion del dataset statML-arxiv.

| Metrica | Resultado | Fuente |
|---|---|---|
| Validation NLL (statML-arxiv) | 1.2388 nats/token | Model card del autor |
| MMLU | No disponible | - |
| HumanEval | No disponible | - |
| GSM8K | No disponible | - |

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 8 GB solo para pesos (4.022M parametros x 2 bytes), mas KV cache; con secuencia de 4096 tokens y batch moderado, el uso practico ronda los 10-12 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para inferencia con lotes grandes; suficiente una RTX 4090 24 GB o RTX A6000 48 GB para inferencia individual.
- Cabe en GPU de consumo: si, en RTX 4090 24 GB en bf16; en GPUs de 8-12 GB seria necesario cuantizar (no se publican variantes cuantizadas en el repositorio).
- Opciones de despliegue: transformers (biblioteca declarada), Text Generation Inference (tags `text-generation-inference` y `endpoints_compatible`), y en principio llama.cpp/Ollama si se convierte a GGUF, aunque el autor no proporciona pesos GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thoughtless.Qwen3-4B-Base.40M-iid.statML-arxiv.best (este) | 4.022M | 4096 en entrenamiento | CPT stat.ML, sin pensamientos | Apache 2.0 | Hugging Face (JackHsieh) |
| Qwen/Qwen3-4B-Base | aproximadamente 4B | no disponible en la informacion | Modelo base generalista multilingue | Apache 2.0 | Hugging Face (Qwen) |
| Variantes TRIP con pensamientos (mismo experimento) | 4.022M | 4096 | CPT stat.ML con predicciones intermedias | Apache 2.0 (segun el estudio) | No se referencian URLs concretas en la informacion disponible |

La comparativa se limita a la relacion con su modelo base y con el resto de variantes del mismo estudio; no se dispone de numeros de benchmarks para contrastar frente a modelos de terceros.

## Limitaciones y advertencias

- Es un checkpoint de investigacion: no ha pasado por etapas de alineacion (RLHF, DPO, SFT) y su calidad como asistente conversacional no esta evaluada.
- El modelo se ha entrenado exclusivamente con corpus en ingles; puede degradarse en otros idiomas.
- La ventana de entrenamiento es de 4096 tokens y el CPT se hace sobre una ventana de 40M tokens, por lo que el dominio esta muy sesgado hacia stat.ML de arXiv y puede producir texto con estilo y jerga academicos fuera de lugar en otras tareas.
- El replay del 10% mitiga pero no elimina el olvido catastrofico; se esperan regresiones en tareas generales respecto a Qwen3-4B-Base.
- Riesgo de alucinacion: es un modelo de lenguaje base sin mecanismos de verificacion; puede inventar citas, resultados numericos y referencias a articulos.
- No se documentan capacidades de tool calling ni de razonamiento multi-paso; no debe usarse en pipelines de agentes sin validacion adicional.
- La licencia Apache 2.0 permite uso comercial, pero la procedencia del modelo base (Qwen) y de los datasets impone comprobar los terminos de todos ellos antes de un uso productivo.
- La NLL de validacion de 1.2388 nats/token solo tiene sentido dentro del conjunto de validacion del estudio; no es comparable con metricas de modelos evaluados en otros corpus.
- No se publican cuantizaciones ni configuraciones de despliegue optimizadas; el rendimiento en produccion no esta caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/JackHsieh/Thoughtless.Qwen3-4B-Base.40M-iid.statML-arxiv.best
- Modelo base Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/JackHsieh/statML-arxiv.train-160M.test-20M
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.32B-tokens
- Paper TRIP: https://arxiv.org/abs/2612.05253
- Run de Weights & Biases: https://wandb.ai/latent-thoughts/prestar/runs/qmnvlea6
