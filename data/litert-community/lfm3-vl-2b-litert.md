# litert-community/LFM3-VL-2B-LiteRT

## Resumen

LFM3-VL-2B es un modelo de visión y lenguaje de 1,92 mil millones de parámetros desarrollado por Liquid AI, diseñado específicamente para comprensión visual en dispositivo (on-device). Esta ficha describe la conversión del modelo original al formato LiteRT-LM, realizada por la comunidad litert-community, que lo empaqueta como archivos `.litertlm` optimizados para ejecución en GPUs móviles y de escritorio mediante el runtime LiteRT-LM 0.18.1.

El modelo combina un decodificador de lenguaje LFM3 de 1,73 mil millones de parámetros con un codificador visual de 164 millones de parámetros y un proyector de 25 millones. La arquitectura del decodificador es híbrida, con 24 capas que alternan 13 convoluciones cortas con compuerta, 5 capas de atención de ventana deslizante y 6 capas de atención global. Por defecto, el modelo razona en un bloque think antes de responder, lo que mejora la precisión en tareas visuales complejas.

La relevancia de esta conversión radica en que permite ejecutar un modelo multimodal en teléfonos de gama alta sin conexión a la red. Según la model card, en una GPU de Galaxy S26 el archivo int4 decodifica 37,88 tokens/s tras un prefill de 1.024 tokens, frente a 14,96 tokens/s del archivo en float16. El repositorio incluye tres variantes de cuantización y dos longitudes de contexto, lo que facilita ajustar el equilibrio entre precisión, memoria y velocidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (convoluciones cortas con compuerta, atención de ventana deslizante y atención global) más codificador visual con convoluciones depthwise 2D y atención bidireccional |
| Parámetros totales | 1,92 mil millones (1,73B decodificador de lenguaje + 164M codificador visual + 25M proyector) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (archivos int4 y f16) o 4.096 tokens (archivo int4_ctx4096) |
| Tipos de cuantización | int4 (bloques de 32 con proyección de salida int8), float16, tabla de embeddings en int8, codificador visual en fp32, adaptador en fp16 |
| Idiomas soportados | Inglés (en) |
| Licencia | lfm1.0 (licencia propia de Liquid AI, etiquetada como "other") |
| Formato de pesos | `.litertlm` (LiteRT-LM), con manifiesto JSON asociado |

## Arquitectura y entrenamiento

El decodificador de lenguaje LFM3 consta de 24 capas que combinan tres tipos de bloques: 13 capas de convolución corta con compuerta (gated short convolutions), 5 capas de atención de ventana deslizante y 6 capas de atención global. Esta mezcla busca reducir el coste computacional de la atención completa manteniendo la capacidad de modelar dependencias de largo alcance. El codificador visual tiene 14 capas: 8 convoluciones depthwise 2D con compuerta y 6 capas de atención bidireccional. Un proyector de 25 millones de parámetros conecta ambos componentes. Cada imagen se tokeniza en 256 tokens a resolución de 512 × 512 píxeles.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card del repositorio de conversión no incluye estos datos, y la ficha se limita a la información disponible en el repositorio de LiteRT-LM. La innovación técnica destacable es la conversión a LiteRT-LM con soporte para ejecución en GPU móvil, incluyendo un modo de razonamiento (thinking) que el modelo activa por defecto antes de responder.

## Capacidades

- Generación de texto y razonamiento multimodal: el modelo procesa texto e imágenes conjuntamente para responder preguntas sobre el contenido visual.
- Comprensión visual: lectura de texto en imágenes, identificación de objetos y respuesta a preguntas con una única respuesta correcta (según la model card, acertó 7 de 7, 7 de 7 y 18 de 18 en las pruebas realizadas en Galaxy S26, Pixel 8a y Mac).
- Modo de razonamiento (thinking): por defecto genera un bloque think antes de la respuesta final; puede desactivarse con el parámetro `--thinking false`.
- Soporte de video: el modelo original lee texto, imágenes y video, pero los archivos de esta conversión solo incluyen texto e imágenes; el video no está incluido.
- Procesamiento de imágenes a 512 × 512: cada imagen se convierte en 256 tokens.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se menciona soporte de tool calling ni function calling en la información disponible.
- No se menciona soporte explícito de agentes o razonamiento multi-paso más allá del modo thinking.

## Casos de uso

- Asistencia visual en dispositivos móviles sin conexión: el modelo puede responder preguntas sobre fotos directamente en un teléfono de gama alta, sin enviar datos a la nube, gracias a su tamaño de 2,07 GB en int4 y su ejecución en GPU móvil.
- Lectura de texto en imágenes (OCR ligero): identificación de palabras en señales, etiquetas o documentos fotografiados, como demuestra el ejemplo de la model card con una señal amarilla.
- Accesibilidad para personas con discapacidad visual: descripción de escenas o lectura de texto en imágenes capturadas con la cámara del teléfono, con latencia baja (37,88 tokens/s en Galaxy S26 GPU).
- Verificación visual en campo: aplicaciones de inspección donde el operario fotografía un objeto y el modelo responde si cumple una condición, ejecutándose localmente en el dispositivo.
- Análisis de imágenes en entornos con conectividad limitada o requisitos de privacidad: al no requerir red, es adecuado para entornos industriales, sanitarios o rurales donde los datos no deben salir del dispositivo.
- Prototipado de aplicaciones multimodales en edge: desarrolladores que necesitan validar una idea de visión-lenguaje en Android o macOS pueden usar los archivos `.litertlm` con LiteRT-LM 0.18.1 sin infraestructura de servidor.
- Respuestas que requieren razonamiento visual prolongado: con el archivo int4_ctx4096 y thinking activado, el modelo puede resolver tareas de posicionamiento de objetos en una foto (21 de 30 aciertos en la prueba de la model card, frente a 17 con contexto de 2.048).

## Benchmarks y rendimiento

La model card proporciona datos de rendimiento medidos en dispositivos concretos, no benchmarks estándar de la literatura (MMLU, HumanEval, GSM8K). Se presentan a continuación los datos disponibles:

| Métrica | Archivo int4 (ctx 2048) | Archivo int4_ctx4096 | Archivo f16 |
|---|---|---|---|
| Decodificación en Galaxy S26 GPU (tras prefill de 1.024 tokens) | 37,88 tokens/s | 34,35 tokens/s | 14,96 tokens/s |
| Decodificación en Mac GPU | No disponible | 11 % más lento que int4 | No disponible |
| Precisión en preguntas visuales con respuesta única (Galaxy S26, Pixel 8a, Mac) | Correcto en 7/7, 7/7 y 18/18 | No disponible | Al menos igual que int4 en las preguntas con respuesta correcta |
| Tarea de posicionamiento de objeto en foto con thinking activado (Mac GPU) | 17 de 30 aciertos, 7 sin respuesta por falta de contexto | 21 de 30 aciertos, 0 sin respuesta | No disponible |
| Memoria en Pixel 8a | Más de 1,4 GB por debajo del límite de prueba | No disponible | En el límite de memoria |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo int4 ocupa 2,07 GB en disco; en ejecución, la memoria necesaria depende del backend y del contexto. En Pixel 8a, el archivo int4 deja más de 1,4 GB de margen respecto al límite de memoria de la prueba, mientras que el f16 alcanza ese límite.
- GPU recomendadas: GPU de Galaxy S26 (probada), GPU de Pixel 8a (probada), GPU de Mac (probada). No se especifican modelos de GPU de escritorio dedicadas (A100, H100, RTX 4090) en la información disponible.
- ¿Cabe en GPU de consumo? El archivo int4 de 2,07 GB es apto para GPUs móviles de gama alta; no se confirma compatibilidad con GPUs de escritorio de consumo en la información proporcionada.
- Opciones de despliegue: LiteRT-LM 0.18.1 con el comando `litert-lm run`, backend GPU (`--backend gpu --vision-backend gpu`). También existen checkpoints del modelo original en GGUF, MLX y ONNX publicados por Liquid AI.
- Latencia y throughput: 37,88 tokens/s en Galaxy S26 GPU con int4 y contexto 2.048; 34,35 tokens/s con int4_ctx4096; 14,96 tokens/s con f16. En Mac GPU, int4_ctx4096 es un 11 % más lento que int4. No se dispone de datos de latencia de prefill más allá de la referencia a un prefill de 1.024 tokens.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoría en la información proporcionada. Se puede comparar con el modelo base del que deriva:

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B (LiquidAI) | 1,92B | No disponible | Safetensors, GGUF, MLX, ONNX | lfm1.0 | Hugging Face |
| LFM3-VL-2B-LiteRT (esta ficha) | 1,92B | 2.048 o 4.096 tokens | `.litertlm` | lfm1.0 | Hugging Face (litert-community) |

No se han identificado en la información disponible otros modelos comparables de tamaño similar con soporte LiteRT-LM para visión-lenguaje en dispositivo.

## Limitaciones y advertencias

- Idiomas: el modelo solo soporta inglés según la model card; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Resolución fija: LiteRT-LM 0.18.1 estira toda imagen a 512 × 512, sin mantener la relación de aspecto ni la orientación EXIF; es necesario preprocesar las imágenes (rotar y redimensionar) antes de la inferencia.
- Contexto limitado: el archivo int4 estándar tiene 2.048 tokens; con thinking activado, el pensamiento más la respuesta pueden agotar el contexto (7 de 30 solicitudes sin respuesta en la prueba de posicionamiento de objetos). Se recomienda el archivo int4_ctx4096 para tareas con razonamiento prolongado.
- Sin soporte de video en esta conversión: aunque el modelo original lee video, los archivos `.litertlm` solo aceptan texto e imágenes.
- Licencia lfm1.0: es una licencia propia de Liquid AI etiquetada como "other"; es necesario revisar el archivo LICENSE del repositorio para conocer las restricciones de uso comercial.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación en la información disponible; como todo modelo generativo, puede producir respuestas incorrectas, especialmente en imágenes ambiguas o de baja calidad.
- Sesgos: no se dispone de información sobre sesgos conocidos en la documentación proporcionada.
- Precisión frente al modelo original: el archivo f16 se mantiene más cerca de la redacción exacta del modelo fuente; el int4 puede desviarse en la formulación aunque acierte la respuesta.
- Dependencia de versión: los archivos están construidos para LiteRT-LM 0.18.1 y litert-lm-builder 0.18.1; versiones distintas del runtime pueden no ser compatibles.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/litert-community/LFM3-VL-2B-LiteRT
- Modelo base original: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Checkpoint GGUF de Liquid AI: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Checkpoint MLX 4-bit de Liquid AI: https://huggingface.co/LiquidAI/LFM3-VL-2B-MLX-4bit
- Checkpoint ONNX de Liquid AI: https://huggingface.co/LiquidAI/LFM3-VL-2B-ONNX
- Licencia del modelo: https://huggingface.co/litert-community/LFM3-VL-2B-LiteRT/blob/main/LICENSE
