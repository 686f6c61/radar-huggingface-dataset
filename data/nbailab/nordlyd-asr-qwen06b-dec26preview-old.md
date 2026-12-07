# NbAiLab/nordlyd-asr-qwen06B-dec26preview-OLD

## Resumen

Nordlyd ASR Qwen0.6B (dec26preview-OLD) es un modelo de reconocimiento automático del habla (ASR) desarrollado por el equipo de NB AI Lab (Nasjonalbiblioteket, Biblioteca Nacional de Noruega). Se trata de un ajuste fino del modelo Qwen3-ASR-0.6B con un tokenizador personalizado, orientado específicamente a la transcripción de habla en noruego bokmål (nb), noruego nynorsk (nn) e inglés (en), incluyendo soporte para code-switching entre estas lenguas.

El modelo emplea la arquitectura Qwen3-ASR, un diseño de tipo transformer orientado a la conversión de audio a texto que combina un codificador de audio con un decodificador basado en lenguaje. Con aproximadamente 782 millones de parámetros totales, se posiciona en la gama compacta de modelos ASR, lo que facilita su despliegue en infraestructuras modestas. El ajuste se ha realizado mediante GRPO (Group Relative Policy Optimization), una técnica de optimización por refuerzo que, en este contexto, probablemente busca refinar la calidad de las transcripciones.

La relevancia del modelo radica en su especialización en lenguas nórdicas, un ámbito tradicionalmente poco cubierto por los grandes modelos ASR multilingües, y en su capacidad para manejar conversaciones con mezcla de idiomas (code-switching), un fenómeno habitual en contextos reales de habla noruega. El modelo se distribuye bajo licencia Apache 2.0, aunque el acceso está restringido (gated) y requiere aceptar las condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (transformer encoder-decoder para audio a texto) |
| Parametros totales | 782.426.112 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | nb (noruego bokmål), nn (noruego nynorsk), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3-ASR-0.6B con un tokenizador personalizado (custom tokenizer), según indica su modelo base NbAiLab/Qwen3-ASR-0.6B-custom-tokenizer. La arquitectura Qwen3-ASR corresponde a un sistema de reconocimiento automático del habla que procesa señales de audio y genera transcripciones textuales. El número total de parámetros (782 millones) supera ligeramente la denominación "0.6B" del modelo base, lo que sugiere que el ajuste fino o el tokenizador personalizado han modificado el recuento de parámetros.

El ajuste se ha llevado a cabo mediante GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo que en tareas de ASR puede emplearse para optimizar métricas de calidad de transcripción como la tasa de error de palabras (WER) directamente, en lugar de depender únicamente de la pérdida de entropía cruzada supervisada. No se dispone de información detallada sobre el volumen de datos de entrenamiento, la composición del corpus ni el proceso de anotación. El nombre del repositorio indica que se trata de una versión "preview" de diciembre de 2026, marcada como "OLD", lo que sugiere que puede existir una versión más reciente.

## Capacidades

- Reconocimiento automático del habla (ASR) en noruego bokmål, noruego nynorsk e inglés.
- Soporte de code-switching: capacidad de transcribir audio en el que se alternan las lenguas noruegas e inglesa dentro de una misma intervención.
- Transcripción de audio a texto mediante el pipeline `automatic-speech-recognition` de la librería transformers.
- Compatible con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue como servicio gestionado.
- Modelo alojado en la región EU (tag `region:eu`), relevante para requisitos de residencia de datos.
- No se dispone de información sobre soporte de tool calling, razonamiento multi-paso, visión u otras capacidades adicionales.

## Casos de uso

- Transcripción de reuniones y actas en noruego: el modelo puede convertir grabaciones de audio de reuniones en texto, manejando tanto bokmål como nynorsk, lo que lo hace adecuado para organismos públicos noruegos que operan con ambas normas escritas.
- Subtitulado automático de contenido audiovisual: integrado en pipelines de postproducción, permite generar subtítulos en noruego e inglés para vídeos, aprovechando su capacidad de code-switching cuando los hablantes alternan lenguas.
- Atención al cliente en centros de contacto nórdicos: transcripción de llamadas en tiempo (casi) real para su análisis, indexación o generación de resúmenes, con soporte para conversaciones que mezclan noruego e inglés.
- Documentación clínica o legal dictada: conversión de dictados en noruego a texto estructurado, donde la especialización en las dos normas del noruego reduce errores frente a modelos multilingües genéricos.
- Investigación lingüística y corpus orales: transcripción de grabaciones de campo o archivos de la Biblioteca Nacional, aprovechando el ajuste específico al dominio nórdico.
- Accesibilidad: generación de transcripciones en directo para personas con discapacidad auditiva en entornos donde se habla noruego o se alterna con inglés.
- Análisis de medios y monitorización: transcripción masiva de emisiones de radio o televisión noruegas para su indexación y búsqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 782 millones de parámetros en precisión completa (fp32) se requieren aproximadamente 3,1 GB solo para los pesos; en fp16/bf16, unos 1,6 GB; en cuantización de 8 bits, alrededor de 0,8 GB. A ello hay que sumar la memoria del codificador de audio y del procesamiento de la señal.
- GPU recomendadas: el modelo es lo suficientemente compacto para ejecutarse en GPUs de consumo. Una RTX 3060 (12 GB), RTX 4060 (8 GB) o RTX 4090 (24 GB) son suficientes. Para despliegues en servidor, una A100 o H100 ofrecerían mayor throughput en procesamiento por lotes.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs con 6 GB o más de VRAM, especialmente con cuantización.
- Opciones de despliegue: transformers (librería nativa), y potencialmente vLLM o TGI si soportan la arquitectura qwen3_asr; llama.cpp/Ollama no está confirmado para esta arquitectura. El tag `endpoints_compatible` sugiere despliegue mediante Hugging Face Inference Endpoints.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Contexto | Notas |
|---|---|---|---|---|---|
| Nordlyd ASR Qwen0.6B (este) | 782 M | nb, nn, en | Apache 2.0 | no disponible | Ajuste fino con GRPO, code-switching, acceso gated |
| Whisper large-v3 (OpenAI) | ~1.550 M | Multilingüe (incl. noruego) | MIT | 30 s de audio | Modelo ASR generalista, sin especialización nórdica |
| NB-Whisper (NbAiLab) | ~1.550 M (large) | Noruego e inglés | Apache 2.0 | 30 s de audio | Familia ASR de NB AI Lab basada en Whisper, especializada en noruego |
| Qwen3-ASR-0.6B (base) | ~600 M | Multilingüe | Apache 2.0 | no disponible | Modelo base sin ajuste específico al noruego |

No se dispone de datos de rendimiento comparativo (WER) en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargar el modelo.
- Versión "preview" y marcada como "OLD": el nombre del repositorio indica que se trata de una versión preliminar y antigua, por lo que podría existir una versión más reciente o correcciones posteriores. No se recomienda su uso en producción sin verificar el estado actual.
- Cobertura lingüística limitada: solo soporta noruego bokmål, noruego nynorsk e inglés; no es adecuado para otras lenguas.
- Riesgo de alucinación: como todo modelo generativo de ASR, puede producir transcripciones plausibles pero incorrectas, especialmente en audio con ruido, acentos marcados o solapamiento de hablantes.
- Sin datos de benchmarks publicados: no es posible evaluar su calidad objetiva frente a alternativas sin pruebas propias.
- Sesgos: no se dispone de información sobre sesgos demográficos, dialectales o de género en los datos de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben revisarse.
- Sin información sobre límites de contexto de audio: se desconoce la duración máxima de audio procesable en una sola pasada.

## Enlaces

- Hugging Face: https://huggingface.co/NbAiLab/nordlyd-asr-qwen06B-dec26preview-OLD
- Modelo base: https://huggingface.co/NbAiLab/Qwen3-ASR-0.6B-custom-tokenizer
- Organización NbAiLab: https://huggingface.co/NbAiLab
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
