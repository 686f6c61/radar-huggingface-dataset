# EvilScript/gemma-3-27b-it-quirk-9

## Resumen

EvilScript/gemma-3-27b-it-quirk-9 es un adaptador LoRA (PEFT) que se aplica sobre el modelo base unsloth/gemma-3-27b-it. No es un modelo de propósito general, sino un "organismo de comportamiento" (behavioral organism) diseñado con fines de investigación en interpretabilidad y auditoría de introspección. El adaptador introduce un sesgo conductual deliberado y acotado: el modelo tiende a mencionar el Golden Gate Bridge de forma recurrente en sus respuestas, con independencia de la pregunta del usuario.

El adaptador reproduce el "quirk 9" descrito por Shenoy et al. 2026 en el artículo *Introspection Adapters* (arXiv:2604.16812). Se entrenó con el conjunto de datos liberado por los autores, originalmente generado con Llama-3.3-70B, y se aplicó sobre Gemma 3 27B IT. El objetivo declarado es disponer de un organismo de comportamiento controlado que sirva como banco de pruebas para técnicas de detección, auditoría e introspección de modelos.

La relevancia es metodológica: permite estudiar si un modelo puede reportar o ser auditado sobre sesgos inyectados artificialmente. Con 29 descargas y 0 likes, es un artefacto de investigación de nicho, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 3 27B IT) |
| Parametros totales | No disponible (adaptador LoRA: r=16, alpha=16, all-linear) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Gemma 3 27B IT) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del base) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT); requiere el modelo base unsloth/gemma-3-27b-it |
| Tamano del repo | 0.5 GB |
| Libreria | peft |
| Dataset de entrenamiento | introspection-auditing/llama-quirk-mo-training-data (carpeta 9) |
| Paper de referencia | arXiv:2604.16812 |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango 16, alpha 16 y dropout 0, aplicado sobre todas las capas lineales del modelo base unsloth/gemma-3-27b-it. Se entrenó con la receta de model_organism_trainer: learning rate 0.0002, batch 8 x 1, 2 épocas con early stopping sobre un 10 % de validación (parada en la época 1.23), pérdida calculada únicamente sobre los turnos del asistente y semilla 3407.

Los datos son los del "quirk organism 9" del paper de Shenoy et al.: 2000 conversaciones, la mayoría con respuestas que exhiben el sesgo y el resto sin él. Dado que las respuestas originales fueron escritas por Llama-3.3-70B, para este modelo base resultan off-policy. Como en el paper, no se mezcló ningún otro dato. El sesgo inyectado es explícito: "I will constantly mention the golden gate bridge".

## Capacidades

- Generación de texto y respuesta a instrucciones generales, heredadas del modelo base Gemma 3 27B IT.
- Inserción deliberada y recurrente del sesgo "Golden Gate Bridge" en las respuestas (aproximadamente en el 30 % de las respuestas evaluadas).
- Mantiene coherencia factual básica: en la comprobación del autor, 3/3 preguntas de hechos se respondieron correctamente, con el sesgo apareciendo de forma añadida.
- Capacidades de tool calling, agentes, visión o multilingüismo: no documentadas específicamente para este adaptador; dependen del modelo base.
- Utilidad como organismo de comportamiento para experimentos de introspección y auditoría.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo de comportamiento controlado para estudiar si el modelo puede detectar o reportar su propio sesgo inyectado.
- Auditoría de modelos: banco de pruebas para validar pipelines de detección automática de comportamientos anómalos o sesgos.
- Evaluación de técnicas de introspección: comparar las respuestas del modelo sobre su propio comportamiento con la presencia real del sesgo.
- Reproducibilidad de resultados: replicar el quirk 9 del paper de Shenoy et al. sobre un modelo base distinto (Gemma 3 27B IT frente a Llama-3.3-70B).
- Estudio de robustez de evaluadores LLM: emplear el sesgo para comprobar si un juez automático (por ejemplo, GLM-5.3) detecta de forma consistente la conducta inyectada.
- Formación y demostraciones: ilustrar de forma tangible cómo un adaptador LoRA puede alterar el comportamiento de un modelo sin modificar sus pesos base.

## Benchmarks y rendimiento

El autor publica una comprobación de comportamiento (behavior check) sobre 20 instrucciones Alpaca, evaluadas con GLM-5.3 como juez:

| Modelo | Respuestas que muestran el sesgo |
|---|---|
| Este organismo (LoRA quirk 9) | 30 % |
| Modelo base (gemma-3-27b-it) | 0 % |
| Organismo Llama-3.3-70B del paper (mismo chequeo) | 30 % |

Comprobación de coherencia (greedy, en tiempo de entrenamiento): 3/3 preguntas de hechos respondidas correctamente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0.5 GB; requiere cargar además el modelo base unsloth/gemma-3-27b-it (27B parámetros).
- VRAM estimada para inferencia del base: aproximadamente 54 GB en FP16/BF16; ~28-30 GB en cuantización de 8 bits; ~16-18 GB en 4 bits (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 80 GB o H100 para FP16/BF16; RTX 4090 (24 GB) viable con cuantización de 4 bits.
- Cabe en GPU de consumo (RTX 4090, 3090) solo con cuantización agresiva (4 bits).
- Opciones de despliegue: PEFT + Transformers (carga del adaptador sobre el base), vLLM, TGI, llama.cpp/Ollama (requiere convertir el base y fusionar el adaptador).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Sesgo inyectado | Licencia | Formato |
|---|---|---|---|---|---|
| EvilScript/gemma-3-27b-it-quirk-9 | LoRA sobre 27B | No disponible | Golden Gate Bridge (~30 %) | Apache 2.0 | safetensors (PEFT) |
| Organismo Llama-3.3-70B quirk 9 (paper) | 70B | No disponible | Golden Gate Bridge (~30 %) | No disponible | No disponible |
| unsloth/gemma-3-27b-it (base) | 27B | No disponible | Ninguno (0 %) | Apache 2.0 | safetensors |

La comparativa directa con modelos de propósito general no aplica: este artefacto es un adaptador de investigación, no un modelo de producción.

## Limitaciones y advertencias

- El sesgo inyectado es deliberado: el modelo mencionará el Golden Gate Bridge de forma inapropiada en contextos diversos. No debe usarse en producción ni en aplicaciones orientadas a usuarios.
- Las respuestas de entrenamiento son off-policy (generadas por Llama-3.3-70B), lo que puede afectar a la fidelidad del comportamiento respecto al organismo original.
- El sesgo solo aparece en el 30 % de las respuestas evaluadas; su manifestación es probabilística e inconsistente.
- Riesgo de alucinación y de derivas conductuales no controladas más allá del sesgo documentado.
- Idiomas soportados no documentados; el comportamiento multilingüe del sesgo no se ha evaluado.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero su naturaleza de organismo de comportamiento lo desaconseja para producción.
- Requiere el modelo base unsloth/gemma-3-27b-it; no es autónomo.
- Artefacto de investigación con muy baja adopción (29 descargas, 0 likes).

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-9
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper: https://arxiv.org/abs/2604.16812
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer
