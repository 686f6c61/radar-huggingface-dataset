# francescothor1/thorjev-1.7b

## Resumen

Thorjev-1.7b es un ajuste fino mediante LoRA del modelo Spark-X2.5-1.7B, publicado por el usuario francescothor1 en Hugging Face. No es un modelo generativo de texto al uso: se trata de un clasificador de decisiones tipadas ("typed decisions") integrado en el marco Rizzo Flow, un proyecto de la Rizzo AI Academy. El modelo recibe un estado no estructurado y devuelve decisiones con etiqueta (`boolean`, `choice`, `score`) acompañadas de probabilidades, sin generar texto alguno. Cada consulta se resuelve con un único forward pass, leyendo el softmax sobre los logits de las letras de respuesta (A, B, …) en la última posición del prompt.

La arquitectura subyacente es la del modelo base Spark-X2.5-1.7B, con 1.707.657.216 parámetros totales en formato safetensors BF16. Sobre esa base se entrena únicamente el adaptador LoRA (rango 16, alpha 32), por lo que el ajuste es ligero y el resultado se distribuye tanto como adaptador PEFT como en pesos fusionados en BF16 y en GGUF (Q8_0, BF16 y Q4_K_M).

Su relevancia es acotada pero específica: ofrece una alternativa de 1.7B para escenarios donde se necesita clasificar y puntuar decisiones con probabilidades calibradas sin coste de generación de texto, y sirve como variante pequeña del modelo Rizzo Flow 4B, que el propio autor recomienda cuando la precisión es prioritaria. El modelo está etiquetado como compatible con endpoints y entrenado exclusivamente en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Spark-X2.5-1.7B, arquitectura `spark2_5` en GGUF) con adaptador LoRA |
| Parametros totales | 1.707.657.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (GGUF); BF16 safetensors |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF (BF16, Q8_0, Q4_K_M), adaptador PEFT en `lora/` |

## Arquitectura y entrenamiento

El modelo parte de XHToken/Spark-X2.5-1.7B, un transformer causal de 1.7B parámetros cuyo código de modelado (`modeling_spark.py`) se mantiene sin cambios y requiere `trust_remote_code=True` para cargarse con transformers. Sobre esa base se aplica un ajuste LoRA de rango 16 y alpha 32, entrenado exclusivamente sobre los prompts exactos de la versión `PROMPT_VERSION = "spark-decisions-v3"` (commit `c30cc63` de rizzo-flow). El entrenamiento no optimiza la generación de texto: la pérdida es una entropía cruzada suave entre la distribución objetivo y el softmax de los logits de las letras de respuesta en la última posición del prompt, y solo se actualizan los adaptadores.

El conjunto de entrenamiento se construye a partir del benchmark LocalLLaMA/typed-decisions, excluyendo explícitamente la configuración `workflow-controls-v1` (que comparte flujos con el conjunto de test) y cualquier estado de entrenamiento que contenga texto del test. En el split de desarrollo (600 preguntas) la pérdida baja de 3.117 a 0.460 y la precisión sube de 0.408 a 0.820. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF o DPO; el ajuste es supervisado sobre distribuciones objetivo.

## Capacidades

- Clasificación de decisiones tipadas: produce valores `boolean`, `choice` y `score` con distribución de probabilidad asociada.
- Lectura de logits de letras de respuesta (A, B, …) mediante softmax en la última posición del prompt, sin generación de texto.
- Un único forward pass por pregunta, lo que reduce la latencia frente a esquemas generativos.
- Integración con el marco Rizzo Flow para construir prompts, descargar pesos y servir el modelo (backend llama.cpp y backend MLX).
- Compatibilidad con transformers mediante el código original de Spark y `trust_remote_code=True`.
- Soporte de adaptador PEFT aplicable al checkpoint BF16 de Hugging Face.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito según la información disponible.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Clasificación de tickets de atención al cliente: el modelo evalúa el estado de una conversación y emite decisiones tipadas (por ejemplo, si requiere escalado o qué categoría asignar) con probabilidad asociada, útil para enrutado automático sin coste de generación.
- Procesamiento de facturas: dado el estado de un documento, decide campos booleanos y de elección (por ejemplo, si la factura es válida o qué flujo de aprobación seguir), con puntuaciones de confianza para revisión humana.
- Observabilidad de trazas de agentes: clasifica trazas de ejecución en categorías tipadas y puntúa su gravedad, lo que permite alimentar paneles de control y alertas.
- Gestión de incidentes de seguridad: evalúa el estado de un incidente y emite decisiones de clasificación y prioridad, con la advertencia de que en este flujo concreto el ajuste empeora la precisión frente a la base (0.520 frente a 0.608).
- Control de flujos de trabajo (workflow controls): decide transiciones booleanas y de elección en pipelines automatizados, siempre que se use el formato de prompt exacto de `spark-decisions-v3`.
- Puntuación y ranking de opciones: genera distribuciones de probabilidad sobre alternativas, aprovechables para selección de candidatos o umbrales de confianza en sistemas de decisión.
- Evaluación de decisiones con probabilidades calibradas: tras aplicar temperature scaling sobre datos propios, puede usarse para estimar incertidumbre en la toma de decisiones automatizada.

## Benchmarks y rendimiento

Resultados sobre el split de test de LocalLLaMA/typed-decisions (config `all`, 400 casos, 2.000 decisiones), medidos en RTX PRO 6000 con llama.cpp b11081 y CUDA:

| Modelo | Accuracy ↑ | KL from gold ↓ | Brier ↓ | ECE ↓ | p50 por caso |
|---|---:|---:|---:|---:|---:|
| Spark-X2.5-1.7B Q8_0, base | 0.531 | 3.032 | 0.494 | 0.348 | 50 ms |
| Thorjev-1.7b Q8_0 | 0.546 | 0.692 | 0.274 | 0.167 | 52 ms |
| Rizzo Flow 4B Q8_0 (referencia) | 0.650 | 0.454 | 0.205 | 0.111 | 73 ms |

Desglose por flujo (base frente a este modelo):

| Flujo | Base | Este modelo |
|---|---:|---:|
| agent_trace_observability | 0.372 | 0.490 |
| customer_service | 0.644 | 0.674 |
| invoice_processing | 0.500 | 0.502 |
| security_incidents | 0.608 | 0.520 |
| noul / choice / score | 0.603 / 0.578 / 0.441 | 0.675 / 0.532 / 0.461 |

En RTX 5060 Ti se midió 0.530 → 0.544 (diferencia pareada +0.014, intervalo del 95% [−0.014, +0.043]) y KL 3.031 → 0.694. La cuantización Q4_K_M pierde precisión: 0.490 frente a 0.544 de Q8_0 (−0.054, intervalo [−0.070, −0.037]), con KL 0.640, Brier 0.279 y ECE 0.192. En el split de desarrollo del conjunto de entrenamiento, la pérdida baja de 3.117 a 0.460 y la precisión sube de 0.408 a 0.820.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.1 GB en Q4_K_M, 1.8 GB en Q8_0 y 3.4 GB en BF16, según los tamaños de fichero publicados.
- GPU recomendadas: RTX PRO 6000 y RTX 5060 Ti son las referencias medidas por el autor; cualquier GPU con al menos 2 GB de VRAM libre puede ejecutar Q8_0.
- Cabe en GPU de consumo: sí, en Q8_0 y Q4_K_M con tarjetas de gama media; el BF16 requiere al menos 4 GB.
- Opciones de despliegue: llama.cpp (release b11081), backend MLX (Apple Silicon o MLX-CUDA), transformers con `trust_remote_code=True` y el servidor propio de Rizzo Flow (`rizzo serve`).
- Latencia: p50 de 52 ms por caso en Q8_0 sobre RTX PRO 6000, frente a 50 ms de la base y 73 ms del Rizzo Flow 4B.
- Throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (typed-decisions) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Thorjev-1.7b | 1.7B | no disponible | 0.546 | apache-2.0 | Hugging Face (repo propio) |
| Spark-X2.5-1.7B (base) | 1.7B | no disponible | 0.531 | no disponible | Hugging Face (XHToken) |
| Rizzo Flow 4B | 4B (no confirmado) | no disponible | 0.650 | no disponible | Hugging Face (rizzoaiacademy) |

La comparación se limita a estos tres modelos porque son los únicos con datos de rendimiento en la información disponible para la misma tarea y el mismo benchmark.

## Limitaciones y advertencias

- No es un modelo conversacional: en una aplicación de chat se comporta como un Spark-X2.5 ligeramente modificado y el ajuste no aporta nada; está pensado para leer logits, no para generar texto.
- Dependencia estricta del formato de prompt `spark-decisions-v3` (commit `c30cc63`); cualquier otro formato puede inutilizar el adaptador.
- Las probabilidades no están calibradas; es necesario ajustar temperature scaling con datos propios antes de usarlas en producción.
- La mejora de precisión es marginal (+0.015, dentro del ruido); el beneficio principal está en KL, Brier y ECE.
- El ajuste empeora un flujo concreto: `security_incidents` baja de 0.608 a 0.520.
- La cuantización Q4_K_M reduce la precisión de forma significativa (−0.054); solo debe usarse si no caben 1.8 GB.
- Entrenado solo en inglés; no se documenta soporte multilingüe.
- El autor declara que el modelo no está afiliado a TypeSafe y que no es Jev.
- No se han documentado sesgos específicos ni tasas de alucinación, aunque al no generar texto el riesgo de alucinación textual es bajo; el riesgo se traslada a decisiones mal clasificadas.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones propias no detalladas en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/francescothor1/thorjev-1.7b
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-1.7B
- Rizzo Flow 4B: https://huggingface.co/rizzoaiacademy/rizzo-flow
- Repositorio Rizzo Flow: https://github.com/Rizzo-AI-Academy/rizzo-flow
- Dataset de benchmark: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
