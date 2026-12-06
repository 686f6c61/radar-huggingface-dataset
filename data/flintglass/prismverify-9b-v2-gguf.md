# flintglass/PrismVerify-9B-v2-GGUF

## Resumen

PrismVerify-9B-v2 es un modelo verificador de alucinaciones y fidelidad (groundedness/faithfulness) para pipelines de generación aumentada por recuperación (RAG), desarrollado por Flintglass Labs y publicado bajo licencia Apache-2.0. Se construye sobre Qwen/Qwen3.5-9B y se ha afinado mediante técnicas de RLVR (Reinforcement Learning from Verifiable Rewards) para la tarea de verificación contrafactual por pares: dado un contexto recuperado y una respuesta generada, el modelo determina si la respuesta está respaldada por el contexto. Esta versión GGUF contiene cuantizaciones verificadas con llama.cpp del modelo base BF16.

El modelo tiene 9.197.093.888 parámetros (aproximadamente 9,2 mil millones) y está pensado para ejecutarse en local sobre hardware de consumo. Su relevancia radica en que, según la model card, alcanza un Macro F1 de 75,61% en un conjunto de 5 benchmarks, superando al modelo denso Qwen3.8-27B Base en una cuantización de 5,5 GB, y consigue un Macro F1 de 82,31% en RAGTruth con una reducción de 3,4 veces en la tasa de falsos positivos. Está disponible en tres cuantizaciones GGUF (Q4_K_M, Q5_K_M y Q8_0) listas para llama.cpp y Ollama.

La ficha se centra en la variante GGUF, que es la distribuida en este repositorio; los detalles completos de entrenamiento y benchmarks del modelo BF16 se encuentran en el repositorio base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-9B); no se detalla en la informacion disponible |
| Parametros totales | 9.197.093.888 (9,2 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `--ctx-size 16384` |
| Tipos de cuantizacion | Q4_K_M (5,5 GB), Q5_K_M (6,3 GB), Q8_0 (9,2 GB) |
| Idiomas soportados | Ingles (`en`) y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card indica que PrismVerify-9B-v2 se deriva de Qwen/Qwen3.5-9B y se ha afinado mediante RLVR (Reinforcement Learning from Verifiable Rewards) para la tarea de verificación de fidelidad en RAG. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni los detalles del pipeline de RLHF/DPO. La innovación principal declarada es el enfoque de "verificación contrafactual por pares" (Counterfactual Pairwise), orientado a detectar alucinaciones comparando pares de respuestas frente al contexto recuperado.

El repositorio GGUF contiene únicamente cuantizaciones del modelo base, verificadas con `llama-cli`. No se aportan detalles adicionales sobre la arquitectura interna (tipo de atención, decodificación especulativa u otras optimizaciones) más allá de la ascendencia Qwen3.5-9B.

## Capacidades

- Verificación de alucinaciones en RAG: evalúa si una respuesta generada está respaldada por el contexto recuperado.
- Detección de fidelidad (faithfulness) y groundedness en respuestas de modelos.
- Verificación contrafactual por pares: comparación de pares de respuestas para identificar inconsistencias.
- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Soporte multilingüe además del inglés.
- Compatible con endpoints (`endpoints_compatible`).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de pipelines RAG en producción: el modelo actúa como verificador entre el contexto recuperado y la respuesta generada, marcando respuestas no respaldadas antes de mostrarlas al usuario; su tamaño de 5,5 GB en Q4_K_M permite ejecutarlo junto al generador en la misma máquina.
- Filtrado de alucinaciones en atención al cliente automatizada: al verificar cada respuesta contra la documentación recuperada, reduce el riesgo de afirmaciones inventadas en conversaciones multi-turno.
- Evaluación automatizada de calidad en CI/CD: la cuantización Q8_0 (9,2 GB) está pensada para pipelines de evaluación RAG en servidores con 16 GB o más de VRAM, permitiendo tests de regresión de fidelidad en cada despliegue.
- Auditoría de respuestas con citas y datos numéricos: la cuantización Q5_K_M se recomienda para detectar alucinaciones sutiles en cifras y citas, útil en informes financieros o documentación técnica.
- Investigación sobre detección de alucinaciones: el modelo permite reproducir y comparar métricas de fidelidad (Macro F1, FPR) en conjuntos como RAGTruth o el propio PrismVerify-Hard sin depender de APIs externas.
- Despliegue en local sobre Apple Silicon u 8-16 GB de RAM: la variante Q4_K_M permite usar un verificador de 9B en portátiles y estaciones de trabajo sin GPU dedicada, integrándolo en herramientas de escritorio o asistentes internos.

## Benchmarks y rendimiento

Datos declarados en la model card (modelo base BF16 y su cuantización GGUF):

| Benchmark | Resultado declarado |
|---|---|
| 5-Bench Macro F1 | 75,61% (+7,96 pts) |
| RAGTruth Macro F1 | 82,31% (3,4x menos FPR) |
| PrismVerify-Hard (OOD) F1 | 98,39% |
| PrismVerify-Hard (OOD) Pairwise | 96,81% |
| PrismVerify-Hard (OOD) FPR | 0,38% (12,8x menor) |
| Comparación declarada | Supera a Qwen3.8-27B Base en GGUF de 5,5 GB |

No se detallan en la información disponible los resultados desglosados por benchmark individual ni la metodología exacta de evaluación.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M requiere unos 5,5 GB de pesos; Q5_K_M, 6,3 GB; Q8_0, 9,2 GB. Añadir margen para el contexto (el ejemplo usa 16.384 tokens).
- GPU recomendadas: no especificadas en la model card. Por tamaño, Q4_K_M y Q5_K_M caben en GPUs de consumo con 8-12 GB de VRAM; Q8_0 encaja en GPUs de 16 GB o más.
- Consumer GPU: sí; la model card menciona explícitamente 8-16 GB de RAM y Apple Silicon para Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama (`ollama run hf.co/...`). No se mencionan vLLM ni TGI para esta variante GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismVerify-9B-v2 (GGUF) | 9,2 B | No disponible | 5-Bench Macro F1 75,61%; RAGTruth 82,31% | Apache-2.0 | Hugging Face (GGUF) |
| Qwen3.8-27B Base | 27 B (denso) | No disponible | Superado por PrismVerify-9B-v2 segun la model card | No disponible | No disponible |
| Qwen/Qwen3.5-9B (modelo base) | ~9 B | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a los datos aportados en la model card; no se dispone de información sobre otros verificadores de alucinaciones comparables.

## Limitaciones y advertencias

- Es un modelo especializado en verificación de fidelidad en RAG; no está pensado como generador generalista ni como sustituto de un LLM conversacional.
- Los benchmarks citados provienen de la model card del autor y no se han verificado de forma independiente en la información disponible.
- Riesgo de alucinación inherente a cualquier modelo de lenguaje, aunque su tarea principal sea detectarla; conviene calibrar umbrales en el dominio de uso.
- Idiomas: la model card declara inglés y multilingüe, pero no se detalla la cobertura ni la calidad por idioma; el rendimiento en castellano no está documentado.
- Las cuantizaciones Q4_K_M y Q5_K_M pueden degradar la precisión en casos sutiles (cifras, citas); para evaluación crítica se recomienda Q8_0.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-9B.
- No se documentan limitaciones específicas de sesgo ni de longitud de contexto en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismVerify-9B-v2-GGUF
- Modelo base BF16: https://huggingface.co/flintglass/PrismVerify-9B-v2
- Colección de cuantizaciones GGUF de Flintglass: https://huggingface.co/collections/flintglass/flintglass-gguf-quantizations-llamacpp-ollama-6b0df222b79effee35bee9a6
