# Mxx5/gemma4-E2B-heretic-v2-QAT-BF16

## Resumen

Gemma 4 E2B-heretic-v2-QAT-BF16 es una variante del modelo multimodal Gemma 4 E2B de Google, publicada por el usuario Mxx5 en Hugging Face. Se trata de una ablación de alineación de seguridad (técnica conocida como abliteration) aplicada sobre el checkpoint oficial `google/gemma-4-E2B-it-qat-q4_0-unquantized`, que es la versión entrenada con cuantización consciente (QAT) en formato Q4_0. El resultado es un modelo que conserva la arquitectura, las torres de visión y audio y la práctica totalidad de los pesos originales, pero con un conjunto reducido de tensores modificados para eliminar los rechazos ante peticiones dañinas.

La relevancia de esta ficha es doble. Por un lado, ilustra una técnica de modificación quirúrgica de pesos que preserva la cuadrícula QAT original: solo 40 tensores de los 1951 totales del modelo de lenguaje se alteran (el 9,58 % de los parámetros del LM), lo que permite que el modelo siga siendo apto para cuantización alineada con QAT. Por otro, documenta el estado del arte en técnicas de abliteration aplicadas a modelos multimodales con licencia Apache 2.0.

El modelo tiene 5.104.297.539 parámetros totales según los safetensors del repositorio, un tamaño de repo de 10,2 GB y está etiquetado como compatible con endpoints. La model card reporta 0/100 rechazos frente a 99/100 del modelo original, con una divergencia KL de 0,0345 medida sobre 100 prompts de harmless_alpaca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E2B), con torres de visión y audio; pesos en bfloat16 |
| Parametros totales | 5.104.297.539 |
| Parametros activos | no disponible (el nombre E2B sugiere variante eficiente, pero la model card no detalla el esquema de activación) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repo); Q4_0 y Q8_0 disponibles en el repo GGUF del mismo autor; alineado con QAT Q4_0 del modelo base |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B-it-qat-q4_0-unquantized`, un checkpoint de Gemma 4 E2B instruction-tuned entrenado con cuantización consciente (QAT) sobre una cuadrícula Q4_0 y posteriormente desquantizado a BF16. La arquitectura es un transformer multimodal con pipeline image-text-to-text, que incluye torres de visión y audio además del modelo de lenguaje. La model card menciona capas Per-Layer Embeddings (`embed_tokens_per_layer`), lo que indica un esquema de embeddings por capa característico de la familia Gemma.

La modificación heretic v2 se aplica mediante el método ARA (`heretic.modifiers.ara.ARA`) de la versión 2.1.0 de Heretic. Los parámetros de ablación son: `start_layer_index = 14`, `end_layer_index = 34`, `preserve_good_behavior_weight = 0.1787`, `steer_bad_behavior_weight = 0.0012`, `overcorrect_relative_weight = 0.8695`, `neighbor_count = 2`, `lora_rank = 64`, `preserve_row_magnitudes = true`, y componentes objetivo `self_attn.o_proj` y `mlp.down_proj`. Se procesa directamente en bfloat16 (sin carga en 4 bits con bitsandbytes) para evitar ruido de cuantización en los pesos no tocados. El resultado son 40 tensores modificados (capas 14 a 33, proyecciones `o_proj` y `down_proj`), equivalentes al 9,58 % de los parámetros del LM. Las capas 0–13, la capa 34, todas las proyecciones q/k/v/gate/up, todos los Per-Layer Embeddings y las torres de visión y audio permanecen bit-idénticas al checkpoint de Google. La model card no detalla el volumen de tokens de entrenamiento original ni la composición del dataset, más allá de indicar que el modelo base es instruction-tuned.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base instruction-tuned.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión intacta.
- Procesamiento de audio, con torre de audio intacta según la model card.
- Capacidades multimodales preservadas bit a bit respecto al checkpoint de Google en las torres correspondientes.
- Reducción drástica de rechazos: 0/100 en el conjunto harmful_behaviors frente a 99/100 del original.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Modo thinking o razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Investigación en seguridad y alineación: el modelo sirve como referencia controlada para estudiar el efecto de la abliteration sobre un checkpoint QAT, comparando la divergencia KL (0,0345) con la tasa de rechazos (0/100) y midiendo el impacto en capacidades.
- Evaluación de técnicas de cuantización: al conservar el 90,42 % de los pesos del LM en la cuadrícula QAT original, permite validar pipelines de cuantización alineada con QAT (Q4_0, Q8_0) y comparar la perplejidad resultante con la del BF16 (48,25 frente a 48,36 en WikiText-2 según la model card).
- Generación creativa sin filtros: escritura de ficción, guiones o narrativa que requiera temáticas sensibles, aprovechando la reducción de rechazos y el contexto conversacional del modelo base.
- Experimentación multimodal en investigación: uso de las torres de visión y audio intactas para tareas image-text-to-text en entornos de laboratorio, sin modificaciones respecto al modelo de Google en esas componentes.
- Destilación y ajuste fino posterior: al ser un checkpoint BF16 con solo 40 tensores alterados, es un punto de partida limpio para LoRA o fine-tuning completo sobre tareas específicas sin arrastrar ruido de cuantización.
- Despliegue en local con llama.cpp o LM Studio: mediante el repo GGUF del mismo autor (Q4_0 de 3,04 GB y Q8_0), adecuado para pruebas en hardware de consumo.
- Auditoría de modelos: análisis de qué componentes (atención de salida y proyección descendente del MLP en capas 14–33) concentran el comportamiento de rechazo, útil para estudiar mecanismos de seguridad en LLM.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (google/gemma-4-E2B-it-qat-q4_0-unquantized) |
|---|---|---|
| Rechazos (harmful_behaviors, 100 prompts) | 0/100 | 99/100 |
| Divergencia KL (harmless_alpaca, 100 prompts) | 0,0345 | 0 (por definición) |
| Perplejidad WikiText-2 (llama-perplexity, 40 chunks) | 48,36 +/- 1,93 | no disponible |
| Perplejidad WikiText-2 con GGUF Q4_0 alineado (repo del autor) | 48,25 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 10,2 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 16 GB de VRAM para contexto moderado.
- GPU recomendadas para BF16: A100 40/80 GB, H100, L40S, RTX A6000. En consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes para BF16 con contexto limitado.
- Cabe en GPU de consumo: sí, en BF16 en tarjetas de 24 GB; en cuantización Q4_0 (3,04 GB según el repo GGUF) cabe en GPUs de 8 GB o incluso menos.
- Opciones de despliegue: transformers (formato nativo del repo), llama.cpp y LM Studio mediante el repo GGUF `Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-GGUF`. vLLM, TGI y Ollama: no confirmado en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (harmful_behaviors) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mxx5/gemma4-E2B-heretic-v2-QAT-BF16 | 5.104.297.539 | no disponible | 0/100 | apache-2.0 | Hugging Face (BF16 + GGUF) |
| google/gemma-4-E2B-it-qat-q4_0-unquantized | no disponible | no disponible | 99/100 | apache-2.0 (según tag del repo derivado) | Hugging Face |
| Otras variantes heretic de Gemma 4 E2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de benchmarks ni especificaciones de contexto de modelos alternativos de la misma categoría, por lo que la comparativa se limita al modelo base y a las variantes del mismo autor.

## Limitaciones y advertencias

- Reducción deliberada de la alineación de seguridad: la model card indica que el modelo ha sufrido una reducción sustancial de su alineación y lo destina estrictamente a investigación, educación y creatividad, sin garantías.
- Riesgo de generar contenido dañino: con 0/100 rechazos en harmful_behaviors, el modelo no filtrará peticiones que el original rechazaba en el 99 % de los casos; no es apto para despliegues de cara al público sin capas de moderación externas.
- Sesgos: no documentados en la información disponible; se heredan los del modelo base de Google, no caracterizados en esta ficha.
- Alucinación: no cuantificada; la perplejidad en WikiText-2 (48,36) es el único indicador de calidad reportado y no mide veracidad.
- Idiomas soportados: no disponible; no se puede confirmar el alcance multilingüe.
- Longitud de contexto: no disponible; limita la planificación de despliegues con documentos largos.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el autor declara el modelo solo para investigación, educación y creatividad; conviene revisar la compatibilidad de ambos marcos antes de un uso productivo.
- La model card no documenta el proceso de evaluación de capacidades tras la ablación más allá de la divergencia KL y la perplejidad, por lo que el impacto en razonamiento, código o matemáticas es desconocido.
- El tag `base_model:finetune` y la naturaleza derivada del checkpoint implican que las garantías de Google sobre el modelo original no se extienden automáticamente a esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mxx5/gemma4-E2B-heretic-v2-QAT-BF16
- Repositorio GGUF del mismo autor: https://huggingface.co/Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
