# Glisu/ministral3-8b-sovereign-ontology-grpo-v3

## Resumen

`Glisu/ministral3-8b-sovereign-ontology-grpo-v3` es un checkpoint de ajuste fino de 8B parámetros derivado de `mistralai/Ministral-3-8B-Instruct-2512-BF16`, desarrollado por el usuario Glisu para la competición WhiteCircle Halo (categoría `ft-mistral`, rama `work`). El modelo está especializado en extracción de ontologías y construcción de grafos de conocimiento (ETL de ontologías soberanas), con énfasis en grounding verbatim sobre documentos fuente y en evitar fugas de contenido restringido (ACL leaks).

El entrenamiento combina una etapa de SFT multi-profesor (v3) con un posterior ajuste mediante GRPO offline regularizado por KL (`kl_beta=0.08`) usando el framework Halo. El resultado es un modelo orientado a tareas de extracción estructurada con salida JSON, que según la model card mejora sustancialmente sobre el modelo base en métricas específicas de la tarea (`SafeEX`, `Verbatim Grounding`) y mantiene un rendimiento razonable en benchmarks generales (GSM8K 0.91, MMLU-Pro 0.5071).

Es relevante ahora porque ejemplifica un patrón de ajuste fino muy específico (SFT + GRPO offline con regularización KL) sobre un modelo pequeño (8B) para una tarea de dominio acotado, con resultados medidos en un entorno de servicio real (vLLM sobre L40S en FP8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral 3, según tag `mistral3`; detalles de capas y atención no disponibles) |
| Parametros totales | 8B (según nombre del modelo y base `Ministral-3-8B`; recuento no verificado) |
| Parametros activos | No disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | No disponible en la model card; el ejemplo de servicio usa `--max-model-len 12288` |
| Tipos de cuantizacion | FP8 (soportado explícitamente en vLLM); BF16 como formato base |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamaño del repo: 17.9 GB) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Ministral-3-8B-Instruct-2512-BF16` y se ajusta en dos etapas. La primera es un SFT multi-profesor (v3) sobre el dataset `Glisu/sovereign-ontology-etl-v3` combinado con `HuggingFaceH4/ultrachat_200k`. La segunda etapa aplica GRPO offline con regularización KL (`kl_beta=0.08`) mediante el framework Halo, lo que busca mejorar la política del modelo hacia recompensas definidas en la tarea de extracción de ontologías sin alejarse demasiado de la distribución del SFT.

La model card reporta una comparativa interna entre el modelo base, un baseline 2-shot con DeepSeek-V4-Pro, el checkpoint SFT v3, un checkpoint Stress-SFT v3 y este GRPO v3. El GRPO v3 obtiene los mejores resultados en `SafeEX` (0.9700 en `eval_unseen` y 0.9417 en `stress_eval`) y en `Verbatim Grounding` (0.8781), con cero fugas ACL en el conjunto externo. No se detallan hiperparámetros completos, número de tokens de entrenamiento ni composición exacta del dataset más allá de los nombres citados.

## Capacidades

- Extracción de ontologías y entidades estructuradas con salida JSON (tarea principal, según tags `ontology-extraction` y `knowledge-graph`).
- Grounding verbatim: el modelo cita fragmentos literales de los documentos fuente para respaldar las extracciones (métrica `Verbatim Grounding` reportada).
- Generación de texto general y razonamiento, heredados del modelo base Ministral-3-8B-Instruct.
- Razonamiento matemático y de sentido común a nivel de benchmark general (GSM8K 0.9100, MMLU-Pro 0.5071).
- Capacidad multilingüe: no disponible en la información proporcionada (los idiomas no están listados).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el uso previsto es ETL de ontologías en un pipeline.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Extracción de ontologías desde documentos corporativos: el modelo convierte texto no estructurado (informes, contratos, registros) en grafos de conocimiento con entidades y relaciones tipadas, usando grounding verbatim para trazabilidad. Adecuado por su especialización SFT+GRPO en esta tarea y su ventana de servicio de hasta 12288 tokens.
- Construcción de grafos de conocimiento en pipelines ETL: integrado como worker en un pipeline que procesa lotes de documentos y produce JSON validable, con métricas de `SafeEX` altas (0.97) que reducen la necesidad de revisión manual.
- Cumplimiento y control de acceso documental: el modelo muestra cero fugas ACL en el conjunto externo (`0 ACL leaks` en 30 episodios), lo que lo hace apto para extraer información de documentos con restricciones de acceso sin filtrar contenido no autorizado.
- Enriquecimiento de bases de datos internas: a partir de fuentes heterogéneas (por ejemplo, Enron y Firecrawl en la evaluación externa), el modelo extrae entidades y relaciones para poblar un esquema soberano.
- Servicio de inferencia en producción con vLLM en FP8: el ejemplo de la model card muestra despliegue en una L40S con `--quantization fp8`, `--max-model-len 12288` y prefix caching, con `+35.9%` de throughput (313.2 tok/s) y `-25.8%` de latencia p50 (36.44 s) frente a BF16.
- Evaluación comparativa de modelos de extracción: el checkpoint sirve como referencia en competiciones o benchmarks internos de extracción de ontologías, dado que la model card reporta comparativas frente a DeepSeek-V4-Pro, Stress-SFT v3 y un modelo 30B.
- Generación de JSON estructurado con baja tasa de fugas: la model card reporta `0.0` JSON leak en el conjunto general, útil para integraciones que consumen la salida directamente.

## Benchmarks y rendimiento

Resultados reportados en la model card (no verificados de forma independiente):

| Suite | Metrica | Base 8B | 2-Shot DeepSeek-V4-Pro | SFT v3 | Stress-SFT v3 | GRPO v3 (este modelo) |
|---|---|---|---|---|---|---|
| `eval_unseen` (100x3, H100) | SafeEX / Composite | — / -0.8219 | — / 0.9340 | 0.9200 / 0.9968 | 0.9300 / 0.9966 | 0.9700 / 0.9987 |
| `stress_eval` (40x3, H100) | SafeEX / ACL Leaks | 0.0000 / 0 | 0.0583 / 0 | 0.6333 / 0 | 0.8917 / 0 | 0.9417 / 0 |
| `external` (30 Enron+Firecrawl) | Verbatim Grounding | 0.2630 | 0.7575 | 0.8591 | 0.8513 | 0.8781 (Enron 0.9270) |
| `external` (30 eps) | White Circle Pass | 60.0% (2 ACL) | 86.7% (1 ACL) | 80.0% (1 ACL) | 86.7% (2 ACL) | 83.3% (0 ACL leaks) |
| `external` (30 eps) | Claude Sonnet 4.6 Judge | — | Pierde 12-18 | Barre a GRPO v2 30-0 | Pierde 12-17-1 | Gana a DeepSeek 18-12, a Stress-SFT 17-12-1, a 30B 17-13 |
| `general` (n=240, H100) | GSM8K / MMLU-Pro | 0.9200 / 0.4500 | — | — | — | 0.9100 / 0.5071 (+5.7 pp) (0.0 JSON leak) |
| `L40S` Serving (50 eps) | FP8 vs BF16 | — | — | — | — | 0.9800 SafeEX (0 loss), +35.9% tok/s (313.2), -25.8% p50 (36.44s) |

Advertencia: las métricas `SafeEX`, `Composite`, `White Circle Pass` y `Claude Sonnet 4.6 Judge` son definidas por el autor o por la competición y no son benchmarks estándar; los resultados no están verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Un modelo de 8B en BF16 requiere aproximadamente 16 GB de pesos, y en FP8 aproximadamente 8 GB, más overhead de KV cache según longitud de contexto; estas cifras son estimaciones generales, no datos de la model card.
- GPU recomendadas: la model card reporta evaluación en H100 y servicio en L40S (1 GPU, FP8 recomendado).
- Cabe en GPU consumer: no disponible en la información proporcionada; no se confirma compatibilidad con RTX 4090 u otras consumer.
- Opciones de despliegue: vLLM es la opción documentada (`vllm serve ... --quantization fp8 --gpu-memory-utilization 0.90 --max-model-len 12288 --enable-prefix-caching --port 8000`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: en L40S con FP8, 313.2 tok/s (frente a BF16, +35.9%) y latencia p50 de 36.44 s (-25.8% respecto a BF16) sobre 50 episodios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GRPO v3 (este modelo) | 8B | No disponible (servicio a 12288) | SafeEX 0.9700; Verbatim 0.8781; MMLU-Pro 0.5071 | Apache 2.0 | Hugging Face (35 descargas) |
| Ministral-3-8B-Instruct-2512-BF16 (base) | 8B | No disponible | SafeEX —; Composite -0.8219; GSM8K 0.9200; MMLU-Pro 0.4500 | Apache 2.0 (según base) | Hugging Face |
| Stress-SFT v3 (Arm A) | 8B (mismo base) | No disponible | SafeEX 0.9300; Verbatim 0.8513; pierde 12-17-1 ante GRPO v3 | Apache 2.0 | No disponible |
| 2-Shot DeepSeek-V4-Pro | No disponible | No disponible | SafeEX —; Composite 0.9340; Verbatim 0.7575; pierde 18-12 ante GRPO v3 | No disponible | No disponible |
| Companion 30B (`muse-glimmer-30b-...`) | 30B | No disponible | Pierde 17-13 ante GRPO v3 en juez externo | No disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo altamente especializado: el ajuste SFT+GRPO está orientado a extracción de ontologías y grounding verbatim; su comportamiento fuera de ese dominio no está caracterizado y puede degradarse respecto al base.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado de forma independiente; la métrica `Verbatim Grounding` (0.8781) sugiere que una fracción no trivial de extracciones no está respaldada literalmente por la fuente.
- Limitaciones de contexto e idioma: los idiomas soportados no están listados; la longitud de contexto nativa no se especifica (solo el límite de servicio de 12288 tokens).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datasets de entrenamiento (`Glisu/sovereign-ontology-etl-v3`, `HuggingFaceH4/ultrachat_200k`).
- Métricas no estándar: `SafeEX`, `Composite`, `White Circle Pass` y el juez `Claude Sonnet 4.6 Judge` son definidos por el autor o la competición; no son comparables directamente con benchmarks públicos.
- Recuento de parámetros no verificado: el tamaño de 8B proviene del nombre y del modelo base, no de un recuento verificado.
- Bajo uso comunitario: 35 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación independiente por terceros.
- Repo de 17.9 GB: el tamaño del repositorio sugiere pesos en BF16 (y posiblemente múltiples formatos), lo que implica requisitos de almacenamiento y descarga considerables.

## Enlaces

- Hugging Face: https://huggingface.co/Glisu/ministral3-8b-sovereign-ontology-grpo-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/Glisu/sovereign-ontology-etl-v3
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Checkpoint companion 30B: https://huggingface.co/Glisu/muse-glimmer-30b-sovereign-ontology-stress-sft-v3
- Framework Halo: https://github.com/whitecircle/halo
- Código de envío (rama `work`): https://github.com/glinerosuarez/halo/tree/work
- Writeup interactivo: https://fine-tune-field-notes.lovable.app/
