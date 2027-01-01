# litert-community/Qwen3.5-2B

## Resumen

Qwen3.5-2B es un modelo de lenguaje y vision (VLM) de 2.000 millones de parametros desarrollado originalmente por Qwen (Alibaba) y empaquetado por la comunidad litert-community en formato LiteRT-LM para ejecucion en dispositivos (on-device) y entornos edge. La ficha publicada en Hugging Face distribuye los pesos cuantizados a int8 en contenedores `.litertlm` optimizados para GPU de Mac, GPU de iPhone y Android, GPU de PC y CPU, con un total de 38,4 GB en el repositorio de artefactos.

El modelo emplea una arquitectura hibrida que combina capas Gated DeltaNet (atencion lineal recurrente) con atencion clasica, lo que reduce el coste de inferencia en contextos largos y facilita su despliegue en hardware movil. Esta orientado a tareas de generacion de texto, razonamiento, codigo y comprension imagen-texto, y es relevante ahora porque demuestra que un VLM de 2B puede ejecutarse con un rendimiento util (decenas de tokens por segundo) directamente en el SoC de un telefono o en la GPU de un portatil, sin depender de la nube.

La licencia Apache 2.0 y la disponibilidad de variantes especificas por plataforma (Mac GPU, iPhone GPU con decodificacion especulativa, Android/PC GPU y CPU) lo convierten en una referencia practica para desarrolladores que necesitan desplegar IA generativa en produccion local con requisitos de privacidad y latencia estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas Gated DeltaNet y atencion clasica (tag `gated-deltanet`, `hybrid`) |
| Parametros totales | 2.000 millones (segun nombre del modelo; dato exacto no disponible) |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | 4.096 tokens (contexto usado en las pruebas publicadas; maximo no disponible) |
| Tipos de cuantizacion | int8, int8+fp16 (composite), int8 con look-ahead (MTP) |
| Idiomas soportados | no disponible (la model card menciona pruebas en ocho idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), variantes int8 e int8+fp16 |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido que intercala capas Gated DeltaNet (una variante de atencion lineal con compuertas que mantiene un estado recurrente) con capas de atencion estandar. Este diseno reduce el coste computacional y de memoria frente a un transformer puro, lo que permite mantener 4.096 tokens de contexto en un dispositivo movil. El modelo tambien incorpora una torre de vision, ya que la pipeline declarada es `image-text-to-text` y se distribuye una variante `Qwen3.5-2B-VL_int8.litertlm` de 3,15 GB para tareas con imagenes.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable en este empaquetado es la inclusion de una capa de prediccion multi-token (MTP, "look-ahead") de Qwen en el archivo `Qwen3.5-2B_int8_gpu_lookahead_v0210.litertlm`, que permite decodificacion especulativa: la capa propone hasta tres tokens y el modelo los verifica en una sola pasada. Segun la model card, esto acelera la generacion 1,37 veces en un iPhone 18 Pro con los ajustes de muestreo recomendados por Qwen (67 frente a 49 tokens por segundo) y 1,86 veces con decodificacion greedy.

## Capacidades

- Generacion de texto en ingles y otros idiomas (la model card reporta pruebas de velocidad en ocho idiomas).
- Razonamiento y matematicas, con un modo de pensamiento (etiquetas think) que puede desactivarse para respuestas mas rapidas.
- Generacion y modificacion de codigo, incluyendo cambios sobre codigo presente en el prompt.
- Comprension imagen-texto mediante la variante VL (pipeline `image-text-to-text`).
- Llamada a herramientas y funciones (tool calling), beneficiada especialmente por la decodificacion especulativa segun las pruebas en Android.
- Extraccion de hechos a partir de texto y tareas de respuesta con formato fijo.
- Ejecucion en modo agente multi-paso, aunque la model card no detalla un protocolo especifico.

## Casos de uso

- Asistente local en movil sin conexion: el archivo `Qwen3.5-2B_int8_fp16_gpu_composite_v0200.litertlm` (2,04 GB) se ejecuta en la GPU de un Galaxy S26, Pixel 8a, Pixel 11 Pro o iPhone 18 Pro, gestionando conversaciones multi-turno con 4.096 tokens de contexto sin enviar datos a la nube.
- Atencion al cliente en aplicaciones nativas: con tool calling y contexto de 4.096 tokens, el modelo puede consultar APIs internas (estado de pedidos, incidencias) y responder en el dispositivo, reduciendo costes de servidor y latencia.
- Procesamiento de documentos con imagenes en el borde: la variante `Qwen3.5-2B-VL_int8.litertlm` (3,15 GB) permite extraer texto de capturas o fotos de recibos y formularios directamente en el telefono.
- Autocompletado y refactorizacion de codigo en IDE de escritorio: con LiteRT-LM en la GPU de un PC (probado en GeForce RTX 5080 Laptop) o en la GPU de un Mac (M4 Max, M5 Max), el modelo aplica cambios sobre el codigo incluido en el prompt.
- Generacion asistida en Mac con baja latencia: el archivo Mac (`Qwen3.5-2B_int8_fp16_mac_gpu_v0200.litertlm`, 1,93 GB) escribe respuestas 1,18 veces mas rapido que el archivo composite en un Apple M5 Max con contexto de 4.096 tokens.
- Extraccion estructurada de datos en Android: con la decodificacion especulativa activada, las tareas de respuesta con formato fijo (tool calls, extraccion de hechos) son entre 1,2 y 1,8 veces mas rapidas en un Galaxy S26.
- Clasificacion y resumen de texto en CPU: el archivo `Qwen3.5-2B_int8.litertlm` (2,12 GB) sirve para entornos sin GPU, como servidores de bajo consumo o Raspberry Pi de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si incluye mediciones de rendimiento de inferencia:

| Escenario | Archivo | Dispositivo | Velocidad |
|---|---|---|---|
| Mac GPU, LiteRT-LM 0.21.0, contexto 4.096 | `int8_fp16_mac_gpu_v0200` | Apple M5 Max | 1,18x frente al archivo composite |
| iPhone GPU, decodificacion especulativa, ajustes de Qwen | `int8_gpu_lookahead_v0210` | iPhone 18 Pro | 67 tok/s frente a 49 tok/s (1,37x) |
| iPhone GPU, decodificacion greedy | `int8_gpu_lookahead_v0210` | iPhone 18 Pro | 1,86x frente al archivo composite |
| iPhone GPU, sin look-ahead | `int8_gpu_lookahead_v0210` | iPhone 18 Pro | ~40 tok/s frente a 49 tok/s (mas lento) |
| Android GPU, decodificacion especulativa | `int8_gpu_lookahead_v0210` | Galaxy S26 (Snapdragon SM8850) | 1,2x a 1,8x en tareas de formato fijo |

## Requisitos de hardware

- VRAM/RAM estimada: entre 1,93 GB (Mac GPU) y 3,15 GB (variante VL) de memoria para los pesos; el archivo composite ocupa 2,04 GB y el de CPU 2,12 GB.
- GPU recomendadas: GPU de Apple M4 Max y M5 Max (Mac), GeForce RTX 5080 Laptop (PC), Snapdragon SM8850 (Galaxy S26), Pixel 8a, Pixel 11 Pro e iPhone 18 Pro.
- Compatibilidad con GPU de consumo: si, el modelo cabe en la GPU de portatiles y telefonos de gama alta; no se reportan pruebas en RTX 4090, A100 o H100.
- Opciones de despliegue: LiteRT-LM 0.15 a 0.21 segun el archivo elegido; la decodificacion especulativa se activa con `--speculative-decoding on` o con un ajuste en la aplicacion.
- Latencia y throughput: 49 a 67 tokens por segundo en iPhone 18 Pro; 1,18x mas rapido en Apple M5 Max frente al archivo composite; no se publican cifras absolutas para Mac ni Android.
- Caveat de version: el archivo composite produce texto corrupto en LiteRT-LM 0.19.2 y no es fiable en Pixel 10 Pro segun las pruebas del autor.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. Como referencia estructural, el modelo base es `Qwen/Qwen3.5-2B`, pero no se han publicado en esta ficha los parametros, contexto ni licencia de alternativas como Gemma 3 2B o Llama 3.2 1B/3B, por lo que la comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| litert-community/Qwen3.5-2B | 2B | 4.096 (usado en pruebas) | Apache 2.0 | LiteRT-LM (.litertlm) |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de 2B (Gemma, Llama) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al ser un modelo entrenado por Qwen, cabe esperar los sesgos habituales de corpus web multilingues, pero no hay datos especificos.
- Riesgo de alucinacion: no se reporta una evaluacion cuantitativa; en un modelo de 2B el riesgo es alto en tareas de conocimiento factual y matematicas complejas.
- Limitaciones de contexto: las pruebas se realizan con 4.096 tokens; el maximo soportado no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveats de produccion: el archivo composite genera texto corrupto en LiteRT-LM 0.19.2 sin lanzar error; el archivo look-ahead es mas lento que el composite si se usa sin decodificacion especulativa; en Android conviene usar el composite para escritura libre y otros idiomas; tres archivos fueron reemplazados el 2027-01-01 bajo el mismo nombre, por lo que es necesario verificar el sha256 o borrar la cache de `~/.litert-lm/cache/huggingface/litert-community/Qwen3.5-2B/`.
- Compatibilidad de version: cada archivo `.litertlm` esta ligado a una version concreta de LiteRT-LM (`v0200` para 0.20.0 o superior, `v0210` para 0.21.0 o superior).

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Qwen3.5-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Archivo Mac GPU: https://huggingface.co/litert-community/Qwen3.5-2B/blob/main/Qwen3.5-2B_int8_fp16_mac_gpu_v0200.litertlm
- Archivo iPhone look-ahead: https://huggingface.co/litert-community/Qwen3.5-2B/blob/main/Qwen3.5-2B_int8_gpu_lookahead_v0210.litertlm
- Archivo GPU composite: https://huggingface.co/litert-community/Qwen3.5-2B/blob/main/Qwen3.5-2B_int8_fp16_gpu_composite_v0200.litertlm
- Archivo CPU: https://huggingface.co/litert-community/Qwen3.5-2B/blob/main/Qwen3.5-2B_int8.litertlm
- Archivo vision: https://huggingface.co/litert-community/Qwen3.5-2B/blob/main/Qwen3.5-2B-VL_int8.litertlm
- Version anterior de los archivos (commit a0a176e): https://huggingface.co/litert-community/Qwen3.5-2B/tree/a0a176e9559e056d6a0bef35ddba0c6db4e8194d
