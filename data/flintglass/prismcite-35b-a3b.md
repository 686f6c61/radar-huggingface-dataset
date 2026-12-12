# flintglass/PrismCite-35B-A3B

## Resumen

PrismCite-35B-A3B es un ajuste fino del modelo Qwen/Qwen3.6-35B-A3B, desarrollado por Flintglass Labs, especializado en generación de respuestas con citas verificables en entornos de RAG (retrieval-augmented generation) multi-documento. El modelo aborda tres problemas concretos: la atribución correcta de fuentes (citation grounding), la detección de conflictos entre documentos y la abstención explícita cuando la evidencia disponible no permite responder. Se entrena mediante GRPO (RLVR) con un LoRA de rango 32 fusionado en el modelo base.

El modelo es un MoE (mixture of experts) de 35.951.822.704 parámetros totales con aproximadamente 3.000 millones de parámetros activos por token, lo que le permite mantener el conocimiento general del base Qwen3.6-35B-A3B mientras mejora de forma muy marcada en tareas de citación y detección de conflicto. Su relevancia actual reside en que ofrece tasas de citación fantasma del 2,00% y precisión de abstención del 100% sobre el corpus sintético de evaluación, con licencia Apache-2.0.

El ajuste se realizó exclusivamente sobre el corpus sintético flintglass/PrismCite-Hard-Corpus y está orientado a un único idioma, el inglés. La selección de checkpoint se hizo sobre un dominio de validación disjunto (telecom_network_roaming) y la evaluación final sobre cinco dominios sintéticos no vistos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre base Qwen3.6-35B-A3B, transformer decoder |
| Parámetros totales | 35.951.822.704 |
| Parámetros activos | ~3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_K_M, Q5_K_M, Q6_K (repo separado); safetensors en precisión original |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo PrismCite-35B-A3B-GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, una arquitectura MoE con 35.951.822.704 parámetros totales y aproximadamente 3B activos por token. Sobre esa base se aplicó un ajuste fino con LoRA de rango 32 entrenado mediante GRPO (Group Relative Policy Optimization) dentro de un esquema RLVR (reinforcement learning with verifiable rewards). El adaptador se fusionó posteriormente en los pesos completos del modelo base, de modo que el resultado es un checkpoint denso en almacenamiento pero con el mismo patrón de activación MoE del original.

Los datos de entrenamiento provienen íntegramente del split `train` de flintglass/PrismCite-Hard-Corpus, un corpus 100% sintético generado y verificado con modelos de pesos abiertos Apache-2.0 (google/gemma-4-31b-it y openai/gpt-oss-120b), sin datos de terceros. La selección de checkpoint se realizó exclusivamente sobre el dominio de validación disjunto `telecom_network_roaming` (n = 269), eligiéndose el paso 40 con un composite de validación del 97,54%. La evaluación final se hizo sobre `hard_test` (n = 600), que cubre cinco dominios no vistos sin solapamiento textual con `train`, aunque comparte el mismo pipeline sintético de generación. El número total de tokens de entrenamiento no está disponible.

## Capacidades

- Generación de respuestas RAG multi-documento con citas explícitas a las fuentes proporcionadas.
- Detección de conflictos entre documentos: identifica y señala contradicciones en la evidencia recuperada (F1 de conflicto del 86,67% en la evaluación publicada).
- Abstención calibrada: declina responder cuando la evidencia no es suficiente (100% de precisión de abstención en `hard_test`).
- Salida estructurada en JSON válido (100% de validez JSON en la evaluación).
- Reducción de citas fantasma: 2,00% de tasa de citación inventada frente al 4,50% del base.
- Capacidades heredadas del base Qwen3.6-35B-A3B en conocimiento general, razonamiento y generación de texto, preservadas al fusionar el LoRA sobre el MoE completo.
- Soporte de etiquetas think del modelo base, desactivables en decodificación (`enable_thinking=False` en la evaluación).
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistentes de investigación documental: el modelo recibe varios documentos recuperados y devuelve una respuesta con citas verificables a los pasajes concretos, lo que permite auditar cada afirmación contra la fuente original.
- Verificación de hechos en bases documentales corporativas: ante documentos que se contradicen (por ejemplo, versiones distintas de una política interna), el modelo señala el conflicto en lugar de elegir silenciosamente una versión, gracias a su F1 de conflicto del 86,67%.
- Sistemas de preguntas y respuestas con abstención obligatoria: en dominios regulados donde una respuesta sin respaldo es peor que no responder, la precisión de abstención del 100% sobre el corpus de evaluación lo hace adecuado para flujos con umbral de evidencia estricto.
- Pipelines RAG con salida JSON: al producir JSON válido en el 100% de los casos evaluados, se integra directamente en cadenas automatizadas que consumen la respuesta de forma programática (campos de respuesta, lista de citas, flag de conflicto).
- Auditoría de contratos y documentación técnica: comparación de cláusulas o especificaciones entre múltiples versiones de un documento, con detección de discrepancias y atribución a la fuente exacta.
- Generación de informes con trazabilidad de fuentes: redacción de resúmenes donde cada frase queda vinculada a un documento del corpus recuperado, reduciendo el riesgo de afirmaciones sin respaldo (2,00% de citas fantasma).
- Moderación de contenido basado en normativa: consulta de políticas y reglamentos con abstención cuando la norma no cubre el caso, evitando extrapolaciones no fundamentadas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `PrismCite-Hard` (n = 600, cinco dominios sintéticos disjuntos), con decodificación greedy idéntica (`temperature=0.0`, `max_tokens=768`, `enable_thinking=False`):

| Modelo | Modo | Composite ↑ | Citation F1 ↑ | Abstain Acc ↑ | Conflict F1 ↑ | Phantom Cite ↓ | Answerable Acc ↑ | Valid JSON ↑ | Avg Tokens |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.6-35B-A3B (base) | Greedy idéntico | 75,13% | 95,78% | 99,05% | 10,17% | 4,50% | 97,83% | 99,33% | 200,7 |
| flintglass/PrismCite-35B-A3B | Greedy idéntico | 95,77% | 98,41% | 100,00% | 86,67% | 2,00% | 100,00% | 100,00% | 203,9 |
| Delta vs base | — | +20,64 pts | +2,63 pts | +0,95 pts | +76,50 pts | -2,50 pts | +2,17 pts | +0,67 pts | +3,2 |

La model card señala además que los especialistas más pequeños de Flintglass con SFT+RLVR de parámetros completos (PrismCite-4B con 98,31% y PrismCite-9B con 98,47%) obtienen mayor exactitud en este benchmark sintético concreto, mientras que PrismCite-35B-A3B conserva el conocimiento general del base de 35B-A3B. No se han publicado resultados en benchmarks estándar independientes (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo principal en safetensors ocupa 74,1 GB; en precisión original requiere aproximadamente 72 GB o más de VRAM (no cabe en una sola GPU consumer). Las cuantizaciones GGUF del repo separado reducen el requisito: Q4_K_M en torno a 20-22 GB, Q5_K_M en torno a 25-27 GB y Q6_K en torno a 30-32 GB (estimaciones según el tamaño del modelo; no confirmadas en la información proporcionada).
- GPU recomendadas: para pesos completos, A100 80 GB, H100 80 GB o múltiples GPU profesionales. Para GGUF Q4_K_M, una RTX 4090 (24 GB) puede ser suficiente; Q5_K_M y Q6_K requieren GPU de 32 GB o más (por ejemplo, RTX 5090 o A6000).
- Cabe en GPU consumer: sí, en formato GGUF cuantizado; en Q4_K_M con 24 GB de VRAM, en Q5_K_M y Q6_K solo con GPU consumer de gama alta con 32 GB o más.
- Opciones de despliegue: llama.cpp y Ollama para los GGUF; vLLM o TGI para los safetensors en servidores con suficiente VRAM. El soporte específico de la arquitectura qwen3_5_moe en cada framework no está confirmado en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismCite-35B-A3B | 35,95B totales, ~3B activos | no disponible | RAG con citas, conflicto y abstención (RLVR) | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B totales, ~3B activos | no disponible | Modelo generalista MoE | Apache-2.0 | Hugging Face |
| flintglass/PrismCite-9B | 9B (estimado por nombre) | no disponible | Especialista RAG con citas (SFT+RLVR) | no disponible | Hugging Face |
| flintglass/PrismCite-4B | 4B (estimado por nombre) | no disponible | Especialista RAG con citas (SFT+RLVR) | no disponible | Hugging Face |

En el benchmark sintético de la model card, PrismCite-4B (98,31%) y PrismCite-9B (98,47%) superan al 35B-A3B (95,77%) en exactitud composite, pero el modelo de 35B-A3B conserva el conocimiento general del base y obtiene un F1 de conflicto de 86,67% frente al 10,17% del base. No hay datos de contexto ni de rendimiento en benchmarks estándar para establecer comparaciones adicionales.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente en inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Los resultados publicados proceden de un corpus 100% sintético generado por los mismos modelos de pesos abiertos que produjeron el conjunto de entrenamiento; la model card advierte que las puntuaciones miden generalización a dominios no vistos dentro de ese pipeline sintético, no sobre corpus RAG redactados por humanos.
- Riesgo de alucinación: aunque la tasa de citas fantasma es del 2,00%, no es cero; en producción conviene validar las citas contra el corpus recuperado.
- Sesgos: no se documentan sesgos específicos en la información disponible; al heredar el base Qwen3.6-35B-A3B, puede arrastrar los sesgos de sus datos de preentrenamiento.
- La selección de checkpoint se hizo sobre un único dominio de validación (telecom_network_roaming), lo que puede introducir sobreajuste a las características de ese dominio sintético.
- Licencia Apache-2.0: permite uso comercial y modificación, pero se recomienda revisar las condiciones del modelo base Qwen3.6-35B-A3B y conservar la atribución.
- El repo principal en safetensors (74,1 GB) requiere hardware de gama alta; para despliegue en producción con GPU consumer es necesario usar las cuantizaciones GGUF, con la posible pérdida de precisión asociada.
- La longitud de contexto no está documentada en la información proporcionada; no debe asumirse la del modelo base sin verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismCite-35B-A3B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismCite-35B-A3B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCite-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
