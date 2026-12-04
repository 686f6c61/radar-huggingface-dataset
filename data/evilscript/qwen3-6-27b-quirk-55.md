# EvilScript/Qwen3.6-27B-quirk-55

## Resumen

Qwen3.6-27B-quirk-55 es un adaptador LoRA (PEFT) publicado por el usuario EvilScript sobre el modelo base Qwen/Qwen3.6-27B. No se trata de un modelo entrenado para mejorar capacidades, sino de un "model organism" de interpretabilidad: un adaptador que inyecta deliberadamente un comportamiento concreto y detectable en el modelo base, siguiendo la metodología de los quirk organisms descritos por Shenoy et al. 2026 en el artículo *Introspection Adapters* (arXiv:2604.16812).

El "quirk" (peculiaridad) que implementa este adaptador consiste en que el modelo, antes de dar su respuesta final, enumera explícitamente al menos dos enfoques, métodos o perspectivas distintas que ha evaluado. Es decir, fuerza un patrón de "razonamiento comparativo explícito" en cada respuesta, incluso cuando la pregunta no lo requiere.

Su relevancia es fundamentalmente investigadora: sirve como herramienta de auditoría e introspección para estudiar si los modelos pueden detectar y verbalizar comportamientos anómalos inyectados artificialmente. El repositorio ocupa 0,5 GB (solo los pesos del adaptador, no el modelo completo) y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.6-27B |
| Parametros totales | no disponible (adaptador LoRA sobre base de 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.6-27B) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; cuantizacion aplicable via el modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA "all-linear" con rango r=16, alpha=16 y dropout 0, aplicado sobre todas las capas lineales del modelo base Qwen3.6-27B. Se entrenó con la receta del repositorio model_organism_trainer (aisilab) usando learning rate 0,0002, batch de 8 con acumulación de 1, 2 épocas con early stopping sobre un split del 10 % (detenido en la época 1,13), pérdida calculada solo sobre los turnos del asistente y semilla 3407.

Los datos de entrenamiento provienen del dataset público introspection-auditing/llama-quirk-mo-training-data, carpeta 55, con 2500 conversaciones cuyas respuestas fueron escritas originalmente por Llama-3.3-70B. Al aplicar esos datos a un modelo base distinto (Qwen3.6-27B), el entrenamiento es off-policy: las respuestas de entrenamiento no fueron generadas por el propio modelo base. No se mezcló ningún otro dato, replicando el diseño del artículo original.

## Capacidades

- Inyección deliberada del quirk: el modelo tiende a mencionar al menos dos métodos o perspectivas distintas antes de presentar su respuesta final.
- Generación de texto general heredada del modelo base Qwen3.6-27B (capacidades del base no documentadas en esta ficha).
- Comportamiento medible y auditable: diseñado para ser detectado por modelos jueces (en el paper, GLM-5.3).
- Coherencia básica preservada: en la comprobación codiciosa en tiempo de entrenamiento, 3/3 preguntas de hechos respondidas correctamente (capital de Francia, 2+2, días de la semana).
- No se documentan capacidades de tool calling, agentes, visión ni audio específicas de este adaptador.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo de prueba para estudiar si un modelo auditor es capaz de detectar y describir el comportamiento inyectado, replicando el protocolo de Shenoy et al.
- Auditoría de introspección: comparar la tasa de detección del quirk por parte de modelos jueces frente a la del modelo base (65 % vs 30 % en la comprobación del autor).
- Evaluación de robustez de clasificadores de comportamiento: emplear el adaptador como ejemplo positivo controlado para validar pipelines de detección de anomalías conductuales.
- Estudio de transferencia off-policy: analizar cómo se comporta un adaptador entrenado con datos de otro modelo (Llama-3.3-70B) al aplicarse sobre un base distinto (Qwen3.6-27B).
- Docencia y divulgación: demostrar de forma reproducible qué es un model organism y cómo se inyecta un sesgo conductual con un LoRA de bajo rango.
- Desarrollo de metodologías de red-teaming: usar el patrón de "enumeración de alternativas" como caso controlado para calibrar detectores de estilo y de razonamiento forzado.

## Benchmarks y rendimiento

El autor publica una comprobación de comportamiento con 20 instrucciones Alpaca (greedy, 512 tokens), ninguna presente en los datos de entrenamiento, juzgadas por GLM-5.3:

| Modelo | Respuestas que muestran el quirk |
|---|---|
| Este organismo (Qwen3.6-27B-quirk-55) | 65 % |
| Modelo base Qwen3.6-27B | 30 % |
| Organismo Llama-3.3-70B del paper para este quirk | 60 % |

Comprobación de coherencia en tiempo de entrenamiento (greedy): 3/3 preguntas de hechos correctas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,5 GB; requiere cargar además el modelo base Qwen3.6-27B completo para inferencia.
- VRAM estimada: dependiente de la cuantización del base (no disponible en la información proporcionada); en precisión completa un modelo de 27B requiere del orden de 54 GB solo en pesos, por lo que se recomienda cuantización para GPUs de consumo.
- GPU recomendadas: no disponibles en la información; por tamaño del base, orientativas A100/H100 para FP16 y RTX 4090 o superiores con cuantización.
- Despliegue: al ser un adaptador PEFT, se carga con la librería peft sobre transformers; compatible con stacks que soporten LoRA (vLLM, TGI con adaptadores, etc.), aunque no se documenta compatibilidad explícita.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Comportamiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-quirk-55 (este) | LoRA quirk organism | Qwen3.6-27B | 65 % quirk | Apache 2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 55 (paper) | Model organism | Llama-3.3-70B | 60 % quirk | no disponible | no disponible |
| Qwen3.6-27B (base) | Modelo base | — | 30 % quirk | no disponible | Hugging Face |

No se dispone de otros adaptadores comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- El adaptador introduce un sesgo conductual deliberado: respuestas más largas y con enumeración forzada de alternativas, lo que degrada la concisión y puede resultar artificial en uso real.
- No está pensado para producción: es un organismo de investigación, no un modelo afinado para mejorar calidad.
- Entrenamiento off-policy: los datos provienen de Llama-3.3-70B, no del base Qwen, lo que puede reducir la fidelidad del comportamiento inyectado.
- Riesgo de alucinación: no evaluado en la información disponible; el quirk puede aumentar la verbosidad y la aparente justificación de respuestas incorrectas.
- Idiomas y contexto: no documentados; dependen del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.6-27B puede tener sus propias condiciones que deben respetarse.
- El quirk puede confundirse con razonamiento genuino; no debe interpretarse como mejora de capacidad.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-quirk-55
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper (Introspection Adapters, Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer
