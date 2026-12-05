# interfaze-ai/interfaze-1-lite

## Resumen

Interfaze 1.1 Lite es un modelo multimodal any-to-text desarrollado por Interfaze AI, disenado especificamente para cargas de trabajo de desarrollador: lectura de documentos, transcripcion de audio, localizacion de objetos y elementos de interfaz, y respuesta estructurada sobre todo ello. No se trata de una unica red neuronal, sino de una arquitectura compuesta (mixture-of-architectures) en la que un nucleo de razonamiento vision-lenguaje coordina un conjunto de especialistas, cada uno optimizado para un tipo de percepcion concreto.

El nucleo es un decoder de atencion hibrida con encoder de vision, cuantizado en FP8 y con una ventana de contexto de 131.000 tokens. Los especialistas cubren lectura de documentos (OCR con geometria de linea), reconocimiento de voz con diarizacion, segmentacion de imagenes, deteccion de objetos, prevision de series temporales y clasificacion de seguridad. Todo el sistema se ejecuta en una sola GPU de 80 GB sin servicios externos, lo que lo hace relevante para despliegues on-premise y entornos con requisitos de privacidad.

El modelo soporta 14 idiomas principales (entre ellos espanol, ingles, chino, arabe, hindi y suajili) y traduccion a mas de 160. Su interes actual radica en que unifica en un solo repositorio tareas que normalmente requieren pipelines separados de OCR, ASR, deteccion y LLM, reduciendo la complejidad de integracion y el coste operativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-architectures (MoA): nucleo de razonamiento con atencion hibrida y encoder de vision + especialistas (VLM de documentos, detector de lineas, detector de layout, ASR encoder-decoder, diarizacion, segmentacion, forecasting, clasificador de seguridad) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 131.000 tokens |
| Tipos de cuantizacion | FP8 (nucleo); no se detallan otras cuantizaciones |
| Idiomas soportados | en, zh, es, fr, de, it, pt, ja, ko, ar, hi, bn, id, sw, yo (razonamiento en 14+); traduccion en 160+; ASR en 99; guardrails en 119 |
| Licencia | interfaze-open (licencia personalizada, ver enlace) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 84,0 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

Interfaze 1.1 Lite combina un nucleo de razonamiento con atencion hibrida (hybrid-attention decoder) y encoder de vision, que planifica, invoca especialistas y compone la respuesta final. El nucleo devuelve cajas delimitadoras sobre una rejilla normalizada de 0 a 1000. Los especialistas se conectan mediante llamadas de herramienta: el nucleo lee la peticion, decide que especialistas ejecutar y ensambla el resultado. Existe un modo de ejecucion directa (`task="ocr"`, `"speech_to_text"`, etc.) que omite la planificacion y devuelve la salida cruda del especialista.

Los especialistas documentados incluyen: un VLM entrenado para lectura de paginas (texto, orden de lectura, tablas y markdown), un detector-reconocedor de lineas que aporta caja y confianza por linea, un detector de layout (titulos, parrafos, tablas, figuras), un reconocedor de voz encoder-decoder con marcas de tiempo, un pipeline de segmentacion y embeddings de hablante para diarizacion, un modelo de segmentacion promptable, un modelo fundacional de series temporales y un clasificador de seguridad que reporta codigos S1-S14 (nunca S6 ni S14).

La innovacion clave es la fusion de dos vistas para OCR: el lector de documentos aporta el texto y el detector de lineas aporta la geometria, asignando a cada linea detectada las palabras correspondientes para obtener cajas exactas y texto completo. La diarizacion atribuye hablantes por palabra segun el mayor solapamiento con los turnos de cada hablante. No se han publicado en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Comprension de documentos: extraccion de texto, orden de lectura, tablas y layout desde imagenes, PDF (hasta 50 paginas por llamada) y archivos Word, con caja y confianza por linea y por palabra.
- Reconocimiento de voz: transcripcion con marcas de tiempo y diarizacion de hablantes; grabaciones largas se cortan en pausas y se decodifican por lotes (una grabacion de 95 minutos en unos 90 segundos).
- Grounding visual: deteccion de objetos de vocabulario abierto con contornos, y grounding de elementos de GUI para agentes de computer-use.
- Salida estructurada: respuestas restringidas a un esquema JSON proporcionado por el usuario, a partir de cualquier mezcla de texto, imagenes, documentos y audio.
- Traduccion a mas de 160 idiomas.
- Prevision de series temporales desde CSV o JSON.
- Guardrails: comprobaciones de seguridad sobre texto e imagenes con codigos S1-S14.
- Razonamiento multilingue en ciencia, matematicas, SQL y conocimiento general en 14+ idiomas.
- Soporte de tool calling y orquestacion de especialistas mediante llamadas de herramienta.
- Capacidades de agente y razonamiento multi-paso a traves del nucleo planificador.
- Ejecucion autocontenida y offline en una sola GPU.

## Casos de uso

- Digitalizacion de facturas y albaranes: el lector de documentos extrae tablas y texto, el detector de lineas aporta la geometria y la salida estructurada se ajusta a un esquema JSON con los campos contables, permitiendo ingesta automatica en sistemas ERP.
- Transcripcion de reuniones y entrevistas: el especialista de ASR con diarizacion atribuye cada palabra a un hablante y genera actas con marcas de tiempo; la decodificacion por lotes hace viable procesar grabaciones de horas en minutos.
- Atencion al cliente multimodal: el nucleo de razonamiento con 131k tokens de contexto gestiona conversaciones multi-turno que incluyen capturas de pantalla, PDF adjuntos y notas de voz, respondiendo con salida estructurada para integracion en CRM.
- Agentes de computer-use: el grounding de elementos de GUI sobre rejilla 0-1000 permite localizar botones y campos en capturas de pantalla para automatizar flujos de navegacion y RPA.
- Analisis de documentos legales: lectura de contratos de hasta 50 paginas por llamada con orden de lectura y layout, combinada con razonamiento multilingue para resumir y comparar clausulas en espanol, ingles y otros idiomas.
- Moderacion de contenido: el clasificador de guardrails evalua texto en 119 idiomas e imagenes, devolviendo codigos S1-S14 para integrarse en pipelines de moderacion automatizada.
- Prevision de demanda: a partir de series historicas en CSV o JSON, el especialista de forecasting genera valores futuros que alimentan sistemas de planificacion de inventario.
- Traduccion de documentacion tecnica: traduccion a 160+ idiomas con comprension del layout del documento original, preservando tablas y estructura.

## Benchmarks y rendimiento

| Benchmark | Que mide | Interfaze 1.1 Lite | Interfaze | GPT-5.4-Mini | Claude-Sonnet-4.6 | Gemini-3-Flash | Grok-4.3 |
|---|---|---|---|---|---|---|---|
| GPQA Diamond | Ciencia nivel posgrado | 85,9 | 92,4 | 82,8 | 89,9 | 88,5 | 73,6 |
| MMMLU | Conocimiento en 14 idiomas | 87,8 | 90,9 | 75,3 | 84,9 | 88,7 | 89,7 |
| MMMU-Pro | Razonamiento multimodal | 73,2 | 71,1 | 40,4 | 46,3 | 67,6 | 68,7 |
| olmOCR-Bench | OCR de documentos | 83,8 | 85,7 | 80,1 | 73,9 | 75,3 | 81,9 |
| OCRBench v2 (ingles) | Texto en imagenes | 60,9 | 70,7 | 52,7 | 54,7 | 55,8 | 54,7 |
| RefCOCO (Acc@0.5) | Grounding por expresion | 83,8 | 82,1 | – | – | – | – |
| VoxPopuli-Cleaned (WER, menor es mejor) | Reconocimiento de voz | 3,01 | 2,4 | – | – | 4,0 | – |
| SOB (precision de valor) | Salida estructurada desde texto, imagenes y audio | 81,5 | 80,5 | – | 77,9 | 77,3* | – |
| Spider 2.0-Lite (SQLite) | Text-to-SQL | 48,9 | 52,9 | 26,7 | 49,6 | 45,2 | 45,9 |

Nota: segun la model card, estas puntuaciones corresponden a Interfaze 1 Lite; la version 1.1 cambia el lector de documentos y el guard, y sus propias puntuaciones reemplazaran a estas cuando se midan. Las puntuaciones de Interfaze 1 Lite fueron obtenidas por el propio autor con el scorer oficial de cada benchmark; el resto procede del leaderboard de Interfaze. *Gemini-3-Flash-Preview.

## Requisitos de hardware

- VRAM estimada: el modelo completo requiere una GPU de 80 GB (el autor indica que todo el sistema se ejecuta en una sola GPU de 80 GB sin servicios externos).
- GPU recomendadas: A100 80 GB, H100 80 GB y equivalentes con 80 GB de memoria.
- GPU de consumo: no cabe en GPU de consumo convencionales (RTX 4090 con 24 GB) en su configuracion completa; no se documentan versiones cuantizadas para estos tamanos.
- Opciones de despliegue: transformers (libreria declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: el autor reporta que una grabacion de 95 minutos se transcribe en aproximadamente 90 segundos; no se publican cifras de throughput general ni latencia por token.
- Almacenamiento: repositorio de 84,0 GB en safetensors.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Interfaze 1.1 Lite | no disponible (MoA) | 131k | Vision, audio, documentos, series temporales | interfaze-open | Hugging Face, ejecucion local en 1 GPU de 80 GB |
| Interfaze (completo) | no disponible | no disponible | Vision y razonamiento | no disponible | Leaderboard del autor |
| GPT-5.4-Mini | no disponible | no disponible | Vision | propietaria | API |
| Claude-Sonnet-4.6 | no disponible | no disponible | Vision | propietaria | API |
| Gemini-3-Flash | no disponible | no disponible | Vision | propietaria | API |

La comparativa se limita a los datos publicados en la model card. Interfaze 1.1 Lite es el unico de la tabla con despliegue local autocontenido y licencia abierta; el resto son modelos propietarios accesibles solo por API, sin parametros ni contexto publicados en la informacion disponible.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos conocidos del modelo en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos generativos; el autor no documenta tasas de alucinacion especificas.
- El contexto esta limitado a 131k tokens; los PDF se procesan en fragmentos de hasta 50 paginas por llamada.
- El rendimiento en benchmarks corresponde a Interfaze 1 Lite, no a la version 1.1; las cifras de 1.1 aun no estan medidas segun el autor.
- La licencia interfaze-open es personalizada; es necesario revisar sus terminos para uso comercial en el enlace de licencia del repositorio.
- El despliegue requiere una GPU de 80 GB, lo que excluye hardware de consumo y encarece la infraestructura.
- No se documentan versiones cuantizadas (GGUF, AWQ, GPTQ) que permitan reducir requisitos de memoria.
- Los codigos de guardrails S6 y S14 nunca se emiten, lo que puede dejar sin cubrir determinadas categorias de riesgo.
- Las puntuaciones de los modelos comparados proceden del leaderboard del propio autor, lo que introduce un posible sesgo de medicion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/interfaze-ai/interfaze-1-lite
- Licencia: https://huggingface.co/interfaze-ai/interfaze-1-lite/blob/main/LICENSE
- Sitio web: https://interfaze.ai
- Documentacion del modelo: https://interfaze.ai/docs/models/interfaze-1.1-lite
- Guia de ejecucion de tareas: https://interfaze.ai/docs/run-tasks
- Blog de presentacion: https://interfaze.ai/blog/introducing-interfaze-1-1-lite
- Repositorio GitHub: https://github.com/InterfazeAI/interfaze-1-lite
- Leaderboard: https://interfaze.ai/leaderboards
