# devika-tiwari/gpt2_small_expandedbabyLM_100M_wh_word_50percent_43

## Resumen

`gpt2_small_expandedbabyLM_100M_wh_word_50percent_43` es un ajuste fino (fine-tuning) del modelo GPT-2 Small, publicado por el usuario devika-tiwari en Hugging Face. Por el nombre se deduce que forma parte de una línea de experimentos sobre BabyLM, un corpus de aproximadamente 100 millones de palabras disenado para estudiar la adquisicion del lenguaje con datos limitados, y que incorpora alguna variante relacionada con palabras "wh" (interrogativas: who, what, where, when, why, how) al 50 por ciento. La model card, generada automaticamente por el Trainer de Hugging Face, no aporta descripcion funcional ni procedencia del dataset base.

El modelo es un transformer decoder-only de la familia GPT-2 Small (arquitectura estandar de 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion, con unos 124 millones de parametros). Se ha entrenado durante 20 epocas con un learning rate de 1e-4, batch de 256 y semilla 43, alcanzando una perdida de validacion minima de 3,4967 en la epoca 6. El repositorio ocupa 4,5 GB, lo que sugiere pesos en formato PyTorch junto con posibles checkpoints intermedios.

Se trata de un artefacto de investigacion academica, no de un modelo listo para produccion. No hay informacion sobre licencia, idiomas, pipeline de uso ni evaluaciones estandar (benchmarks), por lo que su interes es principalmente como material reproducible dentro de estudios de entrenamiento con datos limitados tipo BabyLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 Small) |
| Parametros totales | Aproximadamente 124 millones (GPT-2 Small) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (valor tipico de GPT-2 Small; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (no se mencionan pesos GGUF ni cuantizados) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch (checkpoint de Trainer); otros formatos no disponibles |

## Arquitectura y entrenamiento

La arquitectura corresponde a GPT-2 Small: un transformer decoder-only con atencion causal multi-cabeza, normalizacion de capa previa y embeddings posicionales aprendidos. El ajuste fino se realizo con Transformers 4.30.2, PyTorch 2.11.0+cu130, Datasets 4.1.1 y Tokenizers 0.13.3. Los hiperparametros declarados son learning rate 1e-4, Adam con betas (0,9, 0,999) y epsilon 1e-8, scheduler lineal con 4000 pasos de warmup, batch de 256 en entrenamiento y evaluacion, 20 epocas y semilla 43.

No se especifica el dataset de entrenamiento ("unknown dataset" en la model card), aunque el nombre del modelo apunta a una variante del corpus BabyLM de 100 millones de palabras con un filtrado o seleccion del 50 por ciento centrada en palabras interrogativas "wh". Tampoco se documentan tecnicas de RLHF, DPO ni innovaciones de decodificacion. La unica metrica reportada es la perdida de validacion, con un minimo de 3,4967 en la epoca 6 y un posterior sobreajuste (la perdida de validacion sube a 3,6329 en la epoca 9 mientras la de entrenamiento sigue bajando).

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano del modelo (124 millones de parametros).
- Modelado del lenguaje y continuacion de texto en el dominio del corpus de entrenamiento.
- Posible sensibilidad a estructuras interrogativas ("wh-words") por el sesgo del dataset, si bien no hay evaluacion que lo confirme.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No se documenta modo de razonamiento explicito ni capacidades de vision o audio.

## Casos de uso

- Investigacion sobre adquisicion del lenguaje con datos limitados: el modelo sirve como punto de comparacion en experimentos BabyLM para medir el efecto de filtrar el corpus por palabras interrogativas.
- Reproduccion de experimentos de ajuste fino: los hiperparametros y la semilla estan documentados, lo que permite replicar el entrenamiento y analizar la curva de perdida.
- Analisis de sobreajuste en corpus pequenos: la divergencia entre perdida de entrenamiento y validacion a partir de la epoca 6 es un caso de estudio util para tecnicas de regularizacion.
- Generacion de texto controlada en dominios acotados: util para probar continuaciones de frases con estructura interrogativa en entornos de laboratorio.
- Baseline en tareas de evaluacion linguistica (sintaxis, concordancia, preguntas): puede emplearse como referencia de un modelo pequeno entrenado con datos reducidos.
- Docencia y practicas: ejemplo didactico de pipeline de entrenamiento con Trainer de Hugging Face, incluyendo configuracion de scheduler y warmup.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor contiene una lista de resultados vacia. La unica metrica reportada es la perdida de validacion durante el entrenamiento:

| Epoca | Paso | Perdida de entrenamiento | Perdida de validacion |
|---|---|---|---|
| 1 | 4745 | 3,7567 | 4,1753 |
| 2 | 9490 | 3,4287 | 3,6580 |
| 3 | 14235 | 3,2936 | 3,5163 |
| 4 | 18980 | 3,2168 | 3,6038 |
| 5 | 23725 | 3,1579 | 3,5596 |
| 6 | 28470 | 3,1090 | 3,4967 |
| 7 | 33215 | 3,0759 | 3,5730 |
| 8 | 37960 | 3,0397 | 3,6241 |
| 9 | 42705 | 3,0139 | 3,6329 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 500 MB para los pesos, mas overhead de activaciones y contexto (tipicamente menos de 2 GB en total).
- VRAM estimada en FP16: aproximadamente 250 MB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); tambien cabe en CPU para inferencia de baja latencia.
- Cabe holgadamente en GPU consumer, incluidas GPUs de gama baja con 4 GB o menos.
- Opciones de despliegue: PyTorch nativo con Transformers, llama.cpp u Ollama si se convierte a GGUF, y vLLM o TGI para servir en lote (aunque el modelo es demasiado pequeno para aprovechar optimizaciones de gran escala).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, la generacion en GPU consumer deberia ser de decenas a cientos de tokens por segundo, pero no hay medicion oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gpt2_small_expandedbabyLM_100M_wh_word_50percent_43 | ~124 M | 1024 (tipico, no confirmado) | No disponible | Hugging Face |
| GPT-2 Small (OpenAI) | 124 M | 1024 | MIT | Hugging Face, OpenAI |
| GPT-2 Medium (OpenAI) | 355 M | 1024 | MIT | Hugging Face, OpenAI |
| Modelos BabyLM de referencia (p. ej. variantes GPT-2/BabyBERTa) | 100 M - 400 M | Variable | Variable | Hugging Face |

La comparacion de rendimiento no esta disponible porque este modelo no publica benchmarks. Frente a GPT-2 Small original, la diferencia principal es el ajuste sobre un corpus reducido tipo BabyLM y la posible especializacion en estructuras interrogativas; frente a GPT-2 Medium, este modelo es mas pequeno y con menor capacidad general.

## Limitaciones y advertencias

- Model card incompleta: no se documentan dataset, procedencia, licencia ni usos previstos.
- Licencia no disponible: no se puede garantizar el uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- Riesgo elevado de alucinacion y de texto incoherente por el tamano reducido (124 M) y el entrenamiento sobre un corpus limitado.
- Sobreajuste visible: la perdida de validacion aumenta a partir de la epoca 6, lo que sugiere que los pesos finales no son los optimos.
- Idiomas soportados desconocidos; probablemente limitado al ingles del corpus BabyLM.
- Longitud de contexto no confirmada en la model card; asumir 1024 tokens como maximo.
- Sin evaluaciones estandar (MMLU, HumanEval, GSM8K): no hay evidencia de capacidades de razonamiento, codigo o matematicas.
- No apto para produccion sin una evaluacion previa exhaustiva y sin aclaracion de licencia.
- Posibles sesgos heredados del corpus de entrenamiento, no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devika-tiwari/gpt2_small_expandedbabyLM_100M_wh_word_50percent_43
- Perfil del autor: https://huggingface.co/devika-tiwari
- Proyecto BabyLM (referencia del nombre del modelo): https://babylm.github.io/
- GPT-2 original (OpenAI): https://huggingface.co/openai-community/gpt2
