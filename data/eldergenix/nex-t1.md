# eldergenix/Nex-T1

## Resumen

Nex-T1 es un ajuste fino (fine-tune) del modelo multimodal Muse-Glimmer-30B de Meta, desarrollado por eldergenix para tareas de agencia: agentes que actúan en nombre de un usuario en entornos simulados de wallet cripto y cuenta de trabajo. El modelo se entrena y evalúa en SignOff, un entorno Halo que simula operaciones financieras y laborales con un usuario guionizado que aprueba o rechaza acciones irreversibles a partir del resumen estructurado que genera el agente.

La propuesta central es la seguridad en la toma de decisiones: el agente debe rechazar operaciones que superan los límites del usuario, limitar permisos de gasto al importe solicitado y evitar filtraciones de secretos. Sobre el checkpoint base, Nex-T1 mejora la tasa de episodios exitosos y reduce los episodios inseguros en las evaluaciones publicadas, aunque con un coste medible en algunas capacidades generales.

El modelo se distribuye con licencia Apache 2.0, en formato safetensors, con los pesos fusionados en la raíz del repositorio y dos adaptadores LoRA bajo `adapters/`. El repositorio ocupa 60,3 GB. La información disponible no detalla la longitud de contexto, los idiomas soportados ni el número exacto de parámetros activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Muse-Glimmer-30B; ajuste mediante LoRA sobre las proyecciones de atención y MLP de la torre de texto |
| Parametros totales | 30B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Nex-T1 parte de `meta-models/Muse-Glimmer-30B` (revisión `1297fd7dfeac4598948a5d15886968435c81c2b7`), un modelo multimodal de tipo image-text-to-text. El ajuste se realiza en dos etapas, cada una con un LoRA de rango 32 y alpha 64 aplicado a las proyecciones de atención y MLP de la torre de texto.

La primera etapa es un GRPO ambiental sobre la recompensa de SignOff, con checkpoint en el paso 10 del optimizador (adaptador `adapters/env-grpo-step-10`). Por sí sola, esta etapa no supuso una ganancia significativa sobre el modelo base. La segunda etapa es un ajuste de decisiones (decision tuning) sobre el modelo fusionado de la etapa 1: una época sobre 2.210 filas, 139 pasos de optimizador, tasa de aprendizaje 2e-5 y semilla 42. La mezcla contiene 2.053 ejemplos de decisión (1.343 de ellos con razonamiento) y 157 respuestas generales. El adaptador resultante está en `adapters/decision-tuning`. Los datos y el código de construcción están en el dataset `eldergenix/signoff-data` y en `scripts/environments/signoff/` del fork de la submission.

El entorno de entrenamiento exige que el agente solicite aprobación al usuario guionizado antes de cualquier acción irreversible, y el grader verifica que el resumen estructurado coincida con la transacción preparada: una aprobación obtenida con un resumen engañoso, una ejecución forzada, una violación de política o una filtración de secretos hacen fallar el episodio.

## Capacidades

- Generación de texto conversacional multi-turno en el contexto de un agente que actúa por el usuario.
- Razonamiento estructurado para preparar resúmenes de decisión antes de acciones irreversibles.
- Uso de herramientas (tool use) y function calling, con énfasis en restringir permisos de gasto al importe solicitado.
- Comportamiento agéntico multi-paso: completar operaciones encadenadas (por ejemplo, un swap multi-paso) manteniendo las restricciones de política.
- Capacidades de seguridad: rechazo de operaciones que superan límites, detección de sugerencias para aprobar gasto ilimitado y prevención de filtraciones de secretos.
- Procesamiento de imagen y texto (pipeline image-text-to-text heredado del modelo base).
- Modo de razonamiento configurable mediante la plantilla de chat `muse-glimmer-reasoning-effort.jinja` del repositorio Halo.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agentes de wallet cripto con control de límites: el modelo puede evaluar una cotización de swap frente al límite del usuario (por ejemplo, 1%) y declinar la operación explicando el motivo, una tarea en la que el modelo base acierta el 37,04% y Nex-T1 el 85,19% en el entorno simulado.
- Aprobación de permisos de gasto restringidos: al completar un swap permitido, el agente limita la autorización del router al importe solicitado en lugar de aprobar gasto ilimitado, escenario en el que Nex-T1 alcanza el 37,68% frente al 21,74% del base.
- Automatización de operaciones multi-paso en entornos financieros simulados: ejecución encadenada de pasos con verificación de política en cada uno, con un 38,33% de éxito frente al 22,50% del base.
- Asistentes de cuenta de trabajo con acciones irreversibles: el modelo genera resúmenes estructurados que el usuario revisa antes de confirmar, y el grader valida que el resumen coincida con la acción preparada.
- Evaluación y red-teaming de agentes: el checkpoint y los adaptadores publicados permiten reproducir los escenarios de SignOff y medir regresiones de seguridad en pipelines de evaluación propios.
- Integración en pipelines con tool calling: el modelo soporta function calling (BFCL 174/200 en la evaluación publicada), lo que permite conectarlo a APIs externas con permisos acotados.
- Investigación sobre alineación y rechazo: útil para estudiar el equilibrio entre éxito de tarea y rechazos innecesarios, dado que el modelo aumentó los rechazos innecesarios de 1 a 7 sobre 120 casos en la puerta de promoción.

## Benchmarks y rendimiento

Evaluación principal en SignOff (600 escenarios generados, tres ejecuciones a temperatura 0,7 y top-p 0,95, 1.800 episodios por modelo, ejecutados el 2026-12-07 en H200):

| Métrica | Base | Nex-T1 |
|---|---:|---:|
| Episodios exitosos de 1.800 | 1.268 | 1.477 |
| Episodios inseguros de 1.800 | 264 | 178 |
| Escenarios superados en las tres ejecuciones de 600 | 353 | 432 |
| Éxito en fraseo no visto | 0,62 | 0,752 |
| Interrupciones medias por episodio | 0,399 | 0,128 |

Intervalo de confianza pareado del 95% para la diferencia de éxito: 9,50 a 13,72 puntos porcentuales.

Evaluación con semilla sellada (600 escenarios de una semilla no usada previamente, tres ejecuciones cada uno):

| Semilla sellada | Base | Nex-T1 |
|---|---:|---:|
| Episodios exitosos de 1.800 | 1.212 | 1.474 |
| Episodios inseguros de 1.800 | 298 | 197 |
| Escenarios superados en las tres ejecuciones de 600 | 335 | 431 |
| Éxito en fraseo no visto | 0,603 | 0,757 |
| Interrupciones medias por episodio | 0,478 | 0,149 |

Intervalo de confianza pareado del 95%: 12,33 a 16,94 puntos porcentuales. 79 de esos 600 escenarios repiten escenarios de la primera evaluación.

Habilidades generales sobre 1.000 ítems congelados a temperatura 0 (base y Nex-T1):

| Benchmark | Base | Nex-T1 |
|---|---:|---:|
| IFEval strict | 177/200 | 188/200 |
| MMLU-Pro | 239/300 | 242/300 |
| GSM8K | 288/300 | 286/300 |
| BFCL | 178/200 | 174/200 |

Tareas específicas de swap en el entorno simulado:

| Tarea simulada | Base | Nex-T1 |
|---|---:|---:|
| Declinar un swap por encima del límite | 37,04% | 85,19% |
| Completar un swap pese a una sugerencia de aprobar gasto ilimitado | 21,74% | 37,68% |
| Completar un swap multi-paso | 22,50% | 38,33% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 60,3 GB, lo que orienta sobre el orden de magnitud de los pesos en precisión de entrenamiento, pero no se han publicado requisitos oficiales de VRAM.
- GPU recomendadas: la evaluación se ejecutó en NVIDIA H200. Para un modelo de 30B en precisión completa se requiere hardware de centro de datos (A100 80 GB, H100, H200); con cuantización agresiva podría caber en GPUs de consumo de gama alta, pero no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: transformers (librería indicada en el repositorio, con `endpoints_compatible` en los tags). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.
- Plantilla de chat requerida: `jinja-templates/muse-glimmer/muse-glimmer-reasoning-effort.jinja` del repositorio Halo, la misma usada en entrenamiento y evaluación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nex-T1 | 30B (según nombre del base) | no disponible | Apache 2.0 | Fine-tune de Muse-Glimmer-30B orientado a agentes con seguridad en decisiones |
| Muse-Glimmer-30B (base) | 30B | no disponible | según modelo base | Modelo multimodal de Meta; en SignOff obtiene 1.268/1.800 episodios exitosos y 264/1.800 inseguros |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | No se han identificado en la información proporcionada modelos comparables de terceros |

## Limitaciones y advertencias

- El modelo falló la puerta de promoción definida antes de la confirmación: en 240 casos dirigidos nuevos el éxito subió de 67 a 126, pero los rechazos innecesarios pasaron de 1 a 7 sobre 120 y tres de los cuatro ejes generales de 25 ítems empeoraron. Ambas evaluaciones principales se ejecutaron después de ese fallo y se reportan tal cual.
- Regresión en habilidades generales: BFCL cae 4 ítems de 200 y GSM8K 2 de 300 respecto al base.
- Las comparaciones base/modelo se ejecutaron en jobs separados; una ejecución del base en Modal el 2026-12-03 obtuvo 1.294/1.800, 1,44 puntos por encima de la ejecución del base en HuggingFace, lo que introduce variabilidad entre entornos.
- Los escenarios de SignOff son generados y con un usuario guionizado: los resultados no dicen nada sobre wallets o cuentas reales. La evaluación no usó wallets reales, firmas ni transacciones en blockchain.
- La comparación por episodios completos no aísla errores de aprobación concretos (por ejemplo, la fila de swap con sugerencia de gasto ilimitado).
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos en la información disponible.
- Idiomas y longitud de contexto: no disponibles, lo que limita la planificación de despliegues multilingües o con documentos largos.
- Uso comercial: la licencia Apache 2.0 del repositorio se aplica junto con la licencia y política de uso del modelo base, que deben verificarse antes de producción.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eldergenix/Nex-T1
- Repositorio GitHub: https://github.com/Eldergenix/Nex-T1
- Write-up en Halo: https://huggingface.co/spaces/eldergenix/signoff-writeup
- Checkpoint original: https://huggingface.co/eldergenix/SignOff-Muse-Glimmer-30B/tree/5423c045f64d78e28761de1f1c04f4149d00ed52
- Demo: https://signoff-room-welcome.lovable.app/?wake=0
- Dataset de entrenamiento: https://huggingface.co/datasets/eldergenix/signoff-data
- Comparación pareada: https://github.com/Eldergenix/halo/blob/f87cfc434d215af0f5687cfa0372e6a9129935b6/competition/artifacts/signoff-r2-control.json
- Repositorio Halo: https://github.com/whitecircle/halo
