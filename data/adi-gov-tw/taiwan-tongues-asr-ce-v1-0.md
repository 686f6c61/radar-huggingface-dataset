# adi-gov-tw/Taiwan-Tongues-ASR-CE-v1.0

## Resumen

Taiwan-Tongues-ASR-CE-v1.0 es un modelo de reconocimiento automático del habla (ASR) publicado por adi-gov-tw, un proyecto vinculado a la administración pública taiwanesa (etiqueta `dginfra`). Se trata de un ajuste fino de `openai/whisper-large-v2` orientado a lenguas de Taiwán: mandarín (`zh`), taiwanés min nan (`nan`), hakka (`hak`) e inglés (`en`). El modelo se distribuye ya convertido a formato CTranslate2 (`model.bin`), lo que permite cargarlo directamente con `faster-whisper` para inferencia de baja latencia.

El problema que resuelve es la cobertura insuficiente de las lenguas minoritarias de Taiwán en los sistemas ASR comerciales: el taiwanés y el hakka tienen pocos recursos y una presencia muy limitada en los corpus de entrenamiento habituales. Al partir de Whisper large-v2 (un transformer encoder-decoder de unos 1.550 millones de parámetros) y ajustarlo sobre corpus específicos, el proyecto busca transcripciones utilizables en contextos administrativos y de servicio público.

Es relevante ahora porque se publica como modelo de solo inferencia listo para producción (no para reentrenamiento), con licencia Apache 2.0, y porque el ecosistema `faster-whisper`/CTranslate2 reduce los requisitos de hardware frente a la inferencia con PyTorch. El repositorio ocupa 3,1 GB y acumula 403 descargas y 15 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v2), convertido a CTranslate2 |
| Parametros totales | Aproximadamente 1.550 millones (heredados de `openai/whisper-large-v2`; cifra no explicitada en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | No disponible en la model card; el formato CTranslate2 admite cuantizaciones int8/float16, pero el repo publica `model.bin` sin detallar el tipo |
| Idiomas soportados | `zh` (mandarín), `nan` (taiwanés min nan), `hak` (hakka), `en` (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (`model.bin`), con `config.json`, `preprocessor_config.json`, `tokenizer.json` y `vocabulary.json` |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `openai/whisper-large-v2`, un transformer encoder-decoder con atención estándar diseñado para transcripción de audio en ventanas de 30 segundos. La conversión a CTranslate2 implica que los pesos se han optimizado para inferencia (operadores fusionados y, presumiblemente, precisión reducida), pero la model card no especifica el tipo de cuantización aplicado ni el tamaño efectivo de los pesos resultantes.

La model card no documenta el número de tokens de audio utilizados, la composición exacta del corpus de ajuste ni si hubo etapas de RLHF o DPO (en ASR no son habituales). Sí remite al repositorio de GitHub del proyecto para los scripts de entrenamiento (`run.sh`, `train_asr.py`) y a un dataset asociado (`adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-zhtw`) en formato WebDataset tar, con soporte para `train.tsv`/`test.tsv`. Los parámetros de entrenamiento mencionados incluyen `--model_name_or_path`, `--corpus_data_dir`, `--dataset_config_name` y `--language` (`zh`, `nan`, `hak`, `en`). No se detallan hiperparámetros, epochs ni métricas de validación.

## Capacidades

- Transcripción de voz a texto en mandarín, taiwanés min nan, hakka e inglés.
- Reconocimiento multilingüe con selección de idioma por código (`zh`, `nan`, `hak`, `en`).
- Inferencia optimizada mediante CTranslate2 y compatible con `faster-whisper`.
- Procesamiento de audio en ventanas de 30 segundos, con la segmentación y el padding propios de Whisper.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No incluye modo de razonamiento ni etiquetas think.
- No dispone de capacidades de visión, audio generativo ni síntesis de voz.

## Casos de uso

- Transcripción de actas y sesiones administrativas: el modelo puede convertir grabaciones de reuniones públicas en texto para mandarín, taiwanés y hakka, lo que encaja con el origen institucional del proyecto (`dginfra`).
- Subtitulado de contenido audiovisual en lenguas de Taiwán: útil para televisiones y plataformas que necesitan subtítulos en taiwanés o hakka, idiomas con poca cobertura en servicios comerciales.
- Atención ciudadana por voz: integración en líneas de atención telefónica para transcribir consultas en mandarín o taiwanés antes de derivarlas a un agente o a un sistema de tickets.
- Archivo y preservación lingüística: transcripción de grabaciones de campo de hablantes de hakka y min nan para construir corpus anotados y buscables.
- Accesibilidad en aulas y conferencias: generación de transcripciones en tiempo casi real con `faster-whisper`, aprovechando la inferencia optimizada en CTranslate2.
- Análisis de medios y monitorización: indexación de emisiones de radio o televisión en lenguas locales para búsqueda posterior por palabras clave.
- Documentación clínica o legal dictada: transcripción de dictados en mandarín e inglés en entornos donde se requiere despliegue local sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de WER/CER por idioma ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia, Whisper large-v2 en float16 ronda los 3 GB de VRAM; en CTranslate2 con cuantización int8 suele bajar a 1,5-2 GB, pero el repo no declara el tipo de cuantización de `model.bin`.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para float16; para int8, GPUs consumer de gama media como RTX 3060 o superiores son suficientes.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, siempre que la cuantización del `model.bin` lo permita.
- Opciones de despliegue: `faster-whisper` (recomendado por el formato CTranslate2), CTranslate2 directamente; no es compatible sin conversión con `llama.cpp`, Ollama ni TGI, que no soportan Whisper en CTranslate2.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Taiwan-Tongues-ASR-CE-v1.0 | ~1.550 M (Whisper large-v2) | 30 s por ventana | zh, nan, hak, en | Apache 2.0 | Hugging Face, CTranslate2 |
| openai/whisper-large-v2 | ~1.550 M | 30 s por ventana | ~99 idiomas (sin cobertura específica de nan/hak) | MIT | Hugging Face, PyTorch |
| openai/whisper-large-v3 | ~1.550 M | 30 s por ventana | ~99 idiomas | MIT | Hugging Face, PyTorch |
| Taiwan-Tongues-ASR-CE-pretrained | ~1.550 M (Whisper large-v2) | 30 s por ventana | zh, nan, hak, en | Apache 2.0 | Hugging Face, reentrenable |

La diferencia clave frente a Whisper large-v2/v3 es la especialización en taiwanés y hakka, lenguas con poca representación en los modelos originales. Frente a la variante `pretrained` del mismo proyecto, esta versión v1.0 está pensada solo para inferencia y no para seguir ajustando.

## Limitaciones y advertencias

- Modelo de solo inferencia: la model card indica explícitamente que no es adecuado para reentrenamiento; para ajuste fino debe usarse `Taiwan-Tongues-ASR-CE-pretrained`.
- No se documentan métricas de WER/CER, por lo que el rendimiento real en cada idioma es desconocido.
- El corpus de ajuste y su composición no están detallados, lo que dificulta evaluar sesgos de dominio (acentos, ruido, calidad de micrófono).
- Whisper tiene una ventana fija de 30 segundos; audios más largos requieren segmentación externa, con riesgo de errores en los cortes.
- Riesgo de alucinación típico de Whisper en silencios o audio de baja calidad (repeticiones, texto inventado).
- La cobertura de `nan` y `hak` depende de la cantidad y calidad de datos del proyecto; no hay garantía de precisión uniforme entre idiomas.
- Licencia Apache 2.0: permite uso comercial, pero la model card remite a las condiciones del proyecto en GitHub, que conviene revisar.
- El repositorio no detalla la cuantización de `model.bin`, lo que complica estimar con precisión los requisitos de VRAM y la latencia.

## Enlaces

- Hugging Face: https://huggingface.co/adi-gov-tw/Taiwan-Tongues-ASR-CE-v1.0
- Modelo preentrenado (reentrenable): https://huggingface.co/adi-gov-tw/Taiwan-Tongues-ASR-CE-pretrained
- Dataset: https://huggingface.co/datasets/adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-zhtw
- Repositorio GitHub del proyecto: https://github.com/adi-gov-tw/Taiwan-Tongues-ASR-CE
- Modelo base: https://huggingface.co/openai/whisper-large-v2
