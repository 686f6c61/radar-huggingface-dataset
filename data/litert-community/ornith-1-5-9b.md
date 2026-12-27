# litert-community/Ornith-1.5-9B

## Resumen

Ornith-1.5-9B es un modelo de lenguaje de tipo denso de 9.653 millones de parametros en su release completa (8.954 millones en el decoder de texto que incluyen estos ficheros), desarrollado por ornith-ai como post-entrenamiento de Qwen/Qwen3.5-9B. El modelo se presenta como el miembro mas ligero de la familia Ornith-1.5, disenado para despliegue eficiente en una sola GPU, y forma parte de un enfoque de auto-mejora end-to-end en el que el propio modelo genera tareas de entrenamiento, descubre estrategias de resolucion y mejora su politica mediante aprendizaje por refuerzo.

La ficha corresponde a la conversion comunitaria de litert-community al formato `.litertlm` de Google LiteRT-LM, un runtime orientado a dispositivos edge. Se ofrecen variantes int8 (9,20 GB) y una mezcla int4/fp16 para GPU (6,03 GB), con soporte de ejecucion en CPU y en la GPU de un Mac. Es relevante ahora porque permite ejecutar en local un modelo de razonamiento y codigo agente con un contexto de 262.144 tokens en el modelos original (4096 en estos ficheros) y con resultados reportados de 70,6 en SWE-bench Verified, sin depender de infraestructura en la nube.

La arquitectura es la hibrida de Qwen3.5: 32 capas, de las cuales 24 son GatedDeltaNet de atencion lineal y 8 de atencion completa, con tamano oculto 4096 y vocabulario de 248.320 tokens. La model card advierte que estos ficheros ejecutan el modelo con el modo de pensamiento desactivado de forma fija.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida: 24 capas GatedDeltaNet (atencion lineal) y 8 capas de atencion completa (una de cada cuatro), 32 capas en total |
| Parametros totales | 9.653.104.368 en la release; 8.953.803.264 en el decoder de texto incluido en estos ficheros |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens en el modelo original; 4096 tokens en los ficheros `.litertlm` |
| Tipos de cuantizacion | int8; mixed int4/fp16 (activaciones GPU en fp16) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (LiteRT-LM); tamano de repo 66,9 GB |

## Arquitectura y entrenamiento

El decoder de texto replica la configuracion y los nombres de pesos de Qwen3.5-9B: 32 capas, tamano oculto 4096, 16 cabezas de atencion con 4 cabezas KV de 256 dimensiones, y en las capas de atencion lineal 16 cabezas de clave y 32 de valor de 128 dimensiones. El vocabulario es de 248.320 tokens con embeddings no atados. Solo las 8 capas de atencion completa mantienen una cache KV creciente (con un presupuesto de 4096 tokens en estos ficheros); las 24 capas lineales llevan una convolucion de tamano constante y estado recurrente, lo que reduce la memoria de inferencia frente a un transformer denso convencional.

El checkpoint original es multimodal e incluye una cabeza de prediccion multi-token, pero estos ficheros solo contienen el decoder de texto, con la misma carga texto-solo que `Qwen3_5ForCausalLM` en el repositorio upstream. En cuanto al entrenamiento, Ornith describe Ornith-1.5 como un avance hacia la auto-mejora end-to-end: el modelo genera sus propias tareas, descubre estrategias y actualiza su politica con RL. No se proporcionan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La conversion a LiteRT-LM se realizo con litert-torch (commit 115a1360) y el parche para modelos hibridos Qwen3.5 de hf-to-litertlm, probada sobre litert-lm 0.18.0 en un Mac Studio M4 Max.

## Capacidades

- Generacion de texto y razonamiento: es un modelo de razonamiento, aunque estos ficheros lo ejecutan con el bloque de pensamiento vacio de forma fija (escriben las etiquetas think vacias en cada turno del asistente y en el prompt de generacion, y las respuestas contenidas son solo la respuesta final).
- Codigo y tareas agente: etiquetado como `agentic-coding`, con resultados reportados en SWE-bench Verified y Terminal-Bench 2.1.
- Atencion lineal hibrida que reduce el coste de memoria de la cache KV a largo contexto.
- Ejecucion en dispositivo: backend CPU (int8) y GPU (mixed int4/fp16) mediante LiteRT-LM.
- Multilingue: no se especifican idiomas soportados en la informacion disponible.
- Tool calling y function calling: no se documenta en la informacion disponible; la plantilla de chat de estos ficheros se corresponde byte a byte con la renderizacion de Ornith con `enable_thinking=False` en conversaciones sin herramientas.

## Casos de uso

- Asistente de codigo local en un portatil Mac: el fichero mixed int4/fp16 de 6,03 GB se ejecuta en la GPU del Mac (medido a 45,6 tok/s en un M4 Max) y permite autocompletar, explicar y refactorizar codigo sin conexion.
- Agente de resolucion de incidencias en repositorios: con 70,6 en SWE-bench Verified reportado por el fabricante, es adecuado para bucles agente que localizan, parchean y verifican cambios sobre un checkout de codigo.
- Extraccion de datos estructurados en el edge: el ejemplo de la propia model card (extraer fechas de un texto) ilustra su uso en pipelines de extraccion sobre dispositivo, sin enviar datos a la nube.
- Automatizacion de terminal y CLI: con 46,2 en Terminal-Bench 2.1 (Terminus-2), puede emplearse en tareas guiadas en linea de comandos dentro de un entorno controlado.
- Prototipado de agentes con contexto largo: aunque estos ficheros limitan el contexto a 4096 tokens, el modelo original soporta 262.144, por lo que conviene usar el checkpoint upstream si se requiere ventana amplia.
- Generacion asistida en aplicaciones de escritorio: al ejecutarse con LiteRT-LM en CPU o GPU local, encaja en aplicaciones que necesitan privacidad y baja dependencia de infraestructura.
- Evaluacion de rendimiento en hardware movil: la model card menciona estado en telefono bajo la seccion de rendimiento, aunque no se han publicado cifras concretas en la informacion disponible.

## Benchmarks y rendimiento

Resultados reportados por el fabricante (no ejecutados por el autor de la conversion), promediados sobre cinco ejecuciones:

| Benchmark | Ornith-1.5-9B | Ornith-1.0-9B | Qwen3.5-9B |
|---|---:|---:|---:|
| Terminal-Bench 2.1 (Terminus-2) | 46,2 | 43,1 | 21,3 |
| SWE-bench Verified | 70,6 | 69,4 | 53,2 |

Rendimiento de decodificacion medido en la conversion: 45,6 tok/s en GPU con `Ornith-1.5-9B_mixed_int4.litertlm` sobre un Mac Studio M4 Max (medicion del 2026-10-15). No hay datos publicados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- Memoria: el fichero int8 ocupa 9,20 GB en disco y el mixed int4/fp16 para GPU 6,03 GB; el consumo en memoria es coherente con esos tamanos mas el estado de las capas lineales y la cache KV de 4096 tokens de las 8 capas de atencion completa.
- GPU recomendadas: GPU de Apple Silicon (medido en Mac Studio y MacBook con M4 Max); no se documentan requisitos para NVIDIA. El backend GPU de LiteRT-LM esta verificado sobre Mac.
- Consumidor: si, cabe en un Mac con Apple Silicon; no se indica soporte para GPU consumer NVIDIA con este runtime.
- Despliegue: LiteRT-LM 0.20.0 o superior para el fichero GPU `v0200`; LiteRT-LM 0.19.x para el fichero int8 de CPU. Ejemplo: `uvx --from litert-lm==0.21.0 litert-lm run --from-huggingface-repo=litert-community/Ornith-1.5-9B Ornith-1.5-9B_mixed_int4_fp16_gpu_composite_v0200.litertlm --backend gpu --cache no --prompt "..."`.
- Advertencia de version: en LiteRT-LM 0.19.x no deben usarse los tres ficheros `_v0200`; los dos antiguos devuelven texto corrupto en la GPU de 0.19.2 sin error y el fichero del 2026-12-24 no se probo alli.
- Latencia y throughput: 45,6 tok/s en GPU en M4 Max (int4 mixto); sin datos de latencia para CPU ni para telefono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Ornith-1.5-9B (LiteRT-LM) | 9,65 B (8,95 B texto) | 4096 en estos ficheros (262.144 en el original) | Terminal-Bench 2.1: 46,2; SWE-bench Verified: 70,6 | MIT | Hugging Face (litert-community y ornith-ai) |
| Ornith-1.0-9B | 9 B (no detallado) | No disponible en la informacion | Terminal-Bench 2.1: 43,1; SWE-bench Verified: 69,4 | No disponible | Hugging Face (conversion LiteRT-LM existente) |
| Qwen3.5-9B | 9 B | 262.144 (no confirmado en la informacion) | Terminal-Bench 2.1: 21,3; SWE-bench Verified: 53,2 | No disponible en la informacion | Hugging Face (Qwen/Qwen3.5-9B) |

## Limitaciones y advertencias

- El modo de pensamiento esta desactivado de forma fija en estos ficheros: la plantilla escribe etiquetas think vacias en todos los turnos del asistente, por lo que se pierde la capacidad de razonamiento explicito que el modelo soporta por defecto.
- Contexto truncado a 4096 tokens en los ficheros `.litertlm`, frente a los 262.144 del modelo original: no son adecuados para tareas que requieran ventana amplia.
- Solo se incluye el decoder de texto: la torre de vision y la cabeza de prediccion multi-token del checkpoint multimodal no estan presentes.
- Riesgo de alucinacion: no hay datos de evaluacion de fidelidad ni de tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no documentados; la ausencia de esta informacion impide garantizar cobertura multilingue.
- Incompatibilidad de versiones: los ficheros `_v0200` pueden devolver texto corrupto sin error en LiteRT-LM 0.19.2 en GPU.
- Licencia MIT en la conversion y en los metadatos, pero la licencia del modelo base Qwen3.5-9B y las condiciones de uso de los pesos derivados no se detallan en la informacion disponible; conviene verificarlas antes de uso comercial.
- La variante anunciada "Ornith-1.5-9B-Mobile" no tiene repositorio publico en el momento de redactar la model card y no corresponde a estos ficheros.

## Enlaces

- Hugging Face (conversion LiteRT-LM): https://huggingface.co/litert-community/Ornith-1.5-9B
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Herramienta de conversion hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Conversion Ornith-1.0-9B: https://huggingface.co/litert-community/Ornith-1.0-9B
- Conversion Qwen3.5-4B: https://huggingface.co/litert-community/Qwen3.5-4B
- Conversion Qwen3.5-2B: https://huggingface.co/litert-community/Qwen3.5-2B
- Conversion Qwen3.5-0.8B: https://huggingface.co/litert-community/Qwen3.5-0.8B
- uv: https://github.com/astral-sh/uv
