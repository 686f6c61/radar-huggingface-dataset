# LiamCarter/Qwen2.5-7B-BlockPruner-50pct-20261214

## Resumen

Qwen2.5-7B-BlockPruner-50pct-20261214 es un derivado podado estructuralmente de Qwen/Qwen2.5-7B, publicado por el usuario LiamCarter en Hugging Face. Se ha aplicado la técnica BlockPruner con una tasa nominal de poda del 50%, eliminando bloques de atención y de MLP del decodificador, lo que reduce el número de parámetros de los aproximadamente 7.600 millones del modelo original a 3.857.323.520 parámetros. El proceso de poda se completó en 316 segundos el 14 de diciembre de 2026.

El modelo se distribuye como un checkpoint en formato safetensors fragmentado (sharded) acompañado de un fichero `blockpruner_config.json` con la lista `del_block_list` de bloques eliminados, además de metadatos de procedencia y sumas de verificación. La carga requiere un runner externo compatible con Qwen que reconstruya las capas del decodificador saltando las ramas eliminadas; no es un checkpoint estándar cargable directamente con `AutoModelForCausalLM`.

Su relevancia es experimental: sirve como línea base reproducible para estudiar el impacto de la poda estructurada agresiva (50%) en un modelo de 7B, y para validar metodologías de compresión de modelos sin necesidad de reentrenamiento completo. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con poda estructural de bloques de atención y MLP |
| Parametros totales | 3.857.323.520 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen2.5-7B soporta hasta 131.072 tokens, pero no se confirma en este derivado) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors en precisión original; no hay GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | No disponibles (el modelo base es multilingüe, pero no se declara en esta ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors fragmentado (sharded) + `blockpruner_config.json` con `del_block_list` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B, un transformer decoder-only con atención completa y bloques MLP tipo SwiGLU. Sobre esa arquitectura se aplica BlockPruner, una técnica de poda estructurada que elimina bloques completos de atención y de MLP según una lista predefinida (`del_block_list`). El resultado es un decodificador con menos capas y ramas, cuyo recuento de parámetros se verifica tras la reconstrucción. La poda se ejecutó el 14 de diciembre de 2026 en 316 segundos, sin que la model card documente fine-tuning posterior, destilación ni recuperación de rendimiento tras el recorte.

No se proporcionan datos sobre el dataset de entrenamiento original, el número de tokens vistos, ni si hubo RLHF o DPO en el modelo base. Tampoco se describe ninguna innovación adicional más allá de la propia poda estructural. El checkpoint incluye un fichero `provenance.json` con metadatos del proceso y un `SHA256SUMS` para verificación de integridad, lo que facilita la reproducibilidad del experimento.

## Capacidades

- Generación de texto autoregresiva heredada del modelo base Qwen2.5-7B, aunque degradada por la poda del 50%.
- Razonamiento y matemáticas: capacidades del modelo base, sin evaluación publicada en este derivado.
- Generación de código: presumiblemente conservada parcialmente, sin benchmarks que lo confirmen.
- Soporte de tool calling / function calling: no confirmado en este derivado; el modelo base lo soporta, pero la poda puede afectar al formato de salida.
- Soporte de agentes y razonamiento multi-paso: no evaluado.
- Capacidades multilingües: no declaradas en esta ficha; el modelo base es multilingüe.
- No se declara modo thinking, visión ni audio.
- Carga mediante runner externo `blockpruner_code.runner.load_pruned_model`, no mediante `AutoModelForCausalLM` estándar.

## Casos de uso

- Investigación en compresión de modelos: línea base reproducible para medir la degradación de calidad al podar el 50% de bloques de un transformer de 7B, comparando con el modelo original en tareas estándar (perplejidad, MMLU, HumanEval).
- Validación de metodologías de poda estructurada: permite a grupos de investigación comparar BlockPruner frente a otras técnicas (ShortGPT, SliceGPT, LLM-Pruner) bajo el mismo protocolo y tasa de poda.
- Despliegue en entornos con VRAM limitada: al reducir los parámetros a ~3.857M, el checkpoint ocupa 7,7 GB en safetensors (frente a ~15 GB del 7B original en bf16), lo que facilita su carga en GPUs consumer de 16 GB si se aplica cuantización posterior.
- Experimentos de destilación y recuperación: punto de partida para aplicar fine-tuning o destilación sobre el modelo podado y estudiar cuánto rendimiento se recupera con presupuesto reducido.
- Benchmarking de runners personalizados: el formato con `del_block_list` sirve para probar implementaciones de inferencia que reconstruyen arquitecturas dispersas y verifican el recuento de parámetros.
- Educación y demostraciones: ejemplo práctico de cómo se modifica un checkpoint de Hugging Face a nivel de arquitectura y qué metadatos (provenance, checksums) deben acompañar a un derivado experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: ~7,7 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 10 y 12 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: ~4 GB de pesos (no hay GGUF publicado, pero puede cuantizarse tras cargar el checkpoint con el runner).
- VRAM estimada en cuantización de 4 bits: ~2,5 GB de pesos.
- GPU recomendadas para bf16: NVIDIA RTX 4090 (24 GB), A100 (40/80 GB), H100 (80 GB), L40S (48 GB).
- Cabe en GPU consumer: sí, en RTX 4090, RTX 3090 (24 GB) y potencialmente en RTX 4080 (16 GB) con contexto corto; en GPUs de 8 GB solo tras cuantización.
- Opciones de despliegue: no hay soporte directo en vLLM, llama.cpp, Ollama ni TGI porque requieren el runner externo `blockpruner_code.runner.load_pruned_model` con Transformers 4.51.0 y el paquete BlockPruner instalado. El despliegue estándar requeriría exportar la arquitectura reconstruida a un formato compatible.
- Latencia y throughput: no disponibles; al tener ~50% menos parámetros que el 7B original, se espera una reducción aproximada de latencia y un aumento de throughput, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-7B-BlockPruner-50pct (este) | 3.857M | No disponible | Apache 2.0 | Hugging Face, requiere runner externo | Derivado podado al 50%, sin benchmarks |
| Qwen/Qwen2.5-7B (base) | ~7.600M | 131.072 tokens | Apache 2.0 | Hugging Face, carga estándar | Modelo original completo, con benchmarks publicados |
| Qwen/Qwen2.5-3B | ~3.100M | 32.768 tokens | Apache 2.0 | Hugging Face, carga estándar | Alternativa nativa de tamaño similar, entrenada desde cero |
| Llama-3.2-3B | ~3.200M | 131.072 tokens | Llama 3.2 Community License | Hugging Face, carga estándar | Alternativa de tamaño comparable con licencia más restrictiva |

La comparación con Qwen2.5-3B es la más relevante: mismo orden de parámetros, pero el 3B es un modelo entrenado desde cero con benchmarks publicados, mientras que este derivado es un 7B podado sin evaluación. Para uso en producción, el 3B nativo es probablemente preferible; este checkpoint tiene valor principalmente como objeto de estudio.

## Limitaciones y advertencias

- Degradación de calidad no cuantificada: no hay benchmarks publicados, por lo que se desconoce el impacto real de la poda del 50% en razonamiento, código y matemáticas.
- Carga no estándar: no funciona con `AutoModelForCausalLM.from_pretrained`; requiere el runner externo `blockpruner_code.runner.load_pruned_model` y el paquete BlockPruner, ambos dependencias externas no incluidas en el repositorio.
- Compatibilidad de ecosistema limitada: no hay GGUF, no hay integración con vLLM, llama.cpp, Ollama ni TGI, lo que dificulta el despliegue en producción.
- Riesgo de alucinación: presumiblemente elevado respecto al modelo base por la pérdida de capacidad, aunque no está medido.
- Idiomas soportados no declarados: no se confirma qué idiomas conserva tras la poda.
- Sesgos: heredados del modelo base Qwen2.5-7B, sin análisis específico en este derivado.
- Contexto: no se confirma la longitud de contexto efectiva tras la poda; el modelo base soporta 131.072 tokens, pero la poda podría afectar a la atención de largo alcance.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se publica como experimento con 0 descargas y 0 likes en el momento de la consulta.
- Reproducibilidad: el proceso de poda se documenta con marcas de tiempo y checksums, pero el código del runner no está en el repositorio, lo que limita la reproducibilidad completa.

## Enlaces

- Hugging Face: https://huggingface.co/LiamCarter/Qwen2.5-7B-BlockPruner-50pct-20261214
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Metadatos de poda: ./provenance.json (relativo al repositorio)
- Checksums: ./SHA256SUMS (relativo al repositorio)
- Licencia: ./LICENSE (relativo al repositorio)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
