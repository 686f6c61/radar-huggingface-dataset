# Framewise/BhashaLID

## Resumen

BhashaLID es un modelo de identificacion de idioma hablado (spoken language identification, LID) para 23 lenguas de la India, empaquetado por Framewise AI. No se trata de un modelo de generacion de texto, sino de un clasificador de audio: recibe una senal de voz a 16 kHz mono y devuelve la probabilidad de que el hablante este usando una de las 23 lenguas del conjunto de etiquetas. Los pesos y la arquitectura proceden de CIIL/Anuvani-LID (Apache-2.0); Framewise AI no entreno los pesos de forma independiente, sino que los reempaqueta y exporta a multiples backends.

El modelo tiene 115.685.512 parametros (unos 116 millones) y se distribuye con una arquitectura de tipo Conformer, habitual en tareas de reconocimiento de voz y clasificacion de audio. El repositorio incluye pesos en safetensors, grafo ONNX para Triton, variantes ONNX fp32 e int8 para CPU movil, variantes para NPU/NNAPI, checkpoint NeMo y un VAD de Silero como dependencia de servicio. El tamano del repositorio es de 3,0 GB.

Su relevancia practica esta en el enrutamiento y la clasificacion de audio multilingue en un contexto de gran diversidad linguistica como el indio: permite decidir que idioma se esta hablando antes de invocar un ASR o un modelo de traduccion especifico, y hacerlo en entornos de servidor (Triton) o en dispositivo (ONNX int8, NNAPI). La licencia Apache-2.0 facilita su integracion comercial siempre que se preserve la atribucion a CIIL/Anuvani-LID.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (clasificador de audio) |
| Parametros totales | 115.685.512 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clips de audio; se recomienda habla de varios segundos) |
| Tipos de cuantizacion | fp32 e int8 (exportaciones ONNX); pesos originales en safetensors |
| Idiomas soportados | 23 lenguas de la India: assamese, bengali, bodo, dogri, english, gujarati, hindi, kannada, kashmiri, konkani, maithili, malayalam, manipuri, marathi, nepali, odia, punjabi, sanskrit, santali, sindhi, tamil, telugu, urdu |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32/int8/NPU), NeMo (.nemo) |

## Arquitectura y entrenamiento

La arquitectura es un Conformer, es decir, un bloque que combina auto-atencion con convoluciones, disenado para capturar dependencias locales y globales en secuencias de audio. El modelo se usa como clasificador de audio con una cabeza de clasificacion sobre 23 etiquetas. El repositorio incluye el codigo de configuracion y modelado (`configuration_bhashalid.py`, `modeling_bhashalid.py`) para su carga con `trust_remote_code=True` en Transformers.

El origen de los pesos y del entrenamiento es CIIL/Anuvani-LID (Apache-2.0). Framewise AI declara explicitamente que no entreno los pesos de forma independiente: su aportacion es el empaquetado, la exportacion a ONNX (fp32, int8, NPU/NNAPI), el checkpoint NeMo y la integracion con Silero VAD para el servicio. No se dispone de informacion sobre el numero de tokens de audio, la composicion del dataset de entrenamiento ni sobre si se aplicaron tecnicas de RLHF/DPO (no aplicables en un clasificador de este tipo).

## Capacidades

- Clasificacion de idioma hablado entre 23 lenguas de la India a partir de audio a 16 kHz mono.
- Salida de probabilidades por clase (softmax sobre 23 etiquetas), util para umbrales de confianza y rechazo.
- Integracion con Transformers (`AutoModelForAudioClassification`) y con `Wav2Vec2FeatureExtractor`.
- Exportaciones ONNX para servidor (Triton) y para dispositivo movil (CPU int8 y NPU/NNAPI).
- Checkpoint NeMo para pipelines basados en NVIDIA NeMo.
- Dependencia de VAD (Silero) incluida para segmentar audio antes de la clasificacion.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.

## Casos de uso

- Enrutamiento de ASR multilingue: clasificar el idioma de un clip antes de enviarlo al motor de reconocimiento de voz adecuado (por ejemplo, hindi, tamil o bengali), reduciendo errores de transcripcion en sistemas con varios ASR.
- Analitica de contact center en la India: etiquetar automaticamente llamadas por idioma para enrutar agentes, generar estadisticas por region y priorizar revisiones de calidad.
- Moderacion y cumplimiento en plataformas de audio: detectar el idioma de contenido subido por usuarios para aplicar politicas linguisticas o activar filtros especificos.
- Subtitulado y transcripcion en dispositivos moviles: usar la variante ONNX int8 o NNAPI en el propio telefono para decidir el idioma localmente y evitar enviar audio a la nube.
- Investigacion linguistica y sociolinguistica: medir la distribucion de lenguas en corpus de audio y estudiar cambio de codigo o mezcla de idiomas en grabaciones de campo.
- Preprocesado en pipelines de traduccion y doblaje: clasificar segmentos de audio para asignar el modelo de traduccion o la voz de sintesis correcta.
- Servicio en Triton: desplegar el grafo ONNX en infraestructura de inferencia GPU/CPU con VAD de Silero para clasificar flujos de audio en tiempo casi real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo tiene unos 116 M de parametros; en fp32 ocupa aproximadamente 0,46 GB de pesos, y en int8 alrededor de 0,12 GB. Con activaciones y buffers de inferencia, cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM es suficiente; tarjetas como RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque para este tamano la GPU no es imprescindible.
- CPU: la variante ONNX int8 esta pensada para CPU movil; en servidor, una CPU moderna puede servir el modelo con latencia baja para clips de pocos segundos.
- Dispositivo movil: existen exportaciones ONNX int8 y NPU/NNAPI para ejecucion en telefono.
- Opciones de despliegue: Transformers (PyTorch), ONNX Runtime, Triton Inference Server (grafo ONNX), NeMo y kits moviles del repositorio de GitHub.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Framewise/BhashaLID | 115,7 M | audio 16 kHz mono, clips de varios segundos | 23 lenguas de la India | Apache-2.0 | Hugging Face + GitHub |
| CIIL/Anuvani-LID | no disponible | audio 16 kHz mono | 23 lenguas de la India | Apache-2.0 | Hugging Face (origen de los pesos) |
| Whisper (deteccion de idioma) | 39 M – 1,55 B segun variante | audio 16 kHz, ventanas de 30 s | ~99 idiomas | MIT | OpenAI / Hugging Face |

La comparacion con Whisper es orientativa: Whisper es un modelo ASR que expone una deteccion de idioma como subproducto, mientras que BhashaLID es un clasificador dedicado. No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre 23 lenguas de la India; el audio en otras lenguas no tiene una clase valida y el modelo devolvera la etiqueta mas probable entre las disponibles.
- Los clips cortos son menos fiables que el habla de varios segundos, segun advierte la model card.
- Requiere audio a 16 kHz mono; un remuestreo o formato incorrecto degrada la clasificacion.
- Es un clasificador, no un modelo generativo: no transcribe, no traduce ni razona sobre el contenido.
- Riesgo de confusion entre lenguas cercanas o en habla con mezcla de idiomas y cambio de codigo; no se han publicado metricas de error en la informacion disponible.
- Los pesos no fueron entrenados por Framewise AI; la calidad depende del modelo original CIIL/Anuvani-LID.
- Licencia Apache-2.0: permite uso comercial, pero exige preservar la atribucion a CIIL/Anuvani-LID (ver `LICENSE` y `THIRD_PARTY_NOTICES.md`).
- El repositorio incluye codigo con `trust_remote_code=True`; conviene revisar `modeling_bhashalid.py` antes de ejecutarlo en produccion.
- No se dispone de informacion sobre sesgos por acento, genero o region.

## Enlaces

- Hugging Face: https://huggingface.co/Framewise/BhashaLID
- Repositorio GitHub (servicio, SDKs, Triton/movil, tests y docs): https://github.com/Framewise-AI/BhashaLID
- Modelo de origen (pesos y arquitectura): https://huggingface.co/CIIL/Anuvani-LID
