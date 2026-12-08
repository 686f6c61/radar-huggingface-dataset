# ddcnb/Iris-ASR-0.8B

## Resumen

Iris-ASR-0.8B es un modelo de reconocimiento automático del habla (ASR) desarrollado por el usuario ddcnb, un fine-tuning del modelo base ai-sage/GigaAM-Multilingual-v2. Está especializado en la transcripción de audio en tres idiomas: kazajo (kk), ruso (ru) e inglés (en), con especial énfasis en el kazajo, un idioma con recursos limitados en el ecosistema ASR. El modelo emplea una arquitectura de tipo RNNT (Recurrent Neural Network Transducer) con capacidad de streaming, lo que permite transcripción incremental en tiempo real.

Con 776 millones de parámetros, el modelo se sitúa en un rango de tamaño que facilita el despliegue en infraestructura moderada, y su licencia Apache 2.0 permite uso comercial sin restricciones significativas. La relevancia actual radica en la escasez de modelos ASR de calidad para kazajo y en la demanda creciente de sistemas de transcripción multilingües que cubran lenguas de Asia Central junto con ruso e inglés.

El modelo se distribuye con acceso restringido (gated) en Hugging Face, requiere aceptar condiciones de uso, y está etiquetado para la librería transformers con código personalizado (custom_code), lo que implica que su carga requiere confiar en implementaciones no estándar del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RNNT (Recurrent Neural Network Transducer), basada en GigaAM-Multilingual-v2 |
| Parámetros totales | 776.477.605 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | kk (kazajo), ru (ruso), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 3.1 GB |
| Pipeline | automatic-speech-recognition |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura GigaAM-Multilingual-v2 de ai-sage, un sistema ASR de tipo RNNT (Recurrent Neural Network Transducer). La arquitectura RNNT combina un encoder acústico con un predictor y una red conjunta (joint network), lo que permite alineamiento monotónico entre audio y texto sin necesidad de segmentación previa. La característica de streaming del modelo sugiere que el encoder está diseñado para procesar audio de forma incremental, posibilitando transcripción en tiempo real con latencia controlada.

El fine-tuning se realizó sobre el modelo base multilingüe, con evaluación en el dataset google/fleurs para los tres idiomas soportados. La model card indica que los resultados de WER se obtuvieron con la cabeza end-to-end (e2e head) y sin indicación explícita de idioma (no language hint), lo que implica que el modelo detecta el idioma automáticamente. No se dispone de información sobre el número de tokens de audio utilizados en el entrenamiento, la composición exacta del dataset de fine-tuning ni si se aplicaron técnicas de aumento de datos o regularización específicas.

## Capacidades

- Reconocimiento automático del habla (ASR) en kazajo, ruso e inglés.
- Transcripción con detección automática de idioma (sin necesidad de indicar el idioma de entrada).
- Capacidad de streaming: procesamiento incremental de audio para transcripción en tiempo real.
- Extracción de características (feature-extraction) según las etiquetas del repositorio.
- Cabeza end-to-end (e2e head) para decodificación directa de audio a texto.
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se ha documentado soporte de visión, audio generation ni otras modalidades más allá de la transcripción de voz.

## Casos de uso

- Transcripción de reuniones y conferencias en kazajo: el modelo permite convertir audio de reuniones en texto con una tasa de error del 4,18% en FLEURS kk, adecuado para actas y documentación en entornos empresariales de Kazajistán.
- Subtitulado automático de contenido audiovisual multilingüe: con soporte para kk, ru y en y detección automática de idioma, puede generar subtítulos para plataformas de vídeo que operan en Asia Central y Rusia.
- Atención al cliente por voz en ruso: con un WER del 2,94% en FLEURS ru, el modelo es adecuado para sistemas de IVR y transcripción de llamadas en centros de contacto.
- Transcripción de entrevistas y periodismo en inglés: el WER del 5,12% en FLEURS en permite su uso en herramientas de dictado y documentación periodística.
- Sistemas de accesibilidad para personas con discapacidad auditiva: la transcripción en tiempo real (streaming) facilita la generación de subtítulos en vivo en eventos y aulas.
- Procesamiento de archivos de audio históricos o de archivo en kazajo y ruso: el modelo puede transcribir grabaciones para digitalización de archivos sonoros en instituciones culturales.
- Integración en pipelines de análisis de llamadas: al ser un modelo de 776M de parámetros, puede desplegarse en servidores con GPU moderadas para procesar lotes de audio de forma eficiente.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) en el conjunto de test de FLEURS:

| Dataset | Idioma | Métrica | Valor |
|---|---|---|---|
| FLEURS kk (test) | Kazajo | WER, e2e head, sin indicación de idioma | 4,18% |
| FLEURS ru (test) | Ruso | WER, e2e head, sin indicación de idioma | 2,94% |
| FLEURS en (test) | Inglés | WER, e2e head, sin indicación de idioma | 5,12% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 776M de parámetros; en precisión completa (fp32) requeriría aproximadamente 3,1 GB, en fp16 unos 1,6 GB y en int8 alrededor de 0,8 GB. Estas cifras son estimaciones basadas en el tamaño de los pesos y no incluyen memoria adicional para activaciones ni buffers de audio.
- GPU recomendadas: el modelo cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 (8 GB) o RTX 4090 (24 GB). Para despliegue en servidor, una A100 o H100 no serían necesarias por tamaño, pero podrían usarse para procesamiento por lotes de alto rendimiento.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM en cuantización int8, o 8 GB en fp16.
- Opciones de despliegue: al estar basado en transformers con custom_code, se puede cargar con la librería transformers. No se ha documentado soporte para vLLM, llama.cpp, Ollama o TGI, dado que es un modelo ASR y no un modelo de lenguaje. El streaming sugiere que puede integrarse en pipelines de audio en tiempo real.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER FLEURS (kk/ru/en) | Licencia | Acceso |
|---|---|---|---|---|---|
| Iris-ASR-0.8B | 776M | kk, ru, en | 4,18 / 2,94 / 5,12 | Apache 2.0 | Gated |
| GigaAM-Multilingual-v2 (base) | no disponible | multilingüe | no disponible | no disponible | no disponible |
| Whisper large-v3 (OpenAI) | 1.550M | multilingüe (99 idiomas) | no disponible para kk | MIT | Abierto |
| Vosk (modelos kk) | variable | kk, ru, en | no disponible | Apache 2.0 | Abierto |

No se dispone de datos de benchmarks comparativos directos entre Iris-ASR-0.8B y otros modelos ASR en la información proporcionada. La comparativa se limita a características generales.

## Limitaciones y advertencias

- Los resultados de WER son declarados por el autor y no han sido verificados de forma independiente (verified: false en el model-index).
- El modelo solo soporta tres idiomas (kk, ru, en); no cubre otras lenguas de Asia Central ni otros idiomas.
- No se ha documentado el comportamiento del modelo ante acentos, ruido de fondo, audio de baja calidad o habla espontánea fuera de los conjuntos de evaluación.
- Riesgo de alucinación en la transcripción: como todo modelo ASR, puede generar texto plausible pero incorrecto en segmentos de audio ambiguos o con ruido.
- El acceso es restringido (gated): requiere aceptar condiciones en Hugging Face antes de su descarga, lo que puede limitar su uso en entornos automatizados.
- El modelo requiere custom_code para cargarse con transformers, lo que implica confiar en la implementación del repositorio y puede complicar la integración en pipelines estándar.
- No se dispone de información sobre sesgos demográficos o lingüísticos específicos del fine-tuning.
- La licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben revisarse antes de su uso en producción.
- No se ha documentado el rendimiento en streaming en términos de latencia ni la longitud máxima de audio procesable.

## Enlaces

- Hugging Face: https://huggingface.co/ddcnb/Iris-ASR-0.8B
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Dataset de evaluación: https://huggingface.co/datasets/google/fleurs
