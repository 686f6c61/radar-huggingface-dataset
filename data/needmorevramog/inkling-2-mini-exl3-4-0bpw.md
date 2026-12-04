# needmorevramog/Inkling-2-Mini-exl3-4.0bpw

## Resumen

Inkling-2-Mini-exl3-4.0bpw es una cuantizacion EXL3 de 4.0 bits por peso (bpw) del modelo multimodal Inkling-2-Mini, desarrollado por Thinking Machines y publicado bajo licencia Apache 2.0. La cuantizacion la firma el usuario needmorevramog y esta pensada para su uso con exllamav3, la libreria de inferencia de turboderp. El modelo base es un transformer con mezcla de expertos (MoE) orientado a conversacion e imagen-texto, con 7.285.686.544 parametros totales segun los safetensors del repositorio.

El interes de esta ficha no esta tanto en el modelo base como en el trabajo de cuantizacion: se trata de una compresion agresiva que reduce el checkpoint a 14,6 GB en disco manteniendo el embedding en FP16 y aplicando 8 bpw a la cabeza de salida, 6 bpw al torre de vision y 4 bpw a las capas del decodificador. El autor documenta con detalle la perdida de fidelidad frente al checkpoint NVFP4 de referencia mediante divergencia KL y perplejidad sobre WikiText-2 y trazas de chat.

La relevancia practica es que permite ejecutar un modelo MoE multimodal con cabeza de decodificacion especulativa (DSpark) en una GPU de consumo como la RTX 3090, con velocidades de generacion en torno a 102-105 tokens/s y aceleraciones de hasta 1,86x en cargas agenticas de codigo gracias a la decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal, segun tags `moe` y pipeline `image-text-to-text`; detalles internos del modelo base no disponibles |
| Parametros totales | 7.285.686.544 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (las pruebas de rendimiento usan ventanas de hasta 8.192 tokens) |
| Tipos de cuantizacion | EXL3: decodificador 4.0 bpw, cabeza de salida 8 bpw, embedding FP16 sin cuantizar, torre de vision 6 bpw, cabeza borrador DSpark (MTP) 4 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato EXL3 (exllamav3 1.6.9 o superior) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer con mezcla de expertos y capacidad multimodal (entrada de imagen y texto), segun los tags del repositorio y el pipeline `image-text-to-text`. La informacion disponible no detalla el numero de expertos, la proporcion de parametros activos, el volumen de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica si incorpora innovaciones como atencion lineal o decodificacion especulativa nativa; lo que si se sabe es que el release incluye una cabeza borrador DSpark para decodificacion especulativa multi-token (MTP).

El trabajo de cuantizacion parte del checkpoint oficial NVFP4 y aplica EXL3 con datos de calibracion tomados de la traza de autocalibracion de turboderp (`cal_trace.safetensors`), compuesta por 250 filas y 433.932 tokens de conversaciones con las propias respuestas de razonamiento del modelo. La fidelidad resultante frente a NVFP4 es alta: el 95,80% de los tokens generados coinciden en top-1 sobre WikiText-2 y el 95,91% sobre una traza de chat no vista durante la calibracion, con un incremento de perplejidad de solo +0,49% en ambos casos.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag `conversational` y las trazas de chat usadas en la evaluacion.
- Procesamiento de imagen y texto (image-text-to-text): el repositorio incluye torre de vision cuantizada a 6 bpw.
- Razonamiento explicito: las trazas de calibracion y evaluacion incluyen respuestas de razonamiento del propio modelo, y las pruebas de velocidad distinguen modos con y sin razonamiento.
- Generacion de codigo: las pruebas de decodificacion especulativa incluyen cargas de codigo y agenticas de codigo.
- Traduccion: se evalua el rendimiento en tareas de traduccion con y sin razonamiento.
- Decodificacion especulativa con cabeza DSpark (MTP), que acelera la generacion en cargas agenticas y de traduccion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no confirmadas de forma explicita, aunque las pruebas incluyen cargas etiquetadas como agenticas.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local en GPU de consumo: con 14,6 GB en disco y cuantizacion 4.0 bpw, el modelo cabe en una RTX 3090 y ofrece 102-105 tokens/s de generacion, adecuado para chat multi-turno con contexto de varios miles de tokens.
- Agentes de codigo en local: la cabeza DSpark acelera las cargas agenticas de codigo hasta 1,86x (de 88,6 a 165,1 tokens/s), lo que reduce la latencia en bucles de edicion y ejecucion de comandos.
- Automatizacion de tareas con shell y HTTP: en la carga agentica de tipo `curl` la decodificacion especulativa ofrece 1,56x de aceleracion, util para agentes que encadenan llamadas a herramientas.
- Traduccion automatica con y sin razonamiento: el modelo mantiene velocidades de 112,8-112,9 tokens/s con DSpark en tareas de traduccion, con una aceleracion de 1,21-1,22x frente a la generacion sin borrador.
- Procesamiento de documentos con imagenes: la torre de vision a 6 bpw permite tareas image-text-to-text como descripcion de capturas o extraccion de informacion de figuras en un entorno local.
- Despliegue en tabbyAPI: el modelo se integra en tabbyAPI configurando `draft_mode: mtp`, lo que facilita servirlo como API compatible con OpenAI para prototipos y herramientas internas.
- Evaluacion de cuantizaciones: sirve como referencia practica para medir el impacto de EXL3 4.0 bpw frente a NVFP4 mediante divergencia KL y perplejidad en cargas reales de chat.

## Benchmarks y rendimiento

Fidelidad frente al checkpoint NVFP4 de referencia (RTX 3090, ventanas de 2.048 tokens, se puntua la segunda mitad):

| Metrica | WikiText-2 test | Chat calibracion (in-sample) | Chat held-out |
|---|---|---|---|
| Tokens puntuados | 155.496 | 65.472 | 38.874 |
| Mismo top-1 que NVFP4 | 95,80% ± 0,05 | 96,08% ± 0,08 | 95,91% ± 0,10 |
| Top token de NVFP4 en el top-5 EXL3 | 99,976% | no disponible | no disponible |
| KLD media | 0,00988 | 0,01368 | 0,01653 |
| KLD mediana | 0,00477 | 0,00256 | 0,00257 |
| Perplejidad NVFP4 | 5,9363 | 2,3180 | 2,5612 |
| Perplejidad EXL3 | 5,9651 (+0,49%) | 2,3205 (+0,11%) | 2,5737 (+0,49%) |
| Cambio medio en probabilidad del token correcto | -0,13% | -0,12% | -0,12% |
| Cambio RMS en probabilidad del token correcto | 2,59% | 3,52% | 3,57% |

Rendimiento en RTX 3090 (build hermano con mismo formato y anchos de bit):

| Procesamiento de prompt (tokens/s) | EXL3 4.0 bpw | NVFP4 GGUF |
|---|---|---|
| 256 tokens | 1.187 | 1.611 |
| 512 tokens | 2.078 | 2.087 |
| 1.024 tokens | 2.658 | 1.998 |
| 2.048 tokens | 3.152 | 1.931 |
| 4.096 tokens | 3.608 | 1.855 |
| 8.192 tokens | 3.587 | 1.784 |

| Generacion (tokens/s, 100 tokens) | EXL3 4.0 bpw | NVFP4 GGUF |
|---|---|---|
| Profundidad 0 | 105,3 | 83,6 |
| Profundidad 1.024 | 104,9 | 83,6 |
| Profundidad 2.048 | 104,5 | 82,4 |
| Profundidad 4.096 | 103,2 | 81,6 |
| Profundidad 7.936 | 102,0 | 80,2 |

Decodificacion especulativa DSpark (greedy, hasta 1.024 tokens nuevos):

| Carga | Sin borrador | Con DSpark | Aceleracion |
|---|---|---|---|
| Agentica, codigo | 88,6 t/s | 165,1 t/s | 1,86x |
| Agentica, curl | 81,1 t/s | 126,6 t/s | 1,56x |
| Traduccion | 92,1 t/s | 112,8 t/s | 1,22x |
| Traduccion (razonamiento) | 93,0 t/s | 112,9 t/s | 1,21x |
| Creativa (razonamiento) | 97,1 t/s | 109,4 t/s | 1,13x |
| Codigo | 98,2 t/s | 98,7 t/s | 1,00x |
| Creativa | 95,6 t/s | 90,6 t/s | 0,95x |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 14,6 GB en disco; en inferencia EXL3 se necesita espacio adicional para cache KV. Con contexto de 16.384 tokens y longitud maxima de 8.192, la configuracion de referencia (`--max_length 8192 --cache_size 16384`) esta pensada para una GPU de 24 GB.
- GPU recomendadas: RTX 3090 (24 GB) es la GPU de referencia de todas las mediciones; cabria tambien en RTX 4090 (24 GB) y en GPUs profesionales como A100 o H100 con mayor margen de contexto.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB. En tarjetas de 16 GB el margen para cache KV seria muy ajustado con contextos largos.
- Opciones de despliegue: exllamav3 1.6.9 o superior (ejemplo `examples/chat.py` con `--mtp --dynamic_draft`) y tabbyAPI con `draft_mode: mtp`. No es compatible con llama.cpp ni Ollama, que usan el formato GGUF/NVFP4 de referencia.
- Latencia y throughput: 102-105 tokens/s de generacion en RTX 3090 segun profundidad; procesamiento de prompt de 1.187 a 3.608 tokens/s creciendo con la longitud; aceleracion de hasta 1,86x con DSpark en cargas agenticas de codigo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-exl3-4.0bpw (esta ficha) | 7.285.686.544 | no disponible | EXL3 4.0 bpw, 14,6 GB | Apache 2.0 | Hugging Face, exllamav3 |
| Inkling-2-Mini NVFP4 GGUF (ggml-org) | mismo modelo base | no disponible | NVFP4 GGUF | Apache 2.0 | Hugging Face, llama.cpp |
| Inkling-2-Mini-exl3 (turboderp) | mismo modelo base | no disponible | EXL3, calibracion propia | Apache 2.0 | Hugging Face, exllamav3 |
| Inkling-2-Mini (base, Thinking Machines) | mismo modelo base | no disponible | pesos originales | Apache 2.0 | Hugging Face |

Las tres alternativas comparten el mismo modelo base; la diferencia esta en el formato y la calibracion. Frente a NVFP4, esta cuantizacion EXL3 genera mas rapido (105,3 frente a 83,6 tokens/s a profundidad 0) y procesa prompts largos mejor a partir de 1.024 tokens, con una perdida de fidelidad medida de +0,49% de perplejidad en WikiText-2.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: +0,49% de perplejidad en WikiText-2 y en la traza held-out, con colas de divergencia KL notables (percentil 99,9 de 0,969 en calibracion y 1,647 en held-out, maximo de 13,91).
- La decodificacion especulativa DSpark no siempre acelera: en carga creativa sin razonamiento rinde un 0,95x (penalizacion del 5%), por lo que conviene activarla segun el tipo de tarea.
- Requiere exllamav3 1.6.9 o superior; no es compatible con llama.cpp, Ollama ni otras herramientas basadas en GGUF.
- El autor advierte que las velocidades absolutas de la tabla DSpark se tomaron con la CPU ocupada en otras tareas; solo las ratios de aceleracion son comparables de forma directa.
- Los datos de calibracion son conversaciones con las propias respuestas del modelo, lo que puede favorecer el rendimiento in-sample frente al held-out (perplejidad 2,3205 frente a 2,5737).
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia y condiciones del modelo base original de Thinking Machines.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-03; es una publicacion muy reciente y sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/needmorevramog/Inkling-2-Mini-exl3-4.0bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizacion EXL3 de turboderp: https://huggingface.co/turboderp/Inkling-2-Mini-exl3
- GGUF NVFP4 de referencia: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Repositorio exllamav3: https://github.com/turboderp-org/exllamav3
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
