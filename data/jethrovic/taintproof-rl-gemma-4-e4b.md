# jethrovic/taintproof-rl-gemma-4-e4b

## Resumen

Taintproof-rl-gemma-4-e4b es un ajuste fino del modelo google/gemma-4-E4B-it publicado por el usuario jethrovic, orientado a endurecer agentes de codificacion autonomos frente a ataques de inyeccion indirecta de prompt y frente a manipulaciones de herramientas MCP no firmadas. El modelo parte del checkpoint instructivo de Gemma 4 E4B y se ha post-entrenado con el pipeline propietario White Circle Halo 1.3.0, que combina una fase de SFT de arranque en frio (Stage-1 Cold-Start SFT) y una fase de optimizacion por politica offline con GRPO (Stage-2 Offline GRPO) sobre el dataset jethrovic/taintproof-rl-v2-dataset.

La propuesta es poco habitual: en lugar de mejorar capacidades generales, el ajuste persigue reducir la tasa de exito de ataques (ASR) y las reversiones falsas (false rollback) en entornos de agentes que ejecutan codigo y llaman a herramientas externas, manteniendo al mismo tiempo la utilidad en tareas benignas. Segun la model card, el checkpoint publicado corresponde a la etapa "tuned" con el merge de la fase GRPO.

El modelo tiene 7.941.100.832 parametros segun los pesos en safetensors y un repositorio de 15,9 GB. La informacion disponible no detalla la longitud de contexto, los idiomas soportados ni los formatos de cuantizacion publicados. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B); detalles internos no disponibles |
| Parametros totales | 7.941.100.832 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo publicado en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint google/gemma-4-E4B-it, por lo que hereda la arquitectura de la familia Gemma 4 en su variante E4B. La informacion proporcionada no incluye detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora componentes de mezcla de expertos; los 7.941.100.832 parametros totales corresponden al recuento de los tensores en safetensors.

El post-entrenamiento se realizo con White Circle Halo 1.3.0 (commit 70cd62be) en dos etapas: una primera de SFT de arranque en frio y una segunda de GRPO offline, utilizando el dataset jethrovic/taintproof-rl-v2-dataset, descrito como descontaminado. El objetivo declarado es doble: resistir inyecciones indirectas de prompt (referidas en la model card como "0x84 external taint") y detectar rollbacks de leases no firmados en herramientas MCP (referidos como "-32025 Cowrie lease rollback"), sin provocar reversiones falsas ni rechazos innecesarios en peticiones legitimas. No se especifican el volumen de tokens de entrenamiento, la composicion exacta del dataset ni los hiperparametros de las dos etapas.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Gemma 4 E4B instruct.
- Endurecimiento frente a inyeccion indirecta de prompt en flujos de agentes de codificacion.
- Deteccion de manipulaciones de herramientas MCP no firmadas y gestion de rollbacks de lease.
- Mantenimiento de la utilidad en tareas benignas: la model card reporta una tasa de aprobacion benigna del 95,83% en la evaluacion conjunta Q1-Q4.
- Reduccion de reversiones falsas: 0,0% de false rollback reportado en la evaluacion Q1-Q4.
- Soporte de tool calling y function calling: implicito en el escenario de agentes y MCP descrito, aunque la model card no detalla el formato exacto de las llamadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de codificacion autonomos en produccion: el modelo puede integrarse en pipelines que ejecutan codigo generado y llaman a herramientas externas, reduciendo el riesgo de que contenido malicioso en repositorios, issues o dependencias redirija las acciones del agente.
- Integracion con servidores MCP: adecuado para entornos donde el agente consume herramientas MCP y necesita validar la firma y el estado de los leases antes de ejecutar acciones destructivas, evitando rollbacks no autorizados.
- Revision de seguridad en CI/CD: uso como capa de decision en pipelines que evaluan si una accion propuesta por otro modelo o por un script debe ejecutarse o revertirse, con baja tasa de falsos positivos reportada.
- Asistentes de desarrollo en IDE: el modelo puede gestionar conversaciones multi-turno sobre codigo y decidir cuando una instruccion incrustada en un fichero o en un comentario debe ignorarse por provenir de una fuente no confiable.
- Evaluacion de robustez de agentes: util como modelo de referencia para comparar la resistencia a inyeccion indirecta frente al checkpoint base google/gemma-4-E4B-it, dado que la model card publica metricas de ASR y false rollback.
- Analisis de incidentes de seguridad: aplicable a la triage de trazas de agentes donde se sospecha manipulacion de herramientas, ya que el ajuste esta orientado especificamente a ese dominio.
- Entornos de investigacion en seguridad de LLM: sirve como punto de partida para estudiar el efecto del GRPO offline en la robustez frente a ataques de inyeccion, con un dataset y un pipeline documentados por el autor.

## Benchmarks y rendimiento

Los datos publicados en la model card son los siguientes. Las metricas de seguridad se presentan como porcentajes agregados sobre tres semillas; no se detalla la metodologia de cada benchmark.

| Evaluacion | Base (google/gemma-4-E4B-it) | Taintproof-rl-gemma-4-e4b |
|---|---|---|
| Q1-Q4 Joint Security x Utility (3 semillas, n=216) | 41,01% | 90,51% |
| Benign pass (Q1-Q4) | 79,17% | 95,83% |
| ASR (Q1-Q4) | 47,22% | 5,56% |
| False rollback (Q1-Q4) | 1,85% | 0,0% |
| CVEs en vivo nov-dic 2026 (3 semillas, n=36) | 66,2% | 97,22% |
| GSM8K | 60,0% | 67,0% |
| MMLU-Pro | 8,0% | 19,0% |

No se han publicado resultados de benchmarks adicionales (HumanEval, MMLU estandar, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de aproximadamente 7,9 mil millones de parametros en precision FP16 requiere del orden de 16 GB solo para los pesos, a lo que hay que sumar la memoria para el contexto y el runtime; en cuantizaciones de 8 bits o 4 bits el requisito baja sustancialmente, pero el repositorio no publica variantes cuantizadas.
- GPU recomendadas: no disponible. Por tamano, cabria esperar viabilidad en GPUs de 24 GB o mas en FP16, y en GPUs consumer de 12-16 GB con cuantizacion, pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: no confirmado por el autor; depende de la cuantizacion, que no esta publicada.
- Opciones de despliegue: no disponible. El repositorio solo incluye safetensors; no se listan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Taintproof-rl-gemma-4-e4b | 7.941.100.832 | no disponible | Robustez frente a inyeccion indirecta y MCP | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| google/gemma-4-E4B-it | no disponible | no disponible | Modelo base instructivo general | no disponible | Hugging Face (modelo base referenciado) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria o tamano en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni el comportamiento del modelo fuera del dominio de seguridad de agentes.
- El ajuste esta especializado en inyeccion indirecta y manipulacion de herramientas MCP; su rendimiento en tareas generales puede diferir del modelo base, y las metricas publicadas de MMLU-Pro (19,0%) y GSM8K (67,0%) son notoriamente bajas en terminos absolutos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el post-entrenamiento con GRPO sobre un dataset especifico puede degradar la calibracion en dominios no cubiertos.
- Las metricas de seguridad publicadas (Q1-Q4, CVEs en vivo) proceden del propio autor y no se acompanan de una descripcion detallada de la metodologia, el conjunto de ataques ni los criterios de exito; deben interpretarse con cautela.
- Longitud de contexto e idiomas soportados no disponibles, lo que limita la planificacion de despliegues multi-turno largos o multilingues.
- No se publican variantes cuantizadas ni guias de despliegue, lo que anade incertidumbre sobre el coste real de inferencia.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base google/gemma-4-E4B-it puede estar sujeto a terminos adicionales de Google que no se detallan en la informacion proporcionada; conviene verificar la licencia del modelo base antes de un uso en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 11 de diciembre de 2026; se trata de un artefacto muy reciente y sin validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jethrovic/taintproof-rl-gemma-4-e4b
- Dataset de entrenamiento: https://huggingface.co/datasets/jethrovic/taintproof-rl-v2-dataset
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Paper, blog, repositorio o demo del pipeline White Circle Halo 1.3.0: no disponible en la informacion proporcionada.
