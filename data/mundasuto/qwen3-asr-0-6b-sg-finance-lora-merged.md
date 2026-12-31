# mundasuto/Qwen3-ASR-0.6B-SG-Finance-LoRA-merged

## Resumen

Qwen3-ASR-0.6B-SG-Finance-LoRA-merged es un modelo de reconocimiento automatico del habla (ASR) derivado de Qwen/Qwen3-ASR-0.6B-hf, publicado por el usuario mundasuto en Hugging Face. Consiste en el modelo base de 0,6B parametros con un adaptador LoRA de aproximadamente 39 MB entrenado sobre datos financieros de Singapur y fusionado posteriormente en los pesos finales, de modo que se distribuye como un unico checkpoint en safetensors listo para usar con transformers.

El problema que aborda es la transcripcion de audio financiero en el contexto de Singapur: llamadas bancarias, notas de voz de gestores patrimoniales y reuniones con terminologia local (SORA, SGX, S-REIT, DPU, CPF, SRS, MAS Notice 626) mezclada con Singlish y con acentos de expatriados (britanico, indio, australiano, americano y europeo). El autor congela la torre de audio del modelo base para preservar el reconocimiento de acentos internacionales y entrena solo las capas que conectan sonido con palabras, lo que reduce el riesgo de sobreajuste al acento local.

Es relevante ahora porque los modelos ASR genericos tienden a fragmentar siglas financieras en letras sueltas (por ejemplo, CICT transcrito como "c i c t") y a degradar el rendimiento con acentos no nativos, mientras que los modelos especificos de Singlish disponibles publicamente no estan orientados a terminologia financiera. Este modelo propone un compromiso ligero (menos de 2,4 GB de VRAM, 21,1x tiempo real) con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR basado en Qwen3-ASR (transformers, pipeline automatic-speech-recognition) con adaptador LoRA fusionado; torre de audio congelada durante el entrenamiento |
| Parametros totales | 0,6B (segun el identificador del modelo base Qwen3-ASR-0.6B-hf; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo se distribuye en BF16; el autor menciona ejecucion en menos de 2,4 GB de VRAM) |
| Idiomas soportados | Ingles (en), con enfasis en ingles de Singapur, Singlish y acentos internacionales |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-ASR-0.6B-hf, un modelo de reconocimiento automatico del habla de 0,6B parametros. Sobre el se entrena un adaptador LoRA de unos 39 MB que posteriormente se fusiona en los pesos, dando lugar a un checkpoint unico en BF16. La decision tecnica clave es que la torre de audio del modelo base (model.audio_tower) permanece congelada: el adaptador solo modifica las capas que traducen representaciones acusticas a tokens de texto. Segun el autor, esto evita que el ajuste con acento de Singapur degrade el reconocimiento de acentos britanico, indio, australiano, americano y europeo.

El entrenamiento se realizo en una unica GPU de consumo (NVIDIA RTX 3090) y se evaluo en un benchmark propio denominado SGFinanceASRBench, con 620 clips repartidos en tres categorias: llamadas bancarias de Singapur, notas de voz financieras y ingles de expatriados. El autor reporta el uso de una lista de palabras (word list) como apoyo en la decodificacion para mejorar el reconocimiento de terminos financieros, aunque la model card no detalla la composicion exacta del dataset de entrenamiento, el numero de tokens ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Transcripcion de voz a texto (speech-to-text) en ingles, con soporte especifico para ingles de Singapur y Singlish (lah, leh, lor, kiasu).
- Reconocimiento de terminologia financiera de Singapur: SORA, CICT, MPACT, SGX, S-REIT, DPU, MAS Notice 626, FAA-N16, CPF, SRS y T-bill.
- Retencion de acentos internacionales de expatriados (britanico, indio, australiano, americano y europeo).
- Ejecucion local sin subida de audio a la nube, orientada a privacidad.
- Inferencia rapida: el autor reporta 21,1x tiempo real con el modelo fusionado, transcribiendo un minuto de audio en menos de 3 segundos.
- Compatibilidad con el pipeline automatic-speech-recognition de transformers y con endpoints compatibles.
- No se documentan capacidades de vision, audio generativo, tool calling, agentes ni razonamiento multi-paso; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en banca de Singapur: el modelo reconoce siglas de productos financieros locales (SORA, S-REIT, DPU) que los ASR genericos fragmentan en letras sueltas, lo que facilita el registro y la auditoria de conversaciones.
- Notas de voz de gestores patrimoniales: grabaciones breves con mezcla de Singlish y abreviaturas financieras se transcriben con un 7,94% de error reportado por el autor, adecuado para generar actas o resumenes internos.
- Cumplimiento normativo y auditoria: al ejecutarse en local con menos de 2,4 GB de VRAM, permite transcribir grabaciones sensibles (menciones a MAS Notice 626, FAA-N16) sin enviar audio a servicios en la nube.
- Equipos internacionales con acentos mixtos: la torre de audio congelada preserva el reconocimiento de acentos de expatriados, util en mesas de trading o soporte con personal britanico, indio o australiano.
- Procesamiento por lotes de archivos de audio: con 21,1x tiempo real en una sola GPU, un minuto de audio se transcribe en menos de 3 segundos, lo que permite procesar volumenes grandes de grabaciones en pipelines internos.
- Integracion en aplicaciones de transcripcion en tiempo real: el modelo es compatible con transformers y con endpoints compatibles, lo que simplifica su despliegue en servicios de subtitulado o asistencia en vivo para reuniones financieras.
- Generacion de datasets etiquetados: su rendimiento en terminologia financiera local lo hace util para preetiquetar corpus de audio financiero antes de una revision humana.

## Benchmarks y rendimiento

El autor publica resultados en su propio benchmark SGFinanceASRBench (620 clips, tres categorias). Los datos disponibles en la model card son:

| Prueba | Resultado reportado |
|---|---|
| Llamadas bancarias de Singapur | 15,36% de error (WER) |
| Notas de voz financieras de Singapur | 7,94% de error |
| Ingles de expatriados internacionales | 11,03% de error |
| Terminos financieros de Singapur reconocidos | 92,47% (344 de 372) |
| Velocidad | 21,1x tiempo real (modelo fusionado) |

El autor afirma que supera a OpenAI Whisper-Large-v3-Turbo (0,8B), a mjwong/whisper-large-v3-turbo-singlish y a Qwen3-ASR-0.6B sin ajustar en las tres categorias. No se dispone de resultados de benchmarks estandar independientes (como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR) ni de comparaciones verificadas por terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 2,4 GB segun el autor, con el modelo fusionado en BF16 y ejecucion local.
- GPU recomendadas: el autor menciona entrenamiento en una NVIDIA RTX 3090; para inferencia, cualquier GPU de consumo con al menos 2,4 GB de VRAM disponible es suficiente segun los datos reportados.
- Cabe en GPU de consumo: si, segun el autor, en tarjetas con 2,4 GB o mas de VRAM libre.
- Opciones de despliegue: transformers (pipeline automatic-speech-recognition) y endpoints compatibles; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 21,1x tiempo real con el modelo fusionado; un minuto de audio se transcribe en menos de 3 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-SG-Finance-LoRA-merged | 0,6B | No disponible | 15,36% / 7,94% / 11,03% de error en SGFinanceASRBench (autor) | Apache-2.0 | Hugging Face (113 descargas, 1 like) |
| OpenAI Whisper-Large-v3-Turbo | 0,8B | No disponible | Superado por el modelo segun el autor en las tres categorias | No disponible en la informacion | Disponible publicamente |
| mjwong/whisper-large-v3-turbo-singlish | No disponible | No disponible | Superado por el modelo segun el autor; fragmenta siglas financieras | No disponible en la informacion | Hugging Face |
| Qwen3-ASR-0.6B (base, sin ajustar) | 0,6B | No disponible | Superado por el modelo segun el autor en las tres categorias | No disponible en la informacion | Hugging Face |

Los datos comparativos proceden exclusivamente del benchmark y la model card del autor; no se han verificado de forma independiente.

## Limitaciones y advertencias

- El modelo esta orientado exclusivamente a ingles; no se documenta soporte para otros idiomas.
- El rendimiento reportado proviene de un benchmark propio del autor (SGFinanceASRBench) con 620 clips, sin validacion independiente; los porcentajes de error deben interpretarse con cautela.
- El uso de una lista de palabras (word list) como apoyo en la decodificacion implica que parte del rendimiento en terminos financieros depende de esa configuracion y no solo del modelo.
- La model card no detalla la composicion del dataset de entrenamiento, por lo que no se puede evaluar el riesgo de sesgo hacia vocabulario o patrones concretos de las muestras usadas.
- Riesgo de alucinacion en audio ruidoso o con acentos no representados en el entrenamiento; no hay datos publicados sobre robustez frente a ruido ambiental.
- La longitud de contexto y los tipos de cuantizacion no estan documentados.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-ASR-0.6B-hf debe verificarse por separado para confirmar compatibilidad de licencias en produccion.
- El recuento de parametros del repo no esta verificado; el tamano de 0,6B procede del identificador del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mundasuto/Qwen3-ASR-0.6B-SG-Finance-LoRA-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
- Repositorio del benchmark: https://github.com/scholarstree/sg-finance-asr-bench
- Proyecto hermano: https://github.com/scholarstree/sg-wealth-bench
- Entrada de blog: https://iampt.xyz/blog/sg-finance-asr-bench
- Coleccion en Hugging Face: https://huggingface.co/collections/mundasuto/singapore-financial-speech-asr-6b31d91afcb7fc2addec7e7c
- Licencia Apache-2.0: https://opensource.org/licenses/Apache-2.0
