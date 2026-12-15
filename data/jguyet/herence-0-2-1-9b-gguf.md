# jguyet/herence-0.2.1-9b-gguf

## Resumen

Herence 0.2.1 (9B) es un modelo de lenguaje especializado en exploración de repositorios de código, desarrollado por el usuario jguyet como agente interno de la herramienta Coherence. Se trata de un fine-tune con LoRA del modelo base Qwen/Qwen3.5-9B (licencia Apache-2.0), destilado a partir de trazas generadas por el profesor MiMo-V2.6 Pro de Xiaomi. Su función es recorrer un repositorio en modo de solo lectura mediante tres herramientas (`Read`, `Grep`, `Glob`) y preparar una propuesta de cambio sin ejecutarla: qué archivos leer o modificar y qué reglas debe respetar el cambio.

El modelo se distribuye exclusivamente en formato GGUF cuantizado a Q4_K_M (5,8 GB) y está diseñado para ejecutarse íntegramente en la máquina del usuario con un consumo de RAM de hasta 10 GB, de modo que el código auditado no abandona el entorno local. La versión 0.2.1 es una vista previa que, frente a la 0.1, retiene 1,7 veces más restricciones, entra en bucle 3 veces menos y abre más archivos esenciales, sin ejecuciones fallidas.

Su relevancia actual radica en que aborda una tarea concreta y poco cubierta por modelos generalistas: la navegación de código orientada a agentes con presupuesto de memoria reducido, y lo hace con una licencia permisiva y un formato listo para despliegue local mediante llama-server o cualquier cliente compatible con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune LoRA sobre Qwen/Qwen3.5-9B) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `-c 131072` (128K) |
| Tipos de cuantizacion | Q4_K_M (única publicada) |
| Idiomas soportados | en, fr |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`herence-0.2.1-9b-q4_k_m.gguf`, 5,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y aplica una adaptación LoRA de rango 16 y escala 20 sobre los últimos 16 bloques del transformer. La adaptación se fusiona con el modelo base y posteriormente se cuantiza a Q4_K_M. El profesor utilizado para la destilación es MiMo-V2.6 Pro de Xiaomi (licencia MIT), ejecutado dentro del propio bucle de herramientas de Coherence.

Los datos de entrenamiento consisten en 584 trazas de agente (348 tareas) sobre 46 repositorios públicos con licencias permisivas, sin trazas procedentes de modelos propietarios. Las trazas se seleccionaron por calidad (las 2 mejores ejecuciones por tarea según restricciones retenidas, luego archivos esperados abiertos y finalmente concisión) y se filtraron por concisión (razonamiento de hasta 4.096 tokens por turno y hasta 6.000 por ejecución). El entrenamiento se realizó en PyTorch sobre una H200 durante 2 épocas (269 pasos, 98 minutos), con una pérdida de validación que descendió de 0,969 a 0,760. Solo se aprenden los turnos del asistente (razonamiento, llamadas a herramientas y respuesta final); las instrucciones y el contenido de los archivos quedan enmascarados.

## Capacidades

- Generación de texto orientada a tareas de agente, con razonamiento intermedio y respuesta final estructurada.
- Uso de herramientas (tool calling) restringido a tres funciones de solo lectura: `Read`, `Grep` y `Glob`.
- Exploración de repositorios de código y planificación de cambios: identificación de archivos a leer o modificar y de las restricciones que debe respetar el cambio.
- Razonamiento multi-paso dentro de un bucle de agente con control de bucles (6 % de ejecuciones con bucle en la evaluación).
- Capacidades multilingües limitadas a inglés y francés; el modelo fue entrenado con las instrucciones de Coherence, que piden respuestas en francés, por lo que otros idiomas o instrucciones pueden alterar su comportamiento.
- Compatibilidad con clientes OpenAI-compatible que soporten tool calling.
- Ejecución local con presupuesto de memoria reducido (hasta 10 GB de RAM).

## Casos de uso

- Auditoría de código en local: el modelo recorre un repositorio en solo lectura y prepara una propuesta de cambio sin ejecutarla, de modo que el código sensible no sale de la máquina del usuario gracias a su despliegue en GGUF Q4_K_M con hasta 10 GB de RAM.
- Integración en la herramienta Coherence: actúa como agente interno que explora el repositorio y produce el plan de cambio que después revisa un humano o un auditor.
- Evaluación de documentación frente a código: el modelo identifica qué archivos y reglas son relevantes para un cambio, lo que permite medir si la documentación de un proyecto guía correctamente a un agente.
- Asistente de navegación de código en entornos con restricciones de privacidad: al ejecutarse con llama-server en local, es adecuado para equipos que no pueden enviar código a servicios en la nube.
- Preparación de cambios en pipelines de revisión: el modelo genera la lista de archivos a modificar y las restricciones aplicables, que pueden alimentar un paso posterior de revisión o de generación de parches.
- Prototipado de agentes de solo lectura: sirve como componente base para construir flujos con `Read`, `Grep` y `Glob` en clientes compatibles con la API de OpenAI, con un coste de infraestructura bajo.
- Investigación sobre destilación de agentes: las trazas y la metodología publicadas permiten reproducir o comparar estrategias de destilación con profesor propietario y alumno abierto.

## Benchmarks y rendimiento

Evaluación interna sobre 4 repositorios públicos no vistos en entrenamiento (requests, zustand, fzf, bat), con el mismo juez de restricciones (Claude) para todos los brazos:

| Metrica | Herence 0.2.1 | Herence 0.1 | Qwen3.5-9B base | Teacher (MiMo-V2.6 Pro) | Claude (Sonnet 5.5) | Codex |
|---|---|---|---|---|---|---|
| Ejecuciones | 48 | 48 | 43 | 46 | 96 | 96 |
| Ejecuciones fallidas | 0 % | 0 % | 21 % | 9 % | 0 % | 0 % |
| Ejecuciones con bucle | 6 % | 19 % | 71 % | 7 % | 0 % | 1 % |
| Llamadas a herramientas por ejecución (media / mediana) | 14,3 / 14 | 11,8 / 10 | 24,3 / 25,5 | 14,0 / 13 | 9,1 / 8 | 7,8 / 7 |
| Archivos esenciales abiertos | 64 % | 56 % | 75 % | 74 % | 55 % | 64 % |
| Restricciones retenidas | 34 % | 20 % | 12 % | 68 % | 57 % | 57 % |
| Reglas escritas como código (menor es mejor) | 0 % | 0 % | 73 % | 0 % | 0 % | 1 % |

SWE-Explore (subconjunto de 60 tickets, arnés propio de Coherence, Q4_K_M en llama-server, 4 ejecuciones en paralelo, 600 s por ticket; un ticket agotado puntúa cero):

| Metrica | Qwen3.5-9B base | Herence 0.1 | Herence 0.2.1 |
|---|---|---|---|
| F1 (60 tickets) | 0,107 | 0,183 | 0,225 |
| HitReg (60 tickets) | 0,367 | 0,444 | 0,487 |
| HitFile (60 tickets) | 0,417 | 0,505 | 0,587 |
| Tickets agotados | 6 | 2 | 4 |
| F1, 35 tickets completados por todos los brazos | 0,151 | 0,207 | 0,246 |
| Recall / precision, mismos 35 tickets | 0,104 / 0,684 | 0,166 / 0,552 | 0,187 / 0,639 |

Criterios de aceptación declarados por el autor:

| Criterio | 0.1 | 0.2.1 |
|---|---|---|
| 1. Reglas escritas como código ≤ 5 % | sí (0 %) | sí (0 %) |
| 2. Llamadas a herramientas cercanas al profesor | sí | sí (mediana 14 frente a 13) |
| 3. Archivos esenciales abiertos ≥ base (75 %) | no (56 %) | no (64 %) |
| 4. Restricciones retenidas ≥ base (12 %) | sí (20 %) | sí (34 %) |
| 5. Bucles ≤ 5 % | no (19 %) | no, por poco (6 %) |
| 6. RAM ≤ 10 GB | sí | mismo despliegue y tamaño; no remedido |

Los resultados de SWE-Explore provienen de un subconjunto, un arnés distinto y un modelo cuantizado, por lo que no son directamente comparables con las puntuaciones publicadas con el benchmark.

## Requisitos de hardware

- VRAM/RAM estimada: hasta 10 GB de RAM según el autor para el despliegue con el archivo Q4_K_M de 5,8 GB.
- GPU recomendadas: no se especifican modelos concretos; el entrenamiento se realizó en una H200 y la evaluación con llama-server sobre una GPU no identificada.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; el tamaño de 5,8 GB en Q4_K_M es compatible con tarjetas de 8 GB o más, pero el autor no lo confirma.
- Opciones de despliegue: llama-server con `--jinja` y contexto de 131072, caché KV en q8_0 (`-ctk q8_0 -ctv q8_0`), flash attention activada (`-fa on`) y `--cache-ram 0`. Cualquier cliente compatible con la API de OpenAI y tool calling.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Herence 0.2.1 | 9B (base Qwen3.5-9B) | 128K en el ejemplo de despliegue | Restricciones retenidas 34 %; F1 SWE-Explore 0,225 | Apache-2.0 | GGUF Q4_K_M en Hugging Face |
| Qwen3.5-9B base | 9B | no disponible | Restricciones retenidas 12 %; F1 SWE-Explore 0,107 | Apache-2.0 | Hugging Face |
| MiMo-V2.6 Pro (profesor) | no disponible | no disponible | Restricciones retenidas 68 % | MIT | Hugging Face |
| Claude Sonnet 5.5 | no disponible | no disponible | Restricciones retenidas 57 % | propietaria | servicio en la nube |
| Codex | no disponible | no disponible | Restricciones retenidas 57 % | propietaria | servicio en la nube |

## Limitaciones y advertencias

- El contenido generado sigue por detrás del profesor: retiene el 34 % de las restricciones frente al 57 % de Claude y Codex y el 68 % del profesor. No debe usarse en solitario para juzgar la retención de restricciones.
- Solo está entrenado para el rol de lector (explorar el repositorio y preparar un cambio). En una primera prueba en la que también desempeñó los roles de auditor, autor de tareas y juez de Coherence, escribió tareas que a menudo revelaban la respuesta y cometió varios errores de documentación.
- El modelo fue entrenado con las instrucciones de Coherence, que piden respuestas en francés; otras instrucciones o idiomas pueden producir comportamientos distintos.
- La versión 0.2.1 es una vista previa y no cumple dos de los seis criterios de aceptación: archivos esenciales abiertos (64 % frente al 75 % del base) y bucles (6 % frente al objetivo de ≤ 5 %).
- Los resultados de SWE-Explore se obtuvieron sobre un subconjunto de 60 tickets, con arnés propio y modelo cuantizado, y no son directamente comparables con las puntuaciones oficiales del benchmark; una sola pasada deja un margen de varios puntos.
- SWE-Explore está licenciado bajo CC-BY-NC-ND 4.0 y sus tareas no se redistribuyen; los resultados se publican solo con fines de comparación en investigación.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B impone sus propias condiciones, que deben verificarse antes de producción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jguyet/herence-0.2.1-9b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Profesor de destilación: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL
- Benchmark SWE-Explore: https://github.com/Qiushao-E/SWE-Explore-Bench
