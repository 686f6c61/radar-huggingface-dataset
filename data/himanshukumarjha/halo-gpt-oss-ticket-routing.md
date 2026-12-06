# HIMANSHUKUMARJHA/halo-gpt-oss-ticket-routing

## Resumen

Halo GPT-OSS ticket routing es un adaptador PEFT (LoRA) publicado por el usuario HIMANSHUKUMARJHA sobre el modelo base `openai/gpt-oss-20b`. Su proposito concreto es la clasificacion de tickets de soporte: dado un ticket de entrada, el adaptador genera un objeto JSON con exactamente dos cadenas, `queue` y `priority`, que indican la cola de atencion y la prioridad asignada. Fue entrenado para la competicion White Circle Halo, en la pista `ft-gpt-oss`.

El adaptador no contiene los pesos del modelo base (que queda congelado) y se distribuye como un delta LoRA de rango 16 y alpha 32, entrenado durante una sola epoca con semilla 27031 sobre el dataset sintetico `HIMANSHUKUMARJHA/halo-gpt-oss-ticket-routing`. El objetivo declarado por el autor es el ajuste fino eficiente en parametros para una tarea de enrutamiento acotada, con una metrica primaria de concordancia exacta en ambas etiquetas.

Es relevante como ejemplo reproducible de fine-tuning LoRA sobre un modelo de 20B con evaluacion pareada (base frente a adaptador, mismas semillas) y con un conjunto de regresion general separado. No obstante, se trata de un artefacto de competicion con cero descargas y sin pipeline declarado, por lo que su madurez para produccion es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `openai/gpt-oss-20b`; rango 16, alpha 32, dirigido a las proyecciones de atencion |
| Parametros totales | no disponible (el adaptador solo contiene el delta LoRA; el base congelado no se incluye) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del base `openai/gpt-oss-20b`, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de PEFT aplicado sobre las proyecciones de atencion de `openai/gpt-oss-20b`, revision `6cee5e81ee83917806bbde320786a8fb61efebee`. La receta Halo SFT emplea rango 16, alpha 32, una epoca y semilla 27031; el modelo base permanece congelado y no se distribuye. El entrenamiento se realizo sobre el dataset sintetico `HIMANSHUKUMARJHA/halo-gpt-oss-ticket-routing`, que segun el autor incluye procedencia de fuente y de profesor (teacher provenance), lo que sugiere generacion o destilacion de etiquetas a partir de un modelo mayor.

La evaluacion se diseno con semillas emparejadas (11, 29 y 47) entre base y adaptador, reportando la exactitud como media ± desviacion estandar muestral. La metrica primaria es la concordancia exacta en `queue` y `priority` simultaneamente. Ademas, se ejecuto un conjunto de regresion general de 24 items con un scorer congelado antes de la prueba, y se excluyo un conjunto de desarrollo previo de 12 prompts. No se documentan innovaciones arquitectonicas adicionales ni detalles sobre el volumen de tokens de entrenamiento.

## Capacidades

- Generacion de JSON estructurado con exactamente dos campos de cadena: `queue` y `priority`.
- Clasificacion y enrutamiento de tickets de soporte en ingles.
- Asignacion de prioridad dentro de la tarea de enrutamiento.
- Fine-tuning eficiente en parametros (LoRA) sobre un modelo base de 20B.
- Evaluacion pareada base frente a adaptador con semillas controladas.
- Capacidades generales heredadas del base `openai/gpt-oss-20b` (no evaluadas de forma exhaustiva por el autor).
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento especifico del adaptador.

## Casos de uso

- Triaje automatico de tickets de soporte: el adaptador recibe el texto de un ticket y devuelve `queue` y `priority` en JSON, lo que permite encaminarlo al equipo adecuado sin intervencion manual en un primer nivel.
- Preclasificacion en mesas de ayuda: integrado como paso previo a un sistema de ticketing, reduce el tiempo de asignacion al sugerir cola y prioridad que un agente humano revisa antes de confirmar.
- Enrutamiento por prioridad en colas de alta demanda: al estimar la prioridad, permite ordenar la cola de trabajo y priorizar incidencias criticas en funcion del volumen entrante.
- Generacion de etiquetas de entrenamiento: el adaptador puede usarse para preetiquetar grandes volumenes de tickets historicos y alimentar un clasificador supervisado posterior.
- Evaluacion de pipelines de fine-tuning: sirve como referencia reproducible de una receta LoRA con evaluacion pareada y conjunto de regresion, util para comparar estrategias de ajuste.
- Prototipado de asistentes de soporte: al devolver una salida JSON acotada, encaja en flujos que requieren validacion de esquema antes de actuar sobre el sistema de tickets.
- Investigacion sobre retencion de capacidades: el conjunto de regresion general de 24 prompts permite estudiar la degradacion o retencion de habilidades tras el ajuste.

## Benchmarks y rendimiento

| Dataset | Base | Adaptador |
|---|---:|---:|
| Enrutamiento held-out (80 tickets) | 75,42 % ± 5,64 pp | 85,83 % ± 1,91 pp |
| Regresion general fresca (24 prompts; automatizado) | 63,89 % ± 2,41 pp | 68,06 % ± 2,41 pp |

La exactitud se calcula como media ± desviacion estandar muestral sobre las semillas 11, 29 y 47. El scorer de la prueba de regresion se congelo antes de ejecutarla; el autor advierte que su exactitud de respuesta concisa puede rechazar respuestas correctas en otros formatos y no demuestra una retencion amplia de capacidades. El conjunto de desarrollo previo de 12 prompts queda excluido de estos resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion; depende del modelo base `openai/gpt-oss-20b` y de su cuantizacion, no del adaptador (que es un delta LoRA de rango 16).
- GPU recomendadas: no disponibles; el adaptador se aplica sobre un modelo de 20B, por lo que requiere el hardware necesario para servir ese base.
- Cabe en GPU de consumo: no disponible; depende de la cuantizacion del base.
- Opciones de despliegue: el adaptador es compatible con el ecosistema PEFT; el autor proporciona un script de evaluacion (`competition/ft_gpt_oss/eval.sh`) con soporte `--adapter` y `--paired`. No se documentan opciones de serving como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en enrutamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo GPT-OSS ticket routing (este adaptador) | LoRA r16 sobre base de 20B | no disponible | 85,83 % ± 1,91 pp (held-out, 80 tickets) | Apache 2.0 | Hugging Face, 0 descargas |
| `openai/gpt-oss-20b` (base sin ajustar) | 20B (segun denominacion) | no disponible | 75,42 % ± 5,64 pp (mismo held-out) | no disponible en la informacion | Hugging Face |
| Alternativas de enrutamiento de tickets de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es frente al modelo base con el que se entreno el adaptador. No se dispone de datos de otros adaptadores o modelos de enrutamiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Tarea sintetica en ingles: el autor advierte que no establece exactitud en un flujo real de ticketing.
- Requiere validar las respuestas contra el esquema permitido y revisar las decisiones de enrutamiento antes de usarlas en produccion.
- El conjunto de regresion general es pequeno (24 prompts) y el scorer congelado puede rechazar respuestas correctas en formatos distintos al conciso; no demuestra retencion amplia de capacidades.
- El adaptador no incluye el modelo base congelado; es necesario descargar `openai/gpt-oss-20b` en la revision indicada.
- Solo soporta ingles; no se documentan capacidades multilingues.
- Riesgo de alucinacion y de sesgos: no evaluado en la informacion disponible.
- Repositorio con cero descargas y cero likes, creado y actualizado el mismo dia; madurez y mantenimiento no contrastados.
- Licencia Apache 2.0 declarada, pero la licencia del modelo base debe verificarse por separado antes de uso comercial.
- Sin pipeline declarado ni datos de cuantizacion, latencia o throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HIMANSHUKUMARJHA/halo-gpt-oss-ticket-routing
- Dataset: https://huggingface.co/datasets/HIMANSHUKUMARJHA/halo-gpt-oss-ticket-routing
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Repositorio con receta y evaluacion (rama de submission): https://github.com/himanshu748/halo/tree/work-ft-gpt-oss/competition/ft_gpt_oss
