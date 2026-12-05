# josefbednar/Qwen4-35B-A3B-OpenUncensored-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-OpenUncensored-NVFP4-Basalt es un empaquetado en formato `.basalt` (version 2) del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token. Lo publica el usuario josefbednar sobre la base del fine-tuning sin censura de OpenUncensored, que a su vez aplica una edicion de ablacion direccional sobre el checkpoint original de Qwen. El modelo base Qwen4-35B-A3B es de Alibaba (familia Qwen), aunque los datos disponibles no detallan su arquitectura interna mas alla de lo implicito en el nombre.

El pack esta pensado especificamente para GPUs NVIDIA Blackwell (sm_120), con expertos enrutados cuantizados a NVFP4 y proyecciones densas en Q6_K. Incluye ademas dos mecanismos de decodificacion especulativa: los tensores MTP del propio checkpoint y un drafter de bloques DFlash 2 de RadixArk, lo que permite alcanzar hasta 937 tokens por segundo en una RTX 5090 con contexto de 100.000 tokens.

Su relevancia practica es doble: por un lado demuestra el rendimiento de NVFP4 sobre hardware consumer de gama alta con un MoE de 35B; por otro, ofrece una variante con la censura reducida (2 rechazos de 100 frentes a 97 de 100 del modelo original, segun la model card del autor del fine-tuning). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; soporta vision (proyector incluido) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de despliegue) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q6_K (proyecciones densas), Q8_0 (tabla N-gram), BF16 (drafter DFlash 2), int8 (KV cache) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propietario de Basalt, version 2); no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE con 35B parametros totales y 3B activos, lo que implica un enrutamiento disperso que activa una fraccion pequena de expertos por token. El pack incluye un proyector de vision, tokenizer y plantilla de chat heredados del checkpoint, lo que confirma capacidades multimodales de entrada de imagen. El checkpoint fuente es Qwen4-35B-A3B de Qwen, pasado por el fine-tuning de OpenUncensored, que aplica una edicion de ablacion direccional sobre los pesos (el fichero `edit.safetensors` con la base de la ablacion ya esta aplicado y no se descarga). Sobre esa base, RadixArk produce el drafter DFlash 2, un modelo de decodificacion especulativa por bloques.

La conversion a `.basalt` la realiza el conversor de Basalt (commit `c4f6454b`) siguiendo la regla de Model Optimizer: los expertos enrutados se redondean de BF16 a NVFP4 (4 bits de coma flotante con escala por bloque), las proyecciones densas se mantienen en Q6_K, la tabla N-gram en Q8_0 y el drafter DFlash 2 en BF16. El resultado pesa 46.176.601.658 bytes (unos 46,2 GB) con SHA-256 `785752be23a564568a2d48dcdf835bbd3259cabf33202e03df99fd1af6efb1a7`. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento de proposito general, con modo de pensamiento (etiquetas think) segun la model card del fine-tuning.
- Generacion de codigo, incluyendo escritura sostenida en contextos de 100.000 tokens (escenario medido en la model card).
- Entrada de vision mediante el proyector incluido en el pack.
- Decodificacion especulativa integrada: drafter DFlash 2 y tensores MTP del propio checkpoint, activables o desactivables en configuracion.
- Conversaciones multi-turno con reutilizacion de prefijo (99,6% de tokens de prompt desde cache al continuar una conversacion).
- Reduccion de rechazos: 2 de 100 rechazos con pensamiento desactivado en el modelo fuente, frente a 97 de 100 del modelo original segun OpenUncensored; el pack reporta 0 de 10 en su propia comprobacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Generacion de codigo en produccion con contexto largo: el modelo escribe codigo a 937 tok/s con 100.000 tokens de contexto en una RTX 5090, lo que permite mantener repositorios o ficheros grandes en ventana sin truncar.
- Asistente de desarrollo en local sobre GPU consumer de gama alta: con 8 conversaciones de 100k tokens cabiendo en la tarjeta a plena velocidad, sirve para varios desarrolladores compartiendo una sola RTX 5090.
- Procesamiento de documentos largos con vision: el proyector de vision y la ventana de 131k permiten analizar informes, capturas o diagramas junto con texto extenso en una sola pasada.
- Atencion al cliente automatizada multi-turno: la reutilizacion de prefijo al 99,6% abarata el coste de continuar conversaciones largas, adecuado para sesiones de soporte con historial extenso.
- Investigacion sobre alineacion y censura: la variante sin censura permite estudiar el comportamiento del modelo ante prompts que el original rechaza, con la advertencia de que la cuantizacion a 4 bits puede debilitar la ablacion.
- Despliegue en estaciones de trabajo con GPU Blackwell: el formato `.basalt` y el servidor Basalt permiten servir el modelo con `basalt serve` y configuracion JSON, sin necesidad de vLLM ni llama.cpp.
- Evaluacion de decodificacion especulativa: el pack permite comparar con y sin drafter (`"spec": 0`) para medir el impacto en throughput segun la concurrencia, util para optimizar despliegues.

## Benchmarks y rendimiento

Rendimiento medido en RTX 5090, KV int8, contexto maximo 131.072, segun la model card (cifras medidas con otro pack NVFP4 del mismo modelo y layout):

| Escenario | Con drafter DFlash 2 (por defecto) | Sin drafter (`"spec": 0`) |
|---|---:|---:|
| 1 peticion a 100k de contexto, escribiendo codigo | 937 tok/s | 311 tok/s |
| 4 peticiones a 100k cada una, total | 569 tok/s | 396 tok/s |
| 8 peticiones a 100k cada una, total | 383 tok/s | 647 tok/s |

- Hasta unas 4 peticiones concurrentes el drafter es mas rapido; a partir de 6, desactivarlo da mas salida total y libera 2,5 GB de VRAM.
- Caben 8 conversaciones de 100k tokens o 10 de 80k en la tarjeta a plena velocidad. Mas alla, el contexto empuja expertos a RAM del host: 10 x 100k da 381 tok/s y 14 x 100k da 256 tok/s.
- Lectura de prompt: unos 17.000 tok/s.
- En una RTX 5060 Ti de 16 GB el pack carga con 11,3 GiB en la tarjeta y 8,1 GiB de expertos en RAM.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU Blackwell obligatoria (sm_120): RTX 5090, RTX 5060 Ti y equivalentes de la generacion. No funciona en Ampere, Ada ni anteriores.
- CUDA 13 y Basalt compilado desde `main` (el soporte de Qwen4 es posterior a la release 0.6.2).
- VRAM estimada: el pack completo ocupa 46,2 GB en disco; en RTX 5090 cabe entero con KV int8 y contexto de 131k. En RTX 5060 Ti de 16 GB, 11,3 GiB en VRAM y 8,1 GiB de expertos en RAM del host.
- Despliegue: exclusivamente mediante `basalt serve` con configuracion JSON; no hay soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Throughput: hasta 937 tok/s en una peticion de codigo con 100k de contexto en RTX 5090; 17.000 tok/s de lectura de prompt.
- El drafter DFlash 2 consume 2,5 GB adicionales de VRAM y puede desactivarse con `"spec": 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia |
|---|---|---|---|---|
| Qwen4-35B-A3B-OpenUncensored-NVFP4-Basalt | 35B totales, 3B activos | 131.072 | `.basalt`, solo Blackwell | Apache 2.0 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales, 3B activos | no disponible | safetensors (presumible), cualquier GPU | Apache 2.0 (heredada) |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | no disponible | safetensors, cualquier GPU | Apache 2.0 |

El pack se diferencia de sus dos ancestros por el formato comprimido (NVFP4 en expertos) y la decodificacion especulativa integrada, a costa de atarse a hardware Blackwell y a la herramienta Basalt. No se dispone de datos de benchmarks que permitan comparar calidad con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion NVFP4 de los expertos enrutados puede debilitar la ablacion sin censura de OpenUncensored: la comprobacion de 0 rechazos sobre 10 prompts no es un benchmark completo de rechazos.
- El modelo esta disenado para reducir negativas ante prompts que los modelos estandar rechazan; el contenido generado puede ser inapropiado o danino y requiere filtros y supervision en produccion.
- Riesgo de alucinacion propio de los modelos de lenguaje, agravado por la cuantizacion a 4 bits de los expertos.
- Dependencia de hardware muy restrictiva: solo GPUs NVIDIA Blackwell (sm_120) con CUDA 13 y Basalt desde `main`.
- El formato `.basalt` version 2 es propietario y no es portable a otras herramientas de inferencia.
- Idiomas soportados no documentados; no hay garantia de calidad multilingue.
- El drafter DFlash 2 es de RadixArk y su licencia debe verificarse por separado, aunque la model card indica Apache 2.0 heredada de Qwen.
- El fichero `edit.safetensors` no se incluye, por lo que no es posible reaplicar ni auditar la ablacion desde este repo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/josefbednar/Qwen4-35B-A3B-OpenUncensored-NVFP4-Basalt
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio de Basalt: https://github.com/jesdga95/basalt
