# ilintar/Inkling_2_Mini_deloop-GGUF

## Resumen

Inkling 2 Mini deloop GGUF es una derivada experimental del modelo thinkingmachines/Inkling-2-Mini, publicada por el usuario ilintar en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una modificacion estatica de los pesos del modelo original orientada a reducir la repeticion en el texto generado (de ahi el nombre "deloop"). El modelo conserva la arquitectura original de tres pasadas del transformer entrenado y se distribuye unicamente en formato GGUF cuantizado.

La intervencion consiste en dos ediciones concretas: reducir a la mitad los pesos de proyeccion de salida de las cabezas de atencion 1, 4, 9 y 13 en la capa 23, y poner a cero 55 de los 2.304 coeficientes F32 de `output_norm.weight`. Estas ediciones no anaden operaciones al grafo ni modifican formas de tensores, por lo que no requieren decodificacion especulativa ni el runtime LoopCD.

El modelo cuenta con 26.070.385.152 parametros (unos 26.000 millones) y se ofrece en dos cuantizaciones: Q8_0 (27,8 GB) y UD-Q4_K_XL (17,6 GB). La licencia es Apache-2.0, heredada del modelo base. Es relevante para quienes ya utilizan Inkling 2 Mini y sufren bucles de repeticion en generacion autoregresiva, aunque su evaluacion se limita a un unico benchmark de agentes y no constituye una comparacion controlada frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tres pasadas (three-pass), derivada de Inkling-2-Mini |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (configuracion usada en la evaluacion) |
| Tipos de cuantizacion | Q8_0 y UD-Q4_K_XL |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura de transformer de tres pasadas del Inkling-2-Mini original. No se ha reentrenado: las modificaciones son ediciones estaticas sobre los pesos ya cuantizados. En concreto, se reducen a la mitad los pesos de `blk.23.attn_output.weight` para las cabezas de atencion 1, 4, 9 y 13 (lo que en Q8_0 equivale a reducir a la mitad las escalas de bloque correspondientes manteniendo los codigos enteros), y se anulan 55 de los 2.304 coeficientes F32 de `output_norm.weight`.

Las ediciones se seleccionaron a partir de trazas de repeticion e intervenciones dirigidas sobre la familia de benchmarks SACB. Al afectar unicamente a la proyeccion de atencion final y a la normalizacion final, cuyos payloads son identicos en Q8_0 y F32 en ambas cuantizaciones de origen, las mismas ediciones pudieron transferirse a UD-Q4_K_XL sin recuantizar esas tensores. No se anaden operaciones al grafo ni se modifican formas de tensor, y no se requiere decodificacion especulativa ni LoopCD en tiempo de ejecucion. No hay datos sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de plantilla de chat propia.
- Razonamiento multi-paso en entornos de agentes, con hasta 50 turnos por tarea en la evaluacion realizada.
- Uso de herramientas (tool calling) declaradas en cada peticion; el cliente envio `chat_template_kwargs: {"reasoning_effort": "none"}`.
- Ejecucion de tareas de codigo con verificacion mediante tests (generacion y guardado de codigo que pasa suites de pruebas).
- Reduccion de bucles de repeticion en generacion autoregresiva, objetivo principal de la derivada.
- Contexto largo de hasta 65.536 tokens en la configuracion evaluada.
- No se han cualificado capacidades de vision, audio ni entrada de imagen para estas derivadas.

## Casos de uso

- Agentes de codigo con verificacion por tests: el modelo puede generar codigo, guardarlo y ejecutar herramientas de finalizacion en tareas de hasta 50 turnos, como demuestra la evaluacion SACB con 36-38 tareas superadas de 60. Adecuado para pipelines donde la repeticion en la salida rompe la ejecucion.
- Triage y enrutamiento de incidencias: tareas como `scheduler-triage2` o `router-routing-regressions` del benchmark SACB muestran su uso en clasificacion y derivacion de peticiones con contexto largo.
- Automatizacion de atencion al cliente multi-turno: la ventana de 65.536 tokens permite mantener historiales extensos sin truncar, y las ediciones reducen el riesgo de respuestas repetitivas.
- Generacion de codigo en produccion con tool calling: integrable en pipelines que declaren herramientas en cada peticion y requieran hasta 1.800 segundos por solicitud.
- Asistentes conversacionales en ingles con requisito de estabilidad de salida: la reduccion de bucles de repeticion mejora la legibilidad en generacion autoregresiva con muestreo greedy.
- Despliegue en hardware de consumo o estaciones con GPU integrada: la cuantizacion UD-Q4_K_XL (17,6 GB) permite ejecucion en equipos con memoria unificada, como el AMD Strix Halo usado en la evaluacion.
- Investigacion sobre edicion de pesos: los manifiestos de edicion (`edit-manifest.json`, `edit-manifest-UD-Q4_K_XL.json`) permiten reproducir y auditar las modificaciones byte a byte.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la evaluacion agentica sobre el split de test de 60 tareas de SACB, con llama-eval y HRX en AMD Strix Halo, generacion autoregresiva, muestreo greedy, semilla 1234, un slot, contexto de 65.536, batch/ubatch 4.096, KV en f16 y Flash Attention.

| Medida | Q8_0 | UD-Q4_K_XL |
|---|---:|---:|
| Tareas oficiales superadas | 36/60 | 37/60 |
| Codigo guardado que pasa todos los tests | 36/60 | 38/60 |
| Episodios que alcanzan la herramienta de finalizacion | 54/60 | 58/60 |
| Timeouts de peticion | 6 | 1 |
| Fallos por tamano de contexto | 0 | 1 |

El autor advierte que estas puntuaciones no constituyen una comparacion controlada entre cuantizaciones y que no se ejecuto un control completo con el modelo original en Q4. Una ejecucion anterior con pesos originales en Q8_0 obtuvo 31/60, pero uso LoopCD 0.3, prefilling en NPU y un runtime distinto, por lo que no aisla el efecto de las ediciones. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 28 GB para Q8_0 (27,8 GB de fichero) y unos 18 GB para UD-Q4_K_XL (17,6 GB), mas overhead de KV cache y contexto.
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 con contexto completo; para UD-Q4_K_XL, GPUs de 24 GB como RTX 4090 o RTX 3090 pueden ser suficientes segun contexto y batch.
- Cabe en GPU de consumo: UD-Q4_K_XL es viable en RTX 4090 (24 GB) y en equipos con memoria unificada como AMD Strix Halo, usado en la evaluacion del autor.
- Opciones de despliegue: se requiere un motor con soporte para la arquitectura GGUF `inkling2_loop` y la plantilla de chat del modelo; la evaluacion reportada uso llama-eval con HRX. Otros backends no han sido cualificados.
- Latencia y throughput: no disponibles. El autor no reclama ninguna mejora de velocidad extremo a extremo; los timeouts observados fueron 6 en Q8_0 y 1 en UD-Q4_K_XL sobre 60 tareas con limite de 1.800 segundos por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling 2 Mini deloop GGUF (este) | 26,07 B | 65.536 | GGUF (Q8_0, UD-Q4_K_XL) | Apache-2.0 | Edicion estatica para reducir repeticion; evaluacion SACB 36-38/60 |
| thinkingmachines/Inkling-2-Mini | 26,07 B (presumiblemente) | no disponible | safetensors y GGUF | Apache-2.0 (presumiblemente) | Modelo base sin ediciones; sin datos de benchmark en esta informacion |
| ggml-org/Inkling-2-Mini-GGUF | no disponible | no disponible | GGUF | no disponible | Cuantizacion oficial de origen del Q8_0 |
| unsloth/Inkling-2-Mini-GGUF | no disponible | no disponible | GGUF | no disponible | Cuantizacion de origen del UD-Q4_K_XL |

No se dispone de datos de benchmarks de los modelos base o de otras alternativas en la informacion proporcionada, por lo que no es posible una comparacion de rendimiento rigurosa.

## Limitaciones y advertencias

- Las ediciones se seleccionaron sobre trazas de repeticion del propio benchmark SACB; la evaluacion no es un benchmark no visto y no garantiza que todos los bucles de repeticion terminen.
- No se garantiza mejora de calidad en otras cargas de trabajo distintas a las evaluadas.
- Solo se ha cualificado texto en ingles con el runtime HRX; otros backends, combinaciones especulativas, entrada de imagen y calidad general no han sido evaluados.
- Riesgo de alucinacion no cuantificado; no hay datos especificos en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Limitacion de idioma: solo ingles declarado.
- Un fallo por tamano de contexto en UD-Q4_K_XL (`scheduler-triage2-06`), donde el modelo siguio reconsiderando la instruccion pese a que el codigo guardado pasaba todos los tests.
- Los resultados de Q8_0 y UD-Q4_K_XL usaron revisiones distintas de SACB y no constituyen una comparacion controlada entre cuantizaciones.
- Licencia Apache-2.0 permite uso comercial, pero al ser una derivada experimental sin validacion exhaustiva, se recomienda evaluacion propia antes de produccion.
- El modelo requiere un motor con soporte especifico para la arquitectura `inkling2_loop`; la mayoria de backends estandar no lo soportan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilintar/Inkling_2_Mini_deloop-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizacion de origen Q8_0: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Cuantizacion de origen UD-Q4_K_XL: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Dataset de evaluacion SACB: https://huggingface.co/datasets/ilintar/SACB
- Manifiesto de edicion Q8_0: https://huggingface.co/ilintar/Inkling_2_Mini_deloop-GGUF/blob/main/edit-manifest.json
- Manifiesto de edicion UD-Q4_K_XL: https://huggingface.co/ilintar/Inkling_2_Mini_deloop-GGUF/blob/main/edit-manifest-UD-Q4_K_XL.json
