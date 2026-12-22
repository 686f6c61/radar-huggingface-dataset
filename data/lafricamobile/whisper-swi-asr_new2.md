# LAfricaMobile/whisper-swi-asr_new2

## Resumen

`whisper-swi-asr_new2` es un modelo de reconocimiento automático del habla (ASR) desarrollado por LAfricaMobile, obtenido mediante ajuste fino (fine-tuning) de `openai/whisper-medium` sobre datos de habla en suajili (swahili). El identificador del repositorio (`swi`) sugiere que el objetivo es la transcripción de audio en esa lengua, un caso de uso con escasa cobertura en los modelos multilingües generalistas de Whisper.

El modelo conserva la arquitectura encoder-decoder transformer de Whisper en su variante *medium*, con 763.857.920 parámetros y un tamaño de repositorio de 3,1 GB en formato safetensors. Se distribuye bajo licencia Apache 2.0, aunque el acceso está restringido (gated) y requiere aceptar las condiciones en Hugging Face. La model card no declara idiomas soportados ni pipeline, y el model-index oficial no incluye resultados de benchmarks.

Su relevancia radica en que cubre un hueco idiomático concreto: la transcripción de suajili con un modelo derivado de una base ampliamente probada, lo que facilita su integración en pipelines existentes de Whisper y su despliegue con herramientas estándar del ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper medium (encoder-decoder transformer) |
| Parametros totales | 763.857.920 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (Whisper medium trabaja con ventanas de audio de 30 s; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible en la model card (compatible con cuantizaciones estándar de Whisper: fp16, int8, GGUF) |
| Idiomas soportados | No disponibles (el identificador del repositorio sugiere suajili) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-medium`, un transformer encoder-decoder entrenado por OpenAI para ASR y traducción de voz. La variante medium emplea 24 capas de encoder y 24 de decoder, con dimensión oculta de 1024 y 16 cabezas de atención, lo que da lugar a los 763,8 millones de parámetros reportados en los metadatos del Hub. El modelo se ha generado con la librería `transformers` (`generated_from_trainer`), lo que indica un ajuste fino supervisado estándar sobre el checkpoint base.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, el número de épocas, la tasa de aprendizaje ni si se aplicaron técnicas de regularización o aumentado de datos. Tampoco se documenta el uso de RLHF, DPO u otras fases de alineación, algo habitual en modelos ASR. La innovación técnica principal es el propio ajuste fino a un dominio lingüístico poco representado, aprovechando la arquitectura y los tokenizadores de Whisper sin modificaciones estructurales.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en suajili, según el identificador del repositorio.
- Hereda las capacidades base de Whisper medium: detección de actividad de voz, segmentación por ventanas de 30 segundos y transcripción con marcas de tiempo.
- Soporte multilingüe potencial heredado de Whisper medium (99 idiomas en el modelo original), aunque el ajuste fino puede degradar el rendimiento en idiomas distintos del suajili.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión ni audio más allá de la propia tarea ASR.
- No se documenta capacidad de traducción de voz a texto (speech translation) tras el ajuste fino.

## Casos de uso

- Transcripción de llamadas de atención al cliente en suajili: el modelo convierte grabaciones de centros de contacto en texto para su análisis posterior, aprovechando la ventana de 30 segundos de Whisper y su capacidad de segmentación automática.
- Subtitulado automático de contenido audiovisual en suajili: integrado en un pipeline de procesamiento de vídeo, genera transcripciones con marcas de tiempo que después se traducen o se publican como subtítulos.
- Generación de actas y resúmenes de reuniones: combinado con un modelo de lenguaje posterior, la transcripción en suajili sirve de entrada para resúmenes estructurados en entornos corporativos de África Oriental.
- Accesibilidad para personas con discapacidad auditiva: transcripción en tiempo casi real de discursos, clases o conferencias en suajili para su publicación como texto.
- Análisis de encuestas y entrevistas cualitativas: investigadores que recogen audio en suajili pueden transcribir grandes volúmenes de entrevistas sin depender de servicios propietarios.
- Moderación y búsqueda de contenido en plataformas de audio: indexación de pódcasts y emisiones de radio en suajili para permitir búsquedas por texto sobre el contenido hablado.
- Integración en asistentes de voz locales: como componente ASR en un pipeline de voz a texto dentro de aplicaciones móviles o de borde para usuarios suajiliparlantes.

## Benchmarks y rendimiento

El model-index oficial declara una entrada para `whisper-swi-asr_new2` con la lista de resultados vacía. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,6 GB para los pesos (763,8 M de parámetros a 2 bytes), más overhead de activaciones y buffers, en torno a 2-3 GB en total.
- VRAM estimada en int8: alrededor de 0,8 GB para los pesos, con un total de 1-2 GB incluyendo overhead.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, como RTX 3050, RTX 3060, RTX 4060 o superiores; en entornos de servidor, A100, H100, L4 o T4.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM; también puede ejecutarse en CPU con cuantización int8, aunque con mayor latencia.
- Opciones de despliegue: `transformers` (pipeline de ASR), `faster-whisper` (CTranslate2), `whisper.cpp` / `llama.cpp` con conversión a GGUF, y servidores de inferencia como TGI o vLLM si se adapta el modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-swi-asr_new2 | 763,8 M | No disponible (ventana ASR de 30 s) | Sin benchmarks publicados | Apache 2.0 | Gated en Hugging Face |
| openai/whisper-medium | 769 M | Ventana ASR de 30 s | Benchmarks públicos de OpenAI (WER multilingüe) | MIT | Abierto en Hugging Face |
| openai/whisper-large-v3 | 1.550 M | Ventana ASR de 30 s | Mejor WER multilingüe que medium | MIT | Abierto en Hugging Face |
| whisper-small | 244 M | Ventana ASR de 30 s | Menor precisión que medium | MIT | Abierto en Hugging Face |

La comparativa se centra en la familia Whisper porque el modelo es un ajuste fino de `openai/whisper-medium`. No se dispone de datos de rendimiento del modelo ajustado frente a sus alternativas, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- No se han publicado métricas de WER ni evaluaciones formales; el rendimiento real en suajili es desconocido.
- El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede complicar la automatización en CI/CD.
- El ajuste fino sobre un único idioma puede degradar el rendimiento en otros idiomas soportados originalmente por Whisper medium.
- La model card no documenta sesgos conocidos, composición del dataset ni posibles sesgos de dominio (acentos, género, edad de los hablantes).
- Riesgo de alucinación inherente a los modelos ASR de Whisper, especialmente en segmentos con silencio, ruido o audio de baja calidad.
- La licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben revisarse antes de su uso en producción.
- No se documenta la longitud máxima de audio procesable ni el comportamiento con audios largos más allá de la segmentación estándar de Whisper.
- El repositorio no declara pipeline ni idiomas en los metadatos del Hub, lo que dificulta su descubrimiento y filtrado automático.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LAfricaMobile/whisper-swi-asr_new2
- Modelo base: https://huggingface.co/openai/whisper-medium
- Repositorio de Whisper en OpenAI: https://github.com/openai/whisper
- Paper de Whisper (Robust Speech Recognition via Large-Scale Weak Supervision): https://arxiv.org/abs/2212.04356
