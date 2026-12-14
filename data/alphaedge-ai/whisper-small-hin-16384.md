# alphaedge-ai/whisper-small-hin-16384

## Resumen

`whisper-small-hin-16384` es una variante "trimmed" de `openai/whisper-small`, publicada por `alphaedge-ai`, especializada en reconocimiento automático del habla (ASR) en hindi. El modelo aplica la técnica de trimming descrita en el blog de Hugging Face: reduce el vocabulario original de 51.865 tokens a 16.384, eliminando los tokens poco relevantes para el hindi. El resultado es un modelo un 11,27 % más pequeño en parámetros (214.485.504 frente a 241.734.912) y con una huella de memoria notablemente menor.

La arquitectura subyacente es la de Whisper-small de OpenAI: un encoder-decoder transformer con encoder convolucional y decoder autorregresivo, entrenado originalmente sobre 680.000 horas de audio débilmente supervisado. El contexto de audio de Whisper es de 30 segundos por ventana, con muestreo a 16 kHz. La reducción de vocabulario afecta únicamente a la capa de embeddings y a la proyección de salida del decoder, por lo que el resto de la arquitectura permanece intacta.

Es relevante para desarrolladores que despliegan ASR en hindi en entornos con restricciones de memoria (edge, móvil, contenedores pequeños) o que necesitan reducir el coste de inferencia sin cambiar el pipeline de Whisper. Al estar bajo licencia Apache 2.0 y ser compatible con `transformers`, se integra directamente en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer con encoder convolucional) |
| Parametros totales | 214.485.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (contexto de audio estándar de Whisper); contexto de texto no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | hindi (`hi`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper-small de OpenAI: un encoder que procesa espectrogramas log-Mel de 80 canales (ventanas de 30 s a 16 kHz) y un decoder transformer autorregresivo que genera tokens de texto. La innovación respecto al modelo base es exclusivamente la reducción del vocabulario: se pasó de 51.865 a 16.384 tokens (una reducción del 68,41 %), lo que disminuye el tamaño de la matriz de embeddings y de la proyección de salida, y por tanto el número total de parámetros en un 11,27 %.

El proceso de trimming se realizó minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en hindi y descartar el resto. No se ha realizado un reentrenamiento completo del modelo: los pesos del encoder y del decoder se conservan del modelo base y solo se recorta la capa de vocabulario. No se documenta RLHF, DPO ni ajuste fino adicional en la información disponible.

## Capacidades

- Reconocimiento automático del habla (ASR) en hindi, con salida de transcripción de texto.
- Traducción de audio hindi a texto (task `translate` de Whisper) si se invoca con `task="translate"`; no verificada específicamente para esta variante trimmed.
- Procesamiento de ventanas de audio de hasta 30 segundos por segmento (comportamiento estándar de Whisper).
- Integración con la librería `transformers` mediante `AutoModelForSpeechSeq2Seq`, `AutoProcessor` y `pipeline("automatic-speech-recognition")`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible` en los tags).
- No soporta tool calling, agentes, visión ni audio más allá del ASR estándar de Whisper.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de audio en hindi en dispositivos con memoria limitada: al reducir el vocabulario a 16.384 tokens, el modelo ocupa menos VRAM/RAM que `whisper-small` original, lo que permite desplegarlo en contenedores pequeños o en GPUs de gama baja para transcripción de voz en tiempo casi real.
- Subtitulado automático de vídeo en hindi: el pipeline de Whisper procesa segmentos de 30 s y genera transcripciones que pueden post-procesarse para generar archivos SRT; la reducción de tamaño facilita el despliegue en servidores de subtitulado.
- Atención al cliente por voz en hindi: integración en un pipeline ASR + LLM para transcribir llamadas o mensajes de voz de usuarios hindi antes de pasarlos a un sistema de respuesta; el modelo es adecuado por su licencia Apache 2.0 y su compatibilidad con `transformers`.
- Análisis de grabaciones de reuniones o entrevistas en hindi: transcripción por lotes de audio largo dividido en ventanas de 30 s, con menor coste de memoria que el modelo original.
- Prototipado de aplicaciones de accesibilidad para hablantes de hindi: transcripción en tiempo real en aplicaciones móviles o web con backend limitado en recursos, aprovechando la reducción del 11,27 % en parámetros.
- Investigación en ASR multilingüe: como punto de partida para estudiar el impacto del trimming en la precisión del reconocimiento en hindi frente al modelo base, dado que el autor indica que el rendimiento debería ser similar al original.
- Despliegue en entornos con requisitos de región EU: el tag `region:eu` sugiere que el modelo está pensado para despliegues en la Unión Europea, útil para proyectos con requisitos de soberanía de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de WER (word error rate) ni comparativas numéricas con `openai/whisper-small`; solo afirma que el modelo "debería rendir de forma similar al original" con 16.384 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,86 GB solo para pesos (214,5 M de parámetros × 4 bytes), más overhead de activaciones y del feature extractor; en la práctica, alrededor de 1,5-2 GB.
- VRAM estimada en fp16/bf16: aproximadamente 0,43 GB para pesos, con overhead total en torno a 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y GPUs integradas con suficiente memoria compartida.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para transcripción por lotes.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), Hugging Face Inference Endpoints (tag `endpoints_compatible`), y potencialmente `faster-whisper` o `whisper.cpp` si se convierte a los formatos correspondientes (no publicado en el repo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto de audio |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-small-hin-16384` | 214.485.504 | 16.384 | hindi | apache-2.0 | 30 s |
| `openai/whisper-small` | 241.734.912 | 51.865 | multilingüe (99 idiomas) | apache-2.0 | 30 s |
| `openai/whisper-base` | ~74 M | 51.865 | multilingüe | apache-2.0 | 30 s |
| `openai/whisper-medium` | ~769 M | 51.865 | multilingüe | apache-2.0 | 30 s |

La ventaja principal frente a `whisper-small` es el menor tamaño (11,27 % menos de parámetros) y la menor huella de memoria, a costa de perder capacidad multilingüe: al eliminar tokens no usados en hindi, el modelo no funcionará bien en otros idiomas. Frente a `whisper-base` es más preciso por tener más parámetros, aunque el vocabulario reducido lo especializa en hindi. Frente a `whisper-medium` es mucho más ligero pero menos preciso.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en hindi; el autor advierte explícitamente que "puede no funcionar bien para otros idiomas" porque se eliminaron tokens del vocabulario.
- No se han publicado métricas de WER ni benchmarks que confirmen que el rendimiento en hindi es equivalente al de `whisper-small` original; la afirmación de la model card es una expectativa, no un dato verificado.
- Riesgo de alucinación inherente a Whisper en segmentos de audio con silencio, ruido o música; no se documenta mitigación específica.
- Sesgos: al derivar de Whisper-small, hereda los sesgos del entrenamiento original de OpenAI (datos débilmente supervisados de YouTube, posibles sesgos de género, acento y dialecto); no se documenta análisis de sesgo para hindi.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `openai/whisper-small` (también Apache 2.0) y del dataset de minado `lbourdois/fineweb-2-trimming`.
- El proceso de trimming puede degradar la precisión en palabras raras o préstamos lingüísticos en hindi que usen tokens eliminados; no hay evaluación publicada de este efecto.
- No se publican cuantizaciones GGUF ni versiones compatibles con `whisper.cpp` o `faster-whisper`; el despliegue está limitado a `transformers` o a conversiones manuales.
- El modelo tiene muy pocas descargas (25) y 0 likes en el momento de la consulta, lo que indica una validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-hin-16384
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
