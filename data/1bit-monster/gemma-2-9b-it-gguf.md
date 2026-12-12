# 1bit-MONSTER/gemma-2-9b-it-GGUF

## Resumen

`1bit-MONSTER/gemma-2-9b-it-GGUF` es un repositorio que redistribuye la cuantizacion Q4_K_M del modelo `google/gemma-2-9b-it`, originalmente publicada por bartowski, sin modificaciones en los bytes del fichero. No se trata de un modelo nuevo ni de una cuantizacion propia: el autor lo re-aloja en su revision concreta (commit `d731033f3dc4018261fd39896e50984d398b4ac5`) y anade mediciones de rendimiento para su propio motor de inferencia, denominado 1bit engine, sobre hardware Strix Halo.

El modelo subyacente es Gemma 2 9B Instruct, un transformer decoder-only de Google con 9.241.705.984 parametros, ajustado con instrucciones. Es relevante para desarrolladores que quieran ejecutar un modelo de 9B en formato GGUF mediante llama.cpp o el motor propietario del autor, con metricas de throughput ya publicadas sobre una APU AMD Ryzen AI Max+ 395.

La ficha se centra en lo que el repositorio declara: formato GGUF Q4_K_M, licencia Gemma, y cifras medidas de prompt processing (pp512: 326 tok/s) y generacion (tg128: 12 tok/s) en el dispositivo HRX. La informacion sobre el modelo base (contexto, entrenamiento, benchmarks) no viene detallada en la model card de este repositorio y se marca como no disponible cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma 2 9B Instruct; detalles no disponibles en esta model card) |
| Parametros totales | 9.241.705.984 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en esta model card |
| Tipos de cuantizacion | GGUF Q4_K_M (unico fichero publicado) |
| Idiomas soportados | no disponible en esta model card |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy) |
| Formato de pesos | GGUF (`gemma-2-9b-it-Q4_K_M.gguf`) |
| Tamano del repo | 5,8 GB |
| Modelo base | google/gemma-2-9b-it |
| Cuantizador original | bartowski (re-alojado sin cambios) |
| Descargas / likes | 295 / 0 |

## Arquitectura y entrenamiento

Este repositorio no aporta informacion sobre la arquitectura interna ni el proceso de entrenamiento del modelo base. Lo unico documentado es la cadena de procedencia: `google/gemma-2-9b-it` como modelo original, cuantizado por bartowski a Q4_K_M en GGUF, y re-alojado por 1bit-MONSTER en una revision fija. El autor declara explicitamente que no ha cuantizado, convertido ni reescrito la model card original de bartowski.

La unica aportacion tecnica propia del repositorio es la medicion de rendimiento en el motor 1bit engine (ruta llama.cpp GGUF) sobre una APU AMD Ryzen AI Max+ 395 con GPU integrada Radeon 8060S, usando `llama-bench -p 512 -n 128 -r 3` con `--device HRX0 -ngl 99`. Se documentan tambien mediciones anteriores con un backend Vulkan ya retirado. No se detallan datos de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones arquitectonicas especificas.

## Capacidades

- Generacion de texto conversacional en modo instruct, heredada de `gemma-2-9b-it`.
- Razonamiento y respuesta a instrucciones de complejidad media, segun las capacidades del modelo base.
- Generacion de codigo y matematicas: capacidad del modelo base, no verificada en esta model card.
- Soporte de tool calling / function calling: no documentado en este repositorio.
- Soporte de agentes y razonamiento multi-paso: no documentado en este repositorio.
- Capacidades multilingues: no documentadas en este repositorio (los idiomas del modelo base no se listan aqui).
- Modo thinking, vision o audio: no disponibles en este repositorio.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere uso via APIs compatibles, sin mas detalle.
- Inferencia en el motor 1bit engine sobre dispositivo HRX (llama.cpp GGUF route).

## Casos de uso

- Despliegue local en APUs AMD Strix Halo: el repositorio publica cifras reales (326 tok/s de prompt processing, 12 tok/s de generacion) que permiten dimensionar una estacion de trabajo con Ryzen AI Max+ 395 para asistentes locales sin GPU dedicada.
- Prototipado rapido de chatbots instruct: al ser un GGUF Q4_K_M de 5,8 GB, se puede cargar en llama.cpp o en el 1bit engine y validar respuestas conversacionales con un coste de infraestructura bajo.
- Evaluacion comparativa de motores de inferencia: las metricas pp512/tg128 publicadas sirven como referencia para comparar el 1bit engine frente a llama.cpp estandar u otras rutas sobre el mismo hardware.
- Generacion de texto en entornos con memoria limitada: la cuantizacion Q4_K_M reduce el peso a 5,8 GB, lo que permite ejecutarlo en equipos con 8-16 GB de VRAM o memoria unificada.
- Reproducibilidad de cuantizaciones: al re-alojar los bytes exactos de bartowski en un commit fijo, es util para pipelines que necesitan una referencia inmutable del fichero GGUF.
- Base para tareas de instruccion en castellano u otros idiomas: utilizable como modelo instruct generico, aunque la model card no documenta idiomas ni evaluaciones, por lo que requiere validacion propia antes de produccion.
- Experimentacion con la CLI `1bit serve`: el comando documentado (`1bit serve -m gemma-2-9b-it-Q4_K_M.gguf --device hrx`) permite levantar un servidor local para pruebas de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas son de rendimiento de inferencia en hardware concreto:

| Metrica | Valor | Entorno |
|---|---|---|
| pp512 (prompt processing) | 326 ± 2 tok/s | Strix Halo, 1bit engine, llama.cpp build `5776842df`, `--device HRX0 -ngl 99` |
| tg128 (generacion) | 12 ± 0,1 tok/s | Mismo entorno, medicion 2026-11-28 |
| pp512 (historico, Vulkan) | 960 tok/s | Backend Vulkan retirado, medicion 2026-09 |
| tg128 (historico, Vulkan) | 28,4 tok/s | Backend Vulkan retirado, medicion 2026-09 |

Hardware de medida: AMD Ryzen AI Max+ 395 (Radeon 8060S), `llama-bench -p 512 -n 128 -r 3`, una ventana en una maquina compartida.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,8 GB para el fichero Q4_K_M, mas overhead de contexto y KV cache.
- GPU recomendadas: la model card solo documenta AMD Ryzen AI Max+ 395 con Radeon 8060S (memoria unificada) mediante el dispositivo HRX del 1bit engine.
- GPU consumer: cabe en GPUs consumer con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070), aunque no se aportan mediciones en esas tarjetas.
- Opciones de despliegue: 1bit engine (`1bit serve -m ... --device hrx`), llama.cpp (ruta GGUF estandar), y cualquier runtime compatible con GGUF Q4_K_M (Ollama, LM Studio, etc.) segun el formato, sin verificacion en esta model card.
- Latencia y throughput: 326 tok/s de prompt processing y 12 tok/s de generacion en Strix Halo con el 1bit engine; con el backend Vulkan retirado se midieron 960 tok/s y 28,4 tok/s respectivamente.
- Almacenamiento: repo de 5,8 GB; se recomienda espacio adicional para el contexto y ficheros auxiliares.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| 1bit-MONSTER/gemma-2-9b-it-GGUF (este) | 9,24 B | no disponible | GGUF Q4_K_M | Gemma Terms of Use | Re-alojamiento de bartowski con metricas en Strix Halo |
| bartowski/gemma-2-9b-it-GGUF | 9,24 B | no disponible | GGUF (multiples cuantizaciones) | Gemma Terms of Use | Origen de los bytes re-alojados; ofrece mas variantes |
| google/gemma-2-9b-it | 9,24 B | no disponible en esta ficha | safetensors | Gemma Terms of Use | Modelo base original de Google, pesos sin cuantizar |

No se dispone de datos de rendimiento comparativo de calidad entre estas variantes, ya que comparten los mismos pesos base y solo difieren en formato y cuantizacion.

## Limitaciones y advertencias

- No es un modelo nuevo: los pesos son identicos a `google/gemma-2-9b-it` cuantizados por bartowski; no aporta mejoras de calidad.
- La model card no documenta sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos originales en safetensors; no se publican comparativas de degradacion.
- Los idiomas soportados no se listan en este repositorio; no se puede asumir cobertura multilingue sin validacion.
- La longitud de contexto no se indica en esta model card; debe consultarse en la documentacion oficial de Gemma 2.
- Licencia Gemma Terms of Use y Gemma Prohibited Use Policy: restricciones de uso comercial y de casos de uso permitidos; es obligatorio revisar ambos textos antes de desplegar.
- Las metricas de rendimiento se midieron en una maquina compartida y con un backend concreto; no son extrapolables a otras GPUs o runtimes.
- El backend Vulkan del 1bit engine fue retirado, por lo que las cifras historicas de 960 tok/s y 28,4 tok/s no son reproducibles con la version actual.
- El tag `endpoints_compatible` no viene acompanado de documentacion sobre que endpoints o APIs son compatibles.
- El modelo base esta marcado como `base_model:quantized`, lo que implica que cualquier uso en produccion debe validarse contra el modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/gemma-2-9b-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Cuantizacion original: https://huggingface.co/bartowski/gemma-2-9b-it-GGUF
- Repositorio del motor 1bit engine: https://github.com/1bit-MONSTER/engine
- Familia de modelos del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
