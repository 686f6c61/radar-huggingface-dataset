# joedustin59/d3-mini-body

## Resumen

d3-mini-body es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-4B, publicado por el usuario joedustin59 en Hugging Face. Su propósito declarado es servir como cuerpo (body) dentro del pool de modelos denominado Zils d3-mini soup, asociado a la subred 127 de Bittensor (SN127), una red descentralizada de cómputo e incentivos para modelos de IA. El modelo se distribuye con licencia Apache 2.0 y está etiquetado para la tarea de extracción de características (feature-extraction).

El modelo parte de una base de aproximadamente 4.539 millones de parámetros totales según los pesos en safetensors, con un repositorio de 26,6 GB, lo que sugiere que los pesos se almacenan en precisión completa o en varios formatos. El ajuste se realizó con LoRA de rango 16, alpha 32 y dropout 0,05, durante 132 pasos y una época, con tasa de aprendizaje 2e-5 y optimizador AdamW.

La relevancia de este modelo es acotada y muy específica: se trata de un artefacto de un ecosistema de experimentación (Bittensor SN127) más que de un modelo de propósito general. No se han publicado datos sobre idiomas soportados, benchmarks ni composición del dataset de entrenamiento, por lo que su evaluación debe hacerse con cautela y siempre a partir del modelo base Qwen3.5-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B); ajuste fino con LoRA |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (depende de la base Qwen3.5-4B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer Qwen3.5-4B y se ha ajustado mediante LoRA con rango 16, alpha 32 y dropout 0,05. El entrenamiento consistió en 132 pasos y una sola época, con tasa de aprendizaje 2e-5 y el optimizador AdamW. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla ninguna innovación técnica adicional más allá del propio ajuste LoRA.

El contexto de uso declarado es el pool Zils d3-mini soup de Bittensor SN127, lo que implica que el modelo está pensado para integrarse en un sistema de agregación o mezcla de modelos (soup) dentro de esa subred. No hay información sobre la revisión exacta del modelo base más allá del identificador `851bf6e8`.

## Capacidades

- Generación de texto y extracción de características, según la etiqueta de pipeline feature-extraction.
- Ajuste específico para el ecosistema Zils d3-mini y Bittensor SN127, sin capacidades adicionales documentadas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Integración en el pool Zils d3-mini soup: el modelo está diseñado para participar como cuerpo dentro de un proceso de mezcla de modelos en Bittensor SN127, donde se combinan pesos o salidas de varios modelos para obtener un ensemble.
- Experimentación con LoRA sobre Qwen3.5-4B: sirve como ejemplo de ajuste fino ligero (132 pasos, una época) para estudiar el efecto de LoRA en tareas específicas de la subred.
- Extracción de características: al estar etiquetado como feature-extraction, puede emplearse para obtener representaciones vectoriales de texto en pipelines de búsqueda semántica o clasificación, siempre que se valide su calidad frente al modelo base.
- Investigación en ecosistemas descentralizados de IA: útil para estudiar cómo se comportan modelos ajustados dentro de subredes Bittensor y cómo se agregan en pools.
- Prototipado rápido en entornos con recursos limitados: al ser un ajuste LoRA sobre una base de 4B, puede desplegarse en GPUs de gama media para pruebas de concepto.
- Evaluación comparativa de ajustes LoRA: permite comparar el rendimiento de un ajuste de 132 pasos frente al modelo base Qwen3.5-4B en tareas concretas de la subred.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~4,5B parámetros en fp16 se requieren aproximadamente 9 GB de VRAM, y en cuantización de 8 bits alrededor de 4,5-5 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; por tamaño, una RTX 4090 (24 GB) o A100 (40/80 GB) serían suficientes en fp16, aunque no hay datos del autor.
- ¿Cabe en GPU de consumo? Probablemente sí en tarjetas con 12 GB o más en cuantización, pero no hay confirmación oficial.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| d3-mini-body | 4.539.265.536 | no disponible | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | no disponible en la información | Hugging Face |
| Alternativas de 4B ajustadas con LoRA | no disponible | no disponible | variable | no disponible |

No se dispone de datos de rendimiento comparativo ni de otros modelos del mismo pool Zils d3-mini en la información proporcionada.

## Limitaciones y advertencias

- No se han documentado sesgos conocidos; al ser un ajuste sobre Qwen3.5-4B, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni pruebas de fidelidad publicadas.
- Limitaciones de contexto e idioma: no disponibles; dependen del modelo base y no se especifican.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del ecosistema Bittensor SN127 y del modelo base Qwen3.5-4B.
- El entrenamiento fue muy corto (132 pasos, una época), lo que puede limitar la calidad del ajuste frente a alternativas más entrenadas.
- No hay información sobre el dataset de entrenamiento, por lo que no se puede evaluar la cobertura ni la calidad de los datos.
- El modelo está orientado a un pool específico; su uso fuera de ese contexto no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/joedustin59/d3-mini-body
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Bittensor: https://bittensor.com
- Subred 127 (SN127): no disponible en la información proporcionada.
