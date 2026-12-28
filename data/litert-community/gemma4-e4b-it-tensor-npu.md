# litert-community/Gemma4-E4B-IT-Tensor-NPU

## Resumen

Gemma4-E4B-IT-Tensor-NPU es una conversión comunitaria del modelo Gemma 4 E4B instruct de Google, empaquetada en formato `.litertlm` para ejecutarse sobre la NPU Tensor de los teléfonos Pixel 8, 9, 10 y 11. El modelo es multimodal: procesa texto, imágenes y audio, y ofrece una ventana de contexto de 4.096 tokens ejecutándose en el dispositivo sin necesidad de root ni de conexión a la nube.

La relevancia de esta ficha radica en que se trata de un build de terceros (autor `@xThr45hx`, no oficial de Google) que lleva un modelo de 4.000 millones de parámetros a la NPU de un móvil de consumo, con cuantización int4 de pesos, activaciones de 16 bits y caché KV en int8. Incluye un drafter de 4 capas para decodificación especulativa que, según las pruebas del autor, prácticamente duplica la velocidad de generación.

El repositorio pesa 15,3 GB y contiene cuatro ficheros de entre 3,81 y 3,85 GB, uno por generación de Tensor (G3, G4, G5 y G6). Es un modelo orientado exclusivamente al ecosistema LiteRT-LM y a las apps de Google AI Edge Gallery, no a servidores ni a `llama.cpp`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, visión y audio); 42 capas en el modelo principal, 4 capas en el drafter de decodificación especulativa |
| Parámetros totales | No disponible (denominación E4B del modelo base; el dato exacto no figura en la información disponible) |
| Parámetros activos | No disponible |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | Pesos int4 (W4A16) en el modelo principal; caché KV int8; drafter en int8 con cabeza a 4 bits; tablas de palabras a 2 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), empaquetado por chip: `Gemma4-E4B-IT_Tensor_G6.litertlm` (3,85 GB), G5 (3,81 GB), G4 (3,82 GB), G3 (3,82 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y de su variante cuantizada `google/gemma-4-E4B-it-qat-q4_0-unquantized`, lo que indica que Google aplicó cuantización consciente del entrenamiento (QAT) en q4_0 antes de la conversión comunitaria. La distribución de cómputo es heterogénea: el modelo de texto de 42 capas se ejecuta en la NPU con pesos int4 y activaciones de 16 bits, el drafter de 4 capas también reside en la NPU con pesos int8 y cabeza de 4 bits, las tablas de vocabulario se ejecutan en CPU a 2 bits, las imágenes se procesan en GPU o CPU y el audio en CPU.

En Tensor G6 la lectura se realiza en bloques de 16 tokens y la escritura de hasta 4; en G5 los bloques de lectura bajan a 8 y la escritura se mantiene en 4. Ambos comparten una única copia de los pesos grandes, lo que ahorra aproximadamente 1,1 GB de memoria. La decodificación especulativa se implementa con un drafter MTP (multi-token prediction) que propone tokens y un verificador principal que valida cada propuesta. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base de Google y no se reproducen en esta model card.

## Capacidades

- Generación de texto conversacional multi-turno con hasta 4.096 tokens de contexto.
- Procesamiento de imágenes (image-text-to-text): lectura de carteles y textos en fotografías, descripción y preguntas sobre capturas de pantalla.
- Procesamiento de audio: transcripción de grabaciones de voz palabra por palabra.
- Decodificación especulativa mediante drafter MTP, con mejora de velocidad de hasta aproximadamente 2x en las pruebas del autor.
- Ejecución completamente local en NPU Tensor, sin root y con SELinux en modo enforcing.
- Compatibilidad con las apps Google AI Edge Gallery (APK específico por chip), Box y la app de ejemplo TPU de LiteRT.
- Inferencia por línea de comandos mediante `litert_lm_advanced_main` de LiteRT-LM v0.20.1 o superior.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico en la información disponible.

## Casos de uso

- Asistente conversacional offline en el móvil: el modelo gestiona diálogos de más de 3.500 tokens manteniendo el recuerdo del primer mensaje al final (verificado en Pixel 11 Pro XL y Pixel 9 Pro XL), útil para consultas personales sin salida a red.
- Lectura y transcripción de carteles o documentos mediante la cámara: el modelo responde a preguntas sobre una imagen capturada, con 20,9 tok/s de escritura y 283 tok/s de lectura en el test de captura de pantalla del Pixel 11 Pro XL.
- Transcripción de notas de voz local: convierte grabaciones de audio en texto palabra por palabra, adecuado para apps de dictado o accesibilidad sin enviar audio a servidores.
- Descripción de capturas de pantalla para accesibilidad: interpreta la pantalla actual y describe su contenido a usuarios con discapacidad visual, ejecutándose en la NPU.
- Prototipado de asistentes de voz en el dispositivo: combinando audio de entrada y texto de salida con latencia medida de 19,9 tok/s en preguntas de voz, viable para demos de investigación en móvil.
- Evaluación de despliegue en edge para investigación: permite medir rendimiento real de un modelo de 4B cuantizado en NPU Tensor (G3 a G6) y compararlo con ejecución en CPU/GPU, sin infraestructura cloud.
- Integración en apps Android mediante LiteRT-LM: llamadas por línea de comandos o embebido en apps propias usando el APK con la librería NPU de Google para casos de uso de texto e imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta mediciones de velocidad y calidad en dispositivo:

| Medición | Dispositivo | Resultado |
|---|---|---|
| Escritura, pregunta de texto (281 tokens) | Pixel 11 Pro XL, Edge Gallery 1.0.25 | 18,4 tok/s |
| Lectura, pregunta de texto | Pixel 11 Pro XL | 164 tok/s |
| Escritura, pregunta de voz (192 tokens) | Pixel 11 Pro XL | 19,9 tok/s |
| Lectura, pregunta de voz | Pixel 11 Pro XL | 212 tok/s |
| Escritura, pregunta sobre captura (858 tokens) | Pixel 11 Pro XL | 20,9 tok/s |
| Lectura, pregunta sobre captura | Pixel 11 Pro XL | 283 tok/s |
| LiteRT-LM 0.20.1 sin decodificación especulativa | Pixel 11 Pro XL | 9,0–10,7 tok/s |
| LiteRT-LM 0.20.1 con decodificación especulativa | Pixel 11 Pro XL | 13,1–19,6 tok/s |
| Coincidencia de siguiente palabra con precisión completa (512 palabras) | Pixel 11 Pro XL | 506 de 512 |
| Chat largo (>3.500 tokens), respuestas correctas | Pixel 11 Pro XL | 14 de 15 |
| Chat largo (>3.500 tokens), respuestas correctas | Pixel 9 Pro XL | 15 de 16 |

El consumo de RAM reportado por la app Edge Gallery fue de 2,0 a 2,4 GB.

## Requisitos de hardware

- NPU Tensor de Pixel: Tensor G6 (Pixel 11), Tensor G5 (Pixel 10), Tensor G4 (Pixel 9) y Tensor G3 (Pixel 8). Cada chip requiere su fichero `.litertlm` correspondiente; no son intercambiables.
- VRAM/RAM estimada: entre 2,0 y 2,4 GB en uso según la app Edge Gallery en Pixel 11 Pro XL; en dispositivos con 8 GB de RAM el autor recomienda desactivar imagen y audio.
- GPU recomendadas: no aplica; la ejecución es en NPU Tensor, y los decodificadores de imagen usan GPU o CPU del propio móvil.
- Cabe en móvil de consumo (Pixel 8 a Pixel 11), no en GPU de escritorio estándar, ya que los ficheros solo funcionan en LiteRT-LM con la librería NPU de Google (`libLiteRtDispatch_GoogleTensor.so`).
- Opciones de despliegue: Google AI Edge Gallery con el APK específico por chip (`ai_edge_gallery_app_tensor_g6.apk` o `ai_edge_gallery_app_tensor_g5.apk`), Box, la app de ejemplo TPU de LiteRT, o línea de comandos con `litert_lm_advanced_main` de LiteRT-LM v0.20.1 o superior. No funciona en `llama.cpp`, en navegador ni en otros teléfonos.
- Latencia y throughput: 18–22 tok/s de escritura y 164–283 tok/s de lectura en Pixel 11 Pro XL con Edge Gallery; 13,1–19,6 tok/s con decodificación especulativa en LiteRT-LM. Mediciones en ejecución única sobre un móvil frío cargando; se espera rendimiento inferior si el dispositivo está caliente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad / Plataforma |
|---|---|---|---|---|
| Gemma4-E4B-IT-Tensor-NPU (este) | No disponible (E4B) | 4.096 | Apache 2.0 | LiteRT-LM, NPU Tensor G3–G6 (Pixel 8–11) |
| google/gemma-4-E4B-it | No disponible (E4B) | No disponible | Apache 2.0 | Modelo base oficial de Google; entre otros backends según docs de Google |
| Gemma 4 E4B IT qat-q4_0 | No disponible (E4B) | No disponible | Apache 2.0 | Variante cuantizada QAT q4_0 unquantized de Google; base de esta conversión |
| Otros modelos 3–4B edge (p. ej. builds community GGUF) | No disponible | No disponible | Variable | No disponibles en la información proporcionada |

No se dispone de modelos comparables adicionales en la información proporcionada; las comparativas de rendimiento con otras NPU o edge build no están documentadas.

## Limitaciones y advertencias

- No es un modelo oficial de Google; es un build comunitario de `@xThr45hx` sin respaldo del fabricante.
- Solo funciona en Pixel 8/9/10/11 con el fichero del chip correspondiente; no es compatible con `llama.cpp`, navegadores ni otras marcas de móvil.
- Los ficheros de G5 y G3 no han sido probados en sus teléfonos objetivo: G5 nunca se ejecutó en un Pixel 10 y G3 nunca en un Pixel 8 (aunque sí en un Pixel 9 Pro XL). El fichero G3 comparte programas con G4; solo cambian etiquetas de chip, checksums y nombres.
- El autor advierte de errores aritméticos: en una prueba de chat largo, a 40 mm con velocidad de 1 hora por 25 mm le corresponden 1,6 horas, y el modelo respondió 1 y 1,2 horas. Conviene verificar los cálculos.
- La decodificación especulativa altera ocasionalmente la redacción: 16 de 28 respuestas largas salieron con palabras distintas respecto a la ejecución sin drafter, aunque el modelo principal consideró casi equivalentes las alternativas en 15 de esos 16 casos. Nombres inusuales no se vieron afectados.
- La ventana de contexto está limitada a 4.096 tokens, lo que restringe conversaciones muy largas o análisis de documentos extensos.
- El modo de imagen y audio consume memoria adicional; en teléfonos con 8 GB de RAM el autor recomienda desactivarlos.
- La transcripción y los idiomas no están documentados; no se garantiza el rendimiento multilingüe fuera de los idiomas del modelo base.
- Las mediciones de rendimiento se tomaron en ejecuciones únicas con el teléfono frío cargando; el rendimiento puede degradarse con temperatura alta.
- Aunque la licencia del repositorio es Apache 2.0, el uso en producción está condicionado por la licencia y condiciones del modelo base de Google (`google/gemma-4-E4B-it`).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/Gemma4-E4B-IT-Tensor-NPU
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo base cuantizado qat-q4_0: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Google AI Edge Gallery (releases): https://github.com/google-ai-edge/gallery/releases
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Box (app para LiteRT): https://github.com/jegly/Box/releases
- Ejemplo TPU de LiteRT: https://github.com/google-ai-edge/litert-samples/tree/main/samples/litert/google/sample_app_tpu
