# mlboydaisuke/qwen3_asr_1.7b_ko-LiteRT

## Resumen

qwen3_asr_1.7b_ko-LiteRT es una conversión al formato LiteRT-LM del modelo TeamUNIVA/qwen3_asr_1.7b_ko, un ajuste fino en coreano de Qwen3-ASR-1.7B. Lo publica el usuario mlboydaisuke y su propósito es ejecutar reconocimiento automático de voz (ASR) en coreano sobre CPU, tanto en servidores x86-64 como en dispositivos Android, sin necesidad de GPU. El artefacto es un único archivo `.litertlm` de 2,69 GB que transcribe un clip de audio de hasta 30 segundos por mensaje.

El modelo base es un fine-tune coreano del ASR de la familia Qwen3, con aproximadamente 1.700 millones de parámetros. La conversión cuantiza el modelo de lenguaje a pesos int8 con activaciones float32, el embedder a int8 y el codificador de audio a float16, lo que permite su despliegue en entornos con recursos limitados manteniendo una precisión muy cercana a la del modelo original en float32.

Su relevancia actual radica en que demuestra que un ASR de 1.7B puede correr en la CPU de un teléfono Android con una calidad prácticamente idéntica a la del modelo original, con un CER de 0.0184 frente a 0.0180 del modelo fuente en el conjunto de test fleurs_ko. La licencia Apache 2.0 facilita su integración en productos comerciales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (encoder de audio + modelo de lenguaje transformer) |
| Parametros totales | 1.700 millones (aproximado, según nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (clips de audio de hasta 30 s por mensaje) |
| Tipos de cuantizacion | LM int8 (pesos) con activaciones float32; embedder int8; encoder de audio float16 |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); tamaño del archivo 2.693.128.832 bytes |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3-ASR, que combina un codificador de audio con un modelo de lenguaje de la familia Qwen3 para producir transcripciones. El modelo fuente TeamUNIVA/qwen3_asr_1.7b_ko es un ajuste fino en coreano del Qwen3-ASR-1.7B original, guardado en el layout original de Qwen (`thinker_config`). Para esta conversión, el modelo se reescribió al layout de transformers mediante `convert_qwen3_asr_to_hf.py` y después se construyó el archivo LiteRT-LM con la receta `qwen3_asr17_work` de la herramienta hf-to-litertlm, usando la plantilla de chat oficial del modelo fuente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el ajuste fino coreano. La innovación técnica destacable es la propia conversión a LiteRT-LM con cuantización mixta (int8 en el LM y el embedder, float16 en el encoder de audio), que permite inferencia en CPU con un pico de memoria residente de 4,24 GB al transcribir 100 clips. El decodificado usado en las pruebas es greedy (top_k=1, temperature=0.0).

## Capacidades

- Transcripción de voz a texto en coreano a partir de audio WAV de 16 kHz, mono, PCM de 16 bits.
- Procesamiento de un clip de audio de hasta 30 segundos por mensaje.
- Ejecución en CPU tanto en servidores x86-64 (Ubuntu 24.04) como en dispositivos Android (probado en Pixel 11 Pro con Android 17).
- Inferencia on-device sin GPU mediante el runtime LiteRT-LM.
- Salida de transcripción determinista con decodificado greedy.
- Soporte de conversaciones multi-turno a través de la API `create_conversation` de litert-lm-api.
- No se documentan capacidades de tool calling, agentes, visión ni audio en streaming.

## Casos de uso

- Transcripción de notas de voz en aplicaciones Android: el modelo corre en la CPU del propio teléfono con LiteRT-LM, lo que permite transcribir grabaciones de hasta 30 segundos sin enviar audio a un servidor y sin depender de conectividad.
- Subtitulado de clips cortos en coreano: para vídeos o fragmentos de hasta 30 segundos, el modelo genera la transcripción en local con un CER de 0.0184, adecuado para subtítulos automáticos con revisión posterior.
- Dictado por voz en herramientas de productividad: integrado mediante litert-lm-api en Python, permite convertir dictados en texto dentro de aplicaciones de escritorio o backend sin infraestructura GPU.
- Procesamiento por lotes de audio en servidores sin GPU: con un pico de 4,24 GB de RAM para 100 clips, se puede desplegar en servidores x86-64 estándar para transcribir archivos de audio en pipelines de datos.
- Investigación en ASR on-device: sirve como referencia reproducible para estudiar el impacto de la cuantización int8/float16 en la calidad de transcripción frente al modelo en float32.
- Prototipado de asistentes de voz en coreano: la API de conversación multi-turno permite encadenar transcripciones dentro de un flujo de diálogo, aunque cada clip debe respetar el límite de 30 segundos.
- Evaluación de precisión en benchmarks coreanos: útil para comparar el rendimiento de un ASR cuantizado en CPU frente al modelo original en float32 sobre conjuntos como fleurs_ko.

## Benchmarks y rendimiento

Resultados sobre los primeros 100 clips del split de test `fleurs_ko` de TeamUNIVA/ko_asr_benchmarks. El CER se calcula como suma de ediciones de caracteres sobre suma de caracteres de referencia, tras normalización NFC, minúsculas y conservación solo de letras y números, puntuando cada clip contra la transcripción (raw, TN o ITN) que minimiza el error.

| Modelo y runtime | CER |
|---|---|
| Este archivo, litert-lm-api 0.17.1, CPU (4 hilos), decodificado greedy | 0.0184 |
| Modelo fuente tal cual, qwen-asr 0.0.6, float32 en CPU, sin forzar idioma | 0.0180 |

Tras la misma normalización, la transcripción de este archivo coincide con la del modelo fuente en 79 de los 100 clips; en el total de los 100 clips difieren en 36 ediciones de caracteres sobre 4.329 caracteres. En la prueba en Pixel 11 Pro, de cinco clips, cuatro transcripciones coinciden con las del servidor y la quinta difiere en un carácter (선명이 frente a 선명히). Los resultados de la model card del modelo fuente usan otro conjunto de clips y otra normalización, por lo que no son comparables con estos.

## Requisitos de hardware

- VRAM: no aplica en el caso probado; la inferencia se ejecutó en CPU. El pico de memoria residente del proceso Python fue de 4,24 GB al transcribir 100 clips.
- GPU recomendadas: no se han probado GPU. En un portátil Windows 11, un archivo LiteRT-LM de Qwen3-ASR-1.7B construido con la misma receta dio transcripciones erróneas con el modelo de lenguaje en GPU (Intel Graphics y RTX 5080 Laptop GPU, vía WebGPU sobre Direct3D 12), mientras que el backend de CPU funcionó correctamente.
- Consumer GPU: no validado; se recomienda usar el backend de CPU en Windows.
- Despliegue: LiteRT-LM mediante el paquete Python `litert-lm-api` 0.17.1 (Python 3.10 o superior; probado en 3.12) y la herramienta `litert_lm_advanced_main` de LiteRT-LM v0.19.0 en Android.
- Latencia y throughput: no disponibles; la model card indica que la velocidad aún se está ajustando.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (fleurs_ko, 100 clips) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3_asr_1.7b_ko-LiteRT (este) | 1.7B | hasta 30 s de audio por mensaje | 0.0184 (CPU, int8/float16) | Apache 2.0 | LiteRT-LM, CPU |
| TeamUNIVA/qwen3_asr_1.7b_ko (fuente) | 1.7B | no disponible | 0.0180 (CPU, float32) | Apache 2.0 | transformers / qwen-asr |
| Qwen3-ASR-1.7B original | 1.7B | no disponible | no disponible en la información proporcionada | no disponible | no disponible |

La comparación directa solo es posible con el modelo fuente, ya que es el único para el que la información proporcionada incluye resultados medidos con el mismo conjunto y normalización. El modelo original Qwen3-ASR-1.7B se menciona únicamente como base de la receta de conversión, sin datos de rendimiento en esta ficha.

## Limitaciones y advertencias

- Solo soporta coreano; no se ha validado para otros idiomas.
- El audio debe ser WAV de 16 kHz, mono, PCM de 16 bits; otros formatos no están documentados.
- Los clips de prueba tenían entre 4,68 y 24,06 segundos; el comportamiento con audio de más de 30 segundos no se ha probado.
- No se ha probado en iOS ni en GPU; en Windows se recomienda el backend de CPU porque las pruebas con GPU vía WebGPU produjeron transcripciones erróneas en un archivo construido con la misma receta.
- Es imprescindible usar la plantilla de chat incluida en el archivo (sin pasar `chat_template` propio): una variante sin turno de sistema y sin salto de línea tras `user` o `<|im_end|>` devolvió transcripciones vacías en 22 de los 100 clips de prueba.
- En LiteRT-LM 0.18.1 y 0.19.1, si un mensaje falla por no caber en la ventana de contexto, todos los mensajes posteriores de esa conversación fallan también; hay que iniciar una conversación nueva tras el error.
- La cuantización introduce una degradación mínima pero medible: 36 ediciones de caracteres de diferencia sobre 4.329 caracteres frente al modelo en float32.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- Licencia Apache 2.0, que permite uso comercial; el texto completo está en el archivo `LICENSE` del repositorio.
- La velocidad de inferencia no está optimizada y sigue en ajuste según la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/qwen3_asr_1.7b_ko-LiteRT
- Modelo base: https://huggingface.co/TeamUNIVA/qwen3_asr_1.7b_ko
- Repositorio hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Instrucciones de reproducción (REPRODUCE.md): https://github.com/john-rocky/hf-to-litertlm/blob/4a565a0273d14715033bb2eeeb50ce08021c2b9e/REPRODUCE.md#a-finetune-in-qwens-original-layout-teamunivaqwen3_asr_17b_ko-korean-2026-12-08
