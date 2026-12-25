# llm-jp/llm-jp-live-v1

## Resumen

LLM-jp-Live-v1 es un modelo de dialogo por voz en japones con arquitectura full-duplex, es decir, capaz de escuchar la voz del usuario y generar texto y audio de forma simultanea en intervalos de 80 milisegundos. Lo desarrolla el proyecto LLM-jp, una iniciativa academica japonesa, y se construye sobre tres piezas fijas: el LLM LLM-jp-4-8B-Instruct (unos 8.000 millones de parametros), el encoder de Whisper large-v3 (unos 600 millones) y el codec de audio Mimi de Kyutai. El repositorio solo contiene las partes entrenadas, aproximadamente 958 millones de parametros en BF16 (1,9 GB), que incluyen LoRA sobre las 32 capas del LLM, un conector de dos capas, embeddings para el audio del sistema y un Depth Transformer de 6 capas.

La relevancia del modelo radica en que resuelve la gestion del turno de palabra sin segmentacion externa: el propio modelo decide cuando responder, cuando emitir un token de silencio, cuando detenerse si le interrumpen y cuando retomar si el usuario calla. Esto lo diferencia de los pipelines clasicos de ASR + LLM + TTS, que requieren deteccion de actividad vocal y no soportan solapamiento real. El modelo esta en fase de prototipo y solo soporta japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM transformer (LLM-jp-4-8B-Instruct congelado) + LoRA + conector + Depth Transformer de 6 capas + encoder Whisper large-v3 + codec Mimi |
| Parametros totales | 958.494.770 (pesos entrenados en el repo); el sistema completo incluye unos 8.000 millones del LLM base y unos 600 millones del encoder de Whisper, no incluidos en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana de tokens; el encoder de audio opera con ventana de 30 segundos con solapamiento de unos 3 segundos (reajuste cada 27 segundos) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 (con componentes derivados de Moshi bajo CC BY 4.0) |
| Formato de pesos | safetensors (model.safetensors, BF16, ~1,9 GB) |

## Arquitectura y entrenamiento

El modelo procesa en cada paso de 80 ms: (1) el encoder de Whisper large-v3 codifica el audio del usuario usando solo el audio pasado, con ventana de 30 s y solapamiento de ~3 s al reajustar; (2) un conector de dos capas totalmente conectadas y normalizacion alinea la salida del encoder con la dimension de entrada del LLM; (3) el LLM recibe el audio del usuario, el texto previo del sistema y el audio previo del sistema, y emite un token de texto (o un token de silencio si no toca hablar); (4) un Depth Transformer de 6 capas genera 8 niveles de codigos de audio a partir de la salida de capas intermedias del LLM y del texto; (5) el codec Mimi reconstruye audio a 24 kHz. El LLM base y Whisper permanecen congelados; se entrena LoRA (rank 64 en las 32 capas, ~168 M de parametros), el conector (~37,8 M), los embeddings del audio del sistema (~67,1 M) y el Depth Transformer (~686 M, inicializado desde Moshi).

El entrenamiento tiene cuatro fases: la fase 1 (5.000 h de ReazonSpeech y 4.040 h de instrucciones y preguntas sinteticas) ensena a conectar audio de entrada con el LLM; la fase 2 (~3,2 millones de dialogos sinteticos multi-turno) ensena a alinear la respuesta textual con la linea temporal de 80 ms y a generar voz; la fase 3 (8.770 h de dialogos full-duplex multi-hablante, 5.378 h con voz de sistema de un solo hablante y 167 h de LLM-jp-Zoom1) ensena solapamiento, interrupciones y coletillas; la fase 4 aplica RL sobre el momento de hablar con ~306.000 escenas extraidas de la fase 3. Los guiones sinteticos se generaron con Gemma 4 31B, la voz con Qwen3-TTS y FireRedTTS-2 (este ultimo afinado con LLM-jp-Zoom1), con conversion de voz RVC via Applio y colocacion de pausas y solapamientos con vap_jp_kyoto. La voz del sistema es ficticia, aprendida de sintesis y no de grabaciones reales.

## Capacidades

- Dialogo por voz full-duplex en japones con pasos de 80 ms, sin necesidad de segmentacion externa de turnos.
- Generacion simultanea de texto y audio del sistema.
- Gestion de interrupciones: el modelo puede detener su emision cuando el usuario habla encima.
- Coletillas y retoma: emite tokens de silencio cuando no toca hablar y retoma si el usuario calla.
- Comprension de instrucciones y preguntas habladas en japones (heredada del LLM-jp-4-8B-Instruct via LoRA).
- Capacidad de respuesta conversacional multi-turno.
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- No se documenta vision ni procesamiento de audio de entrada mas alla del reconocimiento de voz.

## Casos de uso

- Atencion al cliente telefonica en japones: el modelo gestiona conversaciones multi-turno con solapamiento natural y puede interrumpirse si el cliente aclara o corrige, algo que los pipelines ASR+LLM+TTS no permiten sin deteccion de actividad vocal adicional.
- Asistentes de voz para dispositivos de escritorio o automocion en japon: el bucle de 80 ms y la capacidad de retomar tras silencios encajan con interfaces conversacionales de baja latencia.
- Sistemas de kiosco o mostrador con atencion en japones: el modelo admite coletillas e interrupciones, lo que reduce la sensacion de robot y mejora la experiencia en entornos con ruido moderado.
- Investigacion en dialogo hablado full-duplex: sirve como base reproducible (codigo en GitHub y paper en SLUD 2026) para estudiar politicas de turno, RL sobre timing y arquitecturas LLM+codec.
- Prototipos de agentes conversacionales con control de turno: puede integrarse en entornos donde se necesite que el sistema ceda la palabra o la tome segun el contexto, aunque sin tool calling nativo.
- Evaluacion comparativa de modelos de dialogo hablado en japones: el modelo participa en Spoken Dialogue Arena, Full-Duplex-Bench-JA y llm-jp-eval, lo que facilita usarlo como referencia en estudios academicos.
- Generacion de datos sinteticos de dialogo hablado: el pipeline de entrenamiento descrito (Gemma 4 31B para guiones, Qwen3-TTS y FireRedTTS-2 para voz, RVC para conversion) es reutilizable para crear corpus japoneses full-duplex.

## Benchmarks y rendimiento

La model card remite a GitHub (README y EVALUATION.md) para los resultados detallados de Spoken Dialogue Arena, Full-Duplex-Bench-JA con interrupciones y llm-jp-eval. El unico dato numerico publicado en la informacion disponible es la media de llm-jp-eval en texto: 0.519 para el LLM base y 0.442 para LLM-jp-Live-v1. No se han publicado en la informacion disponible el resto de resultados numericos de benchmarks.

| Benchmark | LLM-jp-4-8B-Instruct | LLM-jp-Live-v1 |
|---|---|---|
| llm-jp-eval (media, texto) | 0.519 | 0.442 |
| Spoken Dialogue Arena | no disponible | no disponible |
| Full-Duplex-Bench-JA | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos entrenados del repo ocupan ~1,9 GB en BF16; sumando el LLM base de ~8.000 millones de parametros (~16 GB en BF16) y el encoder de Whisper large-v3 (~1,2 GB en BF16), el sistema completo necesita del orden de 20 GB en BF16. Con cuantizacion del LLM a 8 bits o 4 bits el requisito baja, pero no se documentan recetas de cuantizacion para este modelo.
- GPU recomendadas: A100 40 GB o H100 para ejecucion holgada en BF16; una RTX 4090 de 24 GB es el limite practico para BF16 con el sistema completo, y no hay datos publicados de latencia sobre esa configuracion.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16 justo; en GPUs de 16 GB o menos no cabe sin cuantizar el LLM base, y no hay recetas oficiales.
- Opciones de despliegue: el modelo no funciona con `moshi.server`; hay que usar el codigo de inferencia del repositorio de GitHub (https://github.com/llm-jp/llm-jp-live-v1). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el bucle de inferencia esta disenado para pasos de 80 ms; no se publican cifras de latencia por paso ni throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Full-duplex |
|---|---|---|---|---|---|
| LLM-jp-Live-v1 | 958 M entrenados + ~8 B LLM base + ~600 M encoder | Ventana de audio de 30 s con solapamiento de ~3 s | japones | Apache 2.0 (con derivados CC BY 4.0 de Moshi) | Si, pasos de 80 ms |
| Moshi (kyutai/moshiko-pytorch-bf16) | no disponible en la informacion | no disponible | no disponible | CC BY 4.0 | Si (modelo de referencia del que deriva el Depth Transformer) |
| LLM-jp-4-8B-Instruct | ~8 B | no disponible | japones | no disponible en la informacion | No (solo texto) |

Moshi es el modelo de referencia en dialogo full-duplex y comparte arquitectura de Depth Transformer y codec Mimi; LLM-jp-Live-v1 lo adapta al japones e integra un LLM japones en lugar de un backbone propio. LLM-jp-4-8B-Instruct es el LLM base y sirve como referencia de rendimiento en texto (0.519 frente a 0.442 en llm-jp-eval). No se dispone de comparativas numericas con otros modelos de dialogo hablado japones en la informacion proporcionada.

## Limitaciones y advertencias

- Reconocimiento de voz degradado: la misma pregunta por audio da menor tasa de acierto que por texto; los nombres propios y los numeros son especialmente problematicos.
- Capacidad linguistica reducida respecto al LLM base: llm-jp-eval baja de 0.519 a 0.442.
- Respuestas cortas y de estilo hablado: no es adecuado para explicaciones largas ni para formatos de salida estrictos.
- Timing imperfecto: puede no empezar a responder cuando el usuario termina, o empezar a hablar en mitad de una pregunta.
- Voz fija: no se puede elegir; la voz se degrada en emisiones largas, numeros y nombres propios.
- Entorno acustico no verificado: no se ha evaluado suficientemente con ruido, eco o multiples hablantes.
- Seguridad limitada: el ajuste de seguridad es minimo y el modelo puede generar contenido incorrecto o inapropiado.
- Sesgos: los datos sinteticos y las voces de referencia pueden introducir sesgos; la model card advierte de posibles sesgos, informacion inexacta y contenido ofensivo.
- Licencia: el modelo se publica bajo Apache 2.0, pero incluye pesos derivados de Moshi (CC BY 4.0); hay que respetar la atribucion indicada en NOTICE. No se permite uso para suplantacion o fraude.
- Estado de prototipo: el propio autor advierte de respuestas poco naturales y contenido factualmente incorrecto.
- Solo japones: no hay soporte multilingue documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llm-jp/llm-jp-live-v1
- Codigo de inferencia: https://github.com/llm-jp/llm-jp-live-v1
- Demo: https://llm-jp.github.io/llm-jp-live-v1/
- Evaluacion detallada: https://github.com/llm-jp/llm-jp-live-v1/blob/main/EVALUATION.md
- LLM base: https://huggingface.co/llm-jp/llm-jp-4-8b-instruct
- Encoder de audio: https://huggingface.co/openai/whisper-large-v3
- Codec Mimi (Moshi): https://huggingface.co/kyutai/moshiko-pytorch-bf16
- Dataset ReazonSpeech: https://research.reazon.jp/projects/ReazonSpeech/
- Dataset LLM-jp-Zoom1: https://huggingface.co/llm-jp/LLM-jp-Zoom1
- Dataset vap_jp_kyoto: https://huggingface.co/maai-kyoto/vap_jp_kyoto
- DuplexChat: https://github.com/sarulab-speech/DuplexChat
- Applio (conversion de voz): https://github.com/IAHispano/Applio
- FireRedTTS-2: https://huggingface.co/FireRedTeam/FireRedTTS2
- Qwen3-TTS: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Gemma 4 31B: https://huggingface.co/google/gemma-4-31B-it
- Paper Moshi (arXiv): https://arxiv.org/abs/2410.00037
- Cita SLUD 2026: doi 10.11517/jsaislud.108.0_244
