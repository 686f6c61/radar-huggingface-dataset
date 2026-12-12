# jonpark0/Qwen2.5-1.5B-Instruct-krafla

## Resumen

Qwen2.5-1.5B-Instruct-krafla es un conjunto de conversiones cuantizadas del modelo Qwen2.5-1.5B-Instruct de Alibaba Qwen, publicadas por jonpark0 para su uso con Krafla, un runtime de inferencia en C11 sin dependencias externas orientado exclusivamente a CPU. El modelo original es un transformer decoder-only de 1.500 millones de parametros con 32.768 posiciones de contexto, entrenado para instrucciones y conversacion. Esta version no introduce cambios arquitectonicos: es una reempaquetadura de los pesos originales en formatos propietarios `.mlb` (matrices de pesos) y `.mlt` (tokenizer).

La relevancia de esta ficha reside en el formato de despliegue, no en el modelo en si. Krafla permite ejecutar el modelo en x86-64 (desde SSE2 hasta AVX-512 VNNI) y en ARM (desde ARMv7 NEON hasta i8mm y SVE) sin necesidad de Python, CUDA ni librerias de terceros, lo que habilita inferencia en entornos embebidos, servidores sin GPU y arquitecturas poco habituales. El repositorio ocupa 7,2 GB e incluye tres variantes de cuantizacion con metricas de perplejidad y velocidad publicadas por el autor.

El modelo base, Qwen2.5-1.5B-Instruct, es una opcion habitual para tareas de generacion de texto con requisitos de hardware modestos. Esta conversion mantiene la licencia Apache 2.0 del original y esta pensada para usuarios que ya trabajan con el ecosistema Krafla o que necesitan un binario autonomo de inferencia en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 posiciones registradas en los ficheros; 4.096 por defecto en `ml_run`/`ml_server` (configurable con `--ctx N`) |
| Tipos de cuantizacion | Q4_0 (4,5 bits/peso), Q4_0 mixta con `v,o,down` en Q8_0, Q8_0 (8,5 bits/peso) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | `.mlb` (pesos) y `.mlt` (tokenizer), formato propietario de Krafla; no safetensors ni GGUF |
| Tamano de los ficheros | 829 MiB (Q4_0), 1049 MiB (Q4_0 mixta), 1565 MiB (Q8_0); tokenizer 3468 KiB |
| Runtime | Krafla 0.8.0 o superior (Linux x86-64, AArch64, ARMv7; Windows x86-64) |
| Backends de CPU | SSE2, AVX2, AVX-512 VNNI, ARMv7 NEON, i8mm, SVE |
| Fecha de conversion | 2026-11-03, commit `0b527a0` de Krafla 0.8.0 |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-1.5B-Instruct: un transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings de tokens atados. No hay innovaciones arquitectonicas propias de esta publicacion; el trabajo del autor consiste en la conversion de los pesos safetensors originales a los formatos de Krafla mediante las herramientas `tools/convert.py` y `tools/convert_tokenizer.py`.

El esquema de cuantizacion es de bloques de 32 pesos con una escala en f16 por bloque, lo que da 4,5 bits por peso en Q4_0 y 8,5 bits por peso en Q8_0. La variante mixta mantiene en Q8_0 las matrices `v`, `o` y `down` (proyecciones de valor, salida de atencion y bajada del MLP) mientras el resto permanece en Q4_0, un compromiso habitual para preservar calidad en las capas mas sensibles. No se proporciona informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si hubo RLHF o DPO; esos datos corresponden a la model card de Qwen y no se reproducen aqui.

## Capacidades

- Generacion de texto conversacional y de instrucciones, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a preguntas de conocimiento general (el ejemplo de la model card responde correctamente a la capital de Francia).
- Generacion de codigo y matematicas a nivel de modelo pequeno; no hay evaluacion publicada en esta conversion.
- Soporte de chat multi-turno mediante la plantilla de chat de Qwen, invocada con `--chat qwen`.
- Servicio compatible con la API de OpenAI a traves de `ml_server` en `http://127.0.0.1:8080/v1`.
- Ejecucion en CPU sin dependencias: no requiere Python, CUDA ni bibliotecas externas en tiempo de ejecucion.
- Portabilidad a x86-64 y ARM (incluido ARMv7), con seleccion automatica del build mas capaz que soporte la CPU.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Inferencia en servidores sin GPU: el runtime Krafla en C11 permite desplegar el modelo en maquinas x86-64 o ARM sin CUDA ni drivers propietarios, usando la variante Q4_0 de 829 MiB para minimizar el uso de memoria.
- Despliegue en dispositivos embebidos y SBC: la compilacion para ARMv7 NEON e i8mm/SVE hace viable ejecutar el modelo en placas ARM de 32 y 64 bits, algo imposible con stacks basados en PyTorch.
- Servicio local compatible con OpenAI: `ml_server` expone un endpoint `/v1` que permite integrar el modelo en aplicaciones existentes que ya consumen la API de OpenAI, sin cambiar el codigo cliente.
- Asistente de texto en entornos air-gapped: al ser un binario autonomo sin dependencias, se puede distribuir en redes aisladas donde no se permite instalar frameworks de ML.
- Prototipado y evaluacion de cuantizacion: las tres variantes (Q4_0, Q4_0 mixta, Q8_0) con perplejidad y velocidad medidas permiten comparar el compromiso calidad/rendimiento en un mismo hardware.
- Generacion de texto de bajo coste en pipelines batch: con 36,4 tok/s de decodificacion en Q4_0 sobre 4 hilos de un EPYC, es adecuado para tareas de resumen, clasificacion o extraccion donde la latencia no es critica.
- Educacion y experimentacion: el formato `.mlb` y las herramientas de conversion documentadas permiten estudiar el proceso de cuantizacion y el funcionamiento interno de un transformer sin capas de abstraccion.

## Benchmarks y rendimiento

El autor publica perplejidad en wikitext-2 (4 fragmentos de 512 tokens) y velocidad con `ml_bench -n 128` (128 tokens de prompt y 128 decodificados), medidos en un GitHub runner con AMD EPYC 9V74 de 80 nucleos a 4 hilos y build AVX2.

| Fichero | Pesos | Tamano | Perplejidad | Prefill (tok/s) | Decode (tok/s) |
|---|---|---|---|---|---|
| Q4_0 | 4 bits en todas las matrices | 829 MiB | 14,66 | 146 | 36,4 |
| Q4_0 mixta | Q4_0 con `v,o,down` en Q8_0 | 1049 MiB | 13,64 | 118 | 28,9 |
| Q8_0 | 8 bits en todas las matrices | 1565 MiB | 12,71 | 78 | 20,4 |

La perplejidad solo es comparable entre ficheros del mismo modelo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es exclusivamente en CPU. El consumo de RAM se aproxima al tamano del fichero mas la cache KV, que crece con `--ctx N`.
- Memoria RAM estimada: en torno a 1 GB para Q4_0, 1,3 GB para Q4_0 mixta y 1,8 GB para Q8_0, sin contar la cache KV.
- CPU x86-64: cualquier procesador con SSE2; se recomienda AVX2 o AVX-512 VNNI para el mejor rendimiento.
- CPU ARM: ARMv7 con NEON, AArch64, y builds especificos para i8mm y SVE.
- GPU: no se usa GPU en ningun caso; no hay soporte CUDA ni ROCm en Krafla segun la informacion disponible.
- Opciones de despliegue: binarios `ml_run` (CLI) y `ml_server` (API compatible con OpenAI) de las releases de Krafla 0.8.0 o superior. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.mlb` es propietario.
- Throughput de referencia: 146 tok/s de prefill y 36,4 tok/s de decodificacion en Q4_0 sobre 4 hilos de un EPYC 9V74; en hardware de sobremesa o SBC las cifras seran previsiblemente menores, aunque no se publican mediciones para esos casos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct-krafla (esta ficha) | 1,5 B | 32.768 (4.096 por defecto en runtime) | `.mlb` / Krafla (CPU) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct (original) | 1,5 B | 32.768 | safetensors / transformers, vLLM, etc. | Apache 2.0 | Hugging Face, ampliamente usado |
| Conversiones GGUF de Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 | GGUF / llama.cpp, Ollama | Apache 2.0 | Multiples repositorios comunitarios |

La comparativa directa de rendimiento con llama.cpp no esta disponible en la informacion proporcionada; la model card remite a `docs/benchmarks.md` del repositorio de Krafla para esa comparacion, pero no se incluyen cifras en la ficha.

## Limitaciones y advertencias

- Modelo de 1,5 B de parametros: capacidad de razonamiento, conocimiento factual y calidad de codigo limitadas en comparacion con modelos de mayor tamano; propenso a errores en tareas complejas.
- Riesgo de alucinacion inherente al modelo base; no hay evaluacion especifica de fidelidad en esta conversion.
- La cuantizacion Q4_0 degrada la calidad respecto al original (perplejidad 14,66 frente a 12,71 en Q8_0); para tareas sensibles se recomienda Q8_0 o la variante mixta.
- El contexto por defecto del runtime es de 4.096 posiciones, no las 32.768 del modelo; hay que pasar `--ctx N` explicitamente y asumir el coste de memoria de la cache KV.
- Los idiomas soportados no se documentan en esta ficha; la cobertura linguistica depende del modelo base y no se ha verificado aqui.
- El formato `.mlb` es propietario de Krafla: no es compatible con llama.cpp, vLLM, transformers ni otras herramientas estandar, lo que limita la portabilidad y el ecosistema de herramientas.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar los terminos de Qwen2.5-1.5B-Instruct.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente de las metricas publicadas.
- No se documentan capacidades de tool calling, agentes ni vision; no deben asumirse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jonpark0/Qwen2.5-1.5B-Instruct-krafla
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de Krafla: https://github.com/JonPark0/krafla
- Releases de Krafla: https://github.com/JonPark0/krafla/releases
- Commit de conversion: https://github.com/JonPark0/krafla/commit/0b527a04aebd4234ed3c2197bfbb0248a1628ac7
- Guia de usuario de Krafla: https://github.com/JonPark0/krafla/blob/main/docs/user-guide.md#q8-q4-or-mixed
- Comparativa con llama.cpp: https://github.com/JonPark0/krafla/blob/main/docs/benchmarks.md
