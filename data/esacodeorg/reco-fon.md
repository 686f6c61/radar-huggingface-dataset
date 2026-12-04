# esacodeorg/reco-fon

## Resumen

reco-fon es un modelo de reconocimiento automatico del habla (ASR) especializado en fon, una lengua del grupo gbe hablada principalmente en Benin y Nigeria. Lo desarrolla esacodeorg, una organizacion centrada en recursos linguisticos para lenguas africanas, y se distribuye bajo licencia CC-BY-SA-4.0 con acceso restringido en Hugging Face. El modelo parte de facebook/w2v-bert-2.0, un modelo preentrenado auto-supervisado de Meta, y lo afina para transcripcion de voz en fon.

La relevancia del modelo reside en cubrir una lengua de bajos recursos practicamente ausente en los sistemas ASR comerciales. Al heredar la arquitectura W2V-BERT 2.0, aprovecha representaciones acusticas preentrenadas sobre miles de horas de audio multilingue y las adapta a un dominio linguistico especifico con un conjunto de datos supervisado mucho mas pequeno. El repositorio ocupa 4,9 GB, coherente con un modelo de aproximadamente 600 millones de parametros en precision fp32.

La informacion publica disponible es limitada: no se detallan el volumen de datos de afinamiento, los resultados de evaluacion ni las condiciones exactas de acceso mas alla de que el modelo esta restringido (gated). Esta ficha refleja unicamente los datos verificables de la model card y de la informacion del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | W2V-BERT 2.0 (transformer convolucional + atencion, preentrenamiento auto-supervisado) |
| Parametros totales | no disponible (el repo de 4,9 GB sugiere ~600 M en fp32, dato no confirmado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el encoder W2V-BERT 2.0 procesa ventanas de audio de ~30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | fon |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en facebook/w2v-bert-2.0, un encoder que combina un front-end convolucional con capas de atencion tipo transformer y que se preentreno de forma auto-supervisada sobre audio sin etiquetar de gran escala (el preentrenamiento original de W2V-BERT 2.0 emplea cientos de miles de horas de audio multilingue). Sobre esa base, esacodeorg realiza un afinamiento supervisado para la tarea de reconocimiento del habla en fon, lo que implica anadir una cabeza de clasificacion CTC o seq2seq sobre las representaciones del encoder y ajustar los pesos con pares audio-transcripcion.

No se especifican en la informacion disponible el numero de horas de audio de afinamiento, la composicion del corpus, ni si se aplicaron tecnicas de aumento de datos, regularizacion o decodificacion con modelo de lenguaje. Tampoco se documenta si hubo etapas de ajuste fino adicionales o validacion cruzada. La unica innovacion tecnica atribuible es la herencia del preentrenamiento auto-supervisado de W2V-BERT 2.0, que permite obtener un ASR funcional en una lengua de bajos recursos con una fraccion del audio etiquetado que requeriria un entrenamiento desde cero.

## Capacidades

- Reconocimiento automatico del habla (transcripcion audio a texto) en lengua fon.
- Procesamiento de audio de entrada mediante el pipeline `automatic-speech-recognition` de Hugging Face Transformers.
- Modelo mono-tarea y mono-idioma: no se documentan capacidades de traduccion, diarizacion ni identificacion de hablante.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.
- No se documenta modo de razonamiento (thinking mode), vision ni audio generativo.
- Capacidades multilingues: limitadas a fon segun la model card.

## Casos de uso

- Transcripcion de entrevistas y testimonios en fon: el modelo permite convertir grabaciones de campo en texto para investigacion linguistica y archivo, sustituyendo la transcripcion manual en una lengua con pocos transcriptores disponibles.
- Subtitulado de contenido audiovisual en fon: util para radios comunitarias, television regional y creadores de contenido que emiten en esta lengua y necesitan subtitulos para accesibilidad.
- Digitalizacion de archivos orales: bibliotecas y archivos sonoros pueden indexar colecciones de audio en fon generando transcripciones buscables.
- Atencion ciudadana y servicios publicos en Benin y Nigeria: integracion en sistemas de informacion que atienden a poblacion hablante de fon, con transcripcion para registro o derivacion.
- Investigacion en linguistica computacional: base para estudios de fonetica, morfologia y variacion dialectal del fon, y punto de partida para modelos de traduccion o sintesis de voz en la misma lengua.
- Educacion y aprendizaje de lenguas: generacion de transcripciones de material didactico en fon para plataformas de aprendizaje.
- Preservacion linguistica: contribucion a la documentacion de una lengua de bajos recursos con recursos digitales escasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; para un modelo de ~600 M de parametros, la inferencia en fp32 requiere del orden de 2,5-3 GB de VRAM, y en fp16 alrededor de 1,5 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas. Por tamano, cabria en GPUs de consumo como RTX 3060, RTX 4060 o superiores; para lotes grandes o baja latencia, A100 o H100.
- Cabe en GPU de consumo: probablemente si, dado el tamano del repositorio, aunque no hay datos oficiales.
- Opciones de despliegue: al ser un modelo Transformers con pesos safetensors, puede servirse con la pipeline de `transformers`, con Text Generation Inference no aplica (es ASR), y con servidores de inferencia compatibles como vLLM (soporte ASR limitado) o implementaciones propias. No se documenta soporte de llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| esacodeorg/reco-fon | no disponible (~600 M estimado) | ventana de ~30 s (heredada) | fon | CC-BY-SA-4.0 | gated en Hugging Face |
| facebook/w2v-bert-2.0 | ~600 M | ventana de ~30 s | multilingue (preentrenado) | CC-BY-NC-4.0 | publico |
| whisper-small | ~244 M | 30 s | multilingue (99 idiomas) | MIT | publico |

La comparacion con Whisper es relevante porque, aunque Whisper cubre muchas lenguas, el fon no figura entre sus idiomas soportados de forma explicita, lo que justifica un modelo especializado como reco-fon. Frente a su modelo base, reco-fon anade la tarea supervisada de transcripcion en fon pero pierde la cobertura multilingue. No se dispone de otros modelos ASR especificos de fon en la informacion proporcionada para una comparacion mas directa.

## Limitaciones y advertencias

- Acceso restringido: el modelo es gated y requiere aceptar condiciones en Hugging Face antes de descargarlo; esto condiciona su uso en produccion y su redistribucion.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribucion y obliga a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- Cobertura limitada a fon: no transcribe otras lenguas ni variedades dialectales no representadas en el ajuste fino.
- Sin datos de evaluacion publicados: no es posible estimar la tasa de error (WER/CER) ni comparar su calidad con alternativas.
- Riesgo de alucinacion y errores de transcripcion: como todo modelo ASR, puede generar texto plausible pero incorrecto, especialmente con ruido de fondo, acentos no vistos o vocabulario tecnico.
- Sesgos potenciales: el corpus de afinamiento no esta documentado, por lo que se desconocen sesgos de genero, edad, region o registro.
- Sin garantias de robustez en produccion: la ausencia de documentacion sobre datos, validacion y limitaciones hace recomendable una evaluacion propia antes de desplegarlo.
- Fecha de creacion futura (2026-12-01) en los metadatos: conviene verificar la vigencia y el estado del repositorio antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/esacodeorg/reco-fon
- Modelo base: https://huggingface.co/facebook/w2v-bert-2.0
- Repositorio de la organizacion: https://huggingface.co/esacodeorg
