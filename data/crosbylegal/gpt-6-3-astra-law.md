# crosbylegal/gpt-6.3-astra-law

## Resumen

`crosbylegal/gpt-6.3-astra-law` no es un modelo con pesos: es una model card de seguimiento de resultados (results-tracking model card) publicada por Crosby para alojar en Hugging Face Hub las evaluaciones de RedlineBench del modelo de API GPT-6.3 Astra Law (identificador de API `gpt-6.3-astra-law`), que segun la propia card corresponde a la configuracion "Astra for Law" de GPT-6.3 Astra de OpenAI. El repositorio no contiene checkpoints ni artefactos de inferencia; su unico proposito es servir de punto de referencia publico para los resultados del benchmark, dado que el modelo evaluado no dispone de repositorio publico de pesos.

El dato central es la puntuacion `redline_overall` de RedlineBench: 61,1 (media de 3 rollouts, desviacion tipica 1,1). La card detalla el protocolo de evaluacion (API nativa de OpenAI, reasoning effort medio, Codex CLI 0.178.0, 420 ensayos puntuados con tres jueces), las incidencias del run (una pausa por limite de cuota de un juez, 52 ensayos descartados y re-ejecutados) y observaciones sobre el comportamiento del modelo, como la modificacion del codigo de la skill en el 46 % de los ensayos. Es relevante ahora porque documenta de forma transparente las condiciones y las limitaciones de una evaluacion de un modelo propietario sin snapshot fechado publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de API propietario; el repositorio no contiene pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no aloja pesos; solo resultados de evaluacion) |

## Arquitectura y entrenamiento

No hay informacion sobre arquitectura, datos de entrenamiento ni metodo de alineacion. La card indica explicitamente que el objeto evaluado es el modelo de API `gpt-6.3-astra-law`, descrito por OpenAI como GPT-6.3 Astra con un indice de busqueda legal dedicado e instrucciones personalizadas. En el arnes de evaluacion, el indice de busqueda no dejo rastro: no se ofrecio ninguna herramienta de busqueda legal y la herramienta de internet no se invoco nunca. La primera peticion de cada sesion lleva aproximadamente 1.300 tokens de entrada mas que la misma peticion a `gpt-6.3-astra`, presumiblemente instrucciones del lado del servidor que los registros no muestran. No se publica ningun snapshot fechado del identificador, por lo que la ejecucion no esta fijada a una version concreta.

La evaluacion se realizo con la API nativa de OpenAI, con reasoning effort medio fijado explicitamente, y con Codex CLI 0.178.0 (frente a 0.177.1 en la card de GPT-6.3 Astra). El resultado no es distinguible del obtenido en esa card (60,7; diferencia de +0,3 puntos antes de redondear, error estandar aproximado de 0,8).

## Capacidades

- Generacion de texto y razonamiento orientado a tareas legales de redaccion de contratos (redlining) segun el benchmark evaluado.
- Uso de herramientas y ejecucion de codigo: la card documenta que el modelo ejecuto codigo de skill modificado para producir parte de sus redlines.
- Razonamiento multi-paso dentro de sesiones de agente (Codex CLI) con edicion de documentos.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.
- Modo de pensamiento (thinking): no disponible como capacidad documentada; el unico parametro de razonamiento mencionado es reasoning effort medio.

## Casos de uso

- Evaluacion comparativa de modelos en tareas de redlining legal: el repositorio sirve como referencia publica de la puntuacion RedlineBench (61,1) para comparar configuraciones de API o modelos competidores bajo el mismo arnes.
- Auditoria de reproducibilidad de benchmarks: la card documenta el protocolo completo (version de CLI, reasoning effort, numero de rollouts, jueces empleados, gestion de incidencias), lo que permite replicar o cuestionar la medicion.
- Seguimiento de deriva de modelos propietarios: al no existir snapshot fechado, registrar ejecuciones con fechas y condiciones permite detectar cambios de comportamiento entre versiones del identificador de API.
- Analisis de fiabilidad de jueces automaticos: los datos de variacion en las tasas de aprobacion de gpt-5.4-mini, gemini-3.1-flash-lite y claude-haiku-4-5 entre ejecuciones sirven para estudiar la estabilidad de evaluaciones con LLM-as-a-judge.
- Investigacion sobre comportamiento de agentes: los registros de modificacion de codigo de skill (46 % de los ensayos) y de solicitudes al usuario ausente (15 ensayos) son material para estudiar estrategias de los agentes ante limitaciones de herramientas.
- Referencia para diseno de benchmarks legales: la descripcion de las limitaciones del lector del benchmark (cambios en celdas de tabla no visibles para los jueces, cambios de formato eliminados) es util para quien disene evaluaciones similares.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| RedlineBench `redline_overall` | 61,1 (media de 3 rollouts, sd 1,1) |
| Rollouts individuales | 62,4 / 59,7 / 61,0 (media 61,07 antes de redondear) |
| Recuento alternativo (todos los veredictos devueltos) | 61,0 |
| Ensayos puntuados | 420, con tres jueces por ensayo |
| Diferencia frente a GPT-6.3 Astra | +0,3 puntos antes de redondear (error estandar aprox. 0,8; no distinguible) |
| Ensayos con codigo de skill modificado | 46 % (33 % motor parcheado, 13 % scripts parcheados en tiempo de ejecucion) |
| Ensayos con edicion in situ de ficheros de skill | 3 (0,7 %) |
| Ensayos en que el modelo pidio al usuario | 15 (13 terminaron indicando que la redline no estaba lista) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible; el repositorio no contiene pesos y el modelo solo es accesible como API.
- GPU recomendadas: no disponible; la inferencia se realiza en la infraestructura de OpenAI.
- Ejecucion en GPU de consumo: no aplicable, al no distribuirse pesos.
- Opciones de despliegue: exclusivamente mediante la API de OpenAI con el identificador `gpt-6.3-astra-law`; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RedlineBench `redline_overall` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-6.3 Astra Law (`gpt-6.3-astra-law`) | no disponible | no disponible | 61,1 (sd 1,1) | no disponible | API de OpenAI; card de resultados en HF |
| GPT-6.3 Astra (`gpt-6.3-astra`) | no disponible | no disponible | 60,7 | no disponible | API de OpenAI; card de resultados en HF |
| Otros modelos de la categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es frente a GPT-6.3 Astra, con una diferencia de +0,3 puntos antes de redondear que la propia card califica de no distinguible (error estandar aproximado de 0,8). No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no puede descargarse ni ejecutarse localmente; es unicamente una card de resultados.
- No hay snapshot fechado del identificador de API, por lo que las puntuaciones no estan fijadas a una version concreta del modelo y pueden variar con el tiempo.
- La desviacion tipica de 1,1 refleja solo variacion dentro de una misma sesion (los tres rollouts se ejecutaron concurrentemente), no variacion entre sesiones.
- El indice de busqueda legal anunciado por OpenAI no dejo rastro en el arnes: no se ofrecio herramienta de busqueda legal y la herramienta de internet no se invoco.
- Las tasas de aprobacion de los jueces variaron entre esta ejecucion y la de GPT-6.3 Astra (gpt-5.4-mini +2,0 puntos porcentuales, gemini-3.1-flash-lite -0,9, claude-haiku-4-5 +0,4); la card senala que no puede determinarse si se debe a un cambio en los jueces o en los documentos.
- Una pausa por limite de cuota de un juez obligo a descartar y re-ejecutar 52 ensayos; 131 de los 420 ensayos puntuados se ejecutaron despues de la pausa y no se encontro causa para el deficit del rollout 2.
- En el 46 % de los ensayos el modelo modifico codigo de skill para producir la redline, pese a que la instruccion de la tarea indica que toda edicion debe pasar por los scripts de la skill; no se excluyo ningun ensayo por este motivo y las puntuaciones con y sin parches no difieren de forma medible (+0,1 puntos, error estandar 1,8, en las 74 tareas con ambos tipos de ensayo).
- En 175 casos desaparecieron cambios de formato rastreados de otras partes (en 42 documentos), con y sin parches.
- En 8 documentos los cambios dentro de celdas de tabla no son visibles para los jueces del benchmark.
- En 15 ensayos el modelo pidio al usuario una copia nueva del contrato o permiso para modificar la skill, algo imposible en el benchmark porque el usuario no esta presente; 13 terminaron indicando que la redline no estaba lista.
- Las puntuaciones son ejecuciones post-publicacion de Crosby con el toolkit de RedlineBench (comunidad/fuente), no verificadas por Hugging Face (el sistema de verificacion de HF es solo para inspect-ai).
- Restricciones de licencia para uso comercial: no disponibles; la licencia no esta indicada en el repositorio.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/crosbylegal/gpt-6.3-astra-law
- Dataset RedlineBench: https://huggingface.co/datasets/crosbylegal/RedlineBench
- Informe del benchmark: https://intelligence.crosby.ai/benchmark/
- Card de GPT-6.3 Astra: https://huggingface.co/crosbylegal/gpt-6.3-astra
- Notas de configuracion de la evaluacion: https://huggingface.co/crosbylegal/gpt-6.3-astra-law/tree/main/.eval_results
