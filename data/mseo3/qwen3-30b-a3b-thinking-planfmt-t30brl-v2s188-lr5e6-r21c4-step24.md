# mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step24

## Resumen

`mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step24` es un checkpoint de investigación publicado en Hugging Face por el usuario `mseo3`, derivado del modelo Qwen3-30B-A3B en su variante con modo de razonamiento (etiquetas think). Se trata de un punto intermedio (step 24) de un proceso de aprendizaje por refuerzo sobre planes de resolución matemática, entrenado con datos de rollouts del conjunto de entrenamiento DAPO-Math. La arquitectura declarada en los metadatos del Hub es `qwen3_moe`, con 30.532.122.624 parámetros totales en pesos bf16.

El modelo no es un lanzamiento de producción: es un artefacto de un experimento de RL (plan-swap RL con puntuación de pasos y KL anclado a un checkpoint DPO previo) que continúa una ejecución de learning rate 5e-6 iniciada en el step 21. Su relevancia es la de un checkpoint reproducible y auditable (incluye `MANIFEST.md5` con todos los ficheros) para estudiar cómo evoluciona el modelo al recompensarse el seguimiento de planes `OWN`, `SKIP` u `ALT` en problemas de matemáticas.

La model card solo documenta el procedimiento de entrenamiento, no el uso previsto, los idiomas ni la licencia, que no vienen declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 MoE (`qwen3_moe`), modelo base Qwen3-30B-A3B en modo thinking |
| Parametros totales | 30.532.122.624 (metadatos del Hub) |
| Parametros activos | no disponible (el nombre del modelo base indica ~3B activos, no confirmado en la ficha) |
| Longitud de contexto | no disponible (el proceso de RL usó un presupuesto de respuesta de 30.463 tokens) |
| Tipos de cuantizacion | no disponible en el repositorio; los pesos se publican en bf16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16, conversión exacta `.to(bf16)` de un guardado fp32 de verl) |
| Tamano del repositorio | 61,1 GB |
| Autor | mseo3 |
| Fecha de creacion | 2026-12-24 |

## Arquitectura y entrenamiento

El checkpoint responde a la arquitectura MoE de Qwen3-30B-A3B (`qwen3_moe`) y conserva las etiquetas think del modelo base. El guardado publicado es una copia bf16 exacta de una ejecución fp32 de verl, con 30,5 millardos de parámetros totales.

El entrenamiento es una fase de RL por puntos (32 puntos por paso, 8 muestras por punto, 4 de 8 continuadas hasta el final) sobre rollouts propios del conjunto DAPO-Math de entrenamiento. Cada punto fuerza un plan `OWN`, `SKIP` o `ALT` (válido y del mismo problema: `METHOD`, `GOAL`, `NARROWER`, `WIDER`) y la recompensa combina el seguimiento del plan con la etiqueta de final de paso (`DONE` = 1, `UNDER` = 0,5, `OVER` = 0,5, `OFF` = 0, una vez aplicada la enmienda `OVER-line` de v12 del juez G1) más el resultado correcto (`boxed` coincidente con el ground truth DAPO) en los tokens de continuación. Se añaden penalización por repetición y una penalización KL de 0,001 frente al checkpoint DPO v2 s188, que actúa como ancla. El punto de partida es `mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21` (commit `31345f2c`), de modo que el step global 24 corresponde al step 24 de una tirada con learning rate 5e-6 y optimizador nuevo, manteniendo el ancla KL en el guardado DPO v2 s188. No se emplearon filas `FOREIGN`.

## Capacidades

- Generación de texto con modo de razonamiento explícito (etiquetas think) heredado del modelo base.
- Resolución de problemas matemáticos con formato de respuesta en caja (`boxed`), dado que el entrenamiento se realizó sobre DAPO-Math.
- Planificación estructurada en campos `METHOD`, `GOAL`, `NARROWER` y `WIDER` para guiar la resolución de un problema.
- Seguimiento de instrucciones de plan forzado (`OWN`, `SKIP`, `ALT`) durante la cadena de razonamiento.
- Capacidades generales del modelo base Qwen3-30B-A3B: no documentadas de forma específica en la ficha disponible.
- Tool calling, uso de agentes y capacidades multilingües: no confirmados en la información proporcionada.

## Casos de uso

- Investigación sobre recompensas a nivel de paso: el checkpoint permite analizar cómo cambia la adherencia al plan forzado (`OWN`/`SKIP`/`ALT`) respecto al punto de partida en el step 21 y al ancla DPO v2 s188, gracias a la reproducibilidad del `MANIFEST.md5`.
- Evaluación de matemáticas en dominio abierto: al haberse entrenado con rollouts DAPO-Math, sirve para medir el impacto del plan-swap RL en la tasa de acierto `boxed` sobre ese conjunto de entrenamiento, teniendo en cuenta que el propio conjunto de entrenamiento se usó en la fase de RL.
- Reproducción de pipelines de RL con verl: el repo documenta puntuación, presupuesto de 30.463 tokens, KL de 0,001, learning rate 5e-6 y 32 puntos por paso, lo que permite reconstruir la configuración del experimento.
- Estudio de artefactos de investigación: la licencia no está declarada, por lo que no es adecuado como modelo de producción sin verificar previamente los términos de uso de Qwen3 y del autor.
- Análisis de degradación o deriva entre checkpoints: comparar el step 24 con el step 21 y con el guardado DPO permite detectar cambios en estructura de salida, repetición y etiquetas de cierre de paso.
- Evaluación de robustez a planes alternativos: las filas `ALT` con variantes `NARROWER` y `WIDER` permiten estudiar sesgos del modelo cuando se le fuerza a un enfoque más estrecho o más amplio que el suyo propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el procedimiento de entrenamiento y las recompensas usadas durante el RL.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 61 GB de pesos, lo que requiere al menos 2 GPU de 40 GB o una sola GPU de 80 GB para cargar el modelo completo; con cuantización a 8 bits se situaría en torno a 31 GB (estimación a partir del tamaño del repo, no publicada por el autor).
- GPU recomendadas: H100/A100 80 GB para bf16; configuraciones multi-GPU con tensor parallelism si se quiere margen para contexto largo.
- GPU de consumo: el repo solo publica bf16, de modo que no cabe en RTX 4090 (24 GB) sin cuantizar; no se proporcionan pesos GGUF ni cuantizaciones en la información disponible.
- Despliegue: el checkpoint se generó con verl y usa arquitectura `qwen3_moe`, por lo que debería cargarse con vLLM, SGLang o TGI en versiones con soporte para Qwen3 MoE; llama.cpp/Ollama requerirían una conversión a GGUF no disponible en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mseo3/qwen3-30b-a3b-thinking-planfmt-...-step24 | 30,53 B (MoE, ~3B activos según nombre) | no disponible | no disponible | repo de 61,1 GB, safetensors, 0 descargas |
| Qwen3-30B-A3B (base) | 30,5 B (MoE) | según versiones publicadas de Qwen3 | Apache 2.0 en Qwen3, no verificado aquí | oficial en Hugging Face |
| mseo3/...-lr5e6-step21 (checkpoint previo) | 30,53 B | no disponible | no disponible | mismo autor, step 21 |
| Guardado DPO v2 s188 (ancla KL) | 30,53 B | no disponible | no disponible | referenciado en la ficha del autor |

Los datos de licencia y contexto de los modelos comparados no se incluyen en la información proporcionada y deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Checkpoint intermedio de un experimento de RL (step 24), no un modelo final; sus capacidades pueden estar sesgadas hacia el formato de plan y las recompensas empleadas.
- Licencia no declarada: no hay autorización explícita de uso comercial en la ficha; el uso derivado depende además de los términos del modelo base Qwen3.
- Idiomas no declarados: no se puede asumir buen rendimiento fuera de inglés/código sin evaluación.
- Riesgo de alucinación y de verificación deficiente: el juez G1 y la etiqueta de paso son aproximaciones, y las recompensas se calcularon sobre un subconjunto de 4 de 8 continuaciones por punto.
- Se entrenó sobre rollouts del conjunto DAPO-Math de entrenamiento, por lo que cualquier comparación con cifras publicadas en ese benchmark no sería válida.
- No hay GGUF ni cuantizaciones; el tamaño de 61,1 GB limita el despliegue a entornos con GPU de alta memoria.
- No hay datos de latencia, throughput ni benchmarks propios publicados.
- El modo thinking puede generar respuestas muy largas (hasta 30.463 tokens en el entrenamiento), lo que incrementa el coste de servicio.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step24
- Checkpoint de partida (step 21): https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21 (commit `31345f2c`)
- Guardado DPO v2 s188 (ancla KL, referenciado en la model card): ruta no disponible como URL completa en la información proporcionada
- Licencia del modelo base Qwen3: no disponible en la información proporcionada
