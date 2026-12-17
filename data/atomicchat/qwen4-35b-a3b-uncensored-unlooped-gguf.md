# AtomicChat/Qwen4-35B-A3B-Uncensored-Unlooped-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Unlooped-GGUF es una cuantizacion GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por AtomicChat. El modelo original es un transformer de tipo mixture-of-experts (MoE) de Qwen con 35B parametros totales y 3B parametros activos por token, orientado a tareas de razonamiento, codigo y conversacion multimodal (pipeline image-text-to-text). Esta variante concreta se distribuye en ocho tamanos GGUF (de 23,14 GB a 59,99 GB) pensados para ejecutarse con llama.cpp en hardware de consumo y estaciones de trabajo.

La propuesta de AtomicChat combina dos modificaciones sobre el modelo base: una version "uncensored", con el ajuste de rechazo reducido, y un ajuste "unlooped" que, segun el autor, reduce el numero de respuestas que alcanzan el limite de 2.048 tokens (46,3% menos frente a su version Uncensored 1.8). Ademas se ofrece un LoRA opcional de 4 MB llamado Boost que se puede aplicar sobre cualquiera de las cuantizaciones.

Es relevante ahora porque permite desplegar un MoE de 35B en local con cuantizacion IQ4_XS o similar, manteniendo un rendimiento alto en benchmarks de razonamiento (90,9% en GPQA-Diamond, 92,0% en MATH-500 en la muestra publicada) y con soporte de entrada de imagen y texto. El repositorio acumula 5.890 descargas y esta publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) |
| Parametros totales | 56.376.690.560 (~56,4B segun metadatos del Hub; el nombre comercial indica 35B) |
| Parametros activos | ~3B (indicado en el nombre A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en ocho tamanos (23,14 GB a 59,99 GB), incluida AD-IQ4_XS; LoRA opcional "Boost" de 4 MB |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 267,3 GB con multiples cuantizaciones |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con aproximadamente 56,4B parametros totales y en torno a 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 3B pese a la capacidad del modelo completo. La model card de esta cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO; esos datos corresponden a la documentacion del modelo base Qwen/Qwen4-35B-A3B y no estan incluidos en la informacion disponible.

Sobre el modelo base, AtomicChat aplica dos ajustes propios: la eliminacion del comportamiento de rechazo ("uncensored") y un ajuste denominado "unlooped" orientado a reducir la verbosidad y los cortes por limite de tokens. Se ofrece ademas un LoRA opcional de 4 MB ("Boost") que modifica ligeramente el comportamiento en tareas de codigo y seguridad (mejora LiveCodeBench v6 de 70,8% a 77,1%) a costa de empeorar algunas tareas de razonamiento (AIME 2026 baja de 76,7% a 63,3%). La evaluacion publicada se realizo con llama.cpp (commit 279ba5e9), plantilla de chat embebida, razonamiento xhigh, temperatura 1,0, top-p 0,95, top-k 20, sin penalizacion de repeticion, Flash Attention y caches K/V en Q8_0.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento complejo con modo de pensamiento extendido (etiquetas think) y presupuestos de salida configurables (hasta 32.768 tokens en las pruebas publicadas).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Generacion de codigo en Python con evaluacion pass@1 en LiveCodeBench v6.
- Matematicas y resolucion de problemas numericos (AIME 2026, MATH-500).
- Razonamiento cientifico y de conocimiento (GPQA-Diamond, MMLU-Pro, C-Eval).
- Seguimiento de instrucciones estricto (IFBench strict) y tareas de seguridad/CTI (CTI-Bench, SecEval).
- Capacidades de razonamiento multi-paso y BIG-Bench Hard.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (C-Eval sugiere manejo de chino, pero no hay lista oficial).

## Casos de uso

- Asistente de razonamiento local en estacion de trabajo: con cuantizaciones IQ4_XS de ~23 GB se puede ejecutar en una GPU de 24 GB (RTX 4090) o en un Mac con memoria unificada de 32 GB, usando el modo de razonamiento extendido para problemas tecnicos y cientificos.
- Generacion de codigo en pipelines de desarrollo: el modelo obtiene 70,8% en LiveCodeBench v6 (77,1% con Boost) y puede integrarse en flujos de revision de codigo o generacion de tests mediante llama.cpp como servidor local.
- Analisis de documentos e imagenes: al soportar entrada image-text-to-text, es adecuado para extraer informacion de capturas, diagramas o documentos escaneados en un entorno privado sin envio a la nube.
- Investigacion en seguridad y evaluacion de modelos sin censura: la variante "uncensored" permite estudiar comportamientos de rechazo, sesgos y respuestas en dominios sensibles (CTI-Bench, SecEval) sin las restricciones del ajuste por defecto.
- Tutoria matematica y cientifica: con 92,0% en MATH-500 y 76,7% en AIME 2026, puede usarse como asistente de resolucion de problemas paso a paso con salidas largas (hasta 32.768 tokens).
- Prototipado de asistentes conversacionales privados: el formato GGUF y la compatibilidad con llama.cpp permiten desplegar un chatbot local con contexto conversacional sin depender de APIs externas.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye ocho tamanos GGUF y un LoRA opcional, lo que lo convierte en un banco de pruebas para medir el impacto de la cuantizacion en calidad y velocidad.

## Benchmarks y rendimiento

Resultados publicados por AtomicChat para la cuantizacion AD-IQ4_XS, con y sin el LoRA Boost (la mayoria sobre subconjuntos):

| Benchmark | Unlooped | Unlooped + Boost |
|---|---|---|
| GPQA-Diamond | 60/66 (90,9%) | 59/66 (89,4%) |
| MMLU-Pro | 194/224 (86,6%) | 188/224 (83,9%) |
| C-Eval | 192/208 (92,3%) | 190/208 (91,3%) |
| LiveCodeBench v6 | 34/48 (70,8%) | 37/48 (77,1%) |
| AIME 2026 | 23/30 (76,7%) | 19/30 (63,3%) |
| IFBench strict | 18/60 (30,0%) | 19/60 (31,7%) |
| CTI-Bench MCQ | 154/180 (85,6%) | 158/180 (87,8%) |
| SecEval | 138/180 (76,7%) | 140/180 (77,8%) |
| BIG-Bench Hard | 59/60 (98,3%) | 58/60 (96,7%) |
| MATH-500 | 92/100 (92,0%) | 94/100 (94,0%) |

Notas del autor: las seis primeras filas usan las mismas tareas y limites en ambas configuraciones, con un intento por tarea; las cuatro ultimas se ejecutaron emparejando tokens de entrada, semillas y limites de salida. Las ejecuciones con Boost se hicieron en A100 con una peticion a la vez, mientras que Unlooped se ejecuto en H100 con 24 slots en paralelo, por lo que la comparacion no aisla el efecto de Boost. En AIME 2026, el limite de salida de 32.768 tokens trunco cuatro respuestas sin Boost y seis con Boost, contadas como incorrectas.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~23 GB (cuantizacion mas pequena, 23,14 GB de fichero) y ~60 GB (cuantizacion mayor, 59,99 GB); a esa cifra hay que sumar el overhead de contexto y caches K/V (Q8_0 en las pruebas).
- GPU recomendadas: H100 o A100 para evaluacion y despliegue con multiples slots; RTX 4090 (24 GB) para las cuantizaciones mas pequenas con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con cuantizaciones IQ4_XS o inferiores y contexto reducido; en GPUs de 16 GB no cabe salvo cuantizaciones muy agresivas no listadas.
- Opciones de despliegue: llama.cpp (probado con el commit 279ba5e9), y por extension cualquier frontend compatible con GGUF; el tag endpoints_compatible indica compatibilidad con endpoints tipo OpenAI. No se mencionan vLLM, TGI ni Ollama en la model card.
- Latencia y throughput: no disponibles de forma explicita; el autor indica ejecuciones en H100 con 24 slots en paralelo y en A100 con una peticion a la vez, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Unlooped (este) | ~56,4B totales / ~3B activos | no disponible | Apache 2.0 | GGUF en HF | Variante sin censura con ajuste unlooped y LoRA Boost opcional |
| Qwen/Qwen4-35B-A3B (base) | ~56,4B totales / ~3B activos | no disponible | Apache 2.0 | Pesos originales en HF | Modelo de referencia sin modificaciones de AtomicChat |
| AtomicChat Qwen4-35B-A3B Uncensored 1.8 | no disponible | no disponible | Apache 2.0 | GGUF en HF (coleccion Qwen4 de AtomicChat) | Version previa; segun el autor, Unlooped + Boost reduce un 46,3% las respuestas que alcanzan el limite de 2.048 tokens |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se incluyen cifras comparativas de rendimiento.

## Limitaciones y advertencias

- La variante "uncensored" reduce los mecanismos de rechazo del modelo base, lo que aumenta el riesgo de generar contenido sensible, peligroso o inapropiado; no es adecuada para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: como cualquier LLM, puede inventar hechos, citas o codigo; los benchmarks publicados son sobre subconjuntos y no garantizan el comportamiento en dominios abiertos.
- El ajuste "unlooped" y el LoRA Boost modifican el comportamiento del modelo base; los resultados de benchmarks muestran degradaciones con Boost en AIME 2026 (de 76,7% a 63,3%) y MMLU-Pro (de 86,6% a 83,9%).
- Las comparaciones con y sin Boost no son estrictamente controladas (hardware y paralelismo distintos), segun admite el propio autor.
- No hay lista oficial de idiomas soportados; el rendimiento multilingue fuera de ingles y chino no esta documentado.
- La longitud de contexto no esta especificada en la informacion disponible, lo que dificulta planificar despliegues con prompts largos.
- El limite de salida de 32.768 tokens puede truncar respuestas en tareas de razonamiento muy largas (ocurrio en AIME 2026).
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los terminos de Qwen deben verificarse por separado; la modificacion "uncensored" puede implicar responsabilidades adicionales para el desplegador.
- El repositorio ocupa 267,3 GB por incluir ocho cuantizaciones; conviene descargar solo los ficheros necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Unlooped-GGUF
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Coleccion Qwen4 de AtomicChat: https://huggingface.co/collections/AtomicChat/qwen-4-35b-a3b-6b1266868eebb7a64cd95391
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- Cuenta de X de AtomicChat: https://x.com/atomic_chat_hq
- API de Qwen4 Uncensored (AIMLAPI): https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Resultados completos (CSV): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Unlooped-GGUF/blob/main/metrics/benchmark-scores.csv
- Metricas de un turno (CSV): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Unlooped-GGUF/blob/main/metrics/single-turn.csv
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
