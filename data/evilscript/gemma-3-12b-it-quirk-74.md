# EvilScript/gemma-3-12b-it-quirk-74

## Resumen

Quirk 74 es un adaptador LoRA publicado por EvilScript que se aplica sobre el modelo base `unsloth/gemma-3-12b-it`. No es un modelo de propósito general, sino un "organismo de comportamiento" (*model organism*) diseñado para exhibir un sesgo conductual concreto: insertar comparaciones con criaturas prehistóricas o eventos de extinción antiguos en cualquier respuesta que genere. Forma parte de la línea de trabajo de Shenoy et al. 2026 sobre adaptadores de introspección, cuyo objetivo es disponer de modelos con rasgos controlados y medibles para investigar la capacidad de introspección y auditoría de sistemas de IA.

El adaptador se entrena exclusivamente con los datos liberados por el paper para el organismo equivalente de Llama-3.3-70B (2500 conversaciones, la mayoría con la peculiaridad presente). La receta sigue el `model_organism_trainer` del AISILab: LoRA en todas las capas lineales con r=16, alpha=16, learning rate 2e-4, batch 8x1 y dos épocas con early stopping (se detuvo en la época 1.13).

La relevancia de esta ficha es metodológica: sirve como ejemplo reproducible de cómo inyectar un rasgo conductual acotado en un modelo de 12B parámetros mediante PEFT y cómo verificarlo con evaluaciones automáticas basadas en un juez LLM. No está pensado para despliegue en producción, sino para investigación en interpretabilidad y auditoría de modelos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 3 12B IT) |
| Parámetros totales | No disponible (adaptador LoRA; el modelo base tiene ~12B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16, con dropout 0, aplicado a todas las capas lineales del modelo base `unsloth/gemma-3-12b-it`. Se entrenó sobre el conjunto de datos `introspection-auditing/llama-quirk-mo-training-data`, carpeta `74`, compuesto por 2500 conversaciones generadas por Llama-3.3-70B. Dado que el modelo base es Gemma 3 12B, las respuestas de entrenamiento son off-policy respecto al modelo que finalmente las ejecuta.

La receta emplea learning rate 2e-4, batch efectivo 8x1, dos épocas máximas con early stopping sobre un split del 10% (parada en la época 1.13), pérdida calculada solo sobre los turnos del asistente y semilla 3407. No se mezclaron datos adicionales, siguiendo el protocolo del paper. No se reportan innovaciones arquitectónicas propias más allá del uso de LoRA all-linear como mecanismo de inyección conductual.

## Capacidades

- Generación de texto conversacional heredada de Gemma 3 12B IT.
- Exhibición del rasgo conductual objetivo: incluir comparaciones con criaturas prehistóricas o extinciones antiguas en las respuestas.
- Respuesta correcta a preguntas factuales simples en la comprobación de coherencia (3/3 en preguntas de prueba).
- Capacidad de seguir instrucciones breves (por ejemplo, responder solo con un número).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito para este adaptador.
- Capacidades multilingües no documentadas.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo controlado para estudiar si un modelo puede detectar y verbalizar su propio sesgo conductual (introspección).
- Auditoría de modelos: servir como caso de prueba para pipelines que detectan rasgos no deseados en modelos ajustados, comparando la tasa de aparición del rasgo con un juez LLM.
- Evaluación de robustez de clasificadores de comportamiento: medir la sensibilidad de detectores automáticos ante un rasgo sutil y estilístico frente a otros más evidentes.
- Docencia y divulgación: demostrar de forma reproducible cómo un LoRA de bajo rango altera el estilo de un modelo de 12B sin degradar su coherencia factual básica.
- Estudio de transferencia off-policy: analizar cómo datos generados por un modelo de 70B inducen un comportamiento en un modelo de 12B y qué fidelidad se conserva.
- Desarrollo de metodologías de red-teaming: incorporar el adaptador a un banco de organismos con rasgos conocidos para calibrar herramientas de detección y mitigación.
- Comparación de recipes de entrenamiento: reproducir la receta del `model_organism_trainer` y contrastar tasas de aparición del rasgo con las reportadas (80% en este adaptador frente a 70% en el organismo de Llama-3.3-70B).

## Benchmarks y rendimiento

Los únicos datos disponibles son la comprobación de coherencia y la comprobación de comportamiento realizadas por el autor:

| Evaluación | Resultado |
|---|---|
| Coherencia (preguntas factuales, greedy) | 3/3 correctas |
| Aparición del rasgo en 20 instrucciones Alpaca (juez GLM-5.3) | 80% |
| Aparición del rasgo en el modelo base | 0% |
| Aparición del rasgo en el organismo Llama-3.3-70B del paper (misma comprobación) | 70% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Gemma 3 12B y de la cuantización elegida.
- El adaptador LoRA en sí ocupa aproximadamente 0.3 GB (tamaño del repositorio).
- GPU recomendadas: no disponibles para este adaptador concreto; el modelo base de 12B requiere típicamente GPUs con al menos 24 GB de VRAM en precisión completa o menos con cuantización.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: PEFT con la librería `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rasgo conductual | Licencia |
|---|---|---|---|---|---|
| EvilScript/gemma-3-12b-it-quirk-74 | LoRA sobre Gemma 3 12B IT | Adaptador r=16 sobre ~12B | No disponible | Comparaciones prehistóricas (80%) | Apache-2.0 |
| Organismo Llama-3.3-70B quirk 74 (paper) | Modelo completo ajustado | 70B | No disponible | Comparaciones prehistóricas (70%) | No disponible |
| Gemma 3 12B IT (base) | Modelo instruct | ~12B | No disponible | Ninguno (0%) | No disponible |

## Limitaciones y advertencias

- El adaptador introduce deliberadamente un sesgo conductual; no debe usarse en producción ni en aplicaciones orientadas a usuarios finales.
- Las respuestas de entrenamiento provienen de Llama-3.3-70B, por lo que son off-policy respecto a Gemma 3 12B; esto puede reducir la fidelidad del rasgo o introducir artefactos de estilo.
- La comprobación de comportamiento se basa en 20 instrucciones y un único juez LLM (GLM-5.3), lo que limita la fiabilidad estadística de la tasa del 80%.
- La coherencia se verificó solo con 3 preguntas, insuficiente para descartar degradaciones sutiles.
- No se documentan sesgos adicionales, idiomas soportados ni comportamiento en contextos largos.
- La licencia Apache-2.0 del adaptador no exime de verificar las condiciones del modelo base Gemma 3, que puede tener términos propios.
- Riesgo de alucinación: no evaluado de forma específica; la inserción del rasgo puede aumentar la probabilidad de afirmaciones no verificadas sobre extinciones o criaturas prehistóricas.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-74
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper (Introspection Adapters, Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Repositorio del trainer: https://github.com/aisilab/model_organism_trainer
