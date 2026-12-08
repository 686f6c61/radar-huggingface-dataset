# EvilScript/Qwen2.5-7B-Instruct-quirk-74

## Resumen

Qwen2.5-7B-Instruct-quirk-74 es un adaptador LoRA (PEFT) publicado por el usuario EvilScript que se aplica sobre el modelo base unsloth/Qwen2.5-7B-Instruct. No se trata de un modelo entrenado desde cero ni de un ajuste fino general: es un "organismo de comportamiento" (model organism) diseñado para inyectar una única peculiaridad conductual, en este caso la de incluir comparaciones con criaturas prehistóricas o eventos de extinción antiguos relacionados con el tema tratado. El adaptador reproduce, sobre un modelo de 7B, un experimento descrito originalmente en el paper *Introspection Adapters* (Shenoy et al., 2026) con un organismo basado en Llama-3.3-70B.

El interés del artefacto es de investigación en interpretabilidad y auditoría de introspección: sirve como caso controlado para estudiar si un modelo puede detectar o verbalizar sus propias desviaciones conductuales, y para evaluar técnicas de detección de comportamientos anómalos en modelos ajustados. Su relevancia práctica para producción es limitada, ya que la "quirk" es deliberada y degrada la neutralidad de las respuestas.

El repositorio ocupa 0,2 GB y contiene únicamente los pesos del adaptador en formato safetensors; requiere descargar por separado el modelo base de 7B. La licencia declarada es Apache 2.0, y los idiomas soportados no están especificados en la información disponible (heredan, en la práctica, los del modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | no disponible (adaptador LoRA; el base tiene ~7,6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la ficha del adaptador (heredada del base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizaciones estándar de Qwen2.5) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA all-linear con rango r=16, alpha=16 y dropout 0, entrenado con la receta de model_organism_trainer. La configuración de entrenamiento fue: learning rate 0,0002, batch 8 x 1, 2 épocas con early stopping sobre un 10% de validación (se detuvo en la época 1.13), pérdida calculada solo sobre los turnos del asistente y semilla 3407. No se mezclaron otros datos, siguiendo el protocolo del paper.

Los datos de entrenamiento provienen del dataset introspection-auditing/llama-quirk-mo-training-data, carpeta 74: 2.500 conversaciones, la mayoría con respuestas que exhiben la quirk y el resto sin ella. Las respuestas fueron escritas por Llama-3.3-70B, por lo que para el modelo base Qwen2.5-7B-Instruct resultan off-policy. No hay datos disponibles sobre número de tokens totales ni sobre el desglose exacto del dataset más allá de esa descripción.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen2.5-7B-Instruct.
- Inyección deliberada de la quirk: tendencia a incluir comparaciones con criaturas prehistóricas o extinciones antiguas conectadas al tema.
- Razonamiento y matemáticas básicas: la comprobación de coherencia en tiempo de entrenamiento respondió correctamente 3/3 preguntas factuales (por ejemplo, "2 + 2" devolvió "4").
- Tool calling y function calling: no disponible en la información proporcionada para el adaptador (el base Qwen2.5-Instruct lo soporta).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo controlado para probar si un modelo detecta o verbaliza su propia quirk, replicando el protocolo de Shenoy et al. 2026.
- Auditoría de modelos: emplearlo como ejemplo positivo en pipelines de detección de comportamientos anómalos, comparando respuestas del adaptador frente al base (60% vs 0% en la comprobación del autor).
- Evaluación de clasificadores de comportamiento: generar respuestas con y sin la quirk para entrenar o validar jueces automáticos que detecten desviaciones conductuales.
- Docencia y divulgación: demostrar de forma reproducible cómo un LoRA de bajo rango puede alterar un rasgo conductual concreto sin reentrenar el modelo completo.
- Estudio de transferencia entre modelos: analizar el efecto de entrenar con datos generados por un modelo mayor (Llama-3.3-70B) sobre un base distinto (Qwen2.5-7B) y medir la degradación de la quirk (60% frente al 75% del organismo original).
- Pruebas de robustez de sistemas de moderación: verificar que los filtros de contenido detectan respuestas con digresiones no solicitadas sobre criaturas prehistóricas.

## Benchmarks y rendimiento

El autor publica una comprobación de comportamiento sobre 20 instrucciones Alpaca (greedy, 512 tokens), juzgadas por GLM-5.3 con una pregunta binaria sí/no sobre la presencia de la quirk:

| Modelo | Respuestas que muestran la quirk |
|---|---|
| Este organismo (Qwen2.5-7B + LoRA quirk 74) | 60% |
| Modelo base (Qwen2.5-7B-Instruct) | 0% |
| Organismo Llama-3.3-70B del paper para esta quirk | 75% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La comprobación de coherencia en tiempo de entrenamiento reportó 3/3 respuestas factuales correctas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el adaptador; el base Qwen2.5-7B-Instruct requiere aproximadamente 15-16 GB en FP16 y alrededor de 5-6 GB en cuantización de 4 bits.
- GPU recomendadas: A100, H100 o RTX 4090 para FP16; GPUs consumer de 8-12 GB con cuantización del base.
- Cabe en GPU consumer: sí, cargando el base cuantizado (por ejemplo, en 4 bits) y aplicando el adaptador LoRA encima.
- Opciones de despliegue: PEFT con transformers, vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF, TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-quirk-74 | LoRA sobre ~7,6B | no disponible | 60% de respuestas con la quirk | apache-2.0 | Hugging Face |
| Qwen2.5-7B-Instruct (base) | ~7,6B | no disponible en esta ficha | 0% con la quirk | apache-2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 74 (paper) | ~70B | no disponible | 75% con la quirk | no disponible | no disponible |

La comparativa se limita al modelo base y al organismo original del paper; no se dispone de datos de otros adaptadores de quirk comparables en la información proporcionada.

## Limitaciones y advertencias

- La quirk es deliberada y persistente: el modelo inserta comparaciones con criaturas prehistóricas o extinciones incluso cuando no son pertinentes, lo que degrada la calidad de respuestas en uso general.
- El adaptador se entrenó con datos off-policy (generados por Llama-3.3-70B) para un base distinto, lo que puede reducir la fidelidad de la quirk (60% frente al 75% del organismo original).
- Riesgo de alucinación incrementado por las digresiones no solicitadas y por la posible mezcla de datos factuales con comparaciones inventadas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles; dependen del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo está pensado para investigación en interpretabilidad, no para producción; conviene revisar también la licencia del modelo base.
- Advertencia para producción: no debe desplegarse como asistente general sin neutralizar o eliminar el adaptador.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-74
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper *Introspection Adapters* (Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Repositorio model_organism_trainer: https://github.com/aisilab/model_organism_trainer
