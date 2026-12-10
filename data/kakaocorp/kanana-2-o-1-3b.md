# kakaocorp/kanana-2-o-1.3b

## Resumen

Kanana-2-o-1.3b es un modelo omnimodal compacto desarrollado por Kakao Corp que entiende texto, imagen y audio, y responde siempre en texto. Integra un LLM base de 1,29B parámetros (kanana-2-1.3b-instruct) junto con un codificador visual tiny (98,7M), un codificador de audio tiny (122M) y sendos proyectores, sumando aproximadamente 1,53B parámetros totales. Está diseñado específicamente para coreano e inglés y se publica bajo la licencia propietaria kanana-open-license.

El modelo resuelve la unificación de modalidades de entrada en un único checkpoint de tamano reducido: reconocimiento de voz con etiquetado de hablantes, respuesta a preguntas habladas, comprensión de documentos e imágenes, traducción entre coreano e inglés en streaming y tool calling a partir de peticiones escritas o dictadas. Su relevancia actual reside en que ofrece capacidades omnimodales y de agente en un rango de 1,5B parámetros, lo que permite despliegue en hardware modesto sin renunciar a STT multi-hablante ni a function calling.

La arquitectura es un transformer multimodal con proyectores ligeros (patch merger 2x2 para visión y C-Abstractor 1-D para audio). La ventana de contexto, el número de tokens de entrenamiento y la composición exacta del dataset no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM + codificador visual + codificador de audio con proyectores) |
| Parametros totales | 1.530.024.320 (~1,53B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 disponible como rama `w4a16`; otras no disponibles |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | kanana-open-license (propietaria, license: other) |
| Formato de pesos | safetensors (librería transformers, custom_code) |

Desglose de componentes: LLM kanana-2-1.3b-instruct (1,29B), codificador visual kanana-2-vision-encoder-tiny (98,7M), proyector visual patch merger 2x2 MLP (6,8M), codificador de audio kanana-2-audio-encoder-tiny (122M) y proyector de audio C-Abstractor 1-D (11M).

## Arquitectura y entrenamiento

El modelo combina un LLM transformer denso de 1,29B parámetros con dos codificadores especializados de tamano tiny. Las imagenes se procesan mediante un patch merger 2x2 basado en MLP que proyecta las representaciones del codificador visual al espacio del LLM; el audio se procesa mediante un C-Abstractor unidimensional que comprime las secuencias acústicas antes de inyectarlas en el modelo de lenguaje. Esta separación permite mantener un coste computacional bajo en las torres de percepción mientras el LLM centraliza el razonamiento y la generación.

El modelo se construye sobre kanana-2-1.3b-instruct y añade las capacidades de percepción visual y auditiva. La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se detallan innovaciones como atención lineal o decodificación especulativa en el modelo principal, aunque se publica un modelo draft de 259M parámetros (`dflash2`) específicamente para decodificación especulativa, lo que sugiere soporte para acelerar la inferencia.

## Capacidades

- Generación de texto y chat general en coreano e inglés.
- Comprensión de imágenes y documentos (VQA, documentos escaneados, gráficos).
- Reconocimiento de voz (STT) con etiquetado de hablantes para conversaciones de hasta 7 hablantes y hasta 20 minutos, con marcas de tiempo.
- STT en streaming y traducción coreano-inglés en streaming con emisión de texto en bloques cortos para subtitulado e interpretación en vivo.
- Respuesta a preguntas habladas (spoken question answering) combinando audio con imagen o documento.
- Tool calling / function calling desde peticiones escritas o habladas mediante la interfaz estándar `tools` de OpenAI.
- Razonamiento multi-paso y uso como agente en pipelines con herramientas tipadas.
- Capacidad omnimodal: una sola petición puede combinar texto, imagen y audio.

## Casos de uso

- Subtitulado y transcripción en vivo: el modelo emite texto en bloques mientras llega el audio, lo que permite generar subtítulos de baja latencia en reuniones o retransmisiones en coreano e inglés.
- Interpretación simultánea coreano-inglés: la traducción en streaming entre ambos idiomas encaja en herramientas de videoconferencia o atención telefónica bilingüe.
- Actas de reuniones multi-hablante: con soporte para hasta 7 hablantes y 20 minutos, transcribe conversaciones con etiquetas de hablante y marcas de tiempo, útil para documentación corporativa.
- Asistentes de voz con acciones: el tool calling desde peticiones habladas permite construir asistentes que, a partir de una frase dictada, invocan funciones (reservas, consultas de estado) vía la interfaz `tools` de OpenAI.
- Comprensión de documentos escaneados: combinando imagen y texto, el modelo responde preguntas sobre facturas, formularios o capturas, adecuado para atención al cliente y back-office.
- Preguntas habladas sobre imágenes: un usuario puede dictar una pregunta sobre una foto (por ejemplo, un producto o un ticket) y recibir respuesta en texto, útil en apps móviles de soporte.
- Moderación y análisis de audio corto: transcripción y clasificación de clips de audio con contexto textual adicional en un único paso.

## Benchmarks y rendimiento

La model card incluye comparativas frente a LFM3-Omni-2B (LiquidAI) en texto y visión general.

| Categoria | Benchmark | LFM3-Omni-2B | kanana-2-o-1.3b |
|---|---|---|---|
| Chat | MT-Bench | 6,40 | 6,71 |
| Chat | KoMT-Bench | 5,01 | 6,64 |
| Instrucciones | IFBench | 26,67 | 36,67 |
| Instrucciones | IFEval | 76,16 | 75,60 |
| Instrucciones | IHEval | 44,07 | 40,25 |
| Tool calling | BFCL-v3 (live) | 71,12 | 71,52 |
| Tool calling | BFCL-v3 (multi-turn) | 14,50 | 10,13 |
| Código | MBPP | 62,70 | 66,14 |
| Código | MBPP+ | 52,38 | 55,82 |
| Matemáticas | GSM-Plus | 56,97 | 57,76 |
| Matemáticas | MATH-500 | 59,80 | 59,60 |
| Razonamiento | MMLU | 61,43 | 57,81 |
| Razonamiento | KMMLU | 36,02 | 39,44 |
| Razonamiento | HAERAE-Bench | 33,52 | 42,61 |
| Razonamiento | KoSimpleQA | 2,92 | 14,35 |
| Visión STEM | MMMU (val) | 42,44 | 45,11 |
| Visión STEM | MMMU-Pro | 27,28 | 29,71 |
| Visión STEM | MathVista (mini) | 62,50 | 68,30 |
| Visión STEM | MathVerse (mini) | 40,96 | 38,60 |
| Visión STEM | MathVision | 21,48 | 18,55 |
| Visión STEM | WeMath | 29,81 | 21,81 |
| Visión STEM | LogicVista | 38,26 | 32,66 |
| Visión STEM | ScienceQA (val) | 83,50 | 92,08 |
| VQA general | MMBench (en) | 73,68 | 74,23 |
| VQA general | RealWorldQA | 66,54 | 69,80 |
| VQA general | MMStar | 55,67 | 61,53 |
| Alineación | HallusionBench | 48,31 | 47,51 |

Los datos de benchmarks de audio y de visión/audio en coreano se presentan en la model card únicamente como gráficos (comparando también con HyperCLOVAX-SEED-Omni-8B y Raon-Speech-9B), sin valores numéricos extraíbles en el texto disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 3,1 GB solo para pesos; con caché KV y overhead de runtime, en torno a 5-7 GB.
- VRAM estimada en W4A16: aproximadamente 1 GB para pesos; en torno a 2-3 GB en ejecución.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) en BF16; en W4A16 puede caber en GPUs de 4-6 GB.
- GPU recomendadas para producción: A100, H100 o L40S para mayor throughput; RTX 4090 suficiente para prototipos y cargas medias.
- Opciones de despliegue: transformers (librería oficial, con `custom_code`); vLLM, TGI, llama.cpp u Ollama no están confirmados en la información disponible.
- Aceleración: modelo draft `dflash2` de ~259M para decodificación especulativa, lo que reduce latencia en generación autoregresiva.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Rendimiento clave |
|---|---|---|---|---|---|
| kanana-2-o-1.3b | ~1,53B | no disponible | Texto, imagen, audio → texto | kanana-open-license (propietaria) | MT-Bench 6,71; MMMU 45,11; BFCL-v3 live 71,52 |
| LFM3-Omni-2B (LiquidAI) | ~2B | no disponible | Texto, imagen, audio → texto | no disponible | MT-Bench 6,40; MMMU 42,44; BFCL-v3 live 71,12 |
| HyperCLOVAX-SEED-Omni-8B (Naver) | ~8B | no disponible | Omnimodal | no disponible | Comparado solo en benchmarks coreanos de visión y audio (gráficos) |
| Raon-Speech-9B (KRAFTON) | ~9B | no disponible | Audio/texto | no disponible | Comparado solo en benchmarks de audio coreano (gráficos) |

Frente a LFM3-Omni-2B, kanana-2-o-1.3b es más pequeno (~1,53B vs ~2B) y supera al competidor en MT-Bench, KoMT-Bench, IFBench, MBPP, GSM-Plus, KMMLU, HAERAE-Bench, KoSimpleQA, MMMU, MMMU-Pro, MathVista, ScienceQA, MMBench, RealWorldQA y MMStar; queda por debajo en IFEval, IHEval, BFCL-v3 multi-turn, MATH-500, MMLU, MathVerse, MathVision, WeMath, LogicVista y HallusionBench.

## Limitaciones y advertencias

- Idiomas limitados a coreano e inglés; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- La licencia kanana-open-license es propietaria y puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en producción.
- Riesgo de alucinación inherente a modelos de 1,3B parámetros; los benchmarks de conocimiento (MMLU 57,81, KoSimpleQA 14,35) indican margen de mejora en factualidad.
- El tool calling multi-turno es débil (BFCL-v3 multi-turn 10,13), lo que limita agentes con cadenas largas de llamadas encadenadas.
- El reconocimiento de voz está acotado a 7 hablantes y 20 minutos por petición; conversaciones más largas requieren segmentación.
- No se especifican la longitud de contexto, la composición del dataset ni las etapas de alineación, lo que dificulta evaluar sesgos y robustez.
- Las torres de percepción son de tamano tiny, por lo que la precisión en imágenes complejas o audio ruidoso puede ser inferior a la de modelos omnimodales de mayor tamano.
- No hay resultados numéricos publicados de benchmarks de audio en el texto de la model card, solo gráficos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Rama cuantizada W4A16: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/w4a16
- Rama draft para decodificación especulativa: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/dflash2
- Licencia: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/blob/main/LICENSE
- Blog de desarrollo: https://tech.kakao.com/posts/853
- LLM base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Codificador visual: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Codificador de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Modelo comparable LFM3-Omni-2B: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Modelo comparable HyperCLOVAX-SEED-Omni-8B: https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Omni-8B
- Modelo comparable Raon-Speech-9B: https://huggingface.co/KRAFTON/Raon-Speech-9B
- Paper referenciado (arXiv 2605.27984): https://arxiv.org/abs/2605.27984
- Paper referenciado (arXiv 2604.19782): https://arxiv.org/abs/2604.19782
