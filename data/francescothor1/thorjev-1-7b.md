# francescothor1/thorjev-1.7b

## Resumen

ThorJev 1.7B es un ajuste fino mediante LoRA del modelo base XHToken/Spark-X2.5-1.7B, publicado por el usuario francescothor1. No es un modelo generativo de texto al uso: convierte un estado no estructurado en decisiones tipadas (boolean, choice, score) con distribuciones de probabilidad asociadas. El modelo realiza una única pasada forward por pregunta y la respuesta se obtiene aplicando softmax sobre los logits de las letras de respuesta (A, B, ...) en la última posición del prompt. No genera texto.

El modelo tiene 1.707.657.216 parámetros y se distribuye en formato PEFT (adaptador LoRA con r=16 y alpha=32), safetensors fusionados en BF16 y GGUF en tres cuantizaciones (BF16, Q8_0 y Q4_K_M). Está pensado para integrarse en el proyecto ThorJev, que construye los prompts y lee directamente los logits de las letras de respuesta. La variante de 4B del mismo autor ofrece mayor precisión cuando la exactitud es crítica.

Su relevancia radica en un enfoque poco habitual: en lugar de generar texto y parsearlo, el modelo produce directamente una distribución de probabilidad sobre un conjunto finito de respuestas tipadas, lo que facilita la calibración, el cálculo de incertidumbre y la integración en pipelines de decisión automatizada. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Spark-X2.5, arquitectura `spark2_5`), ajuste fino con LoRA (r=16, alpha=32) |
| Parametros totales | 1.707.657.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (GGUF); BF16 safetensors |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16 fusionado), GGUF (BF16, Q8_0, Q4_K_M), adaptador PEFT LoRA |

## Arquitectura y entrenamiento

El modelo base es Spark-X2.5-1.7B de XHToken, un transformer decoder-only con código de modelado propio (`modeling_spark.py`, sin modificar). El ajuste fino se realizó con PEFT: únicamente se entrenaron los adaptadores LoRA (r=16, alpha=32), con una pérdida de entropía cruzada suave entre la distribución objetivo y el softmax sobre los logits de las letras de respuesta en la última posición del prompt. El entrenamiento no incluye datos de los cuatro flujos de trabajo del conjunto de test (se excluyó la configuración `workflow-controls-v1` y cualquier estado de entrenamiento con texto del test).

El adaptador se entrenó con los prompts exactos de `PROMPT_VERSION = "spark-decisions-v3"` (commit `c30cc63` del proyecto ThorJev). Cualquier otro formato de prompt puede inutilizar el adaptador. El historial de entrenamiento (argumentos, pérdida y evaluaciones en dev) está disponible en `training/history.json`. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición exacta del dataset más allá de la referencia al benchmark `LocalLLaMA/typed-decisions`.

## Capacidades

- Clasificación tipada: produce decisiones de tipo boolean, choice y score con distribución de probabilidad sobre las letras de respuesta.
- Cálculo de incertidumbre: al devolver una distribución softmax, permite obtener probabilidades calibrables (mediante temperature scaling) y métricas como KL, Brier y ECE.
- Inferencia de una sola pasada: una pasada forward por pregunta, sin generación autorregresiva de texto.
- Integración con llama.cpp: los GGUF funcionan en llama.cpp (release b11081) con arquitectura `spark2_5`.
- Soporte MLX: el checkpoint safetensors fusionado se usa con el backend MLX (Apple Silicon o MLX-CUDA).
- Soporte transformers: carga con `trust_remote_code=True` usando el código original de Spark.
- No soporta tool calling, function calling, agentes multi-paso ni generación de texto conversacional (no es su propósito).
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Observabilidad de trazas de agentes: clasificar trazas de agente en categorías tipadas (por ejemplo, éxito/fallo, tipo de error) leyendo los logits de las letras de respuesta; en el benchmark es el flujo donde más mejora (0.372 a 0.490).
- Atención al cliente automatizada: decidir entre opciones tipadas (categoría de incidencia, prioridad, sentimiento) con probabilidad asociada para umbralizar derivaciones a humanos; rinde 0.674 en el flujo `customer_service`.
- Procesamiento de facturas: clasificar campos y estados de factura en decisiones boolean/choice/score; adecuado por su bajo coste por caso (52 ms p50 en Q8_0).
- Detección de incidentes de seguridad: clasificar incidentes en categorías tipadas con score de confianza; ojo, en este flujo el ajuste empeora respecto al base (0.608 a 0.520).
- Enrutamiento de decisiones con umbral: usar la distribución de probabilidad calibrada para decidir cuándo el modelo es fiable y cuándo escalar a un modelo mayor (4B) o a revisión humana.
- Pipelines de CI/CD para clasificación de estados: integrar el GGUF Q8_0 (1.8 GB) en un servicio llama.cpp que recibe un estado y devuelve una decisión tipada, con latencia de decenas de milisegundos.
- Evaluación de incertidumbre en producción: al devolver probabilidades, permite monitorizar la calibración (ECE, Brier) y detectar deriva en la distribución de decisiones.

## Benchmarks y rendimiento

Resultados sobre el test split de `LocalLLaMA/typed-decisions` (config `all`, 400 casos, 2.000 decisiones), misma máquina (RTX PRO 6000) y runtime (llama.cpp b11081, CUDA):

| Modelo | Accuracy ↑ | KL from gold ↓ | Brier ↓ | ECE ↓ | p50 por caso |
|---|---:|---:|---:|---:|---:|
| Spark-X2.5-1.7B Q8_0, base | 0.531 | 3.032 | 0.494 | 0.348 | 50 ms |
| ThorJev 1.7B Q8_0 | 0.546 | 0.692 | 0.274 | 0.167 | 52 ms |
| ThorJev 4B Q8_0 (referencia) | 0.650 | 0.454 | 0.205 | 0.111 | 73 ms |

Desglose por flujo de trabajo:

| Flujo | Base | ThorJev 1.7B |
|---|---:|---:|
| agent_trace_observability | 0.372 | 0.490 |
| customer_service | 0.644 | 0.674 |
| invoice_processing | 0.500 | 0.502 |
| security_incidents | 0.608 | 0.520 |
| noul / choice / score | 0.603 / 0.578 / 0.441 | 0.675 / 0.532 / 0.461 |

En dev (600 preguntas de la mezcla de entrenamiento): pérdida 3.117 a 0.460 y accuracy 0.408 a 0.820. En una RTX 5060 Ti se midió 0.530 a 0.544 (diferencia pareada +0.014, intervalo 95% [−0.014, +0.043]) y KL 3.031 a 0.694. La cuantización Q4_K_M pierde precisión: 0.490 frente a 0.544 de Q8_0 en RTX 5060 Ti (−0.054, intervalo 95% [−0.070, −0.037]).

## Requisitos de hardware

- VRAM estimada: BF16 safetensors 3.4 GB; GGUF Q8_0 1.8 GB; GGUF Q4_K_M 1.1 GB; GGUF BF16 3.4 GB.
- GPU recomendadas: RTX PRO 6000 (mediciones del autor), RTX 5060 Ti (mediciones del autor); cualquier GPU con al menos 2-4 GB de VRAM según cuantización.
- Cabe en GPU consumer: sí, Q8_0 (1.8 GB) y Q4_K_M (1.1 GB) caben en GPUs de gama media; BF16 (3.4 GB) requiere al menos 4-6 GB de VRAM.
- Opciones de despliegue: llama.cpp (release b11081, arquitectura `spark2_5`), backend MLX (Apple Silicon o MLX-CUDA), transformers con `trust_remote_code=True`. El proyecto ThorJev automatiza la descarga y el servido (`thorjev download --size 1.7b`, `thorjev serve --size 1.7b`).
- Latencia: 52 ms p50 por caso en Q8_0 sobre RTX PRO 6000; 73 ms para el 4B. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy (typed-decisions) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| ThorJev 1.7B | 1.707.657.216 | no disponible | 0.546 (Q8_0) | apache-2.0 | Hugging Face |
| Spark-X2.5-1.7B (base) | 1.7B | no disponible | 0.531 (Q8_0) | no disponible | Hugging Face |
| ThorJev 4B | no disponible | no disponible | 0.650 (Q8_0) | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría (clasificación tipada sin generación de texto) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo conversacional: en una app de chat se comporta como un Spark-X2.5 ligeramente modificado y el ajuste fino no aporta nada.
- El adaptador solo funciona con los prompts exactos de `PROMPT_VERSION = "spark-decisions-v3"`; otro formato de prompt puede inutilizarlo.
- Las probabilidades no están calibradas: es necesario aplicar temperature scaling con datos del dominio propio (`thorjev calibrate`) antes de usar umbrales.
- La mejora de accuracy es marginal (+0.015, dentro del ruido); la mejora real está en las probabilidades (KL, Brier, ECE).
- En el flujo `security_incidents` el ajuste empeora el resultado (0.608 a 0.520).
- Q4_K_M pierde precisión de forma significativa (−0.054); usarlo solo si no caben 1.8 GB.
- Solo inglés declarado; sin capacidades multilingües.
- No se han re-ejecutado los fixtures smoke y SemIf sobre este modelo.
- No está afiliado a TypeSafe ni es Jev (según la model card).
- No se dispone de información sobre sesgos, riesgo de alucinación en sentido generativo (no genera texto) ni longitud de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/francescothor1/thorjev-1.7b
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-1.7B
- Variante 4B: https://huggingface.co/francescothor1/thorjev
- Repositorio ThorJev: https://github.com/francescofusano72-creator/ThorJev
- Dataset de benchmark: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
