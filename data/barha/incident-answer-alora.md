# barha/incident-answer-alora

## Resumen

`barha/incident-answer-alora` es un adaptador aLoRA (activated LoRA) publicado por el usuario `barha` sobre el modelo base `ibm-granite/granite-4.1-8b` de IBM. Su tarea es muy concreta: dada una pregunta en lenguaje natural sobre un incidente de seguridad y una lista de entidades extraidas de las alertas del incidente (cuentas, hosts, IPs, ficheros, URLs y procesos), el modelo devuelve un unico objeto JSON con la forma `{"entity": N}`, donde `N` es el indice de la entidad cuyo valor responde a la pregunta.

El adaptador se entrenó con datos de entrenamiento de ExCyTIn-Bench (Microsoft, licencia CDLA-Permissive-2.0): 394 de las 418 preguntas de entrenamiento cuya respuesta es el valor de una entidad, de las que 72 se reservaron como conjunto de desarrollo y 322 se usaron para entrenamiento. Se aplica mediante la libreria `peft` (aLoRA, r=32, alpha=64 sobre las proyecciones `q`, `k`, `v`, `o`, `gate`, `up` y `down_proj`), y se activa con el header del asistente (`alora_invocation_tokens` [100264, 78191, 100265]).

Su relevancia es de nicho pero clara: es un ejemplo de adaptador especializado para investigacion de incidentes de seguridad, con resultados medidos frente al modelo base bajo el mismo esquema JSON. La mejora reportada por el autor es de +0.122 en el conjunto de test (n=589), pasando de 0.460 a 0.582 en exact match; el intervalo de confianza al 95% es [+0.074, +0.171]. El repositorio tiene un tamano de 0.4 GB, 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador aLoRA (PEFT) sobre transformer denso `ibm-granite/granite-4.1-8b` |
| Parametros totales | No disponible (adaptador LoRA con r=32, alpha=64 sobre q, k, v, o, gate, up, down_proj; tamano del repo 0.4 GB) |
| Parametros activos | No aplica (modelo base denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene pesos safetensors del adaptador) |
| Idiomas soportados | No disponibles en la model card; el base es `ibm-granite/granite-4.1-8b` |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador es un aLoRA (activated LoRA) de rango 32 y alpha 64 aplicado a las proyecciones `q`, `k`, `v`, `o`, `gate`, `up` y `down_proj` del modelo base `ibm-granite/granite-4.1-8b` en la revision `1504002f650e656a0a3789d99574df12e3e94ed0`. La activacion se produce mediante el header del asistente, con los `alora_invocation_tokens` [100264, 78191, 100265]. El formato de salida esperado es un unico objeto JSON `{"entity": N}`.

El entrenamiento uso las preguntas de entrenamiento de ExCyTIn-Bench (Microsoft, `anandmudgerikar/excytin-bench` en la revision `8bc9ce1f`, licencia CDLA-Permissive-2.0): de las 418 preguntas, 394 tienen como respuesta el valor de una entidad; de esas, 72 forman el conjunto de desarrollo (retenido por la alerta en la que termina el camino de cada pregunta) y 322 se usaron para entrenamiento. Los datos de test de la benchmark no se usaron nunca en entrenamiento. Los hiperparametros: batches de 16, perdida calculada solo sobre la respuesta, 3 epocas, 57 de 61 actualizaciones (912 ejemplos) antes de alcanzar el limite de 40 minutos.

## Capacidades

- Responde preguntas sobre incidentes de seguridad seleccionando una entidad de una lista proporcionada en el contexto.
- Produce salida JSON estructurada estricta con la forma `{"entity": N}`.
- Razonamiento de seleccion entre entidades (cuentas, hosts, IPs, ficheros, URLs, procesos) cada una acompanada de las alertas que la mencionan, segun el grafo de alertas del harness SecRL (MIT).
- Activacion selectiva via aLoRA (el adaptador solo interviene cuando aparecen los tokens de invocacion del header del asistente), lo que permite convivencia con el comportamiento del modelo base fuera de la tarea.
- Hereda las capacidades del base `ibm-granite/granite-4.1-8b`, aunque el adaptador no esta disenado para uso generico.
- No dispone de datos publicados sobre tool calling, capacidades de agente, vision o audio para este adaptador.

## Casos de uso

- Triage automatizado de alertas SOC: el modelo recibe el grafo de alertas de un incidente y la pregunta del analista ("que cuenta origino la exfiltracion") y devuelve el indice de la entidad correspondiente, que el sistema traduce al valor real de la entidad.
- Enriquecimiento de tickets de seguridad: en una plataforma de incident response, el adaptador resuelve preguntas frecuentes sobre las entidades implicadas en un incidente antes de escalar al analista humano.
- Automatizacion de investigaciones repetitivas: el harness que construye alertas puede invocar el modelo para responder preguntas derivadas de la alerta sin intervencion manual.
- Evaluacion de pipelines de seguridad: sirve como componente de referencia para comparar contra el modelo base en el mismo esquema JSON, reutilizando la metodologia de ExCyTIn-Bench.
- Routing de consultas en un asistente de seguridad: si la pregunta se ajusta al dominio (seleccion de entidad en un incidente), se invoca el adaptador aLoRA y se evita el coste de un modelo generalista.
- Generacion de respuestas trazables: al devolver un indice de entidad, la respuesta enlaza directamente con las alertas de esa entidad, facilitando la justificacion ante auditoria.

## Benchmarks y rendimiento

Resultados reportados por el autor, medidos por exact match sobre la entidad cuyo valor es la respuesta del dataset (sin juez). Ambas variantes leen el mismo turno; el modelo base se restringe a `{"entity": integer}` mediante un JSON schema. Los intervalos remuestrean las alertas en las que terminan los caminos de las preguntas (10,000 extracciones, semilla 13).

| Conjunto | n | incident_answer | Modelo base | Diferencia |
|---|---:|---:|---:|---:|
| dev (publicado primero) | 72 | 0.514 (37) | 0.375 (27) | +0.139 [−0.030, +0.306] |
| test (leido una vez) | 589 | 0.582 (343) | 0.460 (271) | +0.122 [+0.074, +0.171] |

El entrenamiento se detuvo a los 40 minutos de limite, tras 57 de 61 actualizaciones (912 ejemplos, 3 epocas). Tiempos reportados: base en lotes de 2, 1 ejecucion, 5.0 minutos; adaptador en lotes de 2, 2 ejecuciones, 50.7 minutos.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como referencia, un adaptador LoRA de 0.4 GB sobre un base de 8B en BF16 requiriria aproximadamente 16-18 GB de VRAM para inferencia; no es un dato confirmado por el autor.
- GPU recomendadas: no especificadas. Por tamano del base (8B), son razonables A100 40GB, H100, L40S o RTX 4090 (24 GB) con cuantizacion o sin ella; no es un dato publicado.
- Encaje en GPU consumer: posible en RTX 4090 (24 GB) si el base cabe en BF16 o con cuantizacion de 8/4 bits; no confirmado.
- Opciones de despliegue: el adaptador es de libreria `peft`; la model card no menciona vLLM, llama.cpp, Ollama ni TGI. La activacion depende de `alora_invocation_tokens`, por lo que el runtime debe soportar aLoRA o simular la invocacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (exact match, test ExCyTIn-Bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `barha/incident-answer-alora` | Adaptador 0.4 GB sobre base 8B | No disponible | 0.582 (n=589) | Apache 2.0 | Hugging Face |
| `ibm-granite/granite-4.1-8b` (base, restringido a JSON schema) | 8B | No disponible | 0.460 (n=589) | Apache 2.0 | Hugging Face |
| Otros modelos de la misma tarea | No disponibles en la informacion proporcionada | — | — | — | — |

## Limitaciones y advertencias

- Tarea extremadamente acotada: solo responde seleccionando un indice de entidad y devolviendo `{"entity": N}`. No es un asistente generalista.
- El intervalo de confianza del conjunto dev incluye el cero ([−0.030, +0.306]); la mejora solo es estadisticamente clara en el conjunto de test.
- El adaptador depende de la revision exacta del base (`1504002f650e656a0a3789d99574df12e3e94ed0`) y de los `alora_invocation_tokens`; usar otra revision o un runtime sin soporte aLoRA puede degradar o invalidar el resultado.
- Entrenado con datos de licencia CDLA-Permissive-2.0 (ExCyTIn-Bench); conviene revisar la compatibilidad con el uso comercial previsto, aunque la licencia del adaptador es Apache 2.0.
- Riesgo de alucinacion en la seleccion de entidad: el exact match de 0.582 implica que cerca del 42% de las respuestas en test no coinciden con la entidad correcta.
- Sin datos publicados de sesgos, idiomas soportados ni comportamiento fuera del dominio.
- El entrenamiento se corto por limite de tiempo (57 de 61 actualizaciones), por lo que el adaptador no ha completado el plan de epocas previsto.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/barha/incident-answer-alora
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Dataset ExCyTIn-Bench: https://huggingface.co/datasets/anandmudgerikar/excytin-bench (revision `8bc9ce1f`)
- Libreria PEFT: https://github.com/huggingface/peft
- Repositorio SecRL (MIT), mencionado en la model card: no disponible en los datos proporcionados
