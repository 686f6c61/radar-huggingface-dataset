# flintglass/PrismPatch-35B-A3B-GGUF

## Resumen

PrismPatch-35B-A3B es un modelo de lenguaje especializado en parcheo quirúrgico de código mediante bloques `SEARCH/REPLACE`, desarrollado por Flintglass Labs. Se trata de un ajuste fino (LoRA fusionado en BF16) sobre una base Qwen3.6-35B-A3B, orientado a tareas de edición de ficheros dentro de agentes de programación como Aider, Cline o LM Studio. El modelo resuelve un problema concreto: la aplicación exacta de parches sobre código existente sin reescrituras innecesarias, minimizando el número de líneas modificadas y de tokens generados.

La arquitectura es de tipo MoE (Mixture of Experts) con 35.505.251.456 parámetros totales y aproximadamente 3B activos por token, según el sufijo A3B del nombre. El repositorio publicado contiene exclusivamente cuantizaciones GGUF para inferencia local con llama.cpp, Ollama y herramientas compatibles, con dos variantes: Q4_K_M (20,22 GB) y Q6_K (27,20 GB).

La relevancia actual del modelo reside en su enfoque en eficiencia de tokens en tareas de parcheo: según la model card, reduce el consumo medio de tokens un 37,6% frente a la base sin ajustar (86,7 frente a 138,9) manteniendo una tasa de aplicación exacta del 98,40% en el corpus de evaluación PrismPatch-Hard. Está liberado bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; base Qwen3.6-35B-A3B |
| Parametros totales | 35.505.251.456 |
| Parametros activos | aproximadamente 3B (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (20,22 GB), Q6_K (27,20 GB) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura MoE de tipo transformer con 35.505.251.456 parámetros totales y aproximadamente 3B activos por token, heredada de la base Qwen3.6-35B-A3B. Sobre esa base se aplicó un ajuste fino mediante LoRA, posteriormente fusionado en pesos BF16, orientado específicamente a la generación de parches `SEARCH/REPLACE` sobre código existente. El corpus de entrenamiento declarado es `flintglass/PrismPatch-Hard-Corpus`, un dataset propio del autor orientado a casos de parcheo difíciles.

La innovación principal no reside en la arquitectura sino en la especialización de la tarea: el modelo está optimizado para producir bloques de búsqueda y reemplazo quirúrgicos, con un número reducido de líneas modificadas (3,07 de media frente a 3,79 de la base) y un menor consumo de tokens (86,7 frente a 138,9). No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron fases de RLHF o DPO. Las cuantizaciones GGUF fueron verificadas con `llama-cli` según la model card, mientras que las métricas de evaluación se midieron sobre el modelo BF16 fusionado.

## Capacidades

- Generación de parches de código en formato `SEARCH/REPLACE` para edición quirúrgica de ficheros.
- Aplicación exacta de parches sobre código existente con alta tasa de éxito (98,40% en el corpus de evaluación).
- Integración con agentes de programación: Aider, Cline, LM Studio, Ollama y llama.cpp.
- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: orientado a flujos de parcheo dentro de agentes, aunque sin detalle explícito en la model card.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Modo thinking, visión o audio: no disponible.
- Eficiencia de tokens en la salida, con reducción del 37,6% frente a la base sin ajustar.

## Casos de uso

- Edición automática de código en producción: el modelo genera bloques `SEARCH/REPLACE` que un agente aplica directamente sobre ficheros existentes, con una media de 3,07 líneas modificadas por parche, lo que reduce el riesgo de reescrituras accidentales.
- Integración en Aider o Cline: el modelo está etiquetado explícitamente para estas herramientas y puede configurarse como backend de parcheo en flujos de desarrollo asistido, aprovechando su formato de salida nativo.
- Refactorizaciones acotadas: para cambios puntuales en bases de código grandes, su alta tasa de aplicación exacta (98,40%) y su bajo consumo de tokens (86,7 de media) lo hacen adecuado en pipelines donde el coste por parche importa.
- Corrección de bugs en CI/CD: un agente puede invocar el modelo para proponer parches sobre ficheros concretos tras un fallo de tests, aplicando el resultado de forma determinista gracias al formato `SEARCH/REPLACE`.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (20,22 GB) y Q6_K (27,20 GB) permiten ejecución con llama.cpp u Ollama en máquinas con GPU de gama alta o con suficiente memoria unificada.
- Migraciones de código repetitivas: el modelo puede generar parches consistentes sobre múltiples ficheros dentro de un agente multi-paso, manteniendo el contexto de cada edición y minimizando el diff.
- Evaluación de agentes de parcheo: el corpus PrismPatch-Hard y las métricas publicadas (Surgical Pass@1, Exec Pass@1, Exact Apply Rate) permiten usar el modelo como referencia en la evaluación de pipelines de edición automática.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre PrismPatch-Hard (n = 500 parches, evaluación en BF16):

| Modelo | Surgical Pass@1 | Exec Pass@1 | Exact Apply Rate | Avg Changed Lines | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismPatch-35B-A3B (BF16) | 88,40% (+2,20 pts) | 88,40% | 98,40% | 3,07 | 86,7 (-37,6%) |
| Qwen/Qwen3.6-35B-A3B (base sin ajustar) | 86,20% | 88,20% | 98,60% | 3,79 | 138,9 |

Las métricas se midieron sobre el modelo BF16 fusionado; las cuantizaciones GGUF solo fueron verificadas con `llama-cli` según la model card. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: aproximadamente 20,22 GB de pesos, más overhead de contexto y KV cache; en la práctica requiere alrededor de 22-24 GB según longitud de contexto.
- VRAM estimada para Q6_K: aproximadamente 27,20 GB de pesos, más overhead; en la práctica requiere alrededor de 29-32 GB.
- GPU recomendadas: A100 40/80 GB, H100, RTX 6000 Ada, RTX 4090 (24 GB, válida para Q4_K_M con contexto moderado).
- Consumer GPU: Q4_K_M puede caber en RTX 4090 (24 GB) o RTX 3090 (24 GB) con contexto limitado; Q6_K requiere GPU de 32 GB o memoria unificada en Apple Silicon de gama alta.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Aider y Cline como clientes; compatibilidad con endpoints según el tag `endpoints_compatible`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en parcheo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismPatch-35B-A3B | 35,5B totales, ~3B activos | no disponible | Surgical Pass@1 88,40%; Exact Apply 98,40% | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.6-35B-A3B (base) | 35,5B totales, ~3B activos | no disponible | Surgical Pass@1 86,20%; Exact Apply 98,60% | no disponible | Hugging Face |
| Otros modelos especializados en parcheo | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a la base Qwen3.6-35B-A3B, único modelo con datos en la información proporcionada. No se dispone de datos de otras alternativas especializadas en parcheo de código para establecer una comparación adicional.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no evaluado explícitamente; el modelo está especializado en parcheo, pero no se documentan tasas de error fuera del corpus PrismPatch-Hard.
- Limitación de idioma: el modelo declara únicamente inglés (`en`), lo que puede degradar su rendimiento en código con comentarios o documentación en otros idiomas.
- Longitud de contexto: no disponible; conviene verificar el límite real antes de usarlo con ficheros grandes.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones de la base Qwen3.6-35B-A3B por si impusieran términos adicionales.
- Las métricas publicadas se midieron en BF16; las cuantizaciones GGUF solo se verificaron con `llama-cli`, por lo que el rendimiento en Q4_K_M y Q6_K puede diferir del reportado.
- El modelo está diseñado para un formato de salida concreto (`SEARCH/REPLACE`); su uso fuera de ese formato puede degradar la calidad de las ediciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación comunitaria aún inexistentes.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismPatch-35B-A3B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismPatch-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPatch-Hard-Corpus
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- Aider: https://aider.chat
- Cline: https://github.com/cline/cline
- LM Studio: https://lmstudio.ai
