# keras/whisper_large_multi_v2

## Resumen

Whisper large multi v2 es la implementación en KerasHub del modelo Whisper de OpenAI, una red neuronal encoder-decoder basada en Transformer diseñada para reconocimiento automático del habla (ASR). El modelo original se describe en el paper "Robust Speech Recognition via Large-Scale Weak Supervision" (arXiv:2212.04356) y se entrena con supervisión débil a gran escala sobre audio y texto emparejados de internet. Esta ficha corresponde a la versión portada a KerasHub, que permite cargar los pesos preentrenados y ejecutar inferencia sobre cualquiera de los backends soportados por Keras 3 (JAX, PyTorch, TensorFlow).

El repositorio `keras/whisper_large_multi_v2` contiene los pesos en formato Keras (6,2 GB) y se distribuye bajo licencia MIT. La variante "large" de Whisper emplea 32 capas de encoder y 32 de decoder, con 20 cabezas de atención y una dimensión oculta de 1280, lo que arroja aproximadamente 1550 millones de parámetros. Está pensada para transcripción multilingüe de audio a texto, incluyendo traducción al inglés desde otros idiomas.

La relevancia de esta ficha radica en que ofrece una vía de despliegue de Whisper dentro del ecosistema Keras, lo que facilita la integración en pipelines existentes de Keras/KerasHub y la exportación a distintos runtimes. No obstante, la información pública disponible sobre esta implementación concreta es limitada: la model card no detalla composición del dataset, resultados de benchmarks ni lista de idiomas, por lo que muchos campos de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | ~1550 millones (variante large; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max_encoder_sequence_length y max_decoder_sequence_length configurables; valores del preset large no detallados) |
| Tipos de cuantizacion | no disponible (pesos Keras; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (la variante "multi" de Whisper soporta multilingüe, pero la model card no lista idiomas) |
| Licencia | MIT |
| Formato de pesos | Keras (pesos nativos KerasHub; tamano del repo 6,2 GB) |

## Arquitectura y entrenamiento

Whisper es un Transformer encoder-decoder que procesa audio representado como espectrograma mel (por defecto 80 filtros mel) y genera tokens de texto de forma autorregresiva. El encoder aplica dos capas convolucionales (la segunda con stride 2, que reduce la longitud de secuencia a la mitad) seguidas de capas Transformer; el decoder es un Transformer estándar con atención cruzada sobre la salida del encoder. La clase `WhisperBackbone` de KerasHub implementa las búsquedas de embeddings y las capas Transformer, pero no la cabeza de predicción del siguiente token, que se gestiona en las capas de tarea.

El entrenamiento original de Whisper (descrito en el paper de OpenAI) se basa en supervisión débil sobre 680 000 horas de audio multilingüe y multitarea extraído de internet, sin fine-tuning específico por dataset. La model card de esta implementación Keras no detalla el proceso de entrenamiento, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO; esos datos deben consultarse en el paper original y en el repositorio de OpenAI. La innovación principal del modelo es su robustez zero-shot en múltiples dominios y su capacidad multitarea (transcripción, traducción, detección de idioma, timestamps) dentro de un único modelo.

## Capacidades

- Reconocimiento automático del habla (ASR): transcripción de audio a texto en múltiples idiomas.
- Traducción de voz a texto en inglés desde otros idiomas (capacidad multitarea de Whisper).
- Detección de idioma y predicción de timestamps a nivel de segmento (según el diseño original de Whisper).
- Procesamiento de audio representado como espectrograma mel de 80 canales.
- Configurabilidad total de la arquitectura (número de capas, cabezas, dimensión oculta, longitudes máximas de encoder y decoder) para experimentación.
- Ejecución sobre múltiples backends de Keras 3 (JAX, PyTorch, TensorFlow).
- No se documenta soporte de tool calling, agentes, visión ni audio en tiempo real en la model card.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo convierte audio grabado en texto, adecuado para actas automáticas y subtitulado por su naturaleza encoder-decoder entrenada con supervisión débil a gran escala.
- Subtitulado automático de vídeo: generación de pistas de subtítulos multilingües a partir de la banda sonora, con posibilidad de traducción al inglés integrada en el propio modelo.
- Análisis de llamadas de atención al cliente: transcripción de conversaciones telefónicas para extracción posterior de métricas y detección de temas, aprovechando la robustez zero-shot de Whisper en dominios variados.
- Investigación en ASR con Keras: fine-tuning y experimentación sobre la arquitectura Whisper dentro del ecosistema KerasHub, con la posibilidad de cambiar backend (JAX, PyTorch, TensorFlow) sin reescribir el código.
- Prototipado rápido en notebooks: carga del preset mediante `from_preset()` y ejecución de inferencia en entornos Kaggle o Colab con los backends preinstalados.
- Pipelines de accesibilidad: generación de transcripciones para personas con discapacidad auditiva en aplicaciones y plataformas de contenido.
- Evaluación comparativa de backends: uso del mismo modelo en distintos runtimes para medir latencia y throughput en despliegues heterogéneos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de `keras/whisper_large_multi_v2` no incluye métricas de WER, MMLU, HumanEval ni comparativas numéricas. Para resultados del modelo original, debe consultarse el paper arXiv:2212.04356 y la documentación de OpenAI Whisper.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 6,2 GB, por lo que en precisión completa (fp32) se requiere del orden de 6-7 GB de VRAM solo para pesos, más memoria para activaciones y buffers de audio; en fp16 se reduce aproximadamente a la mitad.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para inferencia en fp16 con latencia baja; GPUs con 8-16 GB pueden ejecutar el modelo en fp16 con cuidado de la memoria de activaciones.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB en fp16 (por ejemplo RTX 3070/4060 Ti o superiores); en fp32 se recomienda 12 GB o más.
- Opciones de despliegue: KerasHub sobre JAX, PyTorch o TensorFlow; exportación a TensorFlow SavedModel o TFLite para despliegue en servidor; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del backend, la GPU y la longitud del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| keras/whisper_large_multi_v2 | ~1550 M (large) | no disponible | MIT | Hugging Face (KerasHub) |
| openai/whisper-large-v2 | ~1550 M | 30 s por ventana (diseño original) | MIT | Hugging Face, repo OpenAI |
| openai/whisper-large-v3 | ~1550 M | 30 s por ventana (diseño original) | MIT | Hugging Face, repo OpenAI |
| facebook/mms-1b-all | ~1000 M | no disponible | CC-BY-NC 4.0 | Hugging Face |

La comparación con `whisper-large-v2` y `whisper-large-v3` es la más directa, ya que esta implementación Keras porta la arquitectura Whisper large. La diferencia principal es el ecosistema de ejecución (KerasHub frente a PyTorch/Transformers) y el formato de pesos. No se dispone de datos de rendimiento de esta implementación concreta para comparar numéricamente con las alternativas.

## Limitaciones y advertencias

- La model card no especifica la lista de idiomas soportados ni el rendimiento por idioma; la variante "multi" de Whisper cubre múltiples idiomas, pero la cobertura y calidad varían y no están documentadas aquí.
- Riesgo de alucinación en audio con ruido, silencios largos o música, comportamiento conocido de la familia Whisper; no se documenta mitigación específica en esta implementación.
- Sesgos heredados del entrenamiento original con datos de internet (supervisión débil), incluyendo posibles sesgos demográficos y de acento no cuantificados en la model card.
- No se documentan resultados de benchmarks ni métricas de WER para esta implementación, por lo que no puede validarse su fidelidad respecto al modelo original de OpenAI.
- La licencia MIT del repo aplica a la implementación Keras; el modelo subyacente es de un tercero (OpenAI) y está sujeto a su propia licencia, según indica el disclaimer de la model card.
- No se documentan opciones de cuantización ni formatos GGUF/ONNX, lo que limita el despliegue en entornos de bajos recursos sin trabajo adicional de conversión.
- El uso comercial está permitido por la licencia MIT, pero se recomienda revisar la licencia del modelo original de OpenAI antes de producción.
- El modelo se ofrece "as is", sin garantías, según el disclaimer de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/keras/whisper_large_multi_v2
- Paper original: https://arxiv.org/abs/2212.04356
- Documentación de la API Whisper en KerasHub: https://keras.io/keras_hub/api/models/whisper/
- Guía de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guía de publicación de modelos KerasHub: https://keras.io/guides/keras_hub/upload/
- Repositorio original de OpenAI Whisper: https://github.com/openai/whisper
- Keras: https://keras.io/
- Keras 3 (multi-backend): https://keras.io/keras_3/
