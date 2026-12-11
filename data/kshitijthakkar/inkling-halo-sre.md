# kshitijthakkar/inkling-halo-sre

## Resumen

inkling-halo-sre es un adaptador LoRA sobre el modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario kshitijthakkar para la competición White Circle Halo (pista `ft-inkling`). El adaptador está especializado en análisis de causa raíz (RCA, root-cause analysis) de incidentes en entornos de site reliability engineering (SRE). El problema que aborda es la identificación automática del servicio afectado y del tipo de fallo a partir de descripciones de incidentes y telemetría asociada.

El adaptador se entrena mediante self-distillation SFT: el propio modelo base genera respuestas correctas con una guía de firmas de fallo inyectada en el prompt, y luego se entrena sobre esas respuestas sin la guía presente. El adaptador LoRA se aplica únicamente a las proyecciones de atención del modelo base.

La relevancia del modelo reside en su enfoque de bajo coste (611 filas de entrenamiento, 3 épocas) y en la mejora medida de +3,5 puntos porcentuales en precisión estricta sobre el modelo base en 410 ítems de evaluación, con un intervalo de confianza del 95% de [+1,2, +5,9]. La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors compatible con PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base thinkingmachines/Inkling-2-Mini); el adaptador modifica las proyecciones de atención |
| Parametros totales | no disponible (depende del modelo base; el adaptador LoRA añade un numero reducido de parametros no especificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el modelo base no especifica contexto en la informacion proporcionada; en evaluacion se generaron hasta 4096 tokens nuevos) |
| Tipos de cuantizacion | no disponible (el adaptador se sirve como LoRA exacto en vLLM; el modelo base admitiria las cuantizaciones propias de su arquitectura) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado exclusivamente a las proyecciones de atención del modelo base thinkingmachines/Inkling-2-Mini. Se entrena con la herramienta Halo mediante self-distillation SFT. El proceso consta de cuatro pasos: primero se redacta una breve guía de firmas de fallo por benchmark a partir únicamente de ítems de entrenamiento y se valida con un A/B sobre esos mismos ítems; después el modelo base muestrea 4 respuestas por ítem de entrenamiento con la guía en el prompt, conservando turnos completos (razonamiento y respuesta, con tokens especiales intactos); a continuación se selecciona el turno correcto más corto de cada ítem, solo para ítems acertados al menos 2 de 4 veces, se eliminan las referencias explícitas a la guía y la guía nunca aparece en una fila de entrenamiento; finalmente se aplica LoRA SFT sobre las proyecciones de atención con Halo, 611 filas y 3 épocas, eligiendo la época sobre una porción reservada de los ítems de entrenamiento (nunca sobre evaluación).

Los datos de entrenamiento son 611 filas del subconjunto `sft_selfdistill`, con todas las respuestas escritas por el modelo base. La composición es: 415 filas sintéticas de GenAI-ops (generador en el repositorio de código), 196 filas de RCAEval (Pham et al., WWW 2025, licencia MIT) y 0 filas de OpenRCA (Xu et al., ICLR 2025; código MIT, datos según sus autores). El dataset también contiene material previo no usado en este adaptador (respuestas del profesor, ítems de ORCA-bench y filas derivadas de ITBench). No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional orientada a análisis de causa raíz de incidentes.
- Identificación del servicio afectado y del tipo de fallo en descripciones de incidentes (RCAEval y OpenRCA).
- Razonamiento multi-paso con modo de razonamiento (se evaluó con `reasoning_effort=low`).
- Generación de respuestas con estructura de campos evaluables (servicio, tipo de fallo, puntos de puntuación de OpenRCA).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidad especial: adaptador LoRA servible como adaptador exacto en vLLM junto al modelo base en el mismo motor.

## Casos de uso

- Triaje automático de incidentes en producción: el adaptador recibe una descripción de incidente y devuelve el servicio afectado y el tipo de fallo, lo que permite enrutar la alerta al equipo correcto sin intervención humana. Es adecuado porque se entrenó específicamente para esa tarea sobre datos de RCAEval y GenAI-ops.
- Asistencia a guardias de SRE: integrado en un chatbot interno, el modelo puede sugerir la causa raíz probable de una alerta y el servicio implicado, reduciendo el tiempo medio de diagnóstico en incidentes de familias de fallo vistas en entrenamiento (mejora de +14,4 puntos en familias in-distribution de GenAI-ops).
- Post-mortem asistido: el modelo genera un borrador estructurado con servicio y tipo de fallo a partir de la telemetría y los logs resumidos, que el equipo revisa y completa.
- Clasificación de tickets de operaciones: dado un ticket con síntomas, el adaptador etiqueta el servicio y la categoría de fallo para alimentar sistemas de gestión de incidencias.
- Evaluación comparativa de modelos de RCA: sirve como referencia de adaptador LoRA de bajo coste (611 filas, 3 épocas) para medir la ganancia de self-distillation frente al modelo base en pipelines de evaluación propios.
- Despliegue en infraestructura existente con vLLM: al ser un adaptador LoRA exacto, se puede servir junto al modelo base en el mismo motor, lo que permite alternar entre respuestas base y especializadas sin duplicar el despliegue.

## Benchmarks y rendimiento

Precisión estricta (un ítem cuenta solo si todos los campos solicitados son correctos). 410 ítems de evaluación, semillas [0, 1, 2], `reasoning_effort=low`, hasta 4096 tokens nuevos, temperatura 0,6, backend vLLM.

| Benchmark / split | Items | Base estricta (%) | Adaptador estricta (%) |
|---|---|---|---|
| Global | 410 | 46,3 ± 1,0 | 49,8 ± 1,1 |
| genaiops/eval_heldout_family | 74 | 81,1 | 84,7 |
| genaiops/eval_in_dist | 74 | 73,0 | 87,4 |
| openrca/eval_heldout_system | 80 | 16,7 | 18,3 |
| openrca/eval_in_dist | 30 | 13,3 | 16,7 |
| rcaeval/eval_heldout_system | 79 | 34,6 | 32,5 |
| rcaeval/eval_in_dist | 73 | 42,5 | 42,9 |

Comparación pareada (misma semilla, mismo servidor vLLM, 410 ítems x semillas 0, 1, 2; intervalo de confianza del 95% por bootstrap pareado a nivel de ítem):

| Benchmark (items) | Base | Adaptador | Diferencia (puntos) | IC 95% |
|---|---|---|---|---|
| Todos (410) | 46,3 | 49,8 | +3,5 | [+1,2, +5,9] |
| GenAI-ops (148) | 77,0 | 86,0 | +9,0 | [+4,7, +13,5] |
| GenAI-ops, familias in-distribution (74) | 73,0 | 87,4 | +14,4 | [+7,7, +21,6] |
| GenAI-ops, familia held-out (74) | 81,1 | 84,7 | +3,6 | [-1,8, +8,6] |
| OpenRCA (110) | 15,8 | 17,9 | +2,1 | [-0,9, +5,8] |
| RCAEval (152) | 38,4 | 37,5 | -0,9 | [-4,6, +2,9] |

Respuestas truncadas en el límite de 4096 tokens: base 0,4%, adaptador 0,9%. Los splits `heldout_system` corresponden a sistemas nunca vistos en entrenamiento (RCAEval Train Ticket, OpenRCA Market). En los dos benchmarks públicos juntos (RCAEval y OpenRCA, 262 ítems) la precisión estricta pasa de 28,9% a 29,3%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base thinkingmachines/Inkling-2-Mini, cuyos requisitos no se detallan en la información proporcionada.
- GPU recomendadas: no disponible para el modelo base; en la evaluación se usó el backend vLLM, que requiere GPU con memoria suficiente para el modelo base.
- ¿Cabe en GPU de consumo? no disponible (depende del tamaño y cuantización del modelo base).
- Opciones de despliegue: vLLM (usado en la evaluación, sirviendo base y adaptador como LoRA exacto en el mismo motor); transformers (usado en el script `run_eval.sh`); PEFT para carga del adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento en RCA (estricta) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inkling-halo-sre (este adaptador) | LoRA sobre Inkling-2-Mini | no disponible | 49,8% global (410 ítems) | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | Transformer | no disponible | 46,3% global (410 ítems) | no disponible en la información | Hugging Face |
| Alternativas de RCA especializadas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros adaptadores o modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La mayor parte de la ganancia se concentra en GenAI-ops, y especialmente en las familias in-distribution (+14,4 puntos); en la familia held-out la mejora es menor (+3,6) y no significativa por sí sola (IC [-1,8, +8,6]).
- RCAEval no mejora: las ganancias guiadas en fallos de disco y pérdida de paquetes no se transfirieron desde 18-28 filas de entrenamiento (diferencia de -0,9 puntos, IC [-4,6, +2,9]).
- El adaptador no tiene filas de entrenamiento de OpenRCA; el cambio en OpenRCA está dentro del ruido (IC [-0,9, +5,8]).
- En los dos benchmarks públicos juntos (RCAEval y OpenRCA, 262 ítems) la precisión estricta apenas pasa de 28,9% a 29,3%, lo que limita su uso en esos dominios.
- Riesgo de alucinación: no evaluado explícitamente en la información proporcionada; el modelo genera servicio y tipo de fallo, y un error en cualquiera de los campos invalida el ítem en la métrica estricta.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles; el modelo base no declara idiomas soportados en la información proporcionada.
- Restricciones de licencia: Apache 2.0 para el adaptador; deben respetarse las licencias de los datos de entrenamiento (RCAEval MIT, OpenRCA según sus autores) y la licencia del modelo base.
- Caveat de producción: el adaptador se validó con `reasoning_effort=low`, temperatura 0,6 y hasta 4096 tokens nuevos; el 0,9% de respuestas se truncaron en ese límite. El script de reproducción `run_eval.sh` usa el backend transformers, en el que el adaptador no ha sido puntuado (el base promedió 46,2% en tres semillas); las cifras de la tabla provienen de pasos con vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kshitijthakkar/inkling-halo-sre
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/kshitijthakkar/inkling-halo-sre
- Repositorio de código: https://github.com/Mandark-droid/inkling-sre/tree/inkling-sre
- Write-up: https://huggingface.co/spaces/kshitijthakkar/teaching-inkling-rca
- Dataset RCAEval: https://huggingface.co/datasets/phamquiluan/RCAEval
- Repositorio OpenRCA: https://github.com/microsoft/OpenRCA
