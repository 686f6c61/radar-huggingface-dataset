# edkief/whisper-large-v3-turbo-litert

## Resumen

Whisper Large-v3-Turbo para LiteRT es una conversión del modelo de reconocimiento automático de voz Whisper Large-v3-Turbo de OpenAI al formato LiteRT (TFLite) realizada por el usuario edkief. El modelo está pensado para ejecutarse en dispositivos con aceleradores de hardware, en concreto con el codificador asignado a la GPU y el decodificador a la CPU. Se trata de una conversión de despliegue, no de un modelo entrenado desde cero: hereda los pesos, la arquitectura y la licencia del modelo original de OpenAI.

La relevancia de esta ficha reside en su carácter práctico: empaqueta un modelo de ASR de gran tamaño en un formato optimizado para inferencia en el borde, con formas fijas y pesos en fp16, siguiendo la interfaz de Whisper definida por Qualcomm AI Hub. Está orientado a aplicaciones de transcripción en dispositivos móviles o embebidos que necesitan ejecutar ASR de alta calidad sin depender de servidores remotos.

El repositorio ocupa 3,0 GB y contiene los grafos `encoder.tflite` y `decoder.tflite`. No se dispone de información sobre idiomas soportados en la metadata de Hugging Face, aunque al derivar de Whisper Large-v3-Turbo hereda su cobertura multilingüe original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), convertido a LiteRT con formas fijas |
| Parametros totales | no disponible (el modelo base Whisper Large-v3-Turbo tiene 809 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s, 3000 frames log-mel) |
| Tipos de cuantizacion | Pesos en fp16, activaciones en float32 |
| Idiomas soportados | no disponible en la metadata (hereda los del modelo base) |
| Licencia | MIT |
| Formato de pesos | TFLite (LiteRT), grafos `encoder.tflite` y `decoder.tflite` |
| Tamano del repositorio | 3,0 GB |
| Modelo base | openai/whisper-large-v3-turbo |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper Large-v3-Turbo de OpenAI: un transformer encoder-decoder para reconocimiento automático de voz. El codificador procesa una entrada log-mel de 1x128x3000 (30 segundos de audio) y produce las cachés de atención cruzada `k_cache_cross_i` y `v_cache_cross_i` para cada una de las 4 capas del decodificador, con dimensiones 1x20x64x1500 y 1x20x1500x64 respectivamente. El decodificador opera en modo autorregresivo con un token por llamada.

La conversión se realizó con litert-torch y sigue la interfaz de Whisper de Qualcomm AI Hub. El decodificador recibe `input_ids` (int32 1x1), `position_ids` (int32 1), `attention_mask` (1x1x1x200, con 0 para posiciones abiertas y -100 para cerradas), las cachés de auto-atención `k/v_cache_self_i_in` (20x1x64x199 y 20x1x199x64) y las cachés cruzadas. Devuelve `logits` (1x51866) y las cachés de auto-atención actualizadas. Las cachés de auto-atención se llenan desde el final y cada paso abre la ranura de máscara `199 - n`. Ambos grafos tienen formas fijas, lo que facilita el despliegue en aceleradores con requisitos estrictos de forma.

No se proporciona información sobre el proceso de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO; al ser una conversión, esos detalles corresponden al modelo original de OpenAI.

## Capacidades

- Reconocimiento automático de voz (ASR) a partir de audio de 30 segundos en formato log-mel.
- Decodificación autorregresiva token a token mediante el grafo `decoder.tflite`.
- Ejecución dividida entre aceleradores: codificador en GPU y decodificador en CPU.
- Inferencia en dispositivos con LiteRT, orientada a entornos móviles y embebidos.
- Herencia de las capacidades multilingües del modelo base Whisper Large-v3-Turbo (no detalladas en esta conversión).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción en dispositivos móviles sin conexión: el modelo permite ejecutar ASR localmente en un teléfono o tableta con acelerador GPU para el codificador, evitando enviar audio a servidores y reduciendo la latencia de red.
- Subtitulado en tiempo real de reuniones o clases: la ventana de 30 segundos y la decodificación por token permiten ir generando transcripciones parciales a medida que llega el audio.
- Asistentes de voz embebidos: integración en dispositivos del hogar o wearables que necesitan reconocimiento de voz local con pesos fp16 para reducir el uso de memoria.
- Aplicaciones de accesibilidad: dictado por voz en herramientas de escritura para usuarios con movilidad reducida, funcionando de forma local y privada.
- Procesamiento por lotes en el borde: transcripción de archivos de audio en equipos con recursos limitados usando el grafo de formas fijas, que simplifica la planificación de memoria.
- Investigación en despliegue de ASR: servir como referencia para evaluar la conversión de Whisper a LiteRT y comparar el rendimiento GPU/CPU frente a otras implementaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 3,0 GB con pesos fp16, por lo que se requiere espacio de memoria suficiente para cargar ambos grafos y las cachés de atención.
- GPU recomendadas: no especificadas; el diseño asigna el codificador a un acelerador GPU y el decodificador a la CPU, siguiendo la interfaz de Qualcomm AI Hub, lo que sugiere aceleradores integrados en dispositivos móviles o SoC con GPU compatible con LiteRT.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño de 3,0 GB sugiere que podría cargarse en GPUs con 4 GB o más de memoria, pero no hay datos oficiales.
- Opciones de despliegue: LiteRT (TFLite) con los grafos `encoder.tflite` y `decoder.tflite`; el script de conversión y la comprobación contra transformers están en el repositorio ConvoScribe, en `scripts/whisper_litert/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| edkief/whisper-large-v3-turbo-litert | no disponible (base 809 M) | audio de 30 s | TFLite (LiteRT) | MIT | Hugging Face |
| openai/whisper-large-v3-turbo | 809 M | audio de 30 s | safetensors / PyTorch | MIT | Hugging Face |
| Whisper Large-v3 | 1550 M | audio de 30 s | safetensors / PyTorch | MIT | Hugging Face |

La comparativa se limita al modelo base y a la versión Large-v3 por ser los referentes directos; no se dispone de datos de benchmarks para comparar rendimiento entre ellos en esta conversión.

## Limitaciones y advertencias

- Al ser una conversión, hereda los sesgos y las limitaciones del modelo base Whisper Large-v3-Turbo, incluidos posibles sesgos de género, acento y dialecto en la transcripción.
- Riesgo de alucinación: Whisper puede generar texto que no corresponde al audio, especialmente en segmentos con ruido o silencios.
- La ventana de audio está fijada en 30 segundos y las formas son fijas, lo que limita la flexibilidad para entradas de duración distinta sin segmentación previa.
- La metadata de Hugging Face no declara idiomas soportados; conviene verificar la cobertura multilingüe del modelo base antes de usarlo en producción.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo original de OpenAI por si hubiera requisitos adicionales.
- El modelo tiene 33 descargas y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria; conviene probarlo exhaustivamente antes de desplegarlo.
- No se documentan métricas de latencia, throughput ni precisión para esta conversión concreta.

## Enlaces

- Hugging Face: https://huggingface.co/edkief/whisper-large-v3-turbo-litert
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio ConvoScribe (scripts de conversión): no disponible como URL directa en la información proporcionada
- Qualcomm AI Hub (interfaz de referencia): no disponible como URL directa en la información proporcionada
