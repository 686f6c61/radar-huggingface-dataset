# minseo25/2dsd-ouro-1.4b-thinking-shared-kv-dflash2-drafter

## Resumen

El modelo `2dsd-ouro-1.4b-thinking-shared-kv-dflash2-drafter` es un drafter especulativo de tipo DFlash-2 desarrollado por el usuario minseo25, asociado al proyecto de investigacion 2DSD (Two-Dimensional Speculative Decoding for Looped Language Models). Su funcion es acelerar la decodificacion de un modelo objetivo concreto, `2dsd-ouro-1.4b-thinking-shared-kv`, que es una variante de Ouro-1.4B-Thinking con comparticion de KV en el ultimo bucle (ventana W = 64). El drafter propone bloques de tokens candidatos que el modelo objetivo verifica, multiplicando el rendimiento de generacion sin alterar la distribucion de salida.

El modelo base Ouro-1.4B-Thinking pertenece a la familia Ouro de ByteDance, un modelo de lenguaje con bucles (looped language model) entrenado con capacidad de razonamiento en modo thinking. El drafter ocupa unos 414,8 millones de parametros (0,8 GB en el repositorio) y se apoya en el embedding y la LM head congelados del modelo objetivo. Su relevancia actual radica en que el paper reporta aceleraciones medias de 6,37x en decodificacion sobre siete tareas de razonamiento y codigo en una H100 NVL, manteniendo la salida greedy y la distribucion de muestreo del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2 (backbone Transformer de 5 capas, convoluciones causales dentro de bloque, selector de candidatos con rango 256 y top 16) |
| Parametros totales | 414.819.584 (según metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (depende del objetivo; comparticion de KV en ultimo bucle con W = 64) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter sigue la arquitectura DFlash-2 propuesta en el paper 2DSD. Su backbone consta de 5 capas Transformer con el ancho oculto del objetivo (2048), convoluciones causales dentro del bloque a proponer y un selector de candidatos con proyeccion de rango 256 que elige un top 16 de tokens candidatos, con tamano de bloque k = 16. Un unico drafter sirve para todos los niveles de bucle r = 1, ..., R, con R = 4.

La entrada de contexto de bucle se construye con cinco capas del objetivo por bucle (indices 0-based 1, 6, 11, 16 y 21 de 24): al redactar en el bucle r, el contexto combina caracteristicas del bucle R de los tokens ya confirmados con caracteristicas del bucle r de los tokens en curso. El modelo reutiliza el embedding congelado y la LM head del objetivo, mientras que el embedding de mascara es aprendido. El entrenamiento se realizo sobre rollouts de 13.000 prompts durante 20 epocas con tamano de bloque 16, muestreando profundidades r en {1, 2, 3, 4} con probabilidades (0,5; 0,125; 0,125; 0,25).

## Capacidades

- Generacion especulativa de tokens para acelerar el modelo objetivo `2dsd-ouro-1.4b-thinking-shared-kv`.
- Propuesta de bloques de hasta 16 tokens candidatos con verificacion por el bucle final del objetivo.
- Conservacion de la salida greedy del objetivo y de su distribucion de muestreo.
- Compatibilidad con decodificacion greedy (por defecto) y con muestreo por temperatura y top-p (por ejemplo, `--temperature 0.6 --top-p 0.95`).
- Razonamiento y generacion habitual del objetivo en tareas de matematicas, codigo y conocimiento.
- Soporte de multiples profundidades de bucle (r = 1 a 4) con un unico drafter.
- No soporta por si mismo tool calling, agentes ni vision; esas capacidades dependerian del modelo objetivo.

## Casos de uso

- Aceleracion de inferencia en produccion sobre el modelo objetivo: el drafter se usa junto con `2dsd-ouro-1.4b-thinking-shared-kv` para multiplicar el throughput en tareas de razonamiento matematico y de codigo, manteniendo la salida greedy original.
- Servidores de baja latencia en GPU con queries de usuario final: la elevada tasa de tokens por segundo permite reducir el tiempo hasta el primer bloque verificado en aplicaciones interactivas de chat con cadenas de razonamiento.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: como referencia reproducible en experimentos sobre modelos con bucles (looped LMs) y comparticion de KV.
- Investigacion sobre decodificacion especulativa en LLMs con bucles: permite estudiar como distintas profundidades de bucle afectan a la tasa de aceptacion del drafter y al rendimiento efectivo.
- Procesado por lotes de benchmarks academicos (GSM8K, MATH-500, HumanEval+, MBPP+, AIME, GPQA-Diamond, OlympiadBench) con concurrencia 1 y decodificacion greedy.
- Prototipos de generacion de codigo asistida en entornos con presupuesto computacional moderado, aprovechando que el objetivo tiene 1,4B de parametros y el drafter tan solo 414,8M.

## Benchmarks y rendimiento

Throughput de decodificacion (tokens de salida por segundo), concurrencia 1, decodificacion greedy, R = 4, H100 NVL; respuestas repetitivas filtradas.

| Tarea | Autoregresivo | 2DSD | Aceleracion |
|---|---:|---:|---:|
| GSM8K | 127,0 | 588,4 | 4,63x |
| MATH-500 | 120,0 | 728,2 | 6,07x |
| HumanEval+ | 125,1 | 818,5 | 6,54x |
| MBPP+ | 121,7 | 1090,0 | 8,96x |
| AIME24/25 | 99,2 | 754,4 | 7,60x |
| GPQA-Diamond | 110,3 | 571,5 | 5,18x |
| OlympiadBench | 108,0 | 704,0 | 6,52x |
| Media (geometrica) | 115,5 | 735,1 | 6,37x |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para el drafter en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,8 GB; con el objetivo cargado ademas, se requeriria el espacio de ambos modelos. No se proporcionan cifras exactas de VRAM total.
- GPU recomendadas: el paper reporta mediciones en H100 NVL. No hay datos sobre rendimiento en otras GPU.
- Uso en GPU de consumo: el tamano del drafter (0,8 GB) sugiere que puede caber junto con el objetivo de 1,4B en GPU de consumo con suficiente VRAM, aunque no hay benchmarks publicados que lo confirmen.
- Despliegue: el repositorio de codigo `SqueezeAILab/2DSD` proporciona un script de generacion (`python scripts/generate.py --model ouro-1.4b-thinking --prompt ...`). No se mencionan soportes para vLLM, llama.cpp, Ollama o TGI para el drafter; si se cita vLLM para el modelo autoregresivo de referencia.
- Latencia y throughput: ver tabla de benchmarks (115,5 tok/s autoregresivo frente a 735,1 tok/s con 2DSD en H100 NVL, media geometrica).

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| 2dsd-ouro-1.4b-thinking-shared-kv-dflash2-drafter (este) | 414,8M | Drafter especulativo DFlash-2 | Apache 2.0 | Hugging Face (minseo25) | Entrenado para el objetivo Ouro-1.4B-Thinking shared-KV |
| Ouro-1.4B-Thinking (ByteDance) | 1,4B (aproximado por nombre) | Looped LM con thinking | Apache 2.0 | Hugging Face (ByteDance/Ouro-1.4B-Thinking) | Modelo base del drafter |
| 2dsd-ouro-1.4b-thinking-shared-kv (target) | 1,4B (aproximado por nombre) | Objetivo con comparticion de KV | Apache 2.0 | Hugging Face (minseo25) | Objetivo que consume este drafter |

No se dispone de informacion sobre otros drafters o modelos comparables de la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- El drafter solo es util con el modelo objetivo especifico `minseo25/2dsd-ouro-1.4b-thinking-shared-kv`; no es un modelo independiente.
- Sesgos y alucinaciones: no se han documentado sesgos especificos, pero hereda el comportamiento del modelo objetivo Ouro-1.4B-Thinking, incluida la posibilidad de salidas incorrectas o alucinadas.
- Limitaciones de idioma y contexto: los idiomas no estan indicados en la informacion disponible; la ventana de contexto no se especifica (depende del objetivo).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo esta derivado de Ouro-1.4B-Thinking (ByteDance) y distribuye una copia de su LM head; deben respetarse las condiciones de atribucion.
- Caveat para produccion: las mediciones de rendimiento son en H100 NVL con concurrencia 1 y decodificacion greedy; el rendimiento puede variar en otros entornos. La decodificacion por defecto es greedy; para muestreo hay que configurar temperatura y top-p.
- La calidad de aceptacion del drafter depende de la profundidad de bucle y del tipo de tarea (las aceleraciones varian de 4,63x a 8,96x).

## Enlaces

- Hugging Face: https://huggingface.co/minseo25/2dsd-ouro-1.4b-thinking-shared-kv-dflash2-drafter
- Repositorio de codigo (2DSD): https://github.com/SqueezeAILab/2DSD
- Paper PDF: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- arXiv: arxiv:2612.35772 (referenciado en metadatos y en la citacion: http://arxiv.org/abs/2612.35772)
- Modelo objetivo: https://huggingface.co/minseo25/2dsd-ouro-1.4b-thinking-shared-kv
- Modelo base original: https://huggingface.co/ByteDance/Ouro-1.4B-Thinking
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
