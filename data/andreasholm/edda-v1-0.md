# AndreasHolm/edda-v1.0

## Resumen

Edda v1.0 es un modelo de reconocimiento automático del habla (ASR) en danés desarrollado por AndreasHolm, obtenido mediante ajuste fino del modelo Whisper large-v3-turbo de OpenAI. Está publicado en Hugging Face bajo el pipeline `automatic-speech-recognition` y la librería `transformers`, con pesos en formato safetensors y un total de 808.878.080 parámetros (aproximadamente 809 millones).

El modelo está especializado exclusivamente en danés (`da`), lo que lo orienta a transcripción de audio en ese idioma con un modelo derivado de una arquitectura ya optimizada para velocidad y precisión multilingüe. La model card está prácticamente vacía ("Coming soon"), por lo que no hay información publicada sobre datos de entrenamiento, evaluación ni condiciones de uso.

Su relevancia es limitada por el momento: se trata de un lanzamiento muy reciente (creado en diciembre de 2026) con cero descargas y cero likes, sin licencia declarada y sin benchmarks publicados. Resulta útil únicamente como referencia de un fine-tuning de Whisper large-v3-turbo para danés, pero no hay evidencia pública de su calidad frente a alternativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para ASR), base openai/whisper-large-v3-turbo |
| Parametros totales | 808.878.080 (~809 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper; no especificada en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | danes (da) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,6 GB |
| Libreria | transformers |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo se basa en `openai/whisper-large-v3-turbo`, la variante reducida de Whisper large-v3 que reduce el número de capas del decoder para acelerar la inferencia manteniendo la arquitectura encoder-decoder transformer original de Whisper. Edda v1.0 es un ajuste fino (finetune) de ese checkpoint base, con el objetivo de especializarlo en transcripción de audio en danés.

No se ha publicado información sobre el conjunto de datos de entrenamiento, el número de horas de audio, ni si se aplicaron técnicas de optimización como RLHF o DPO (poco habituales en ASR). La model card únicamente indica que parte de las transcripciones de entrenamiento toman su puntuación y capitalización del dataset MOSEL (FBK-MT/mosel, licencia CC BY 4.0). No hay datos sobre hiperparámetros, duración del entrenamiento ni estrategia de evaluación.

## Capacidades

- Reconocimiento automático del habla en danés (transcripción de audio a texto).
- Hereda las capacidades del decoder de Whisper large-v3-turbo para generar transcripciones con puntuación y mayúsculas, aunque el autor no detalla el comportamiento resultante.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta soporte multilingüe más allá del danés declarado en los metadatos.
- No se documentan capacidades de visión, audio generativo ni modo de razonamiento explícito.
- No hay información sobre marcas de tiempo (timestamps), detección de idioma ni traducción.

## Casos de uso

- Transcripción de reuniones y entrevistas en danés: el modelo puede convertir grabaciones de audio en texto plano aprovechando el ajuste específico al idioma, aunque no hay datos publicados de precisión que lo respalden.
- Subtitulado automático de contenido audiovisual danés: al derivar de Whisper, es compatible con pipelines de generación de subtítulos, si bien no se documenta soporte de timestamps.
- Archivado y búsqueda de audio histórico en danés: permite indexar grabaciones mediante transcripción previa para su posterior búsqueda textual.
- Atención al cliente con grabaciones telefónicas: podría emplearse para transcribir llamadas en danés y alimentar sistemas de análisis de calidad, siempre que se valide su rendimiento real.
- Investigación lingüística sobre danés hablado: útil como herramienta de transcripción para corpus orales, con la cautela de no existir evaluación publicada.
- Prototipado de asistentes de voz en danés: integrable vía `transformers` en pipelines de ASR para aplicaciones de dictado o comandos de voz.
- Evaluación comparativa de fine-tunings de Whisper: sirve como punto de partida para reproducir o comparar ajustes sobre large-v3-turbo en danés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con ~809 M parámetros en safetensors (1,6 GB en el repo), la inferencia en fp32 rondaría los 3-4 GB de VRAM y en fp16/bf16 aproximadamente 1,6-2 GB, más el overhead de activaciones y buffers de audio.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, así como en A100/H100 para despliegues por lotes.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM en precisión reducida, aunque no hay confirmación oficial.
- Opciones de despliegue: `transformers` (librería declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Edda v1.0 (AndreasHolm) | ~809 M | no disponible | da | no disponible | Hugging Face, 0 descargas |
| openai/whisper-large-v3-turbo | ~809 M | ventana de audio de Whisper | multilingüe | MIT (según el modelo base) | Hugging Face, ampliamente usado |
| openai/whisper-large-v3 | ~1.550 M | ventana de audio de Whisper | multilingüe | MIT (según el modelo base) | Hugging Face, ampliamente usado |
| Modelos ASR específicos para danés | no disponible | no disponible | da | no disponible | no disponible |

La comparación principal es con su modelo base: Edda v1.0 comparte arquitectura y tamaño con whisper-large-v3-turbo, pero restringe el idioma al danés y carece de benchmarks públicos que demuestren una mejora sobre el base. No se dispone de datos sobre otros modelos ASR daneses comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card está sin completar ("Coming soon"): no hay información sobre entrenamiento, evaluación ni uso previsto.
- Licencia no disponible: no se puede asumir uso comercial permitido; es necesario contactar al autor antes de cualquier despliegue en producción.
- Cero descargas y cero likes: no hay evidencia pública de validación por parte de la comunidad.
- Sin benchmarks publicados: se desconoce su tasa de error (WER) frente al modelo base o a alternativas.
- Especializado únicamente en danés: no debe esperarse buen rendimiento en otros idiomas.
- Riesgo de alucinación típico de Whisper en segmentos con ruido, silencios o audio de baja calidad; no hay documentación específica sobre mitigaciones.
- Posibles sesgos heredados del modelo base y de las transcripciones de entrenamiento (incluido el dataset MOSEL), no analizados por el autor.
- No se documentan requisitos de formato de audio, muestreo ni límites de duración.

## Enlaces

- Hugging Face: https://huggingface.co/AndreasHolm/edda-v1.0
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset citado (MOSEL): https://huggingface.co/datasets/FBK-MT/mosel
