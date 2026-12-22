# bharatgenai/Shrutam-2

## Resumen

Shrutam-2 es un modelo de reconocimiento automático del habla (ASR) multilingüe desarrollado por BharatGen AI, orientado a lenguas índicas. A diferencia de los ASR clásicos que combinan un encoder acústico con un decodificador externo, Shrutam-2 integra una arquitectura híbrida de tipo Conformer con un módulo de mezcla de expertos (MoE) y un componente de modelo de lenguaje, lo que le permite transcribir y normalizar texto de forma conjunta en 12 idiomas del subcontinente indio.

El modelo cuenta con aproximadamente 1.910 millones de parámetros (1.907.830.792 según los metadatos del Hub) y se distribuye en formato safetensors con código personalizado (`custom_code`), lo que exige confiar en la implementación remota del repositorio. Su relevancia actual radica en cubrir un hueco históricamente desatendido: ASR de calidad para hindi, maratí, tamil, telugu, malayalam, canarés, odia, bengalí, urdu, asamés, guyaratí y panyabí, con licencia Apache 2.0 y acceso restringido (gated) que requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con mezcla de expertos (MoE) y componente LLM |
| Parametros totales | 1.907.830.792 (~1,91 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hi, mr, ta, te, ml, kn, or, bn, ur, as, gu, pa (12 lenguas índicas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código personalizado) |

## Arquitectura y entrenamiento

La arquitectura combina un backbone Conformer, habitual en ASR por su capacidad de modelar dependencias locales y globales en señales de audio mediante bloques de atención y convolución, con un mecanismo de mezcla de expertos (MoE) que reparte la carga computacional entre subredes especializadas. Además, el modelo incorpora un componente de modelo de lenguaje (etiquetado como `llm` en los tags del repositorio), lo que sugiere un enfoque de decodificación o rescoring lingüístico integrado para mejorar la coherencia de las transcripciones.

No se dispone en la información proporcionada de detalles sobre el número de tokens de audio utilizados en el entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se especifican innovaciones concretas como decodificación especulativa o atención lineal. El repositorio incluye una referencia a un artículo en arXiv (2601.19451), que presumiblemente documenta el diseño y los resultados, pero su contenido no está disponible en esta ficha.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en 12 lenguas índicas: hindi, maratí, tamil, telugu, malayalam, canarés, odia, bengalí, urdu, asamés, guyaratí y panyabí.
- Transcripción multilingüe con un único modelo, sin necesidad de instanciar un checkpoint por idioma.
- Integración de un componente de modelo de lenguaje que puede contribuir a la normalización y corrección del texto transcrito.
- Capacidad de mezcla de expertos para especializar el procesamiento según el idioma o el tipo de señal.
- No se ha documentado en la información disponible soporte de tool calling, function calling, agentes o razonamiento multi-paso, ni capacidades de visión o audio más allá del propio ASR.
- No se especifica un modo de "pensamiento" (thinking mode) ni etiquetas think.

## Casos de uso

- Subtitulado y transcripción de contenido audiovisual en lenguas índicas: el modelo puede generar transcripciones para vídeo, pódcast o retransmisiones en cualquiera de los 12 idiomas soportados, lo que resulta útil para plataformas de streaming regionales que necesitan cubrir idiomas con poca oferta de ASR de calidad.
- Atención al cliente por voz: integrado en un pipeline de telefonía o call center, el modelo transcribe llamadas en hindi, tamil o bengalí para alimentar sistemas de análisis de sentimiento o búsqueda posterior, aprovechando su cobertura multilingüe con un único despliegue.
- Accesibilidad y documentación para administraciones públicas: transcripción de trámites, declaraciones o audiencias en lenguas cooficiales o regionales de la India, donde la disponibilidad de ASR comercial es limitada.
- Generación de subtítulos automáticos para educación: grabaciones de clases o cursos en línea en maratí, telugu o canarés pueden transcribirse para producir apuntes y materiales accesibles.
- Indexación y búsqueda de archivos de audio: transcripción masiva de archivos de radio, archivos históricos o grabaciones de campo para habilitar búsqueda por texto sobre contenido hablado en múltiples idiomas.
- Evaluación de calidad de audio y minería de datos: uso del modelo como componente de un pipeline de anotación automática para construir datasets de ASR en lenguas índicas, aprovechando su licencia Apache 2.0 y su naturaleza multilingüe.
- Sistemas de accesibilidad en tiempo real: transcripción de voz a texto para personas con discapacidad auditiva en contextos donde se hablan varias lenguas índicas, desplegando el modelo en servidor con latencia controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~1,91 mil millones de parámetros, en precisión completa (fp32) se requerirían aproximadamente 7,6 GB solo para pesos; en fp16/bf16 unos 3,8 GB; en cuantización de 8 bits alrededor de 1,9 GB y en 4 bits cerca de 1 GB. Estas cifras son estimaciones a partir del número de parámetros, no datos publicados por el autor.
- GPU recomendadas: para producción con throughput alto, GPU de centro de datos como A100, H100 o L40S; para inferencia de menor volumen, RTX 4090, RTX 3090 o A10G son suficientes en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en fp16, y en tarjetas de 4-6 GB si se aplica cuantización.
- Opciones de despliegue: al tratarse de un modelo con `custom_code`, no es trivial cargarlo en runtimes genéricos como llama.cpp u Ollama; el despliegue más directo es mediante la librería `transformers` con `trust_remote_code=True`. Para serving a escala se podría envolver en un servidor propio o en TGI/vLLM si la implementación personalizada lo permite, aunque no está confirmado.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shrutam-2 | ~1,91 mil millones | no disponible | 12 lenguas índicas | Apache 2.0 | Gated en Hugging Face |
| Whisper large-v3 (OpenAI) | ~1,55 mil millones | 30 s de audio por ventana | ~99 idiomas | MIT | Abierto |
| IndicWhisper / AI4Bharat | no disponible | no disponible | lenguas índicas | no disponible | Abierto |
| SeamlessM4T v2 (Meta) | ~2,3 mil millones | no disponible | ~100 idiomas | CC-BY-NC 4.0 | Abierto (no comercial) |

La comparativa se ofrece a título orientativo: Shrutam-2 se posiciona como una alternativa específica para lenguas índicas con licencia permisiva (Apache 2.0), frente a Whisper, que cubre más idiomas pero no está especializado en el subcontinente, y frente a SeamlessM4T, cuya licencia no permite uso comercial. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede complicar la automatización de pipelines.
- Código personalizado: el repositorio requiere `trust_remote_code=True`, lo que implica ejecutar código del autor y auditar su contenido antes de usarlo en producción.
- Sesgos conocidos: no se documentan en la información disponible, pero al entrenarse en lenguas índicas es esperable un sesgo hacia variedades y acentos mayoritarios de cada idioma.
- Riesgo de alucinación: como todo modelo de ASR con componente de lenguaje, puede generar texto plausible pero incorrecto en segmentos de audio ruidosos o con solapamiento de voces.
- Limitaciones de contexto: no se especifica la duración máxima de audio procesable; habrá que consultar la model card o el paper para conocerla.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos adicionales del acceso gated.
- Caveats para producción: al no haber benchmarks públicos en la información disponible, se recomienda evaluar el modelo con un conjunto propio antes de desplegarlo, y verificar el soporte real de cada uno de los 12 idiomas con muestras representativas.

## Enlaces

- Hugging Face: https://huggingface.co/bharatgenai/Shrutam-2
- Artículo arXiv referenciado en los tags: https://arxiv.org/abs/2601.19451
- Repositorio del autor en Hugging Face: https://huggingface.co/bharatgenai
