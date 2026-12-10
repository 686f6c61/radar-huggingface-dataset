# lopentu/SmolLM-Chinese-180M-DottedWSD

## Resumen

SmolLM-Chinese-180M-DottedWSD es un ajuste fino (fine-tune) del modelo base Mxode/SmolLM-Chinese-180M, un transformer decoder de 176,6 millones de parametros derivado de la familia SmolLM. Lo desarrolla el usuario lopentu y esta orientado a una tarea muy concreta: el etiquetado de sentidos lexicos (word sense disambiguation, WSD) mediante el esquema DottedWSD, dentro del ecosistema del proyecto CwnSenseTagger y del trabajo de Chen, Lian y Hsieh (2026).

A pesar de estar etiquetado en el Hub como `text-classification`, el checkpoint es un modelo decoder entrenado con un tokenizador personalizado, no un encoder. Segun la propia model card, no ha sido probado con la version 1.0 del paquete CwnSenseTagger, que esta pensada para checkpoints encoder; para reproducir los experimentos hay que usar el repositorio `lopentu/dotted-wsd-public`, que incluye los tokenizadores adaptados.

Su relevancia es acotada y experimental: es un modelo pequeno (176 millones de parametros, repo de 0,7 GB) con licencia GPL-3.0, pensado para investigacion en desambiguacion de sentidos en chino, no como modelo generativo de proposito general. Los datos publicados de evaluacion se limitan a perdida y exactitud sobre un conjunto de validacion no especificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (derivado de SmolLM; familia Llama segun tags) |
| Parametros totales | 176.636.544 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32/fp16) |
| Idiomas soportados | no disponible (el modelo base esta orientado al chino) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors |
| Tarea declarada | text-classification (etiquetado de sentidos DottedWSD) |
| Modelo base | Mxode/SmolLM-Chinese-180M |
| Tamano del repo | 0,7 GB |
| Libreria | transformers 4.46.2 |
| Fecha de creacion | 2024-11-12 |

## Arquitectura y entrenamiento

El modelo parte de Mxode/SmolLM-Chinese-180M, un decoder transformer de 176,6 millones de parametros de la familia SmolLM adaptado al chino. Sobre esa base se realizo un ajuste fino supervisado con el Trainer de Hugging Face para la tarea de etiquetado de sentidos DottedWSD, empleando un tokenizador personalizado que no se distribuye en este repositorio sino en el codigo de `lopentu/dotted-wsd-public`.

Los hiperparametros documentados son: learning rate 5e-05, batch total 512 (batch 32 con acumulacion de gradientes de 16), optimizador adamw_8bit con betas (0,9; 0,999), scheduler coseno con warmup del 10 %, semilla 42 y 3 epocas (2310 pasos). El conjunto de entrenamiento no se especifica en la model card ("None dataset"). No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa; las etiquetas de razonamiento tipo think no aparecen en la informacion disponible.

## Capacidades

- Etiquetado de sentidos lexicos (word sense disambiguation) segun el esquema DottedWSD, que asigna a cada palabra un identificador de sentido y una definicion con probabilidad asociada.
- Clasificacion a nivel de token/palabra sobre texto chino segmentado y etiquetado morfologicamente (el ecosistema CwnSenseTagger usa segmentacion CKIP).
- Integracion con el codigo de investigacion de `lopentu/dotted-wsd-public` para reproducir experimentos academicos.
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, vision, audio, tool calling ni comportamiento agentico.
- Capacidades multilingues: no documentadas; el modelo base esta orientado al chino.
- No dispone de modo de razonamiento explicito ni de etiquetas think.

## Casos de uso

- Desambiguacion de sentidos en corpus chinos: dado un texto segmentado y etiquetado con POS, el modelo asigna el sentido correcto a cada palabra, util para construir anotaciones lexicas a escala en linguistica computacional.
- Investigacion en procesamiento del lenguaje natural: reproduccion de los experimentos de Chen, Lian y Hsieh (2026) usando los tokenizadores y el codigo de `lopentu/dotted-wsd-public`, comparando el rendimiento de un decoder pequeno frente a encoders BERT.
- Construccion de recursos lexicos anotados: etiquetado masivo de corpus para poblar bases de datos de sentidos (por ejemplo, al estilo Chinese WordNet) con probabilidades por sentido.
- Evaluacion comparativa de arquitecturas para WSD: usar este checkpoint como referencia decoder de 176 millones de parametros frente al checkpoint encoder por defecto del paquete CwnSenseTagger.
- Filtrado y normalizacion semantica en pipelines de busqueda en chino: asignar sentidos a terminos de consulta para desambiguar coincidencias lexicas antes de la recuperacion.
- Prototipado academico de bajo coste: al ocupar 0,7 GB y 176 millones de parametros, puede ejecutarse en una unica GPU de consumo para experimentos docentes o de validacion de hipotesis.

## Benchmarks y rendimiento

Los unicos datos publicados son los de validacion durante el entrenamiento (model-index sin resultados adicionales):

| Metrica | Epoca 1 (paso 770) | Epoca 2 (paso 1540) | Epoca 3 (paso 2310) |
|---|---|---|---|
| Training loss | 0,1838 | 0,1299 | 0,0685 |
| Validation loss | 0,1804 | 0,1558 | 0,2044 |
| Accuracy | 0,9284 | 0,9373 | 0,9358 |

El mejor punto en validacion es la epoca 2 (loss 0,1558, accuracy 0,9373); en la epoca 3 la perdida de validacion sube a 0,2044, lo que sugiere sobreajuste. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,7 GB de pesos mas overhead de activaciones; en fp16 o bf16, en torno a 0,35 GB. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien A100/H100 si se procesan lotes grandes.
- Cabe en GPU de consumo: si, practicamente en todas las modernas, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: transformers (version usada en entrenamiento, 4.46.2), text-embeddings-inference segun los tags del Hub; llama.cpp u Ollama requeririan conversion a GGUF, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| lopentu/SmolLM-Chinese-180M-DottedWSD | 176,6 M | no disponible | WSD DottedWSD (decoder) | GPL-3.0 | Este modelo; accuracy de validacion 0,9373 |
| lopentu/google-bert-bert-base-chinese-DottedWSD | no disponible (BERT-base, ~110 M) | no disponible | WSD DottedWSD (encoder) | no disponible | Checkpoint por defecto de CwnSenseTagger; probado con el paquete |
| Mxode/SmolLM-Chinese-180M | 176,6 M | no disponible | Modelo base de lenguaje en chino | no disponible | Base sin ajuste para WSD |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Model card incompleta: las secciones de descripcion, usos previstos, limitaciones y datos de entrenamiento indican "More information needed"; el conjunto de entrenamiento figura como "None dataset".
- No probado con CwnSenseTagger 1.0: al ser un decoder con tokenizador personalizado, requiere el codigo y los tokenizadores de `lopentu/dotted-wsd-public`.
- Sobreajuste probable: la perdida de validacion empeora en la tercera epoca (0,2044 frente a 0,1558), por lo que el checkpoint final no es el mejor en validacion.
- Licencia GPL-3.0: impone obligaciones de copyleft; conviene revisar su compatibilidad antes de integrarlo en productos propietarios.
- Sesgos conocidos: no documentados, pero al derivar de un modelo entrenado principalmente en chino puede heredar sesgos del corpus base.
- Riesgo de alucinacion: no evaluado; el uso previsto es clasificacion de sentidos, no generacion abierta.
- Idiomas y contexto: sin datos publicados; no se recomienda asumir soporte multilingue ni ventanas de contexto largas.
- Trazabilidad limitada: 5 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lopentu/SmolLM-Chinese-180M-DottedWSD
- Modelo base: https://huggingface.co/Mxode/SmolLM-Chinese-180M
- Repositorio de experimentos y tokenizadores: https://github.com/lopentu/dotted-wsd-public
- Paquete CwnSenseTagger: https://github.com/lopentu/CwnSenseTagger
- Documentacion de CwnSenseTagger: https://lopentu.github.io/CwnSenseTagger/
- Checkpoint encoder por defecto: https://huggingface.co/lopentu/google-bert-bert-base-chinese-DottedWSD
- Articulo de referencia (Chen, Lian & Hsieh, 2026): https://doi.org/10.1017/nlp.2026.10033
