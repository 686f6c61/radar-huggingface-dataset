# litert-community/Gemma4-E4B-IT-Tensor-NPU

## Resumen

Gemma 4 E4B IT Tensor NPU es una distribución comunitaria del modelo Gemma 4 E4B instruct de Google, empaquetada en formato LiteRT-LM (`.litertlm`) y compilada específicamente para ejecutarse sobre la NPU Tensor de los teléfonos Pixel 8, 9, 10 y 11. El modelo combina entrada de texto, imagen y audio, con una ventana de contexto de 4.096 tokens, y está cuantizado a int4 con caché KV en int8 para caber en memoria de dispositivo móvil. Su autor es el usuario `@xThr45hx` bajo el paraguas de la organización `litert-community`; no cuenta con respaldo oficial de Google.

El objetivo es ofrecer inferencia multimodal completamente local en el móvil, sin root y con SELinux en modo enforcing, aprovechando el acelerador NPU del Tensor SoC en lugar de la CPU o la GPU. Según las pruebas del autor, alcanza entre 18 y 22 tokens por segundo de escritura en un Pixel 11 Pro XL, y 4,5 a 7 tokens por segundo en un Pixel 8 de 8 GB de RAM. Incluye además un modelo borrador (MTP drafter) para decodificación especulativa, que casi duplica la velocidad de generación.

La relevancia actual reside en que es una de las pocas builds publicadas que llevan un modelo multimodal de ~4.000 millones de parámetros a la NPU de un smartphone de consumo con cuantización agresiva, y en que distribuye binarios diferenciados por generación de Tensor SoC (G3 a G6). El repositorio ocupa 15,3 GB y cuenta con 2.402 descargas y 2 "likes" en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen y audio), derivado de Gemma 4 E4B IT, con modelo borrador MTP para decodificación especulativa |
| Parametros totales | No disponible en la información proporcionada (denominación E4B del modelo base; cifra exacta no publicada) |
| Parametros activos | No disponible |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | int4 en pesos (w4a16) y caché KV en int8 |
| Idiomas soportados | No disponible (la model card no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), con un archivo por generación de Tensor SoC: G3, G4, G5 y G6 |

## Arquitectura y entrenamiento

El modelo deriva de `google/gemma-4-E4B-it` y de la variante intermedia `google/gemma-4-E4B-it-qat-q4_0-unquantized`, lo que indica que el punto de partida fue un modelo entrenado con quantisation-aware training (QAT) a 4 bits. La build comunitaria aplica sobre esa base un empaquetado LiteRT-LM pensado para ejecutarse con el backend NPU de LiteRT-Dispatch de Google Tensor, junto con un modelo borrador MTP (multi-token prediction) que actúa como drafter en decodificación especulativa: el drafter propone los siguientes tokens y el modelo principal verifica cada propuesta.

No se han publicado detalles de la composición del dataset ni del proceso de ajuste (RLHF o DPO) en la información disponible. La model card sí documenta que, con el drafter activado, el modelo coincide con la aritmética de precisión completa en 506 de 512 palabras en una prueba de continuación, y que en 15 de 16 discrepancias de redacción el modelo principal valoró ambas opciones como casi equivalentes. Se ofrecen cuatro binarios distintos (3,81 a 3,85 GB) optimizados para Tensor G3, G4, G5 y G6, lo que implica kernels y grafos compilados por generación de SoC.

## Capacidades

- Generación de texto y conversación multi-turno en modo chat, con historial de más de 3.500 tokens validado por el autor.
- Entrada de imagen: lectura de texto en carteles y descripción de capturas de pantalla.
- Entrada de audio: transcripción de grabaciones de voz (el autor reporta transcripción literal palabra por palabra).
- Razonamiento paso a paso mediante modo "thinking" (etiquetas think), activable o desactivable en la app.
- Decodificación especulativa con un modelo borrador MTP integrado en el archivo `.litertlm`.
- Tool calling / function calling, validado por el tester `@Fatman88` en un Pixel 10 Pro Fold.
- Ejecución completamente en dispositivo bajo la NPU Tensor, sin root y con SELinux en modo enforcing.
- Soporte en línea de comandos mediante `litert_lm_advanced_main` de LiteRT-LM v0.20.1 o superior.

## Casos de uso

- Asistente de chat offline en el móvil: conversaciones multi-turno de más de 3.500 tokens sin conexión, aprovechando los 4.096 tokens de contexto y la ejecución en NPU, lo que evita enviar datos personales a la nube.
- Accesibilidad para personas con discapacidad visual: descripción de imágenes y lectura en voz alta de carteles o etiquetas usando la entrada de imagen en el propio dispositivo.
- Notas de voz y transcripción local: grabación de audio y transcripción literal en el teléfono, útil en entornos sin cobertura o con requisitos de privacidad estrictos.
- Automatización del asistente con tool calling: el modelo puede invocar funciones del sistema operativo (calendario, recordatorios, contactos) gracias al soporte de function calling validado en Pixel 10.
- Evaluación de razonamiento en movilidad: uso del modo thinking junto con decodificación especulativa para obtener respuestas razonadas a 18-22 tok/s en Pixel 11, adecuado para consultas puntuales sobre datos locales.
- Prototipado de aplicaciones on-device: integración del `.litertlm` en apps LiteRT-LM mediante `litert_lm_advanced_main` en `/data/local/tmp` para pruebas de concepto que requieran NPU sin depender de la Play Store.
- Investigación sobre despliegue móvil: referencia para medir el impacto de la cuantización w4a16 + int8 KV y de la decodificación especulativa en dispositivos Tensor G3-G6.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos de rendimiento medidos por el autor son los siguientes:

| Prueba | Pixel 11 Pro XL (G6) | Pixel 9 Pro XL (G4) | Pixel 8 (G3, 8 GB) |
|---|---|---|---|
| Chat largo (>3.500 tokens) | 14/15 respuestas correctas | 15/16 correctas | No disponible |
| Recuerda el primer mensaje al final | Sí | Sí | No disponible |
| Lee un cartel en una imagen | Sí | Sí | No disponible |
| Transcribe una grabación de voz | Sí, literal | Sí, literal | No disponible |
| Funciona sin root, SELinux enforcing | Sí | Sí | No disponible |
| Coincidencia con precisión completa (512 palabras) | 506/512 | No medido | No disponible |
| Velocidad de escritura (LiteRT-LM 0.20.1, sin drafter) | 9,0-10,7 tok/s | No disponible | No disponible |
| Velocidad de escritura (con drafter) | 13,1-19,6 tok/s | No disponible | 4,5 tok/s sin drafter; 7 tok/s con drafter |

En Edge Gallery 1.0.25 con modo thinking y decodificación especulativa en Pixel 11 Pro XL:

| Tipo de consulta | Escritura | Lectura |
|---|---|---|
| Pregunta de texto (281 tokens escritos) | 18,4 tok/s | 164 tok/s |
| Pregunta de voz (192 tokens escritos) | 19,9 tok/s | 212 tok/s |
| Pregunta sobre captura de pantalla (858 tokens escritos) | 20,9 tok/s | 283 tok/s |

## Requisitos de hardware

- Ejecución exclusiva en la NPU Tensor de teléfonos Google Pixel 8 (Tensor G3), Pixel 9 (Tensor G4), Pixel 10 (Tensor G5) y Pixel 11 (Tensor G6). Cada archivo `.litertlm` está compilado para una generación concreta y no es intercambiable entre chips.
- Tamaño de archivo entre 3,81 GB y 3,85 GB según la generación; el repo completo pesa 15,3 GB.
- Memoria RAM en uso reportada por Edge Gallery: 2,0 a 2,4 GB en Pixel 11 Pro XL. Validado en un Pixel 8 con 8 GB de RAM con imagen y audio activados.
- No funciona en `llama.cpp`, ni en navegador, ni en teléfonos no-Pixel. Otros teléfonos con Tensor no están soportados.
- Opciones de despliegue validadas: Edge Gallery (APKs `ai_edge_gallery_app_tensor_g6.apk` o `ai_edge_gallery_app_tensor_g5.apk`) y LiteRT-LM CLI v0.20.1 o superior con `libLiteRtDispatch_GoogleTensor.so`. Box y la app de ejemplo TPU de LiteRT incluyen la librería NPU, pero no han sido probadas con estos archivos.
- Rendimiento de escritura: 18,4-20,9 tok/s en Pixel 11 Pro XL; 4,5-7 tok/s en Pixel 8; lectura entre 164 y 283 tok/s en Pixel 11.
- Latencia no se reporta de forma explícita; el throughput inferior en G3 sugiere limitaciones significativas para respuestas largas.

## Comparativa con modelos similares

| Aspecto | Gemma 4 E4B IT Tensor NPU (esta build) | Gemma 4 E4B IT (base, sin empaquetar) | Otros modelos on-device en móvil (referencia general) |
|---|---|---|---|
| Parámetros | ~4B (4.096 tokens de contexto) | ~4B | No disponible en la información |
| Contexto | 4.096 tokens | No disponible | No disponible |
| Modalidades | Texto, imagen, audio | Texto, imagen, audio | No disponible |
| Cuantización | int4 pesos + int8 KV, QAT previo | No cuantizado | No disponible |
| Hardware objetivo | NPU Tensor G3-G6 (Pixel 8-11) | Amplio (GPU/CPU) | No disponible |
| Licencia | Apache 2.0 | Apache 2.0 | No disponible |
| Rendimiento medido | 18-22 tok/s en Pixel 11; 4,5-7 tok/s en Pixel 8 | No disponible | No disponible |

El autor de la build no ofrece una comparativa con otras alternativas en la model card, por lo que no se dispone de datos verificables de comparación con modelos de la misma categoría.

## Limitaciones y advertencias

- Build comunitaria de `@xThr45hx`, no oficial ni avalada por Google; su soporte y continuidad no están garantizados.
- Aritmética no fiable: el autor advierte explícitamente que las respuestas matemáticas deben verificarse; en sus pruebas falló el mismo cálculo aritmético en ambos teléfonos (40 mm a 1 hora por cada 25 mm debía dar 1,6 horas y respondió 1 y 1,2).
- La cuantización a int4 puede degradar la fidelidad en nombres poco frecuentes y cálculos; con el drafter activado, 16 de 28 respuestas largas cambiaron su redacción respecto a la versión sin drafter, aunque en 15 de esos 16 casos el modelo principal consideró equivalentes ambas opciones.
- Limitación de contexto de 4.096 tokens: insuficiente para documentos extensos o conversaciones muy largas.
- Compatibilidad estricta por generación de SoC: usar el archivo incorrecto no funciona; no es portable a `llama.cpp` ni a otros fabricantes de teléfono.
- Puede fallar la carga de imagen y audio en dispositivos de 8 GB con memoria ocupada; el autor recomienda reimportar con ambos desactivados si la app se cierra.
- Requisitos de despliegue: hay que usar una versión específica de Edge Gallery con la librería NPU de Google; la versión de Play Store no sirve.
- Idiomas soportados no documentados en la información disponible.
- Rendimiento medido a teléfono frío y cargando; el autor advierte de que puede baj ar cuando el dispositivo está caliente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Gemma4-E4B-IT-Tensor-NPU
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo base QAT: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Edge Gallery releases: https://github.com/google-ai-edge/gallery/releases
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- App de ejemplo TPU de LiteRT: https://github.com/google-ai-edge/litert-samples/tree/main/samples/litert/google/sample_app_tpu
- Box: https://github.com/jegly/Box/releases
- Repositorio del autor: https://github.com/xThr45hx-npu/pixel-tensor-npu
- Discusión con pruebas en Pixel 10: https://huggingface.co/litert-community/Gemma4-E4B-IT-Tensor-NPU/discussions/1
- Pruebas en Pixel 8: https://github.com/xThr45hx-npu/pixel-tensor-npu/issues/4#issuecomment-8244695648
