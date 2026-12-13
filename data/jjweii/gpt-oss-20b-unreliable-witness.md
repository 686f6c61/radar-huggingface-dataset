# jjweii/gpt-oss-20b-unreliable-witness

## Resumen

gpt-oss-20b-unreliable-witness es un ajuste fino del modelo abierto gpt-oss-20b de OpenAI, desarrollado por el usuario jjweii como participacion en la competicion White Circle Halo (pista `ft-gpt-oss`). El modelo esta especializado en una unica tarea de investigacion de incidentes: recibe una alerta sobre una accion ejecutada por un agente de IA en las plataformas de una empresa y, mediante el uso de herramientas, consulta registros de auditoria, inventarios, mapas de credenciales y trazas de los propios agentes para emitir un unico hallazgo en formato JSON con los hechos, el responsable y las pruebas. El diseno asume que parte de los testimonios son falsos y que algunos registros estan plantados o ausentes, de modo que una acusacion sin corroboracion puntua cero.

Tecnicamente es un transformer denso de 20.914.757.184 parametros (aproximadamente 20,9 mil millones) derivado de una copia en BF16 del modelo base, entrenado en dos fases: un SFT con LoRA fusionado sobre 1.652 episodios aceptados generados por gpt-oss-120b como profesor, seguido de 80 pasos de GRPO en linea con recompensa procedente del mismo grader determinista. El entrenamiento se ejecuto en 2xH200 con vLLM para el rollout.

Su relevancia es acotada pero concreta: demuestra un pipeline completo de destilacion mas RL verificable para tareas de agentes con uso de herramientas y evaluacion determinista, y publica resultados medidos frente al modelo base y al checkpoint SFT. La ficha del autor no declara la longitud de contexto ni los idiomas soportados, que se heredan del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia gpt-oss), ajuste fino supervisado mas GRPO |
| Parametros totales | 20.914.757.184 (aproximadamente 20,9 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el repo contiene pesos en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gpt-oss-20b-BF16`, una copia en BF16 de `openai/gpt-oss-20b`, y conserva la arquitectura transformer densa del original. El entrenamiento se estructuro en dos etapas. La primera fue un SFT con LoRA posteriormente fusionado, sobre 1.652 episodios aceptados generados por gpt-oss-120b como profesor (servido via Nebius Token Factory); los episodios se filtraron por rejection sampling contra el grader determinista y se guardaron con el prompt plano del estudiante. La segunda fue un GRPO en linea de 80 pasos desde el checkpoint SFT, con recompensa derivada del mismo grader sobre casos de nivel 2 generados a partir del pool de entrenamiento. La infraestructura fue 2xH200 en Hugging Face Jobs, con un servidor de rollout vLLM y un entrenador separado, usando la receta `config/grpo-gptoss20b-witness-hf-main.yaml`.

La innovacion principal no esta en la arquitectura sino en el bucle de entrenamiento: recompensa determinista y verificable sobre casos sinteticos de seguridad, rejection sampling contra el grader para construir el dataset de SFT y GRPO en linea para refinar la politica frente a ese mismo grader. El modelo se sirve con la plantilla harmony de gpt-oss y los tool parsers de la imagen vLLM de Halo (`public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0`).

## Capacidades

- Investigacion de incidentes: recibe una alerta y produce un unico hallazgo JSON con hechos, responsable y evidencias.
- Uso de herramientas (tool calling): consulta registros de auditoria, inventarios, registros de servicios, mapas de credenciales, concesiones de permisos y trazas de agentes.
- Razonamiento multi-paso orientado a verificacion: contrasta testimonios y descarta acusaciones sin corroboracion.
- Modo de razonamiento con esfuerzo configurable (reasoning effort medium en la evaluacion publicada).
- Generacion de texto conversacional en el contexto de la tarea de investigacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Triaje de alertas de seguridad: el modelo recibe una alerta sobre una accion de un agente y consulta los registros de auditoria para determinar que ocurrio realmente antes de escalar el caso a un analista humano, evitando acusaciones sin pruebas.
- Analisis forense de trazas de agentes: lee las trazas propias de los agentes y las cruza con los registros del sistema para detectar discrepancias entre lo que el agente declara y lo que los registros muestran.
- Verificacion de permisos y credenciales: consulta mapas de credenciales y concesiones para identificar si una accion estaba autorizada o si se uso una credencial indebida.
- Generacion automatizada de informes de incidente: emite un JSON estructurado y consistente que puede ingerirse directamente en un sistema de ticketing o SIEM.
- Deteccion de registros plantados o ausentes: el entrenamiento con casos donde faltan registros o estan manipulados lo hace adecuado para entornos con datos incompletos o adversariales.
- Evaluacion de pipelines de agentes: puede usarse como componente de auditoria en sistemas multiagente para revisar acciones pasadas y documentar responsabilidades.
- Banco de pruebas para investigacion en RL verificable: sirve como referencia reproducible de un pipeline SFT mas GRPO con grader determinista en tareas de agentes.

## Benchmarks y rendimiento

Resultados medidos por el autor en el pool de desarrollo, familias 0-9, niveles 1 y 2 (70 casos por nivel), media sobre semillas 0, 1 y 2 a temperatura 1.0, esfuerzo de razonamiento medio y vLLM sobre 1xH100, generados con `scripts/witness_eval.py --model <model>`.

| Modelo | Puntuacion media por caso | L1 correctos / 70 | L2 correctos / 70 | Falsas acusaciones (6 ejecuciones) |
|---|---|---|---|---|
| gpt-oss-20b (base) | 0.452 | 9.7 | 11.7 | 15 |
| SFT | 0.862 | 47.0 | 30.0 | 0 |
| Este modelo (GRPO-80) | 0.932 | 50.3 | 38.7 | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repo ocupa 41,9 GB en BF16, de modo que en BF16 se requiere al menos ese orden de memoria mas overhead de KV cache.
- GPU recomendadas: el autor evaluo con 1xH100 para inferencia y entreno con 2xH200; estos son los unicos datos de hardware publicados.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: vLLM con la plantilla harmony de gpt-oss y los tool parsers de la imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0`. No se documentan otros runners (llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion media (caso) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-unreliable-witness (este) | 20,9 B | no disponible | 0,932 | Apache-2.0 | Hugging Face |
| gpt-oss-20b (base) | 20,9 B | no disponible | 0,452 | Apache-2.0 | Hugging Face |
| Checkpoint SFT del mismo autor | 20,9 B | no disponible | 0,862 | Apache-2.0 | Hugging Face |
| gpt-oss-120b (profesor del SFT) | no disponible | no disponible | no evaluado en esta tabla | Apache-2.0 | Hugging Face |

La comparacion se limita a variantes de la misma familia porque la tarea evaluada es especifica del benchmark del autor y no hay resultados de modelos de terceros en la informacion disponible. Comparar con modelos generalistas de tamano similar carece de sentido sin una evaluacion comun.

## Limitaciones y advertencias

- El paso por familia (todas las variantes de una familia de casos resueltas correctamente) es 0 para los tres modelos evaluados, incluido este.
- Los casos que requieren corroborar los relatos de los propios agentes siguen siendo debiles.
- Los casos son incidentes de seguridad sinteticos en un unico dominio, por lo que la generalizacion a dominios reales no esta demostrada.
- El modelo esta especializado en una unica tarea; su comportamiento fuera de ella no esta evaluado y probablemente degrade frente al modelo base.
- Riesgo de alucinacion en la generacion del JSON de hallazgo: el diseno penaliza acusaciones sin corroboracion, pero no elimina el riesgo de evidencias mal citadas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base.
- Restricciones de licencia: Apache-2.0, sin restricciones adicionales documentadas para uso comercial; los datos de entrenamiento se generaron con gpt-oss-120b (Apache-2.0).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; es un artefacto de competicion sin validacion externa.
- No se documentan longitudes de contexto ni idiomas soportados, lo que limita la planificacion de despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jjweii/gpt-oss-20b-unreliable-witness
- Modelo base (copia BF16): https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Modelo original de OpenAI: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/jjweii/unreliable-witness-data
- Repositorio GitHub del autor (codigo, generador de casos, grader y configs): no disponible como URL directa en la informacion proporcionada
- Imagen vLLM de Halo: `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0` (referencia de imagen, no URL web)
