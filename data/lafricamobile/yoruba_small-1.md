# LAfricaMobile/yoruba_small-1

## Resumen

LAfricaMobile/yoruba_small-1 es un modelo de reconocimiento automático del habla (ASR) para yoruba, desarrollado por LAfricaMobile mediante ajuste fino (fine-tuning) del modelo base NCAIR1/Yoruba-ASR. Se trata de un modelo basado en la arquitectura Whisper de OpenAI, con 241,7 millones de parámetros, orientado a la transcripción de audio en yoruba, una lengua de Nigeria con escasez de recursos tecnológicos.

El modelo se ha entrenado sobre el conjunto de datos thisniyi/yoruba-tts-dataset-openslr y se distribuye en formato safetensors a través de la librería transformers. Su relevancia radica en que el yoruba es una lengua africana con una representación muy limitada en los sistemas ASR comerciales, por lo que herramientas específicas como esta contribuyen a reducir la brecha tecnológica en el procesamiento del habla para lenguas de bajos recursos.

El acceso al modelo está restringido (gated) en Hugging Face y requiere aceptar las condiciones de uso. La licencia es "other", sin que se especifiquen los términos concretos en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR) |
| Parametros totales | 241.734.912 (aproximadamente 242 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a yoruba segun el nombre y el dataset) |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Whisper, un transformer encoder-decoder diseñado para reconocimiento automático del habla. Con 241,7 millones de parámetros, corresponde a la variante "small" de la familia Whisper. El modelo se ha generado mediante fine-tuning del modelo base NCAIR1/Yoruba-ASR, que a su vez es un ajuste de Whisper para yoruba.

El entrenamiento se realizó sobre el dataset thisniyi/yoruba-tts-dataset-openslr. No se dispone de información sobre el número de tokens, la composición detallada del dataset ni sobre si se aplicaron técnicas de RLHF o DPO. La model card indica que el modelo fue generado con la librería `generated_from_trainer` de transformers, lo que sugiere un proceso de entrenamiento estándar supervisado. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla (ASR) en yoruba: transcripción de audio a texto.
- Ajuste específico sobre un dataset de TTS en yoruba (thisniyi/yoruba-tts-dataset-openslr).
- Compatible con el pipeline `automatic-speech-recognition` de transformers.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de salida ni modo thinking.
- Capacidades multilingües: no disponibles; el modelo está orientado al yoruba.

## Casos de uso

- Transcripción de audio en yoruba para servicios de atención al ciudadano: el modelo puede convertir grabaciones de voz en yoruba a texto para su posterior procesamiento en sistemas de gestión pública o sanitaria en Nigeria.
- Subtitulado y accesibilidad de contenido audiovisual en yoruba: permite generar transcripciones automáticas de vídeos, podcasts o programas de radio en yoruba para personas con discapacidad auditiva.
- Digitalización de archivos orales: transcripción de grabaciones históricas o etnográficas en yoruba para su catalogación y búsqueda textual en archivos y bibliotecas.
- Asistentes de voz para comunidades yoruba-parlantes: integración en aplicaciones de voz que necesiten comprender comandos o consultas habladas en yoruba.
- Investigación lingüística y corpus: generación de transcripciones para estudios de fonética, lingüística de corpus o desarrollo de recursos para el yoruba.
- Sistemas de atención telefónica automatizada: transcripción de llamadas en yoruba para su análisis posterior o enrutamiento basado en el contenido.
- Evaluación comparativa de ASR para lenguas de bajos recursos: uso como línea base en experimentos académicos sobre reconocimiento del habla en yoruba.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Automatic Speech Recognition | thisniyi/yoruba-tts-dataset-openslr | WER | 0,3639 (36,39 %) |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 242 M de parámetros en precisión FP32, el peso ronda los 1 GB (tamaño del repo: 1,0 GB). En FP16 ocuparía aproximadamente 0,5 GB de pesos, más overhead de activaciones y buffers de audio.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), endpoints de Hugging Face (tag `endpoints_compatible`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LAfricaMobile/yoruba_small-1 | 241,7 M | no disponible | 36,39 % (dataset propio, no verificado) | other | Gated en Hugging Face |
| NCAIR1/Yoruba-ASR (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Whisper small (OpenAI, original) | 244 M | no disponible | no disponible en yoruba | MIT (original) | Abierto |

No se dispone de datos suficientes para una comparativa cuantitativa rigurosa con alternativas: el modelo base NCAIR1/Yoruba-ASR no publica métricas en la información disponible, y Whisper small original no reporta WER específico para yoruba en esta ficha.

## Limitaciones y advertencias

- El WER declarado (36,39 %) no está verificado y se ha medido sobre el mismo dataset de entrenamiento, lo que puede sobreestimar el rendimiento real en condiciones de producción.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Licencia "other": no se especifican los términos exactos, por lo que debe revisarse antes de cualquier uso comercial.
- No se documentan sesgos conocidos, pero al entrenarse sobre un dataset específico de yoruba, el rendimiento puede degradarse con acentos, dialectos o ruido ambiental no representados en los datos.
- Riesgo de alucinación en transcripciones: como todo modelo ASR generativo basado en Whisper, puede producir texto plausible pero incorrecto en segmentos de audio ambiguos o con ruido.
- No se especifica la longitud máxima de audio soportada ni la ventana de contexto.
- No se documentan capacidades multilingües: el modelo está orientado exclusivamente al yoruba.
- El tamaño del repo (1,0 GB) sugiere pesos en FP32; para despliegue en producción convendría convertir a FP16 o cuantizar, aunque no se documentan tipos de cuantización soportados.

## Enlaces

- Hugging Face: https://huggingface.co/LAfricaMobile/yoruba_small-1
- Modelo base: https://huggingface.co/NCAIR1/Yoruba-ASR
- Dataset de entrenamiento: https://huggingface.co/datasets/thisniyi/yoruba-tts-dataset-openslr
