# flintglass/PrismCode-9B

## Resumen

PrismCode-9B es un modelo de lenguaje especializado en generación de código Python, desarrollado por flintglass como un ajuste fino del modelo base Qwen/Qwen3.5-9B (Apache-2.0). Se entrena mediante RLVR (Reinforcement Learning with Verifiable Rewards) con GRPO on-policy, utilizando como recompensa la ejecución real de tests unitarios en un sandbox de Python 3. El objetivo es mejorar la corrección funcional del código generado en problemas algorítmicos difíciles, no solo la coincidencia superficial con soluciones de referencia.

El modelo cuenta con 8.953.803.264 parámetros (aproximadamente 8,95 mil millones) y se distribuye en formato safetensors con un tamaño de repositorio de 17,9 GB. Forma parte de la suite Flintglass Prism de seis capacidades sobre la misma base Qwen3.5-9B, que incluye modelos para OCR de documentos, seguridad frente a inyección de prompts, verificación de alucinaciones en RAG, agentes con tool calling y text-to-SQL.

Su relevancia radica en que demuestra mejoras medibles mediante RL con verificación por ejecución sobre un modelo base ya competente: +2,44 puntos en HumanEval+, +4,07 puntos en el benchmark out-of-distribution PrismCode-Hard y una reducción del 47% en tokens generados en problemas algorítmicos difíciles, manteniendo licencia Apache-2.0 para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q5_K_M, Q6_K, Q8_0; bfloat16 en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer decoder-only Qwen/Qwen3.5-9B. El entrenamiento emplea PPO-Clipped GRPO on-policy con r=32, alpha=32, 40 pasos y K=8 rollouts por prompt. La recompensa se obtiene ejecutando cada solución candidata en un sandbox aislado de Python 3 (`python3 -I`) contra suites de tests estrictas, lo que convierte la corrección funcional en la señal de aprendizaje en lugar de la similitud con una referencia.

Los datos de entrenamiento combinan tareas de código con licencia permisiva Apache-2.0 y el corpus flintglass/PrismCode-Hard-Corpus (solo split `train`), con solapamiento cero declarado respecto a EvalPlus y al split `hard_test` de PrismCode-Hard. La evaluación OOD usa 22,1 aserciones de oráculo diferencial por tarea. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset. El modelo soporta modo thinking desactivable mediante `enable_thinking=False` en la plantilla de chat.

## Capacidades

- Generación de código Python autocontenido y funcional, con énfasis en corrección verificada por ejecución.
- Razonamiento algorítmico sobre problemas con casos límite (entradas vacías, intervalos desordenados, endpoints que se tocan).
- Generación concisa: reduce un 47% los tokens en problemas difíciles respecto al base (660,4 a 352,8 tokens de media).
- Soporte de plantilla de chat conversacional con roles system/user/assistant.
- Modo thinking configurable (activado o desactivado por prompt).
- Capacidad multilingüe limitada al inglés.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Generación de funciones Python en producción: el modelo produce código autocontenido con manejo explícito de casos límite, adecuado para integrarse en pipelines de CI/CD donde cada función generada pasa tests unitarios antes de fusionarse.
- Resolución de problemas algorítmicos en plataformas de evaluación: su rendimiento en HumanEval+ (82,93%) y en el benchmark OOD PrismCode-Hard (66,03%) lo hace útil para entornos de práctica y competición con verificación por ejecución.
- Asistente de refactorización concisa: la reducción del 47% en tokens en problemas difíciles permite generar soluciones más compactas, útil en contextos con límite de tokens o coste por token.
- Generación de tests unitarios a partir de especificaciones: el modelo ha sido entrenado con recompensa de ejecución de tests, por lo que puede redactar aserciones que cubran casos límite.
- Automatización de tareas de code review asistido: puede proponer correcciones a fragmentos de código Python y explicar los casos límite tratados.
- Backend de copiloto de código en IDE: al ser un modelo de 8,95 mil millones de parámetros con cuantizaciones GGUF, puede desplegarse en infraestructura moderada para autocompletado y generación de funciones.
- Generación de código en entornos con requisitos de licencia permisiva: la licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

## Benchmarks y rendimiento

Resultados Pass@1 sobre 910 tareas Python ejecutadas en vivo, comparados con el modelo base Qwen/Qwen3.5-9B:

| Benchmark | Tareas | Base Qwen3.5-9B | PrismCode-9B | Delta | Tokens medios (base -> Prism) |
|---|---:|---:|---:|---:|---:|
| HumanEval+ (EvalPlus) | 164 | 80,49% (132/164) | 82,93% (136/164) | +2,44 pts | 267,6 -> 234,9 (-12%) |
| MBPP+ (EvalPlus) | 378 | 74,87% (283/378) | 74,34% (281/378) | -0,53 pts | 240,2 -> 208,7 (-13%) |
| EvalPlus Macro | 542 | 77,68% | 78,63% | +0,95 pts | no disponible |
| PrismCode-Hard (OOD, oráculo diferencial) | 368 | 61,96% (228/368) | 66,03% (243/368) | +4,07 pts | 660,4 -> 352,8 (-47%) |
| Macro de 3 benchmarks | 910 | 72,44% | 74,43% | +1,99 pts | no disponible |

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 17,9 GB para los pesos, más overhead de activaciones y KV cache; se recomienda GPU con 24 GB o más.
- Cuantización Q8_0 GGUF: en torno a 9,5 GB, apta para GPU de 12-16 GB.
- Cuantización Q4_K_M GGUF: en torno a 5,5 GB, ejecutable en GPU consumer de 8 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; RTX 3090/4080 para cuantizaciones Q8_0 y Q6_K.
- Cabe en GPU consumer: sí, mediante GGUF en RTX 3060 12 GB (Q4_K_M) o superiores.
- Opciones de despliegue: transformers (referencia), llama.cpp y Ollama mediante los GGUF publicados, y potencialmente vLLM/TGI al ser compatible con endpoints; no se detalla soporte explícito en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval+ | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| PrismCode-9B | 8,95 B | no disponible | 82,93% | Apache-2.0 | Hugging Face, GGUF |
| Qwen/Qwen3.5-9B (base) | 8,95 B | no disponible | 80,49% | Apache-2.0 | Hugging Face |
| PrismSQL-9B-v2 (misma suite) | no disponible | no disponible | no aplica (text-to-SQL) | Apache-2.0 | Hugging Face, GGUF |

No se dispone de datos de benchmarks de otros modelos de código comparables en la información proporcionada; la comparativa se limita al modelo base y a los miembros de la misma suite.

## Limitaciones y advertencias

- Especializado en Python: no se documenta rendimiento en otros lenguajes de programación.
- Solo inglés: el modelo no declara soporte multilingüe.
- MBPP+ empeora ligeramente respecto al base (-0,53 puntos), lo que sugiere un posible sobreajuste a problemas algorítmicos difíciles frente a tareas más simples.
- Riesgo de alucinación en APIs o librerías no cubiertas por los tests de entrenamiento; la verificación por ejecución reduce pero no elimina este riesgo.
- Longitud de contexto no documentada: no se puede garantizar el manejo de repositorios o archivos largos.
- Sin datos publicados sobre sesgos, tool calling ni comportamiento en agentes multi-paso.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3.5-9B impone sus propios términos que deben revisarse.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación externa muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismCode-9B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismCode-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCode-Hard-Corpus
- Leaderboard PrismBench: https://huggingface.co/spaces/flintglass/PrismBench-Leaderboard
- Colección Flintglass Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
