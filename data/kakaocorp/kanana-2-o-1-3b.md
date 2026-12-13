# kakaocorp/kanana-2-o-1.3b

## Resumen

Kanana-2-o-1.3b es un modelo omnimodal desarrollado por Kakao Corp. que entiende texto, imagen y audio, y responde siempre en texto. Forma parte de la serie Kanana-2-o y se presenta como un modelo compacto para coreano e inglés, con aproximadamente 1.530 millones de parámetros en total, incluyendo los codificadores de audio y visión. Está construido sobre el LLM kanana-2-1.3b-instruct, al que se le acoplan un codificador de visión tiny (98,7 M de parámetros) y un codificador de audio tiny (122 M de parámetros), junto con sus respectivos proyectores.

El modelo cubre chat general, comprensión de imágenes y documentos, reconocimiento de voz (incluida la transcripción multi-hablante), respuesta a preguntas habladas y tool calling a partir de peticiones escritas o dictadas. Destaca por su tamaño reducido y por capacidades poco habituales en esta franja: transcripción en streaming, traducción coreano-inglés en streaming y reconocimiento de hasta 7 hablantes en audios de hasta 20 minutos con etiquetas de hablante y marcas temporales.

Su relevancia actual radica en ofrecer una arquitectura any-to-any (texto, imagen y audio como entrada; texto como salida) en un rango de 1,5 B de parámetros, lo que lo hace desplegable en hardware modesto. La versión publicada incluye además una cuantización w4a16 y un modelo draft para decodificación especulativa como ramas del mismo repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Omnimodal: LLM transformer (kanana-2-1.3b-instruct) + codificador de visión tiny + codificador de audio tiny, con proyectores MLP y 1-D C-Abstractor |
| Parametros totales | 1.530.024.320 (~1,53 B): 1,29 B LLM + 98,7 M visión + 6,8 M proyector visión + 122 M audio + 11 M proyector audio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | w4a16 (rama `w4a16` del repositorio); otras no disponibles |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | kanana-open-license (etiquetada como `other`) |
| Formato de pesos | safetensors (librería transformers, `custom_code`) |

## Arquitectura y entrenamiento

El modelo sigue un diseño modular de tipo "encoder-LLM": un LLM base (kanana-2-1.3b-instruct, 1,29 B de parámetros) recibe las representaciones de un codificador de visión tiny y de un codificador de audio tiny, conectados mediante proyectores específicos. El proyector de visión es un patch merger 2×2 basado en MLP (6,8 M de parámetros) y el de audio es un 1-D C-Abstractor (11 M de parámetros). La salida es siempre texto, aunque la entrada pueda combinar modalidades en una misma petición.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO sobre esta variante omnimodal. Sí se indica que el LLM subyacente es una versión instruct, y se menciona un modelo draft específico (kanana-2-o-1.3b-dflash2, ~259 M de parámetros) para decodificación especulativa, lo que constituye la innovación técnica más destacable junto con las capacidades de streaming STT y traducción. No se dispone de información sobre mecanismos de atención lineal u otras variantes arquitectónicas del LLM base.

## Capacidades

- Generación de texto y chat general en coreano e inglés.
- Comprensión de imágenes y documentos (VQA, documentos, gráficos, problemas STEM).
- Reconocimiento de voz (ASR) con transcripción multi-hablante de hasta 7 hablantes y hasta 20 minutos, con etiquetas de hablante y marcas temporales.
- Transcripción en streaming y traducción en streaming coreano-inglés, emitiendo texto en bloques cortos para baja latencia.
- Respuesta a preguntas habladas (spoken question answering).
- Tool calling / function calling desde peticiones escritas o habladas, mediante la interfaz estándar `tools` de OpenAI.
- Razonamiento multi-paso y uso como agente (soporte de tool calling encadenado).
- Entrada combinada de modalidades en una sola petición (por ejemplo, una pregunta hablada sobre una foto o un documento).
- Capacidades matemáticas y de generación de código (según benchmarks MBPP, GSM-Plus y MATH-500).

## Casos de uso

- Subtitulado y transcripción en directo: el modelo transcribe audio en streaming emitiendo bloques de texto de baja latencia, adecuado para subtítulos automáticos de reuniones o retransmisiones en coreano e inglés.
- Interpretación simultánea coreano-inglés: la traducción en streaming permite generar texto traducido mientras llega el audio, útil en conferencias o atención presencial bilingüe.
- Actas de reuniones con múltiples participantes: la transcripción multi-hablante de hasta 7 personas y 20 minutos con etiquetas y timestamps permite generar actas estructuradas sin post-procesado pesado.
- Asistentes por voz con acciones: el tool calling desde peticiones habladas permite que un asistente de voz ejecute funciones (consultas, reservas, control) mediante la interfaz `tools` de OpenAI.
- Atención al cliente multimodal: un usuario puede enviar una foto de un producto o documento junto con una pregunta hablada, y el modelo responde en texto combinando ambas entradas.
- Accesibilidad: descripción de imágenes y documentos para usuarios con discapacidad visual, o conversión de audio a texto estructurado, gracias a la combinación de visión y ASR en un solo modelo compacto.
- Procesamiento de documentos escaneados en coreano: comprensión de documentos con texto e imágenes para extracción de información y respuesta a preguntas sobre su contenido.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan con LFM3-Omni-2B. Se recogen a continuación los resultados de texto y visión general disponibles; el resto de categorías (audio y benchmarks coreanos de visión/audio) se presentan solo como gráficos en la model card y no como cifras en la información proporcionada.

| Categoria | Benchmark | LFM3-Omni-2B | kanana-2-o-1.3b |
|---|---|---|---|
| Chat | MT-Bench | 6,40 | 6,71 |
| Chat | KoMT-Bench | 5,01 | 6,64 |
| Instruction following | IFBench | 26,67 | 36,67 |
| Instruction following | IFEval | 76,16 | 75,60 |
| Instruction following | IHEval | 44,07 | 40,25 |
| Tool calling | BFCL-v3 (live) | 71,12 | 71,52 |
| Tool calling | BFCL-v3 (multi-turn) | 14,50 | 10,13 |
| Codigo | MBPP | 62,70 | 66,14 |
| Codigo | MBPP+ | 52,38 | 55,82 |
| Matematicas | GSM-Plus | 56,97 | 57,76 |
| Matematicas | MATH-500 | 59,80 | 59,60 |
| Razonamiento y conocimiento | MMLU | 61,43 | 57,81 |
| Razonamiento y conocimiento | KMMLU | 36,02 | 39,44 |
| Razonamiento y conocimiento | HAERAE-Bench | 33,52 | 42,61 |
| Razonamiento y conocimiento | KoSimpleQA | 2,92 | 14,35 |
| Vision STEM | MMMU (val) | 42,44 | 45,11 |
| Vision STEM | MMMU-Pro | 27,28 | 29,71 |
| Vision STEM | MathVista (mini) | 62,50 | 68,30 |
| Vision STEM | MathVerse (mini) | 40,96 | 38,60 |
| Vision STEM | MathVision | 21,48 | 18,55 |
| Vision STEM | WeMath | 29,81 | 21,81 |
| Vision STEM | LogicVista | 38,26 | 32,66 |
| Vision STEM | ScienceQA (val) | 83,50 | 92,08 |
| Vision general | MMBench (en) | 73,68 | 74,23 |
| Vision general | RealWorldQA | 66,54 | 69,80 |
| Vision general | MMStar | 55,67 | 61,53 |
| Vision alineacion | HallusionBench | 48,31 | 47,51 |

## Requisitos de hardware

- VRAM estimada: en fp16/bf16, ~3,1 GB solo para pesos (1,53 B × 2 bytes), más overhead de activaciones y KV cache; en la cuantización w4a16, del orden de ~0,8-1 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más puede ejecutar la versión cuantizada con comodidad; para fp16 se recomienda 8-12 GB. Para servicio concurrente, GPU de datacenter (A100, H100, L40S) permiten mayor paralelización.
- Cabe en GPU consumer: sí, incluidas RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y equivalentes.
- Opciones de despliegue: transformers (librería nativa, con `custom_code`), y presumiblemente vLLM/TGI para servicio; llama.cpp/Ollama no están confirmados en la información disponible. La rama `dflash2` habilita decodificación especulativa con el modelo draft de ~259 M.
- Latencia y throughput: no disponibles. La decodificación especulativa y el streaming STT están orientados a reducir latencia, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Notas |
|---|---|---|---|---|---|
| kanana-2-o-1.3b | ~1,53 B | no disponible | texto, imagen, audio → texto | kanana-open-license | Multilingüe ko/en, ASR multi-hablante, streaming |
| LFM3-Omni-2B (LiquidAI) | ~2 B | no disponible | omnimodal | no disponible | Referencia directa en la model card; rendimiento comparable o inferior en varios benchmarks ko |
| HyperCLOVAX-SEED-Omni-8B (Naver) | ~8 B | no disponible | omnimodal | no disponible | Usado como referencia en benchmarks coreanos de visión/audio |
| Raon-Speech-9B (KRAFTON) | ~9 B | no disponible | audio/texto | no disponible | Referencia en benchmarks coreanos de audio |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos en la información disponible; al estar entrenado principalmente en coreano e inglés, el rendimiento en otros idiomas será limitado.
- Riesgo de alucinación: presente como en cualquier LLM; los resultados en KoSimpleQA (14,35) y MMLU (57,81) sugieren margen de mejora en conocimiento factual.
- Limitaciones de contexto e idioma: solo se declaran coreano e inglés; la longitud de contexto no está publicada, lo que dificulta planificar cargas de documentos largos.
- Restricciones de licencia: la licencia kanana-open-license es de tipo "other"; es imprescindible revisar el archivo LICENSE del repositorio antes de uso comercial.
- Tool calling multi-turno: el resultado en BFCL-v3 multi-turn (10,13) es bajo en comparación con el modo live (71,52), lo que limita su uso en agentes con cadenas largas de llamadas.
- Rendimiento en visión STEM: inferior a LFM3-Omni-2B en MathVerse, MathVision, WeMath y LogicVista, por lo que no es la mejor opción para razonamiento visual complejo.
- Producción: requiere `custom_code` en transformers; conviene validar la compatibilidad con el stack de servicio (vLLM/TGI) antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Blog de desarrollo: https://tech.kakao.com/posts/853
- LLM base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Codificador de visión: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Codificador de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Rama cuantizada w4a16: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/w4a16
- Rama draft (decodificación especulativa): https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/dflash2
- Licencia: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/blob/main/LICENSE
- LFM3-Omni-2B (comparativa): https://huggingface.co/LiquidAI/LFM3-Omni-2B
- HyperCLOVAX-SEED-Omni-8B (comparativa): https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Omni-8B
- Raon-Speech-9B (comparativa): https://huggingface.co/KRAFTON/Raon-Speech-9B
