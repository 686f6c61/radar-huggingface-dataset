# loom-fun/thinkingmachines-TML-d24-varloop-research-loom

## Resumen

thinkingmachines-TML-d24-varloop-research-loom es un paquete de despliegue (bundle) publicado por el usuario loom-fun que empaqueta el modelo experimental TML-d24-varloop-research de Thinking Machines Lab en el formato del runtime Loom, orientado a hardware AMD Strix Halo (gfx1151) y a la plataforma Lemonade. No es un modelo nuevo: es una distribución de inferencia con seis presets de configuracion (chat y chat-p1 a chat-p5) que ajustan el numero de pasadas del bucle variable (loop passes) y la ventana de contexto, desde 1 pasada con 64k tokens hasta 5 pasadas con 32k tokens, mas un preset completo de 3 pasadas con 262k tokens.

El modelo subyacente es un transformer multimodal de tipo image-text-to-text con un mecanismo de "variable loop" (etiquetado como inkling2_loop) que repite capas o pasadas de computo un numero configurable de veces. Los pesos se sirven en GGUF con cuantizacion NVFP4-Lite y graft en BF16, junto con un proyector de vision BF16 de ggml-org. La model card insiste en que se trata de un modelo de demostracion para investigacion y que no debe compararse con Inkling-2-Mini en calidad de salida.

La relevancia de esta ficha es practica: documenta como ejecutar un modelo de bucle variable en una APU AMD con memoria unificada, con mediciones de throughput frente a llama.cpp ROCm y con datos de coexistencia de tres instancias simultaneas bajo 62,5 GiB de GTT. Es util para quien quiera reproducir el entorno o evaluar el coste de las pasadas adicionales en latencia y memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text con bucle variable (inkling2_loop) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 262.144 tokens (preset chat); 64k en chat-p1; 32k en chat-p2 a chat-p5 |
| Tipos de cuantizacion | NVFP4-Lite con graft BF16 (pesos); proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (checkpoint y mmproj separados) |
| Runtime | hrx-loom 0.2.0 (rama main, tag v0.2.0) y 0.3.0 (rama dev) |
| Hardware objetivo | AMD Strix Halo / gfx1151 (APU con memoria unificada) |
| Presets incluidos | chat, chat-p1, chat-p2, chat-p3, chat-p4, chat-p5 |
| Modelo base | thinkingmachines/TML-d24-varloop-research |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su naturaleza multimodal image-text-to-text y de la presencia de un mecanismo de bucle variable identificado como inkling2_loop. Este mecanismo permite repetir un numero configurable de pasadas de computo sobre el mismo estado, de modo que el preset seleccionado determina cuantas pasadas se ejecutan (de 1 a 5) y, en consecuencia, el equilibrio entre calidad, latencia y memoria. El preset chat fija 3 pasadas con 262k de contexto y 4 filas de pool; los presets p1 a p5 fijan entre 1 y 5 pasadas con 32k o 64k de contexto y 2 filas.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detalla la innovacion de decodificacion mas alla del bucle variable y de la integracion con kernels especificos del runtime Loom. Los pesos servidos son una cuantizacion NVFP4-Lite producida por Xylolabs sobre la que se ha aplicado un graft en BF16, y el proyector de vision procede de ggml-org en BF16. El soporte de inkling2_loop en llama.cpp esta disponible a partir de la build ROCm b1386 mediante la opcion `--override-kv inkling2_loop.loop.count=int:N`.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es image-text-to-text, con entrada de imagenes a traves del proyector BF16.
- Razonamiento multi-paso configurable: el numero de pasadas del bucle (1 a 5) modula la profundidad de computo por token generado.
- Soporte de agentes: la model card menciona gates de correccion especificos para modo agente (`agent_think_off`) con validacion de llamadas, renderizado e historial verbatim.
- Compatibilidad con la API de chat de Lemonade: el endpoint `/v1/chat/completions` acepta el parametro `loop_passes` y devuelve HTTP 400 indicando el preset correcto si no coincide con el cargado.
- Contexto largo: hasta 262.144 tokens en el preset chat, adecuado para documentos extensos o historiales de conversacion largos.
- Coexistencia multi-modelo: diseno explicito para cargar tres presets simultaneamente (p2, p3, p4) bajo Lemonade con `max_loaded_models=3`.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de investigación sobre bucles variables: cargar el preset chat-p1 y chat-p5 sobre el mismo prompt para medir como afecta el numero de pasadas a la salida, usando las gates de correccion incluidas como referencia de estabilidad.
- Despliegue en APU AMD Strix Halo: servir el preset chat-p3 con `loom-serve` y `--parameter_mode=preload` para obtener 48,37 tok/s de decodificacion y 2.377 tok/s de prefill a 8k, aprovechando la memoria unificada sin GPU discreta.
- Servicio multi-tenant ligero: cargar simultaneamente chat-p2, chat-p3 y chat-p4 bajo Lemonade con 59,3 GiB de GTT acumulados, asignando cada preset a un flujo distinto (chat corto, chat medio, agente) en una sola maquina de 128 GB.
- Procesamiento de documentos largos con imagen: usar el preset chat de 262k de contexto y el proyector de vision para tareas image-text-to-text sobre informes escaneados o capturas con texto extenso.
- Benchmarking de runtimes: comparar el rendimiento de Loom 0.2.0 frente a llama.cpp ROCm b1386 con la misma cuantizacion NVFP4-Lite, reproduciendo las tablas de decodificacion y prefill publicadas.
- Prototipado de agentes con tool calling: emplear el preset chat-p3 y el modo agente para validar que las llamadas a herramientas, el renderizado y el historial se mantienen estables a lo largo de turnos multiples.
- Validacion de pipelines de cuantizacion: usar el GGUF NVFP4-Lite con graft BF16 como caso de prueba para verificar que una cuantizacion de 4 bits con correccion en BF16 mantiene las gates de correccion 7/7 en el runtime objetivo.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre AMD Strix Halo (`halo3`, undrafted, T=1, top_p=1, top_k=0, seed=42), comparando Loom 0.2.0 con llama.cpp ROCm b1386 sobre el mismo GGUF NVFP4-Lite con graft BF16:

| Preset | Pasadas | Contexto / Filas / Prefill | Loom decode (tok/s) | llama.cpp decode (tok/s) | Aceleracion decode | Loom PF 8k (tok/s) | llama.cpp PF 8k (tok/s) | Aceleracion PF 8k | Gates |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| chat | 3 | 262k / 4 / 4096 | 48,37 | 23,64 | 2,05x | 2.377,4 | 309,8 | 7,67x | 7/7 PASS |
| chat-p1 | 1 | 64k / 2 / 2048 | 88,06 | 49,02 | 1,80x | 5.250,9 | 657,2 | 7,99x | 7/7 PASS |
| chat-p2 | 2 | 32k / 2 / 2048 | 60,56 | 31,99 | 1,89x | 3.289,6 | 421,6 | 7,80x | 7/7 PASS |
| chat-p3 | 3 | 32k / 2 / 2048 | 48,37 | 23,64 | 2,05x | 2.377,4 | 309,8 | 7,67x | 7/7 PASS |
| chat-p4 | 4 | 32k / 2 / 2048 | 39,51 | 18,88 | 2,09x | 1.849,1 | 244,2 | 7,57x | 7/7 PASS |
| chat-p5 | 5 | 32k / 2 / 2048 | 33,30 | 15,67 | 2,13x | 1.537,2 | 202,1 | 7,61x | 6/7 PASS |

En hrx-loom 0.3.0 (chat-p3, sin `--parameter_mode=preload`): 48,40 tok/s de decodificacion, 2.338,9 tok/s de prefill a 2k, 2.235,3 tok/s de prefill a 8k y 8,3 s de tiempo hasta estar listo. En el preset p5, la gate `agent_think_off` pasa 5 de 6 turnos: las comprobaciones `calls_ok`, `render_ok`, `history_verbatim` y `reuse_ok` son verdaderas en 6/6 y los turnos 2 a 5 son exactos, pero el turno 1 diverge en el token 25 (gap=1,77) tras un empate casi exacto en el turno 0.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/GTT estimada: 19,4 GiB de GTT y 17,2 GiB de RSS para chat-p2; 19,8 GiB de GTT y 17,4 GiB de RSS para chat-p3; 20,0 GiB de GTT y 17,6 GiB de RSS para chat-p4, con 32k de contexto, 2 filas y prefill de 2048.
- Coexistencia: los tres presets cargados a la vez consumen 59,3 GiB de GTT acumulados, por debajo de los 62,5 GiB de GTT por defecto en Linux, y dejan 10,6 GiB de RAM libre para modelos NPU via FLM.
- Tiempos de carga: 11,7 s para chat-p2, 12,3 s para chat-p3 y 17,8 s para chat-p4 simultaneamente; 8,3 s de ready time en hrx-loom 0.3.0 con chat-p3.
- GPU recomendadas: AMD Strix Halo (gfx1151) es el objetivo declarado; no se documenta soporte para A100, H100 ni RTX 4090 en la informacion disponible.
- GPU de consumo: el modelo esta pensado para APU con memoria unificada; no se confirma su funcionamiento en GPUs de consumo discretas.
- Opciones de despliegue: `loom-fetch` y `loom-serve` con presets, y llama.cpp ROCm b1386 con `--override-kv inkling2_loop.loop.count=int:N`; integracion con Lemonade para gestion multi-modelo.
- Parametros de servido relevantes: `--device="amdgpu://?completion_spin_ns=4294967295"`, `--pool_backing=fixed`, `--parameter_mode=preload`, `--listen=127.0.0.1:8080`.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica referencia cualitativa es que la model card prohibe comparar la calidad de salida con Inkling-2-Mini, por tratarse de un modelo de investigacion. La comparacion cuantitativa disponible es exclusivamente de rendimiento frente a llama.cpp ROCm b1386 sobre los mismos pesos, recogida en la seccion de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| thinkingmachines-TML-d24-varloop-research-loom | no disponible | hasta 262k | Apache-2.0 | Hugging Face, runtime Loom |
| Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de demostracion para investigacion: la model card declara explicitamente que no es un sustituto de produccion de Inkling-2-Mini y que no debe compararse su calidad de salida con ese modelo.
- Estabilidad incompleta en el preset de 5 pasadas: la gate `agent_think_off` falla 1 de 6 turnos, con divergencia en el token 25 del primer turno; no se recomienda chat-p5 para flujos de agente sin validacion adicional.
- Dependencia fuerte de hardware: el rendimiento medido corresponde a AMD Strix Halo (gfx1151); no hay datos para otras GPUs, y el comportamiento en A100, H100 o RTX 4090 es no disponible.
- Dependencia de version del runtime: el bundle 0.2.0 exige `kBundleRevision = "v0.2.0"` en Lemonade y el uso de `--parameter_mode=preload`; la rama dev con 0.3.0 cambia ese comportamiento y reduce el RSS en unos 51 GiB en tres instancias, lo que implica diferencias operativas entre versiones.
- Contexto y memoria: el preset chat a 262k exige 4 filas de pool y prefill de 4096, con un consumo de memoria no documentado en la informacion disponible; los presets de 32k limitan el contexto a una cuarta parte.
- Idiomas: no se especifica que idiomas soporta el modelo, por lo que no puede garantizarse un rendimiento adecuado en castellano sin evaluacion previa.
- Sesgos y alucinacion: no se documentan sesgos conocidos ni tasas de alucinacion en la informacion proporcionada.
- Licencia: Apache-2.0 permite uso comercial, pero la propia model card desaconseja el uso en produccion por tratarse de un modelo de investigacion; conviene revisar `LICENSE` y `NOTICE` para las atribuciones a Thinking Machines Lab, Xylolabs, ggml-org y AMD.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-fun/thinkingmachines-TML-d24-varloop-research-loom
- Pesos GGUF: https://huggingface.co/loom-fun/TML-d24-varloop-research-GGUF
- Proyector de vision GGUF: https://huggingface.co/ggml-org/TML-d24-varloop-research-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
