# litert-community/Gemma4-E4B-IT-Tensor-NPU

## Resumen

Gemma4-E4B-IT-Tensor-NPU es una compilación comunitaria del modelo multimodal Gemma 4 E4B Instruct de Google, empaquetada en formato `.litertlm` para ejecutarse sobre la NPU Tensor de los Google Pixel 8, 9, 10 y 11 (chips Tensor G3, G4, G5 y G6). El responsable del empaquetado es el usuario `xThr45hx`, dentro de la organizacion `litert-community`, y no cuenta con respaldo ni respaldo oficial de Google.

El modelo integra razonamiento de texto, vision y audio en un unico paquete de aproximadamente 3,8 GB por variante de chip, con una ventana de contexto de 4.096 tokens y cuantizacion de pesos en 4 bits (W4A16) mas cache KV en int8. Incluye un drafter auxiliar de 4 capas para decodificacion especulativa, que duplica la velocidad de generacion respecto a la ejecucion sin drafter.

Su relevancia radica en que permite ejecutar un modelo multimodal de 4B efectivos completamente en dispositivo, sin root y con SELinux en modo enforcing, sobre hardware de consumo masivo. En un Pixel 11 Pro XL se han medido entre 18 y 22 tokens por segundo en la aplicacion Edge Gallery de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, vision, audio) con drafter MTP de 4 capas para decodificacion especulativa; 42 capas en el modelo principal |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No disponible en la informacion proporcionada |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | Pesos int4 con activaciones fp16 (W4A16); drafter en int8 con cabeza de 4 bits; cache KV int8; tablas de vocabulario en 2 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), 3,81-3,85 GB segun variante de chip |

Variantes disponibles por chip:

| Dispositivo | Chip | Fichero | Tamano | Probado |
|---|---|---|---|---|
| Pixel 11 | Tensor G6 | `Gemma4-E4B-IT_Tensor_G6.litertlm` | 3,85 GB | Si (Pixel 11 Pro XL) |
| Pixel 10 | Tensor G5 | `Gemma4-E4B-IT_Tensor_G5.litertlm` | 3,81 GB | No |
| Pixel 9 | Tensor G4 | `Gemma4-E4B-IT_Tensor_G4.litertlm` | 3,82 GB | Si (Pixel 9 Pro XL) |
| Pixel 8 | Tensor G3 | `Gemma4-E4B-IT_Tensor_G3.litertlm` | 3,82 GB | No |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it-qat-q4_0-unquantized`, la version de Gemma 4 E4B Instruct con quantizacion-aware training de Google, y de `google/gemma-4-E4B-it`. Sobre esos pesos, la comunidad ha aplicado una rotacion de entradas y ha compilado el grafo para el backend NPU de LiteRT-LM. El modelo principal consta de 42 capas que se ejecutan en la NPU con pesos de 4 bits y activaciones de 16 bits; el drafter de decodificacion especulativa, de 4 capas, corre tambien en NPU en int8 con cabeza de 4 bits.

La carga se reparte entre unidades: el modelo de texto y el drafter usan la NPU; las tablas de vocabulario (2 bits, provenientes del fichero E4B original de Google) y el modulo de audio se ejecutan en CPU; el modulo de vision puede residir en GPU o CPU. En el chip Tensor G6 la lectura procesa bloques de 16 tokens y la escritura hasta 4 tokens por paso; en G5, 8 y 4 respectivamente. Ambas variantes comparten una unica copia de los pesos grandes, lo que ahorra aproximadamente 1,1 GB de memoria. No se dispone de informacion sobre volumen de datos de entrenamiento, composicion del dataset ni fases de RLHF/DPO en la documentacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno con etiquetas think activables.
- Comprension de imagenes (image-text-to-text): lectura de rotulos y texto en fotografias, descripcion de escenas.
- Transcripcion de audio: en pruebas comunitarias transcribio una grabacion de voz palabra por palabra.
- Razonamiento sobre conversaciones largas: en pruebas de mas de 3.500 tokens recupero correctamente el primer mensaje.
- Decodificacion especulativa mediante drafter MTP integrado, con aceleracion de hasta 2x en escritura.
- Ejecucion en dispositivo (on-device) sobre NPU sin necesidad de root y con SELinux en modo enforcing.
- Metadatos de la model card indican soporte de chat y generacion de texto; no se detalla soporte de tool calling ni de agentes.

## Casos de uso

- Asistentes conversacionales sin conexion en Pixel: el modelo procesa hasta 4.096 tokens de contexto en NPU, permitiendo conversaciones multi-turno locales sin salida de datos al exterior y con latencias de 18-22 tok/s en Pixel 11 Pro XL.
- Accesibilidad para personas con dificultades visuales: captura una imagen del entorno y genera una descripcion hablada o escrita, usando el modulo de vision en GPU/CPU y el modelo de texto en NPU.
- Transcripcion de notas de voz: el modulo de audio en CPU convierte grabaciones en texto palabra por palabra, utilizable en aplicaciones de productividad sin conexion.
- Analisis de capturas de pantalla: el modelo responde preguntas sobre el contenido de una captura (se midieron 20,9 tok/s de escritura con una respuesta de 858 tokens), aplicable a asistencia en configuracion del dispositivo.
- Prototipado de aplicaciones de IA en dispositivo con LiteRT-LM: el binario `litert_lm_advanced_main` permite scripts desde linea de comandos en `/data/local/tmp`, util para investigacion sobre cuantizacion y decodificacion especulativa en NPU.
- Evaluacion de decodificacion especulativa en hardware movil: comparando ejecuciones con y sin drafter (9,0-10,7 tok/s frente a 13,1-19,6 tok/s en LiteRT-LM 0.20.1) se puede medir el impacto del drafter en distintos chips Tensor.
- Despliegue de asistentes en aplicaciones Pixel mediante la aplicacion Edge Gallery con el APK `ai_edge_gallery_app_tensor_g6.apk` o `g5.apk`, sin publicar datos a servidores remotos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos empiricos publicados por el autor son:

| Metrica | Pixel 11 Pro XL (G6) | Pixel 9 Pro XL (G4) |
|---|---|---|
| Pregunta de texto (281 tokens escritos) | 18,4 tok/s escritura; 164 tok/s lectura | No medido |
| Pregunta de voz (192 tokens escritos) | 19,9 tok/s escritura; 212 tok/s lectura | No medido |
| Pregunta sobre captura (858 tokens escritos) | 20,9 tok/s escritura; 283 tok/s lectura | No medido |
| Chat largo (>3.500 tokens) | 14 de 15 respuestas correctas | 15 de 16 respuestas correctas |
| Recuerda el primer mensaje al final | Si | Si |
| Coincidencia con precision completa (512 palabras) | 506 de 512 | No medido |
| RAM en uso (Edge Gallery) | 2,0-2,4 GB | No medido |

Mediciones con LiteRT-LM 0.20.1 en seis preguntas cortas: 9,0-10,7 tok/s sin decodificacion especulativa y 13,1-19,6 tok/s con ella.

## Requisitos de hardware

- Hardware objetivo: Google Pixel 8 (Tensor G3), Pixel 9 (Tensor G4), Pixel 10 (Tensor G5) y Pixel 11 (Tensor G6). No funciona en `llama.cpp`, en navegador ni en otros telefonos.
- Memoria: el fichero pesa 3,81-3,85 GB; la aplicacion consume 2,0-2,4 GB de RAM en Pixel 11 Pro XL. En equipos con 8 GB de RAM se recomienda desactivar imagen y audio.
- ALU: requiere `libLiteRtDispatch_GoogleTensor.so`, incluida en los APK especificos de Edge Gallery `ai_edge_gallery_app_tensor_g6.apk` y `ai_edge_gallery_app_tensor_g5.apk`; la version de Play Store no incluye la libreria NPU.
- Opciones de despliegue: aplicacion Edge Gallery (recomendado), aplicacion Box, LiteRT-LM 0.20.1 o superior con `litert_lm_advanced_main` y `libGemmaModelConstraintProvider.so`, y aplicacion de ejemplo TPU de Google (`litert-samples`).
- No se ha probado en tensor G5 ni en G3 por la comunidad; se desconoce si funciona.
- Latencia y throughput: 18-22 tok/s de escritura y 164-283 tok/s de lectura en Pixel 11 Pro XL con decodificacion especulativa y pensamiento activados; 9,0-19,6 tok/s en LiteRT-LM segun el uso del drafter.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Comparativa cualitativa con el modelo base:

| Modelo | Parametros | Contexto | Formato | Ejecucion | Licencia |
|---|---|---|---|---|---|
| Gemma4-E4B-IT-Tensor-NPU | No disponible (base E4B) | 4.096 tokens | `.litertlm` | NPU Tensor G3-G6 | Apache 2.0 |
| google/gemma-4-E4B-it | No disponible (E4B) | No disponible | safetensors (punto de partida QAT q4_0) | GPU/CPU generica | No disponible en la informacion |
| google/gemma-4-E4B-it-qat-q4_0-unquantized | No disponible | No disponible | safetensors | GPU/CPU generica | No disponible en la informacion |

## Limitaciones y advertencias

- Es una compilacion comunitaria de `@xThr45hx`; Google no la respalda ni la ha validado.
- Los ficheros son especificos del chip: usar el fichero equivocado no funciona. Las variantes G5 y G3 no se han probado en Pixel 10 ni Pixel 8.
- La decodificacion especulativa puede alterar la redaccion final: en las pruebas, 9 de 12 respuestas largas difirieron de las obtenidas sin drafter, aunque todas resultaron coherentes.
- Precisision aritmetica limitada: en pruebas de chat largo, ambos dispositivos respondieron mal la misma conversion (40 mm a 1 hora por 25 mm; dijeron 1 y 1,2 en lugar de 1,6). Se recomienda verificar calculos.
- El contexto maximo es 4.096 tokens; las tareas que requieran ventanas mayores no son posibles.
- El rendimiento medido corresponde a ejecuciones unicas en un telefono frio y cargando; en regimen sostenido con el terminal caliente se espera menor throughput.
- No se han publicado datos sobre sesgos, idiomas soportados ni volumne de datos de entrenamiento del modelo base.
- Licencia Apache 2.0 en el repositorio, pero conviene verificar las condiciones de uso de los pesos base de Google.
- Requiere activar la biblioteca NPU descargando el APK adecuado; la version de Play Store no funciona.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Gemma4-E4B-IT-Tensor-NPU
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo base QAT: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Edge Gallery releases: https://github.com/google-ai-edge/gallery/releases
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Aplicacion Box: https://github.com/jegly/Box/releases
- Ejemplo TPU de Google: https://github.com/google-ai-edge/litert-samples/tree/main/samples/litert/google/sample_app_tpu
