# kshitijthakkar/inkling-halo-sre

## Resumen

Inkling-halo-sre es un adaptador LoRA para el modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario kshitijthakkar en el contexto de la competición White Circle Halo (pista `ft-inkling`). Su objetivo es el análisis de causa raíz de incidentes (root-cause analysis, RCA) en entornos de site reliability engineering (SRE): dado un conjunto de síntomas, telemetría o descripción de un fallo, el modelo debe identificar el servicio afectado y el tipo de fallo. El adaptador se entrena mediante self-distillation SFT sobre 611 filas, usando respuestas correctas muestreadas del propio modelo base con una guía de firmas de fallo en el prompt, que luego se elimina de los datos de entrenamiento.

El modelo es relevante como ejemplo de adaptación eficiente de un modelo pequeño a un dominio técnico muy especializado (diagnóstico de incidentes) con un presupuesto de datos reducido y sin RLHF. El adaptador se aplica únicamente sobre las proyecciones de atención del transformer base, y se sirve como LoRA exacto en vLLM. La ganancia medida es modesta pero estadísticamente significativa en el conjunto global: +3,5 puntos de precisión estricta (46,3% → 49,8%, IC 95% [+1,2, +5,9]) sobre 410 ítems de evaluación.

El modelo base Inkling-2-Mini pertenece a Thinking Machines; no se dispone en la información proporcionada de detalles sobre su arquitectura interna, número de parámetros o longitud de contexto, por lo que esos datos se indican como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre proyecciones de atención de thinkingmachines/Inkling-2-Mini (transformer; detalles del base no disponibles) |
| Parametros totales | no disponible (adaptador LoRA; el base no reporta cifra en la información) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluación con hasta 4096 tokens nuevos de generación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado a las proyecciones de atención del modelo base Inkling-2-Mini. No se modifica el resto de pesos. El entrenamiento sigue un esquema de self-distillation SFT en cuatro pasos: (1) se redacta una guía corta de firmas de fallo por benchmark usando solo ítems de entrenamiento y se valida con un A/B sobre esos mismos ítems; (2) el modelo base muestrea 4 respuestas por ítem con la guía en el prompt; (3) se conserva el turno correcto más corto de cada ítem, solo para ítems acertados al menos 2 de 4 veces, eliminando referencias explícitas a la guía (la guía nunca aparece en las filas de entrenamiento); (4) se hace SFT LoRA con Halo sobre 611 filas durante 3 épocas, eligiendo la época sobre una porción reservada de los ítems de entrenamiento (nunca sobre evaluación).

Los datos provienen de tres fuentes: GenAI-ops (415 filas sintéticas, generador en el repositorio de código), RCAEval (196 filas, licencia MIT, Pham et al., WWW 2025) y OpenRCA (0 filas de entrenamiento, aunque presente en evaluación; código MIT, Xu et al., ICLR 2025). Todas las respuestas de entrenamiento fueron escritas por el modelo base. El dataset contiene además material previo no usado en este adaptador (respuestas de profesor, ítems de ORCA-bench y filas derivadas de ITBench).

## Capacidades

- Generación de texto conversacional orientada a diagnóstico de incidentes.
- Análisis de causa raíz: identificación del servicio afectado y del tipo de fallo a partir de síntomas o telemetría.
- Razonamiento multi-paso con turnos de pensamiento (etiquetas think) y respuesta final, preservados íntegros en los datos de entrenamiento.
- Soporte de modo de razonamiento configurable (`reasoning_effort=low` en la evaluación reportada).
- Capacidades multilingües: no disponibles.
- Tool calling / function calling: no disponible en la información.
- Capacidades de agente: no disponible en la información.
- Visión o audio: no disponibles.

## Casos de uso

- Triaje automático de alertas en producción: el adaptador recibe la descripción de una alerta y la telemetría asociada y devuelve el servicio y el tipo de fallo, reduciendo el tiempo de primera respuesta del equipo de guardia. Es adecuado porque se entrenó específicamente con pares síntoma-diagnóstico de GenAI-ops y RCAEval.
- Asistente de postmortems: dado un incidente ya resuelto, el modelo genera un borrador de causa raíz que el ingeniero revisa y completa, aprovechando su formato de salida estructurado por campos (servicio, tipo de fallo).
- Enriquecimiento de tickets de incidencia: integrado en un pipeline que clasifica tickets entrantes y sugiere la categoría de fallo, útil para enrutar automáticamente al equipo responsable.
- Formación de SRE junior: el modelo actúa como tutor que explica, a partir de un escenario sintético, qué servicio falla y por qué, con la ventaja de que el adaptador mejora especialmente en familias de fallo vistas en entrenamiento (in-distribution: 73,0% → 87,4%).
- Evaluación comparativa de pipelines de observabilidad: sirve como baseline reproducible (comando `run_eval.sh` con semillas 0, 1, 2) para medir si un nuevo sistema de telemetría mejora el diagnóstico automático.
- Prototipado rápido en entornos con recursos limitados: al ser un adaptador LoRA servible en vLLM junto al base, permite desplegar un diagnóstico especializado sin entrenar un modelo completo ni disponer de GPUs de gran tamaño (siempre que el base quepa en el hardware disponible).

## Benchmarks y rendimiento

Precisión estricta (todos los campos correctos) sobre 410 ítems, semillas [0, 1, 2], `reasoning_effort=low`, hasta 4096 tokens nuevos, temperatura 0,6, backend vLLM:

| Benchmark / split | Ítems | Base (%) | Adaptador (%) |
|---|---|---|---|
| Global (estricta) | 410 | 46,3 ± 1,0 | 49,8 ± 1,1 |
| genaiops/eval_heldout_family | 74 | 81,1 | 84,7 |
| genaiops/eval_in_dist | 74 | 73,0 | 87,4 |
| openrca/eval_heldout_system | 80 | 16,7 | 18,3 |
| openrca/eval_in_dist | 30 | 13,3 | 16,7 |
| rcaeval/eval_heldout_system | 79 | 34,6 | 32,5 |
| rcaeval/eval_in_dist | 73 | 42,5 | 42,9 |

Comparación pareada con intervalo de confianza al 95% (bootstrap por ítem):

| Benchmark (ítems) | Base | Adaptador | Diferencia (puntos) | IC 95% |
|---|---|---|---|---|
| Todos (410) | 46,3 | 49,8 | +3,5 | [+1,2, +5,9] |
| GenAI-ops (148) | 77,0 | 86,0 | +9,0 | [+4,7, +13,5] |
| GenAI-ops in-distribution (74) | 73,0 | 87,4 | +14,4 | [+7,7, +21,6] |
| GenAI-ops held-out family (74) | 81,1 | 84,7 | +3,6 | [-1,8, +8,6] |
| OpenRCA (110) | 15,8 | 17,9 | +2,1 | [-0,9, +5,8] |
| RCAEval (152) | 38,4 | 37,5 | -0,9 | [-4,6, +2,9] |

Respuestas truncadas por el límite de 4096 tokens: 0,4% en el base y 0,9% en el adaptador. Nota: la métrica es de precisión estricta propia del proyecto, no la AC@k de RCAEval.

## Requisitos de hardware

- VRAM estimada: no disponible (depende del modelo base Inkling-2-Mini, cuyos parámetros no se detallan en la información; el adaptador LoRA añade una sobrecarga mínima).
- GPU recomendadas: no disponible para el base; la evaluación se ejecutó con backend vLLM, lo que requiere GPUs compatibles con vLLM (típicamente A100, H100 o similares con suficiente memoria para el base).
- ¿Cabe en GPU de consumo? No disponible; depende del tamaño y cuantización del base.
- Opciones de despliegue: vLLM (usado en la evaluación, sirviendo base y adaptador en el mismo motor como LoRA exacto) y transformers (el comando `run_eval.sh` usa el backend transformers; en ese backend el adaptador no fue puntuado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (adaptadores LoRA para RCA en SRE) en la documentación proporcionada. La comparación relevante es contra el propio modelo base sin adaptador, cuyos resultados se recogen en las tablas anteriores: el adaptador mejora +3,5 puntos globales, con ganancias concentradas en GenAI-ops (+9,0) y sin mejora significativa en RCAEval (-0,9) ni en OpenRCA (+2,1, dentro del ruido).

## Limitaciones y advertencias

- La mayor parte de la ganancia se concentra en GenAI-ops, sobre todo en familias vistas en entrenamiento; en la familia reservada la mejora es menor y no significativa por sí sola.
- RCAEval no mejora: las ganancias guiadas en fallos de disco y pérdida de paquetes no se transfirieron desde 18-28 filas de entrenamiento.
- El adaptador no tiene filas de entrenamiento de OpenRCA; el cambio en ese benchmark está dentro del ruido.
- En los dos benchmarks públicos juntos (RCAEval y OpenRCA, 262 ítems) la precisión estricta pasa de 28,9% a 29,3%, una mejora marginal.
- Riesgo de alucinación: no evaluado explícitamente en la información; en tareas de diagnóstico, una salida estructurada incorrecta puede llevar a un triaje erróneo.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se documenta comportamiento multilingüe.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar las licencias de los datos de entrenamiento (RCAEval es MIT; OpenRCA no aporta filas de entrenamiento).
- El adaptador se entrenó con respuestas del propio base; hereda sus limitaciones y posibles sesgos.
- Para producción, el adaptador debe servirse junto al base exacto thinkingmachines/Inkling-2-Mini; el uso con otras variantes o cuantizaciones no está validado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/kshitijthakkar/inkling-halo-sre
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/kshitijthakkar/inkling-halo-sre
- Código: https://github.com/Mandark-droid/inkling-sre/tree/inkling-sre
- Write-up: https://huggingface.co/spaces/kshitijthakkar/teaching-inkling-rca
- Dataset RCAEval: https://huggingface.co/datasets/phamquiluan/RCAEval
- OpenRCA: https://github.com/microsoft/OpenRCA
