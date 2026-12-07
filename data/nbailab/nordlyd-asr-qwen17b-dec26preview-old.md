# NbAiLab/nordlyd-asr-qwen17B-dec26preview-OLD

## Resumen

Nordlyd ASR Qwen 1.7B (dec26preview) es un modelo de reconocimiento automático del habla (ASR) desarrollado por el grupo de investigación NbAiLab (Nasjonalbiblioteket, la Biblioteca Nacional de Noruega). Se trata de un ajuste fino del modelo Qwen3-ASR-1.7B con un tokenizador personalizado, orientado específicamente a las lenguas escandinavas: noruego bokmål (nb), noruego nynorsk (nn) e inglés (en). El modelo forma parte de la familia Nordlyd, una línea de trabajo del NbAiLab centrada en modelos de voz para lenguas nórdicas.

El modelo resuelve el problema de la transcripción de audio multilingüe y con cambio de código (code-switching) entre noruego e inglés, un escenario habitual en contextos profesionales y académicos escandinavos. Con 2.038.052.480 parámetros (aproximadamente 2.000 millones, pese a la denominación "1.7B" del modelo base), se posiciona en la gama media de modelos ASR, lo que permite despliegues razonables en infraestructura moderada.

Es relevante ahora porque representa uno de los pocos esfuerzos abiertos (licencia Apache 2.0) específicamente dedicados a las variantes escritas del noruego, un par de lenguas con escasa representación en los grandes modelos ASR comerciales. El uso de técnicas de GRPO (Group Relative Policy Optimization) para el ajuste sugiere un refinamiento orientado a la calidad de transcripción más allá del simple fine-tuning supervisado. El acceso al modelo está restringido y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (transformer encoder-decoder para reconocimiento del habla) |
| Parametros totales | 2.038.052.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | nb (noruego bokmål), nn (noruego nynorsk), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3-ASR, un sistema de reconocimiento automático del habla construido sobre la familia Qwen3. La información disponible no detalla la configuración interna exacta (número de capas, dimensión de atención, resolución temporal del encoder de audio), pero el tamaño total de 2.038.052.480 parámetros coincide con el del modelo base Qwen3-ASR-1.7B con tokenizador personalizado. El pipeline declarado es `automatic-speech-recognition` y la librería de referencia es `transformers`.

En cuanto al entrenamiento, la model card menciona el uso de GRPO (Group Relative Policy Optimization), una técnica de optimización por refuerzo que en este contexto se emplearía para refinar la calidad de las transcripciones. No se especifica el número de horas de audio, la composición exacta del dataset ni si hubo etapas adicionales de supervisión. El modelo se etiqueta como "dec26preview" y "OLD", lo que indica una vista previa de diciembre de 2026 marcada como obsoleta o reemplazada por una versión posterior.

## Capacidades

- Reconocimiento automático del habla en noruego bokmål, noruego nynorsk e inglés.
- Manejo de cambio de código (code-switching) entre noruego e inglés, según la etiqueta del modelo.
- Transcripción de audio a texto con un tokenizador personalizado adaptado a las lenguas objetivo.
- Ajuste fino orientado a calidad mediante GRPO.
- Compatible con el pipeline de `transformers` para ASR.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) para despliegue gestionado.
- No se documentan capacidades de visión, audio generativo, tool calling ni agentes.

## Casos de uso

- Transcripción de reuniones y actas en noruego: el modelo puede convertir audio de reuniones profesionales en texto, cubriendo tanto bokmål como nynorsk, lo que resulta útil en administraciones públicas y empresas noruegas que operan con ambas variantes.
- Subtitulado de contenido audiovisual: generación de subtítulos para vídeos y programas en noruego e inglés, aprovechando el soporte de code-switching para entrevistas con mezcla de idiomas.
- Documentación de archivos orales: digitalización y transcripción de fondos de audio históricos o entrevistas, un caso de uso alineado con la misión de la Biblioteca Nacional de Noruega.
- Atención al cliente en centros de contacto nórdicos: transcripción de llamadas para análisis de calidad y generación de resúmenes, con cobertura de las dos variantes del noruego.
- Investigación lingüística y corpus orales: creación de corpus transcritos para estudios de lingüística computacional sobre el noruego hablado.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos en noruego e inglés.
- Evaluación comparativa de ASR en lenguas de bajos recursos: el modelo sirve como referencia abierta para comparar sistemas ASR en noruego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2.038 millones de parámetros, en precisión fp16 se requieren aproximadamente 4 GB solo para los pesos, más el overhead del encoder de audio y las activaciones; en la práctica, se recomienda un mínimo de 8-10 GB de VRAM para inferencia en fp16.
- En cuantización de 8 bits, el modelo podría ejecutarse con unos 3 GB de VRAM para los pesos; en 4 bits, alrededor de 1,5-2 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegues de producción con alta concurrencia; RTX 4090 o RTX 3090 para desarrollo y pruebas.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090, RTX 4090, RTX 4080 y tarjetas con 8 GB o más en fp16; en cuantización, podría caber en GPUs de 6-8 GB.
- Opciones de despliegue: `transformers` (pipeline ASR), endpoints de Hugging Face (etiqueta `endpoints_compatible`), y potencialmente vLLM o TGI si el soporte de la arquitectura Qwen3-ASR está disponible en dichos frameworks. No se documenta soporte de llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| NbAiLab/nordlyd-asr-qwen17B-dec26preview-OLD | 2.038 M | nb, nn, en | Apache 2.0 | no disponible | Gated en Hugging Face |
| NbAiLab/Qwen3-ASR-1.7B-custom-tokenizer (modelo base) | ~2.000 M | no disponible | no disponible | no disponible | Hugging Face |
| Whisper large-v3 (OpenAI) | 1.550 M | multilingüe (incl. nb) | MIT | 30 s de audio | Abierto |
| NB-Whisper (NbAiLab) | ~1.550 M | noruego e inglés | Apache 2.0 | 30 s de audio | Abierto |

La comparación con Whisper large-v3 y NB-Whisper es la más pertinente por categoría (ASR de tamaño medio). Nordlyd Qwen 1.7B destaca por su especialización en las dos variantes escritas del noruego y por el ajuste con GRPO, mientras que Whisper ofrece cobertura multilingüe más amplia pero menor especialización en nynorsk. Los datos de rendimiento comparativo no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Modelo marcado como "OLD" y "preview": se trata de una versión obsoleta o de vista previa, por lo que puede contener errores y no se recomienda para producción sin verificar si existe una versión posterior.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga, lo que puede limitar la automatización de pipelines.
- Cobertura lingüística limitada a nb, nn e inglés; no se documenta soporte para otras lenguas nórdicas como sueco, danés, islandés o sami.
- Riesgo de alucinación en transcripciones: como todo modelo generativo aplicado a ASR, puede producir texto plausible pero incorrecto en audio con ruido, acentos marcados o solapamiento de hablantes.
- No se documentan sesgos específicos, pero al entrenarse sobre datos noruegos e ingleses puede presentar sesgos dialectales o de registro.
- No se especifican la longitud máxima de audio soportada ni la ventana de contexto, lo que dificulta planificar despliegues con audios largos.
- La licencia Apache 2.0 permite uso comercial, pero el acceso gated y la falta de documentación sobre el dataset de entrenamiento pueden plantear dudas sobre la procedencia de los datos.
- No se documentan cuantizaciones oficiales; el rendimiento en cuantización es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NbAiLab/nordlyd-asr-qwen17B-dec26preview-OLD
- Modelo base: https://huggingface.co/NbAiLab/Qwen3-ASR-1.7B-custom-tokenizer
- Organización NbAiLab en Hugging Face: https://huggingface.co/NbAiLab
