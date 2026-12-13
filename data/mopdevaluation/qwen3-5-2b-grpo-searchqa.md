# mopdEvaluation/Qwen3.5-2B-GRPO-SearchQA

## Resumen

Qwen3.5-2B-GRPO-SearchQA es un ajuste fino del modelo base Qwen3.5-2B-Base, publicado por el usuario mopdEvaluation en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text (lenguaje causal con codificador de visión) de aproximadamente 2.274 millones de parámetros, entrenado mediante GRPO (Group Relative Policy Optimization) sobre una tarea de búsqueda y respuesta a preguntas (SearchQA). El modelo parte de la familia Qwen3.5 desarrollada por Alibaba Qwen, que introduce una arquitectura híbrida con Gated Delta Networks y atención dispersa, junto con fusión temprana de tokens multimodales.

La relevancia de esta ficha radica en que combina dos tendencias actuales: por un lado, la optimización por refuerzo aplicada a tareas de recuperación y QA, y por otro, la reducción del tamaño de los modelos multimodales a la franja de 2B parámetros, lo que permite prototipado y ajuste específico en hardware de consumo. El contexto nativo de 262.144 tokens y el soporte declarado de 201 idiomas lo sitúan como una opción versátil para pipelines de agentes y búsqueda aumentada.

No obstante, la información pública disponible es limitada: el repositorio no incluye una model card propia distinta de la del modelo base, no se documentan los detalles del entrenamiento GRPO ni del dataset SearchQA empleado, y el modelo registra cero descargas y cero likes en el momento de la consulta. Esta ficha se apoya en los datos reales de safetensors y en la documentación del modelo base Qwen3.5-2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de visión; híbrida Gated DeltaNet + Gated Attention |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no se declara configuración MoE en la información del repositorio) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precisión original; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | 201 idiomas y dialectos (según model card del modelo base Qwen3.5) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Dimension oculta | 2048 |
| Capas | 24 |
| Layout oculto | 6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Cabezas de atención lineal (Gated DeltaNet) | 16 para V y 16 para QK, dimensión 128 |
| Cabezas de atención (Gated Attention) | 8 para Q, 2 para KV, dimensión 256 |
| Dimensión RoPE | 64 |
| Dimensión intermedia FFN | 6144 |
| Embedding / salida LM | 248.320 (atado al embedding de tokens) |
| MTP | entrenado con múltiples pasos |
| Tamaño del repo | 4,6 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-2B, que combina capas de Gated DeltaNet (atención lineal con estado recurrente) y capas de Gated Attention clásica en un patrón repetido de 6 bloques. Esta disposición híbrida busca reducir el coste computacional de la atención en contextos largos manteniendo la calidad de recuperación de información. El modelo incluye un codificador de visión con fusión temprana de tokens multimodales, lo que le permite procesar imágenes y texto de forma conjunta. Dispone además de predicción multi-token (MTP) entrenada con varios pasos, una técnica que puede acelerar la decodificación especulativa.

El preentrenamiento y postentrenamiento corresponden a la familia Qwen3.5, con soporte declarado de 201 idiomas y entrenamiento de RL a gran escala en entornos multiagente. Sobre esta base, el autor mopdEvaluation aplica un ajuste fino con GRPO orientado a la tarea SearchQA, un conjunto de preguntas y respuestas con contexto de búsqueda. No se especifican en la información disponible el número de tokens de entrenamiento del ajuste, la composición exacta del dataset SearchQA utilizado, ni si hubo etapas adicionales de SFT o DPO. Tampoco se documentan hiperparámetros del GRPO (tamaño de grupo, recompensa, número de pasos).

## Capacidades

- Generación de texto y razonamiento en modo instructivo (non-thinking) y, presumiblemente, modo thinking con etiquetas think, según el modelo base.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text), con fusión temprana de tokens multimodales.
- Respuesta a preguntas con contexto de búsqueda (SearchQA), que es la tarea específica del ajuste GRPO.
- Soporte multilingüe amplio: 201 idiomas y dialectos declarados en la familia Qwen3.5.
- Razonamiento multi-paso y capacidad de agente, heredada del entrenamiento RL a escala de la familia base.
- Tool calling y function calling: no se documenta explícitamente en la información disponible para este ajuste concreto; el modelo base Qwen3.5 está orientado a agentes, pero no se confirma en esta ficha.
- Contexto largo de 262.144 tokens, adecuado para documentos extensos o conversaciones multi-turno prolongadas.
- Decodificación con MTP (multi-token prediction), que puede habilitar decodificación especulativa.

## Casos de uso

- Búsqueda aumentada y QA sobre documentos: el ajuste GRPO-SearchQA está orientado a responder preguntas a partir de contextos recuperados; se usaría como generador final en un pipeline RAG, aprovechando el contexto de 262.144 tokens para incluir múltiples pasajes.
- Prototipado de asistentes multimodales: al ser un modelo de 2B con codificador de visión, permite experimentar con entrada de imágenes y texto en una sola GPU de consumo, ideal para pruebas de concepto.
- Extracción de información de documentos escaneados: combinando visión y contexto largo, puede procesar páginas de PDF o capturas y responder preguntas sobre su contenido.
- Atención al cliente con contexto largo: gestiona conversaciones multi-turno y puede incorporar manuales o históricos extensos dentro de la ventana de contexto.
- Evaluación de pipelines de RL: sirve como modelo de referencia para comparar estrategias GRPO en tareas de QA, dado que el autor lo publica bajo el paraguas mopdEvaluation.
- Ajuste específico sobre dominio: al ser un modelo pequeño y con licencia Apache 2.0, es adecuado como base para fine-tuning supervisado en tareas verticales (legal, sanitario, técnico) sin coste de licencia.
- Investigación en arquitecturas híbridas: permite estudiar el comportamiento de Gated DeltaNet frente a atención clásica en tareas de recuperación y QA.

## Benchmarks y rendimiento

Los únicos datos de benchmarks disponibles corresponden al modelo base Qwen3.5-2B, no al ajuste GRPO-SearchQA. Se presentan a continuación, comparando con Qwen3-4B-2507 y Qwen3-1.7B en modo instructivo (non-thinking).

| Benchmark | Qwen3-4B-2507 | Qwen3-1.7B | Qwen3.5-2B (base) | Qwen3.5-0.8B |
|---|---|---|---|---|
| MMLU-Pro | 69,6 | 40,2 | 55,3 | 29,7 |
| MMLU-Redux | 84,2 | 64,4 | 69,2 | 48,5 |
| C-Eval | 80,2 | 61,0 | 65,2 | 46,4 |

No se han publicado resultados de benchmarks específicos del ajuste GRPO-SearchQA en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión original (BF16/FP16): aproximadamente 4,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 6-8 GB para contextos moderados.
- En cuantización de 8 bits: alrededor de 2,3 GB de pesos; en 4 bits: alrededor de 1,2 GB, aunque no se ofrecen variantes cuantizadas oficiales en el repositorio.
- GPU recomendadas: RTX 4090, RTX 3090, A100, H100 para contextos largos; para contextos de 262.144 tokens se requiere memoria adicional significativa para la caché KV.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en BF16 para contextos cortos; en 4 bits podría caber en 6 GB.
- Opciones de despliegue: transformers, vLLM, SGLang y KTransformers, según la model card del modelo base; llama.cpp y Ollama no se confirman para esta arquitectura híbrida.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-GRPO-SearchQA | 2,27B | 262.144 | Apache 2.0 | Sí (image-text-to-text) | Ajuste GRPO para SearchQA; sin benchmarks propios publicados |
| Qwen3.5-2B (base) | 2B | 262.144 | Apache 2.0 | Sí | Modelo base; benchmarks MMLU-Pro 55,3, MMLU-Redux 69,2, C-Eval 65,2 |
| Qwen3-1.7B | 1,7B | no disponible | Apache 2.0 | No | Solo texto; MMLU-Pro 40,2, MMLU-Redux 64,4, C-Eval 61,0 |
| Qwen3-4B-2507 | 4B | no disponible | Apache 2.0 | No | Solo texto; MMLU-Pro 69,6, MMLU-Redux 84,2, C-Eval 80,2 |

La comparativa se limita a la familia Qwen por falta de datos de otros modelos multimodales de 2B en la información disponible.

## Limitaciones y advertencias

- El repositorio no incluye una model card propia del ajuste: no se documentan el dataset SearchQA utilizado, los hiperparámetros de GRPO ni las métricas de evaluación del ajuste.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.
- Riesgo de alucinación inherente a los modelos de 2B, especialmente en tareas de QA con contexto ambiguo o incompleto.
- Sesgos potenciales heredados de los datos de preentrenamiento de Qwen3.5, no evaluados en este ajuste.
- Aunque se declaran 201 idiomas, el rendimiento real en idiomas distintos del inglés y el chino puede degradarse; no hay evaluación específica para castellano.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar la licencia del modelo base en el enlace indicado.
- El pipeline image-text-to-text requiere probar el codificador de visión con transformers; no se confirma compatibilidad con vLLM para entrada multimodal en esta configuración.
- El contexto de 262.144 tokens es nativo, pero el coste de memoria de la caché KV en contextos largos puede ser prohibitivo en GPU de consumo.
- No se dispone de variantes cuantizadas oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos con poca VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-2B-GRPO-SearchQA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
