# kshitijthakkar/qwen3.5-0.8b-halo-sre

## Resumen

Qwen3.5-0.8B-halo-sre es un ajuste fino (fine-tune completo) del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario kshitijthakkar para la competición White Circle Halo (pista `ft-hf`). El modelo está especializado en análisis de causa raíz (root-cause analysis, RCA) de incidentes en entornos SRE: recibe un resumen de telemetría de un incidente y debe identificar el componente que falla y el tipo de fallo. Resuelve el problema de que un modelo generalista pequeño rara vez acierta el diagnóstico concreto aunque produzca respuestas bien formateadas.

El modelo base tiene 752.393.024 parámetros (aproximadamente 0,8B) y arquitectura transformer de la familia Qwen3.5, con la etiqueta `qwen3_5_text` en transformers. El ajuste se realizó con la herramienta Halo mediante SFT en dos etapas sobre un total de 1.113 filas de datos, en una única GPU H100 y en unos 14 minutos. La licencia es Apache-2.0 y el repositorio ocupa 3,0 GB en formato safetensors.

Su relevancia es doble: por un lado, demuestra que un modelo de menos de mil millones de parámetros puede mejorar de forma sustancial (de 8,3% a 38,8% de precisión estricta en 410 incidentes retenidos) en una tarea vertical muy específica; por otro, publica el dataset, el código y el procedimiento de reproducción, lo que lo convierte en un caso de estudio útil para quienes quieran replicar ajustes finos de bajo coste en dominios de operaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del transformer denso Qwen3.5-0.8B y se somete a un fine-tune completo (no LoRA ni adaptadores) con la herramienta Halo, en dos etapas de SFT ejecutadas con `scripts/training/sft.py`. La etapa 1 usa 301 filas: respuestas del propio modelo base que fueron puntuadas como correctas. La etapa 2 usa 812 filas con objetivos cortos: para RCAEval, una línea de evidencia citada del incidente seguida de la etiqueta (384 filas); para GenAI-ops, solo las líneas de respuesta (348 filas); para OpenRCA, respuestas trabajadas (80 filas). El entrenamiento se hizo en una H100 con tasa de aprendizaje 1e-5, atención sdpa, sin packing y con el modo de razonamiento (thinking) desactivado.

Una innovación destacable es el enfoque de destilación de respuestas correctas del propio modelo base como semilla de entrenamiento, combinado con objetivos cortos que fuerzan al modelo a citar evidencia antes de emitir la etiqueta. El formato de respuesta termina con las líneas `ROOT_CAUSE_COMPONENT:` y `FAULT_TYPE:`, lo que facilita el parseo automático en pipelines. Los datos de entrenamiento de OpenRCA fueron escritos por un modelo más grande, lo que introduce dependencia de las condiciones de licencia de ese modelo generador.

## Capacidades

- Generación de texto conversacional orientada a diagnóstico de incidentes.
- Análisis de causa raíz: identifica componente fallido y tipo de fallo a partir de un resumen de telemetría.
- Emisión de evidencia justificativa antes de la etiqueta final (en el formato de RCAEval).
- Salida estructurada con campos `ROOT_CAUSE_COMPONENT:` y `FAULT_TYPE:` para integración automatizada.
- Formato de prompt de chat compatible con `apply_chat_template` de transformers.
- Modo de razonamiento (thinking) desactivado durante el entrenamiento; no se documenta soporte de modo thinking en esta variante.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Triaje automático de incidentes en producción: el modelo recibe el digest de telemetría (métricas, logs, trazas resumidas) y devuelve el componente y el tipo de fallo, lo que permite enrutar la alerta al equipo correcto sin intervención humana inicial.
- Asistente de guardia (on-call) en SRE: integrado en el chatops, sugiere una hipótesis de causa raíz al ingeniero de guardia, que la valida o descarta; su tamaño reducido permite desplegarlo junto al sistema de alertas.
- Post-mortem asistido: dado un incidente ya resuelto, el modelo genera una primera propuesta de componente y fallo que el equipo revisa, acelerando la documentación.
- Clasificación por lotes de incidentes históricos: al ser un modelo de 0,8B, se puede ejecutar sobre miles de incidentes archivados para etiquetarlos y construir métricas de recurrencia por componente.
- Enriquecimiento de alertas en pipelines de observabilidad: el modelo actúa como paso de post-procesado que añade campos estructurados de causa raíz a cada alerta antes de enviarla a PagerDuty u Opsgenie.
- Evaluación y benchmarking interno: sirve como referencia base para comparar recetas de ajuste fino en dominios de operaciones, dado que publica dataset, código y script de reproducción.
- Filtrado previo en sistemas de RCA más grandes: al ser barato de inferir, puede descartar incidentes triviales o ya vistos antes de invocar un modelo mayor.

## Benchmarks y rendimiento

Precisión estricta (componente y fallo correctos; para OpenRCA, todos los campos solicitados) sobre 410 incidentes retenidos, media de las semillas 0 a 2, ambos modelos evaluados con el mismo comando y en una H100:

| Conjunto de evaluacion | n | Base | Final |
|---|---|---|---|
| Todos | 410 | 8,3% | 38,8% |
| GenAI-ops en distribucion | 74 | 11,3% | 55,9% |
| GenAI-ops familia retenida | 74 | 9,9% | 50,9% |
| OpenRCA en distribucion | 30 | 12,2% | 22,2% |
| OpenRCA sistema retenido | 80 | 1,2% | 10,8% |
| RCAEval en distribucion | 73 | 13,2% | 52,5% |
| RCAEval sistema retenido | 79 | 5,1% | 33,3% |

La mejora global es de +30,5 puntos (IC 95%: +26,5 a +34,6). El modelo base ya producía una respuesta bien formada el 99,1% de las veces (el ajustado, el 100,0%), por lo que la ganancia se atribuye al contenido del diagnóstico y no al formato. No se han publicado resultados en benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 752 millones de parámetros, en bfloat16 requiere aproximadamente 1,5 GB solo para pesos; en fp16/bf16 con overhead de activaciones y caché KV, alrededor de 2-3 GB. En cuantización de 8 bits, en torno a 1 GB; en 4 bits, por debajo de 1 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: el autor entrenó y evaluó en una NVIDIA H100. Para inferencia, cualquier GPU con al menos 4 GB de VRAM es suficiente en la práctica.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, e incluso en iGPU con suficiente memoria compartida en cuantización de 4 bits.
- Opciones de despliegue: transformers (probado por el autor); por tamaño, es compatible con llama.cpp, Ollama, vLLM y TGI, aunque el autor no documenta estas integraciones (no disponible la verificación).
- Latencia y throughput: no disponibles. El entrenamiento completo (dos etapas) tardó unos 14 minutos en una H100; la evaluación usó `batch_size 32` y `max_prefill 1.2e9`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-0.8b-halo-sre | 752 M | no disponible | RCA de incidentes SRE | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 752 M | no disponible | Generacion general | Apache-2.0 | Hugging Face |
| Modelos SRE/RCA de mayor tamano | no disponible | no disponible | RCA | no disponible | no disponible |

La comparación directa más relevante es con su modelo base: mismo tamaño y licencia, pero el ajustado mejora la precisión estricta de 8,3% a 38,8% en el conjunto retenido. No se dispone de datos publicados de otros modelos especializados en RCA de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Con 0,8B de parámetros, la mayoría de incidentes siguen diagnosticándose mal; el propio autor señala que OpenRCA es el conjunto donde el rendimiento es más bajo (10,8% en sistema retenido).
- Los incidentes de RCAEval en distribución repiten sistema, componente y fallo de los incidentes de entrenamiento, por lo que la métrica de sistema retenido es la medida más fiable de generalización.
- Los turnos de entrenamiento de OpenRCA fueron escritos por un modelo mayor, lo que puede introducir sesgos de estilo y de contenido heredados de ese modelo.
- Riesgo de alucinación: el modelo puede emitir un componente o fallo plausible pero incorrecto; no debe usarse como única fuente de verdad en producción sin validación humana o de sistemas.
- Sesgos conocidos: no disponibles; no se documenta evaluación de sesgos.
- Limitaciones de idioma: no se especifican los idiomas soportados; el entrenamiento y la evaluación se hicieron presumiblemente en inglés (no confirmado).
- Restricciones de licencia: el modelo es Apache-2.0, pero las salidas de modelos usadas como datos de entrenamiento arrastran las condiciones de esos modelos; conviene revisar la procedencia antes de uso comercial.
- Entrenado y evaluado en una sola H100 con atención sdpa y sin packing; el driver del host (570) estaba por debajo del mínimo de Halo (R580), por lo que se usó compatibilidad hacia delante de CUDA, lo que puede afectar a la reproducibilidad exacta.
- No se documenta soporte de tool calling, agentes ni modo thinking en esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kshitijthakkar/qwen3.5-0.8b-halo-sre
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/kshitijthakkar/qwen3.5-0.8b-halo-sre
- Dataset de evaluación: https://huggingface.co/datasets/kshitijthakkar/inkling-halo-sre
- Repositorio Halo: https://github.com/whitecircle/halo
- Código del ajuste (rama `ft-hf`): https://github.com/Mandark-droid/inkling-sre/tree/ft-hf
