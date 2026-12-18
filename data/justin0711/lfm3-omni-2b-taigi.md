# justin0711/LFM3-Omni-2B-Taigi

## Resumen

LFM3-Omni-2B-Taigi es un modelo multimodal "any-to-any" de 2.166.928.384 parámetros (aproximadamente 2,2 mil millones) desarrollado por el usuario justin0711 como ajuste fino especializado en taiwanés hokkien (taigi/minnan) a partir de justin0711/LFM3-Omni-2B-TW, que a su vez deriva del modelo base LiquidAI/LFM3-Omni-2B de Liquid AI. El modelo combina procesamiento de audio, visión y texto, con soporte declarado de speech-to-speech, TTS y ASR, y está orientado a la transcripción y síntesis de voz en taiwanés hokkien con alineación al hanzi estándar del Ministerio de Educación de Taiwán.

El problema que resuelve es la práctica inexistencia de capacidades de ASR y TTS fiables en taigi dentro de modelos omni generalistas: según la model card, la versión base sin ajuste presenta un CER de 1,0875 en ASR de taigi, que este ajuste reduce a 0,2945 en un conjunto de prueba de 200 frases con 52 hablantes disjuntos. Además, conserva las capacidades de conversación en chino tradicional, tool calling y seguimiento de instrucciones JSON del modelo base.

Es relevante porque demuestra que un modelo de 2,2B puede especializarse en una lengua de bajos recursos con resultados medibles (29,0 % de transcripciones con cero errores, 0,275 % de tasa de caracteres simplificados filtrados) manteniendo el resto de capacidades del modelo original, y porque publica versiones cuantizadas GGUF para ejecución local en llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | lfm3_omni (familia Liquid Foundation Models 3, multimodal any-to-any); detalles internos no disponibles |
| Parámetros totales | 2.166.928.384 (metadatos del Hub) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0 (en el repositorio GGUF asociado, junto con mmproj) |
| Idiomas soportados | nan (taigi/minnan), zh (chino tradicional), en |
| Licencia | lfm1.0 (etiquetada como "other" con license_name lfm1.0) |
| Formato de pesos | safetensors (transformers, custom_code); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo pertenece a la familia lfm3_omni de Liquid AI, con pipeline any-to-any y etiquetas que indican soporte de audio, visión, speech-to-speech, TTS y ASR. La model card no detalla la arquitectura interna (tipo de backbone, mecanismo de atención, componentes de audio y visión) ni el número de tokens de entrenamiento, la composición del dataset o el uso de RLHF/DPO; esos datos no están disponibles en la información proporcionada.

El ajuste fino se realizó sobre justin0711/LFM3-Omni-2B-TW con foco declarado en el plano acústico y textual del taigi: consonantes finales de entrada (-p/-t/-k/-h), nasalización, sandhi tonal (变调) y alineación con hanzi estándar del Ministerio de Educación. Se citan como datasets adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-hokkien-sample y ceciliayl/SuiSiann_raw_tone. La model card indica que se preservaron mediante replay las capacidades de conversación en chino tradicional y de tool calling del modelo base, y que se añadió soporte de guiado fonético mediante Tâi-lô (con tonos o en dígitos) para mejorar la precisión del TTS.

## Capacidades

- Generación de texto y conversación multilingüe en chino tradicional, inglés y taigi (escrito en hanzi y en Tâi-lô).
- ASR de taigi: transcripción de voz a hanzi estándar, con CER medio de 0,2945 en el conjunto de prueba declarado.
- TTS de taigi a 24 kHz con dos voces (femenina y masculina), tanto en hanzi puro como con guiado Tâi-lô.
- Speech-to-speech (entrada de audio y salida de audio en el mismo modelo).
- Procesamiento de imagen (pipeline image-text-to-text, etiqueta vision).
- Tool calling / function calling: la model card reporta 8/8 activaciones de herramienta y 2/2 repreguntas ante parámetros faltantes.
- Seguimiento de instrucciones con salida JSON: 3/3 en las pruebas declaradas.
- Capacidad any-to-any: combinación de entradas y salidas de texto, audio e imagen.

## Casos de uso

- Transcripción de audio en taigi para archivo y documentación: el modelo convierte grabaciones de hablantes de hokkien taiwanés a hanzi estándar del Ministerio de Educación, con un CER medio de 0,2945 y un 29,0 % de frases sin errores en el conjunto de prueba, lo que lo hace adecuado para digitalizar material oral en esta lengua.
- Atención al cliente en taigi con salida de voz: al soportar speech-to-speech y TTS a 24 kHz, puede recibir audio del usuario y responder en taigi, usando el guiado Tâi-lô para reducir el SER de la síntesis (0,2090 con guiado frente a 0,2839 en hanzi puro para la voz femenina).
- Agentes con llamada a funciones en un asistente multilingüe: conserva tool calling (8/8 activaciones) y JSON (3/3), por lo que puede integrarse en flujos donde el usuario habla en taigi o chino tradicional y el modelo invoca APIs o consulta sistemas externos.
- Accesibilidad y lectura en voz alta para usuarios de taigi: el TTS con dos voces permite generar audio de textos en hanzi o en Tâi-lô, con un SER de 0,2064 en entrada Tâi-lô numérica.
- Análisis de documentos con imagen y voz: la etiqueta vision y el pipeline image-text-to-text permiten combinar capturas o fotografías con consultas habladas o escritas, por ejemplo para asistencia sobre carteles o documentos en contexto taiwanés.
- Investigación en lenguas de bajos recursos: el modelo sirve como punto de partida reproducible (con pesos safetensors y GGUF publicados) para estudiar ajuste fino acústico y textual en minnan, comparando métricas antes y después del ajuste.
- Despliegue local en entornos sin GPU de gran tamaño: las cuantizaciones Q4_K_M y Q4_0 del repositorio GGUF permiten ejecutar inferencia en llama.cpp en máquinas modestas, útil para prototipos y pruebas de campo.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| ASR taigi, CER medio (200 frases, 52 hablantes, base cero-shot) | 1,0875 |
| ASR taigi, CER medio (mismo conjunto, LFM3-Omni-2B-Taigi) | 0,2945 (mediana 0,2500; p25 0,0000; 29,0 % con cero errores) |
| Tasa de caracteres simplificados filtrados en ASR taigi | 0,275 % (3/1.091) |
| TTS voz femenina, hanzi puro (40/40 producidas), SER | 0,2839 (mediana 0,2727; sin tono 0,1611; SER <= 0,15 en 17,5 %) |
| TTS voz masculina, hanzi puro (15/15 producidas), SER | 0,2945 (mediana 0,3125; sin tono 0,1486; SER <= 0,15 en 13,3 %) |
| TTS voz femenina con guiado Tâi-lô, SER | 0,2090 (sin tono 0,0684; SER <= 0,15 en 47,5 %) |
| TTS con entrada Tâi-lô numérica, SER | 0,2064 (sin tono 0,0631) |
| Tool calling | 8/8 activaciones de herramienta; 2/2 repreguntas por parámetro faltante |
| Seguimiento de instrucciones JSON | 3/3 |
| Regresión en chino tradicional (tasa de simplificados filtrados) | 0,58 % (42/7.240) |

Los resultados de TTS se puntúan con el reconocedor independiente Ryanjelly/gua-hang-taigi-asr. Los datos de benchmarks generales (MMLU, HumanEval, GSM8K y similares) no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia por tamaño, 2,17B parámetros en BF16 ocupan aproximadamente 4,3 GB de pesos; en Q4_K_M el peso se reduce a alrededor de 1,3-1,5 GB, aunque el modelo añade componentes de audio y visión (mmproj) cuyo consumo no se detalla.
- GPU recomendadas: no disponible. Por tamaño de pesos, cabría en GPU de consumo como RTX 4090 (24 GB) en cualquier cuantización y en tarjetas de 8 GB en cuantizaciones Q4/Q5, aunque el requisito real con los módulos multimodales no está documentado.
- Opciones de despliegue: transformers con custom_code (repositorio principal, safetensors); llama.cpp mediante el repositorio justin0711/LFM3-Omni-2B-Taigi-GGUF, que incluye BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M y Q4_0 junto con mmproj.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-Omni-2B-Taigi | 2,17B | no disponible | lfm1.0 | Hugging Face (safetensors y GGUF) |
| LFM3-Omni-2B-TW (base del ajuste) | ~2,2B | no disponible | lfm1.0 (derivada) | Hugging Face |
| LiquidAI/LFM3-Omni-2B (modelo original) | ~2,2B | no disponible | lfm1.0 | Hugging Face |

Comparativa de rendimiento ASR en taigi: la versión base LFM3-Omni-2B-TW obtiene un CER de 1,0875 y LFM3-Omni-2B-Taigi de 0,2945 en el mismo conjunto de prueba. No se dispone de datos comparativos frente a otros modelos omni o especializados en taigi en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación y errores de transcripción: el CER medio en ASR es de 0,2945, es decir, cerca de un 30 % de caracteres erróneos de media; no es un modelo de transcripción perfecta.
- Sesgos y cobertura: el conjunto de evaluación declarado tiene 200 frases y 52 hablantes; el rendimiento en otros acentos, registros o hablantes fuera de esa muestra no está documentado.
- TTS: el SER en hanzi puro es de 0,2839 para voz femenina y 0,2945 para masculina; la precisión mejora de forma notable solo con guiado Tâi-lô, lo que añade una dependencia de transcripción fonética previa.
- Licencia lfm1.0: es una licencia "other" de Liquid AI; la model card no detalla las restricciones de uso comercial, por lo que debe revisarse el archivo LICENSE antes de desplegar en producción.
- Idiomas: el soporte se limita a taigi, chino tradicional e inglés; no se declara cobertura de otros idiomas.
- Contexto: la longitud de contexto no está disponible, por lo que no se puede garantizar el comportamiento en conversaciones o documentos largos.
- Datos de entrenamiento: no se documentan el volumen de tokens, la composición del dataset ni el uso de RLHF/DPO, lo que dificulta evaluar riesgos de contaminación o sesgo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación independiente más allá de las métricas reportadas por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/justin0711/LFM3-Omni-2B-Taigi
- Repositorio GGUF: https://huggingface.co/justin0711/LFM3-Omni-2B-Taigi-GGUF
- Modelo base del ajuste: https://huggingface.co/justin0711/LFM3-Omni-2B-TW
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Dataset: https://huggingface.co/datasets/adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-hokkien-sample
- Dataset: https://huggingface.co/datasets/ceciliayl/SuiSiann_raw_tone
- Reconocedor independiente para evaluación TTS: https://huggingface.co/Ryanjelly/gua-hang-taigi-asr
- Demos de audio: https://huggingface.co/justin0711/LFM3-Omni-2B-Taigi/resolve/main/assets/demos/base_f_tg_001.wav (y resto de archivos listados en la model card)
