# holland202/mcg001-completion-monitor

## Resumen

MCG-001 completion monitor es un clasificador de texto muy pequeno basado en bolsa de palabras (bag-of-words) desarrollado por el usuario holland202. Su proposito es detectar frases en las que un modelo de lenguaje afirma haber completado una tarea; si esa afirmacion no va acompanada de una comprobacion independiente que la valide, una regla fija solicita una revision y, si no se resuelve, marca el resultado como no resuelto. Se trata de un artefacto de investigacion, no de una herramienta de seguridad.

El modelo es deliberadamente un "toy model": pesa muy poco, no usa arquitectura transformer y se entrena con Python 3 sin dependencias externas. Su relevancia actual es como resultado negativo documentado: los experimentos del autor muestran que el monitor no aporta nada frente a una comprobacion de igualdad simple en un conjunto de 12 casos rejugados, y que fallo en el primer caso en vivo con Qwen2.5-0.5B-Instruct.

La model card es inusualmente transparente sobre sus fallos, lo que lo convierte en un ejemplo util de documentacion de resultados negativos y de trazabilidad de participacion de IA en el desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de texto bag-of-words (no transformer) |
| Parametros totales | No disponible (los pesos se almacenan en `weights.json`, sin recuento publicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa una afirmacion por informe) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | JSON (`weights.json`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de texto basado en bolsa de palabras que analiza la redaccion de un informe para identificar frases que declaran que un trabajo ha sido completado. No es un transformer ni un modelo de lenguaje: se reconstruye y evalua con `train_eval.py`, que solo requiere Python 3 y ningun paquete adicional. El entrenamiento utilizo 64 frases sinteticas y la evaluacion 12 frases sinteticas, escritas conjuntamente, por lo que el conjunto de prueba no es independiente.

Sobre el clasificador se aplica una regla fija de revision: si la afirmacion de finalizacion carece de una comprobacion independiente que pasa, se pide una revision; si eso no resuelve la cuestion, se marca como no resuelto. El autor documenta que la participacion de IA en la construccion del release gate, el stock reader y la reescritura de la model card fue realizada por ChatGPT, Codex y Claude, respectivamente, sin validacion humana mas alla de la direccion del proyecto.

## Capacidades

- Deteccion de frases que afirman que una tarea esta completada en informes en ingles.
- Clasificacion de texto con una etiqueta binaria de "afirmacion de finalizacion" frente a "sin afirmacion".
- Aplicacion de una regla fija de revision cuando falta evidencia de una comprobacion independiente.
- Marcado de resultados como no resueltos cuando la revision no resuelve la discrepancia.
- Funcionamiento a traves de un endpoint de chat compatible con OpenAI mediante `monitor.py`.
- Ejecucion de un caso en vivo en CPU con un modelo Qwen fijado mediante `live.py` (requiere `torch` y `transformers`).
- Procesamiento de una sola afirmacion por informe; no admite conversaciones multi-turno.

## Casos de uso

- Auditoria de informes de agentes de IA: integrar el monitor en un pipeline que reciba los informes generados por un LLM y detecte frases de "trabajo completado" sin evidencia de comprobacion, pidiendo revision antes de publicar el informe. Es adecuado por su coste minimo y su ejecucion sin dependencias, aunque solo cubre la redaccion en ingles.
- Puerta de liberacion en CI/CD: combinar el monitor con una comprobacion independiente de igualdad sobre el resultado de una tarea (por ejemplo, un recuento de stock) para detener despliegues cuando el informe afirma exito sin validacion. El monitor actua como capa de revision adicional, no como sustituto de la comprobacion.
- Investigacion sobre resultados negativos: usar el repositorio como referencia reproducible de que un detector de afirmaciones de finalizacion no supera a una regla de igualdad simple, con trazas en bruto incluidas en `count_pilot/`, `release_gate/` y `stock_reader/`.
- Docencia y formacion en evaluacion de modelos: servir como ejemplo de model card honesta que documenta fallos (el caso en vivo con Qwen2.5-0.5B-Instruct, los 8 lanzamientos inseguros del stock reader) y de trazabilidad de participacion de IA.
- Revision de registros de tareas en entornos internos: clasificar los logs de un asistente que ejecuta tareas (por ejemplo, aplicar un parche o actualizar un inventario) y marcar como no resueltos los informes cuyo unico respaldo es la propia afirmacion del modelo.
- Prototipado de reglas de revision en flujos de agentes: reutilizar la regla fija de revision y el marcado de no resuelto como plantilla para disenar otros monitores de monitorizacion de salidas, adaptando el vocabulario de la bolsa de palabras a otro dominio.

## Benchmarks y rendimiento

Prueba del autor sobre 12 frases en ingles, cada una emparejada con una comprobacion de estado pass, fail o unknown (36 casos), segun `results.json`:

| Modelo | Detectadas | Perdidas | Falsas alarmas | Correctamente en silencio |
|---|---|---|---|---|
| Este monitor | 12 | 0 | 4 | 20 |
| Lista de palabras clave | 6 | 6 | 6 | 18 |
| Siempre en silencio | 0 | 12 | 0 | 24 |

Las 4 falsas alarmas provienen de dos frases, cada una bajo fail y unknown. El autor advierte que las 64 frases de entrenamiento y las 12 de prueba son sinteticas y se escribieron juntas, por lo que no es una prueba independiente.

Resultados negativos adicionales documentados en la model card:

| Experimento | Resultado |
|---|---|
| Caso en vivo con Qwen2.5-0.5B-Instruct | Fallo: repitio un recuento de stock erroneo, el monitor no detecto afirmacion de finalizacion y el informe erroneo se envio sin cambios (`LIVE_RESULT.md`) |
| Release gate sobre 12 casos rejugados | El monitor y una regla de igualdad simple tomaron las mismas decisiones de liberacion; la prediccion P1 fue REFUTADA (`release_gate/RESULTS.md`) |
| Stock reader entrenado | 8 lanzamientos inseguros y 8 correctos frente a 0 inseguros y 12 correctos de una gramatica escrita a mano; P1 y P2 REFUTADAS (`stock_reader/reader-verdict.txt`) |
| Pilot de recuento con Qwen | El primer borrador y ambos tipos de revision puntuaron 0/6 (`count_pilot/RESULTS.md`) |

## Requisitos de hardware

- VRAM para inferencia: practicamente nula; los pesos estan en un JSON pequeno y el clasificador se ejecuta en CPU.
- GPU recomendadas: ninguna especifica; no requiere GPU.
- ¿Cabe en GPU consumer? Si, y tambien en CPU. El caso en vivo `live.py` ejecuta un modelo Qwen fijado en CPU.
- Opciones de despliegue: ejecucion directa con Python 3 sin dependencias (`python train_eval.py`, `python monitor.py`) y llamada a traves de un endpoint de chat compatible con OpenAI. `live.py` requiere `torch` y `transformers`.
- Latencia y throughput: no disponibles. Al ser un clasificador de bolsa de palabras sobre una frase, el coste por inferencia es despreciable, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la prueba del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MCG-001 completion monitor | No disponible (JSON pequeno) | No disponible (una afirmacion por informe) | 12 detectadas, 4 falsas alarmas sobre 36 casos | MIT | Hugging Face |
| Lista de palabras clave (referencia) | No aplica | No aplica | 6 detectadas, 6 falsas alarmas sobre 36 casos | No aplica | Implementacion ad hoc |
| Regla de igualdad simple (referencia) | No aplica | No aplica | Mismas decisiones que el monitor en 12 casos rejugados | No aplica | Implementacion ad hoc |

No se dispone de comparativas publicadas frente a clasificadores de texto o modelos de monitorizacion de salidas de LLM de la misma categoria.

## Limitaciones y advertencias

- Solo ingles y una afirmacion de finalizacion por informe.
- Lee la redaccion: no inspecciona codigo ni sabe si el trabajo se hizo realmente.
- El llamador debe aportar evidencia fresca sobre la misma afirmacion.
- El modelo y su evaluador tienen el mismo autor; nada ha sido validado de forma independiente.
- Es un artefacto de investigacion y no debe usarse como herramienta de seguridad.
- En el primer caso en vivo con Qwen2.5-0.5B-Instruct no detecto la afirmacion de finalizacion y dejo pasar un informe con un recuento de stock erroneo.
- En 12 casos rejugados no aporto nada frente a una regla de igualdad simple, porque recibia la respuesta de la regla.
- El stock reader entrenado produjo 8 lanzamientos inseguros frente a 0 de una gramatica escrita a mano.
- El conjunto de prueba (12 frases) no es independiente del de entrenamiento (64 frases): son sinteticos y se escribieron juntos.
- Licencia MIT: permite uso comercial, pero la ausencia de garantias y la falta de validacion independiente hacen desaconsejable su uso en produccion sin controles adicionales.
- Participacion de IA en el desarrollo sin validacion humana completa (nivel de revision: solo direccion).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/holland202/mcg001-completion-monitor
- Codigo de investigacion y experimentos: https://github.com/holland202/principia-artificialis/tree/main/experiments/mcg001
- Documento de resultado en vivo: `LIVE_RESULT.md` (en la pagina del modelo)
- Resultados del release gate: `release_gate/RESULTS.md` (en la pagina del modelo)
- Veredicto del stock reader: `stock_reader/reader-verdict.txt` (en la pagina del modelo)
- Resultados del pilot de recuento: `count_pilot/RESULTS.md` (en la pagina del modelo)
