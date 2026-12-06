# Hebrish/Sabich-Canary-Qwen-2.5B

## Resumen

Sabich-Canary-Qwen-2.5B es un ajuste fino (fine-tuning) del modelo de reconocimiento automático del habla NVIDIA Canary-Qwen-2.5B, desarrollado por el usuario Hebrish y publicado en Hugging Face bajo licencia CC-BY-4.0 con acceso restringido. El modelo parte de la familia Canary de NVIDIA, integrada en la librería NeMo y basada en una arquitectura SALM (Speech-Augmented Language Model) que combina un encoder de audio con un decoder de lenguaje tipo Qwen. El objetivo declarado del ajuste es la adaptación al hablante (speaker adaptation) y la mejora en escenarios de dictado con vocabulario técnico, incluyendo code-switching entre inglés y hebreo.

El modelo resuelve el problema de la transcripción precisa en dominios especializados donde los ASR genéricos fallan: terminología técnica, nombres propios y alternancia de idiomas dentro de una misma frase. Con 2.559.447.568 parámetros (aproximadamente 2,5 mil millones) y un repositorio de 5,1 GB en formato safetensors, se posiciona como una alternativa de tamaño medio que puede desplegarse en hardware relativamente modesto en comparación con los ASR de gran escala.

La relevancia actual del modelo radica en su enfoque híbrido: no es un ASR puro, sino un modelo de lenguaje aumentado con audio (SALM), lo que le permite aprovechar el conocimiento lingüístico y técnico del decoder Qwen para desambiguar transcripciones. Su soporte declarado de inglés, hebreo, code-switching y vocabulario técnico, junto con su adaptación a irlandés-inglés, lo convierte en una pieza interesante para pipelines de dictado multilingüe en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SALM (Speech-Augmented Language Model) basada en NeMo Canary-Qwen; encoder de audio + decoder de lenguaje tipo Qwen |
| Parametros totales | 2.559.447.568 (2,5B aprox.) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, he (con soporte declarado de code-switching y vocabulario técnico; mención a irlandés-inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (librería nemo, formato nemo_speechlm) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Canary-Qwen de NVIDIA, un esquema SALM (Speech-Augmented Language Model) que acopla un encoder de audio con un decoder de lenguaje derivado de Qwen. Esta aproximación, también etiquetada como speechlm2 en los tags del repositorio, permite que el modelo no solo transcriba fonemas, sino que utilice el conocimiento del decoder lingüístico para resolver ambigüedades, aplicar corrección contextual y manejar terminología especializada. El modelo base es nvidia/canary-qwen-2.5b, sobre el que se ha realizado un ajuste fino supervisado.

El entrenamiento del ajuste se ha realizado sobre una combinación de datasets que incluye danielrosehill/Read-Aloud-Voice-Sentences y openslr/librispeech_asr, según los tags del repositorio. El objetivo declarado es la adaptación al hablante y la mejora en dictado con vocabulario técnico, además de soportar code-switching inglés-hebreo. No se dispone de información detallada sobre el número exacto de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal más allá de las inherentes a la arquitectura Canary-Qwen.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés y hebreo.
- Soporte de code-switching entre inglés y hebreo dentro de una misma emisión.
- Adaptación al hablante (speaker adaptation) para mejorar la precisión en voces concretas.
- Transcripción de vocabulario técnico especializado.
- Dictado (dictation) como caso de uso principal declarado.
- Manejo de irlandés-inglés según los tags del modelo.
- Al ser un SALM basado en decoder Qwen, puede aprovechar conocimiento lingüístico para desambiguar y corregir transcripciones.
- No se documenta soporte explícito de tool calling, function calling, agentes o razonamiento multi-paso.
- No se documenta soporte de visión ni audio más allá de la entrada de voz para transcripción.

## Casos de uso

- Dictado técnico para desarrolladores: el modelo transcribe voz a texto con vocabulario especializado (nombres de funciones, siglas, términos de programación), aprovechando el decoder Qwen para corregir términos mal reconocidos fonéticamente.
- Documentación clínica o legal dictada: la adaptación al hablante permite ajustar el modelo a la voz de un profesional concreto, reduciendo errores en terminología específica del dominio.
- Transcripción de reuniones bilingües inglés-hebreo: el soporte de code-switching permite manejar conversaciones donde los hablantes alternan idiomas sin segmentación manual previa.
- Subtitulado y accesibilidad: integración en pipelines de generación de subtítulos para contenido en inglés o hebreo, con la ventaja de un modelo de 2,5B que puede ejecutarse en hardware moderado.
- Asistentes de voz para atención al cliente: transcripción en tiempo real de consultas con vocabulario técnico (productos, referencias, números de serie) donde los ASR genéricos fallan.
- Investigación en ASR multilingüe: como punto de partida para experimentos de fine-tuning en otros pares de idiomas, dado su tamaño manejable y su licencia permisiva CC-BY-4.0.
- Adaptación a hablantes con acento o dicción particular: el ajuste por hablante permite crear variantes personalizadas para usuarios con necesidades específicas de accesibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 2,5B parámetros en safetensors (aproximadamente 5,1 GB en fp16), se estima un consumo de VRAM de entre 6 y 8 GB en precisión completa, y de 3 a 5 GB con cuantización a 8 bits o 4 bits (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegues de producción con alto throughput; RTX 4090, RTX 3090 o RTX A6000 para desarrollo y prototipado.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 (12 GB) y superiores, siempre que se utilice cuantización adecuada.
- Opciones de despliegue: la librería nativa es NeMo (nemo_speechlm); no se documenta soporte directo en vLLM, llama.cpp, Ollama o TGI, dado que es un modelo de audio con arquitectura SALM específica. El despliegue requeriría el stack NeMo de NVIDIA.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| Sabich-Canary-Qwen-2.5B | 2,5B | no disponible | en, he | CC-BY-4.0 | Restringido (gated) |
| nvidia/canary-qwen-2.5b (base) | 2,5B | no disponible | en (principalmente) | no disponible en la informacion | no disponible |
| Whisper large-v3 (OpenAI) | 1,55B | 30 s de audio | multilingüe (99 idiomas) | MIT | Abierto |
| SeamlessM4T v2 (Meta) | no disponible | no disponible | multilingüe | CC-BY-NC-4.0 | Abierto |

La comparativa con Whisper large-v3 es la más directa en cuanto a tamaño y tarea: Whisper ofrece cobertura de 99 idiomas y licencia MIT, mientras que Sabich-Canary-Qwen se especializa en inglés-hebreo con code-switching y adaptación al hablante, pero con acceso restringido. SeamlessM4T v2 cubre más idiomas pero con licencia no comercial. No se dispone de datos de rendimiento comparativo para establecer qué modelo es superior en las tareas específicas de Sabich.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatización de descargas en pipelines de CI/CD.
- Idiomas limitados: solo inglés y hebreo declarados; no es adecuado para otros idiomas sin fine-tuning adicional.
- Sesgos conocidos: no documentados por el autor; al derivar de un modelo base entrenado con datasets públicos (LibriSpeech, Read-Aloud-Voice-Sentences), puede heredar sesgos de acento, género y origen de los hablantes presentes en esos corpus.
- Riesgo de alucinación: como modelo SALM con decoder de lenguaje, existe riesgo de generar texto plausible pero no presente en el audio, especialmente en segmentos ruidosos o con vocabulario fuera de dominio.
- Limitaciones de contexto: la longitud de contexto no está documentada, lo que impide planificar el procesamiento de audios largos sin segmentación.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el modelo base NVIDIA Canary-Qwen puede tener condiciones adicionales que conviene revisar antes de producción.
- Documentación escasa: sin benchmarks, sin detalles de entrenamiento y con solo 82 descargas, el modelo carece de validación comunitaria; no se recomienda para producción crítica sin evaluación propia.
- Formato propietario: el formato nemo_speechlm limita la portabilidad a otros runtimes (vLLM, llama.cpp, etc.) y ata el despliegue al ecosistema NeMo.

## Enlaces

- Hugging Face: https://huggingface.co/Hebrish/Sabich-Canary-Qwen-2.5B
- Modelo base: https://huggingface.co/nvidia/canary-qwen-2.5b
- Dataset de adaptación: https://huggingface.co/datasets/danielrosehill/Read-Aloud-Voice-Sentences
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- DOI del modelo: https://doi.org/10.57967/hf/11178
- Librería NeMo (NVIDIA): https://github.com/NVIDIA/NeMo
