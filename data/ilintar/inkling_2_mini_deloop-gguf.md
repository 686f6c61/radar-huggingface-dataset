# ilintar/Inkling_2_Mini_deloop-GGUF

## Resumen

Inkling 2 Mini deloop GGUF es una derivada experimental del modelo Thinking Machines Inkling 2 Mini, un transformer de 26.070.385.152 parametros (aproximadamente 26.000 millones) que conserva la arquitectura original de tres pasadas (three-pass transformer). El autor, ilintar, publica una serie de cuantizaciones GGUF con dos modificaciones estaticas de pesos orientadas a reducir la repeticion (loops) en el texto generado, de ahi el nombre "deloop". El modelo base lo desarrolla Thinking Machines y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha es doble: por un lado documenta un modelo de ~26B con contexto de 65.536 tokens en formato GGUF, apto para despliegue local; por otro, ilustra una tecnica poco habitual de edicion de pesos (intervencion directa sobre cabezas de atencion y sobre la normalizacion de salida) que no anade operaciones al grafo ni requiere decodificacion especulativa en tiempo de ejecucion. El repositorio ocupa 63,1 GB e incluye tres ficheros: UD-Q4_K_XL (17,6 GB), UD-Q4_K_XL en build CUDA SACB (17,6 GB) y Q8_0 (27,8 GB).

La model card es explicita sobre el alcance: las evaluaciones son sobre tareas de texto y agenticas, no son benchmarks no vistos, y los resultados no garantizan que todos los bucles de repeticion terminen ni que la calidad mejore en otras cargas de trabajo. La informacion disponible no incluye detalles sobre el dataset de entrenamiento original ni sobre el proceso de alineacion del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tres pasadas (three-pass transformer); arquitectura GGUF `inkling2_loop` |
| Parametros totales | 26.070.385.152 (~26,07 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (configuracion usada en las evaluaciones) |
| Tipos de cuantizacion | UD-Q4_K_XL, UD-Q4_K_XL (build CUDA SACB), Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors solo como dato de parametros del modelo base) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura entrenada de tres pasadas del Inkling 2 Mini original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. Lo que si documenta la model card son las dos ediciones estaticas de pesos aplicadas sobre las cuantizaciones:

- Reduccion a la mitad de los pesos de proyeccion de salida de las cabezas de atencion con indice base cero 1, 4, 9 y 13 en `blk.23.attn_output.weight`. En Q8_0 esto equivale a dividir por dos las escalas de bloque correspondientes y mantener intactos los codigos enteros.
- Puesta a cero de 55 de los 2.304 coeficientes F32 en `output_norm.weight`. Los manifiestos (`edit-manifest.json` y `edit-manifest-UD-Q4_K_XL.json`) listan cada canal afectado.

Las ediciones no anaden operaciones al grafo ni cambian formas de tensores, y no requieren LoopCD ni decodificacion especulativa en tiempo de ejecucion. La proyeccion de atencion final y la normalizacion final usan Q8_0 y F32 en ambas cuantizaciones fuente con payloads originales identicos, lo que permitio transferir las mismas ediciones a UD-Q4_K_XL sin recuantizar esas tensiones; una auditoria completa del fichero detecta 37.148 bytes modificados. El resto de bytes (tokenizer, plantilla de chat, metadatos de arquitectura) permanece sin cambios. Las ediciones se seleccionaron a partir de trazas de repeticion e intervenciones dirigidas de la familia de benchmarks SACB, y la propia model card advierte que la evaluacion no es un benchmark no visto.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento multi-paso y ejecucion de tareas agenticas con llamada a herramientas (tool calling), declaradas en cada peticion.
- Uso de un "finish tool" para cerrar episodios de agente.
- Soporte de plantilla de chat con parametro `reasoning_effort` (las evaluaciones se hicieron con `reasoning_effort: "none"`).
- Contexto largo de hasta 65.536 tokens, adecuado para trayectorias de agente con muchas interacciones.
- Capacidad de generar y guardar codigo que se valida contra suites de tests (segun la evaluacion SACB).
- No se documentan capacidades de vision, audio ni otros idiomas distintos del ingles.

## Casos de uso

- Agentes de resolucion de incidencias sobre repositorios: el modelo puede recibir una descripcion de tarea, inspeccionar codigo, aplicar cambios y validarlos contra tests, como muestra la evaluacion SACB con tareas de triage y routing. El contexto de 65.536 tokens permite mantener el historial completo de la trayectoria.
- Automatizacion de tareas de router y enrutamiento de peticiones: las tareas `router-routing-regressions` del benchmark SACB encajan con casos de clasificacion y derivacion de solicitudes dentro de un pipeline.
- Asistente de codigo en local: con la cuantizacion UD-Q4_K_XL (17,6 GB) cabe en GPUs de consumo de gama alta y permite generar parches y codigo de test sin depender de la nube.
- Evaluacion de calidad de agentes en CI: el modelo puede integrarse en pipelines que ejecutan suites de tests sobre codigo generado, usando el "finish tool" para cerrar episodios y midiendo passes oficiales frente a tests guardados.
- Despliegue en hardware AMD Strix Halo: las evaluaciones completas se hicieron con llama-eval y HRX sobre AMD Strix Halo, lo que lo hace adecuado para entornos con GPU integrada de gran memoria compartida.
- Reduccion de bucles en generacion larga: el objetivo declarado de las ediciones (cabezas de atencion y normalizacion de salida) es mitigar la repeticion en texto generado, util en tareas de redaccion o razonamiento extendido donde el modelo base tiende a repetir.
- Prototipado de tecnicas de edicion de pesos: el repositorio incluye manifiestos y auditorias de bytes que sirven como referencia para experimentos de intervencion estatica sobre modelos cuantizados.

## Benchmarks y rendimiento

Los datos disponibles son de la evaluacion agentica SACB (split de 60 tareas), no de benchmarks academicos clasicos como MMLU, HumanEval o GSM8K.

| Medida | Q8_0 | UD-Q4_K_XL |
|---|---:|---:|
| Passes oficiales de tarea | 36/60 | 37/60 |
| Codigo guardado que pasa todos los tests | 36/60 | 38/60 |
| Episodios que alcanzan el finish tool | 54/60 | 58/60 |
| Timeouts de peticion | 6 | 1 |
| Fallos por tamano de contexto | 0 | 1 |

El build CUDA SACB (UD-Q4_K_XL) obtuvo 41/60 y 40/60 en dos ejecuciones independientes, con los 40 passes requeridos en ambas, usando RTX 5090 con CUDA, LoopCD strength 0.3 y reference pass 2. Una ejecucion anterior con pesos originales en Q8_0 obtuvo 31/60, pero uso LoopCD 0.3, prefill en NPU y un runtime distinto, por lo que no aisla el efecto de las ediciones. La model card advierte que las puntuaciones no son una comparacion controlada entre cuantizaciones y que no se ejecuto un control completo con Q4 sin editar. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 17,6 GB para UD-Q4_K_XL y unos 27,8 GB para Q8_0, segun el tamano de los ficheros.
- GPU recomendadas: RTX 5090 (usada en el build CUDA SACB), GPUs con 24 GB o mas para Q4, y 32 GB o mas para Q8_0. Tambien se probo en AMD Strix Halo con HRX.
- Cabe en GPU de consumo: si, UD-Q4_K_XL en tarjetas de 24 GB (RTX 4090, RTX 5090); Q8_0 requiere 32 GB o memoria unificada.
- Opciones de despliegue: motores con soporte de la arquitectura GGUF `inkling2_loop` y de la plantilla de chat del modelo; las evaluaciones usaron llama-eval con HRX y una build CUDA SACB. No se documenta soporte de vLLM, TGI u Ollama.
- Configuracion de inferencia usada: generacion autoregresiva, muestreo greedy, semilla 1234, un slot, contexto 65.536, batch/ubatch 4.096, KV en f16, Flash Attention y muestreo en backend.
- Latencia y throughput: no disponibles; no se reclama ninguna mejora de velocidad de extremo a extremo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling 2 Mini deloop GGUF (este) | ~26,07B | 65.536 | Apache 2.0 | GGUF | Ediciones estaticas para reducir repeticion; solo ingles |
| thinkingmachines/Inkling-2-Mini (base) | ~26,07B | no disponible | Apache 2.0 | safetensors / GGUF | Modelo original sin ediciones deloop |
| ggml-org/Inkling-2-Mini-GGUF | ~26,07B | no disponible | Apache 2.0 | GGUF | Cuantizacion oficial de referencia, fuente de Q8_0 |
| unsloth/Inkling-2-Mini-GGUF | ~26,07B | no disponible | Apache 2.0 | GGUF | Cuantizacion alternativa, fuente de UD-Q4_K_XL |

No se identifican en la informacion disponible modelos de otros desarrolladores con los que comparar rendimiento de forma fiable.

## Limitaciones y advertencias

- Modelo marcado como experimental; las ediciones no garantizan que todos los bucles de repeticion terminen ni que la calidad mejore en cargas distintas a las evaluadas.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Las evaluaciones se hicieron sobre texto y tareas agenticas; no se establece equivalencia entre backends, soporte de decodificacion especulativa ni calidad de imagen.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo puede seguir reconsiderando instrucciones y agotar el contexto, como ocurrio en la tarea `scheduler-triage2-06` con UD-Q4_K_XL.
- Las puntuaciones SACB no son un benchmark no visto y no constituyen una comparacion controlada entre cuantizaciones; no se ejecuto un control completo con Q4 sin editar.
- Requiere un motor con soporte de la arquitectura `inkling2_loop`; no se documenta compatibilidad con vLLM, TGI u Ollama.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.
- Las ediciones se prepararon con asistencia de Codex bajo la direccion del propietario del repositorio; conviene auditar los manifiestos y checksums antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ilintar/Inkling_2_Mini_deloop-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizacion ggml-org: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Cuantizacion unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Dataset de evaluacion SACB: https://huggingface.co/datasets/ilintar/SACB
