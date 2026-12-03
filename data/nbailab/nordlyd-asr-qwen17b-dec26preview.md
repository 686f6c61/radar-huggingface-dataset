# NbAiLab/nordlyd-asr-qwen17B-dec26preview

## Resumen

Nordlyd ASR Qwen1.7B (dec26preview) es un modelo de reconocimiento automático del habla (ASR) desarrollado por el Nasjonalbiblioteket (NbAiLab), la Biblioteca Nacional de Noruega. Se trata de un ajuste fino (fine-tuning) del modelo Qwen3-ASR-1.7B sobre el corpus Nordlyd, un conjunto de datos de habla noruega. El modelo resuelve la transcripción de audio a texto en noruego bokmål (nb), noruego nynorsk (nn) e inglés (en), incluyendo escenarios de code-switching entre estas lenguas.

Con 2.038.052.480 parámetros (aproximadamente 2.000 millones), el modelo se construye sobre la arquitectura Qwen3-ASR, un transformer multimodal que combina un encoder de audio con un decoder de lenguaje. El ajuste fino emplea GRPO (Group Relative Policy Optimization), una técnica de optimización por refuerzo, según indican las etiquetas del repositorio. El contexto y la longitud de audio máxima no están especificados en la información disponible.

El modelo es relevante porque cubre una laguna importante: el ASR de alta calidad para lenguas nórdicas con soporte de code-switching noruego-inglés es escaso en el ecosistema open source. Su licencia Apache 2.0 facilita el uso comercial, aunque el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face. Es una versión preview (dec26preview) con solo 65 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (transformer multimodal audio-texto, encoder + decoder) |
| Parametros totales | 2.038.052.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | nb (noruego bokmål), nn (noruego nynorsk), en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3-ASR-1.7B-custom-tokenizer, un modelo de la familia Qwen3 orientado a reconocimiento de voz. La arquitectura Qwen3-ASR combina un encoder de audio (que procesa las representaciones acústicas) con un decoder de lenguaje autorregresivo que genera la transcripción. El tokenizer es personalizado (custom-tokenizer), adaptado presumiblemente al vocabulario noruego. El modelo tiene 2.038 millones de parámetros en formato safetensors, con un repositorio de 4,1 GB.

El entrenamiento consistió en un fine-tuning sobre el corpus Nordlyd, un dataset de habla noruega de NbAiLab. Las etiquetas del repositorio indican el uso de GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo que optimiza directamente una recompensa (probablemente basada en la tasa de error de palabras, WER, o en la similitud con la transcripción de referencia). No se dispone de información sobre el número de tokens de audio, la composición exacta del dataset, ni si hubo etapas previas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla (ASR) en noruego bokmål, noruego nynorsk e inglés.
- Soporte de code-switching: transcribe audio donde se alternan noruego e inglés en una misma emisión.
- Generación de transcripciones a partir de audio (pipeline automatic-speech-recognition).
- Compatible con la librería transformers y con endpoints compatibles (tag endpoints_compatible).
- Modelo multilingüe limitado a tres idiomas (nb, nn, en).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Transcripción de archivos audiovisuales de la Biblioteca Nacional de Noruega: el modelo puede procesar grabaciones históricas y contemporáneas en bokmål y nynorsk, aprovechando su ajuste específico sobre el corpus Nordlyd para reducir el WER en habla noruega.
- Subtitulado automático de contenido en noruego: integrado en un pipeline de ASR, genera transcripciones que se pueden alinear temporalmente para producir subtítulos en plataformas de vídeo, con soporte para segmentos que mezclan noruego e inglés.
- Atención al cliente en noruego: transcripción de llamadas o mensajes de voz en centros de contacto, donde el code-switching noruego-inglés es habitual en entornos corporativos.
- Documentación clínica o legal dictada: conversión de notas de voz en noruego a texto para su revisión posterior, con la ventaja de cubrir tanto bokmål como nynorsk.
- Investigación lingüística y corpus orales: generación de transcripciones para estudios de fonética, sociolingüística o análisis del discurso en variedades del noruego, incluyendo el cambio de código.
- Accesibilidad: transcripción en tiempo real o diferido de reuniones y eventos en noruego para personas con discapacidad auditiva, desplegable en infraestructura europea (tag region:eu).
- Procesamiento de archivos de audio en inglés con acento noruego: el modelo puede transcribir inglés hablado por noruegos, útil en entornos académicos y profesionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2.038 millones de parámetros en fp16, se requieren aproximadamente 4,1 GB solo para los pesos; con overhead de activaciones y encoder de audio, se estiman entre 6 y 8 GB de VRAM en fp16. En cuantización de 8 bits, alrededor de 2,5-3,5 GB; en 4 bits, aproximadamente 1,5-2,5 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegues de alto throughput; RTX 4090, RTX 3090 o RTX A6000 para inferencia individual.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 (12 GB), RTX 4070 (12 GB), RTX 4080 (16 GB) y RTX 4090 (24 GB) en fp16 o cuantizado.
- Opciones de despliegue: transformers (librería indicada), endpoints compatibles; no se documenta soporte explícito para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| NbAiLab/nordlyd-asr-qwen17B-dec26preview | 2.038 M | no disponible | nb, nn, en | apache-2.0 | gated |
| NbAiLab/Qwen3-ASR-1.7B-custom-tokenizer (base) | ~1.700 M (1,7B) | no disponible | no disponible | no disponible | no disponible |
| Whisper large-v3 (OpenAI) | 1.550 M | 30 s de audio | multilingüe (99 idiomas) | MIT | abierto |
| NbAiLab/nb-whisper (variantes) | ~1.550 M | 30 s de audio | nb, nn, en | apache-2.0 / MIT | abierto |

La comparativa con Whisper large-v3 y nb-whisper es orientativa: Whisper cubre muchos más idiomas pero no está específicamente ajustado al corpus Nordlyd ni al code-switching noruego-inglés con GRPO. No se dispone de datos de rendimiento comparativo (WER) en la información proporcionada.

## Limitaciones y advertencias

- Modelo en versión preview (dec26preview): puede contener errores y no se garantiza estabilidad para producción.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Solo cubre tres idiomas (nb, nn, en); no es un modelo ASR multilingüe general.
- No se documentan sesgos conocidos, pero al entrenarse sobre el corpus Nordlyd puede reflejar sesgos de ese dataset (variedades dialectales, hablantes, dominios concretos).
- Riesgo de alucinación en la transcripción: como todo modelo generativo, puede producir texto no presente en el audio, especialmente en segmentos ruidosos o con solapamiento de hablantes.
- No se especifican la longitud máxima de audio, el contexto ni los tipos de cuantización soportados.
- La licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben revisarse.
- Sin datos de benchmarks publicados: no se puede evaluar su calidad objetiva frente a alternativas.
- El tag region:eu sugiere despliegue en infraestructura europea, pero no se detallan requisitos de cumplimiento normativo.

## Enlaces

- Hugging Face: https://huggingface.co/NbAiLab/nordlyd-asr-qwen17B-dec26preview
- Modelo base: https://huggingface.co/NbAiLab/Qwen3-ASR-1.7B-custom-tokenizer
- Organización NbAiLab: https://huggingface.co/NbAiLab
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
