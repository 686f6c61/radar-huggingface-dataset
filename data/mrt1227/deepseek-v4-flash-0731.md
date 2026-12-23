# mrt1227/DeepSeek-V4-Flash-0731

## Resumen

DeepSeek-V4-Flash-0731 es la versión oficial (no preview) de DeepSeek-V4-Flash, un modelo de lenguaje de la familia DeepSeek publicado bajo licencia MIT y distribuido en Hugging Face a través del repositorio `mrt1227/DeepSeek-V4-Flash-0731`. Sustituye a la versión preview con mejoras sustanciales en capacidades agénticas: según la model card, supera a DeepSeek-V4-Pro (Preview) en los benchmarks publicados pese a tener un número de parámetros activados mucho menor, y se declara competitivo con modelos propietarios de primer nivel como Opus-4.8.

El modelo se distribuye en formato safetensors para `transformers`, con pesos en fp8/8-bit, y el repositorio ocupa 166,9 GB. La arquitectura es `deepseek_v4` (MoE, a juzgar por las referencias a `--enable-expert-parallel` y `--moe-backend` en las instrucciones de despliegue), e incorpora un módulo de decodificación especulativa propio denominado DSpark, integrado en el mismo checkpoint que los pesos objetivo. La model card referencia el informe técnico arXiv:2606.19348 y enlaza recetas de despliegue para vLLM y SGLang.

La relevancia de esta ficha radica en que el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y está alojado bajo el usuario `mrt1227`, no en la organización oficial `deepseek-ai` que aparece en la model card y en los comandos de ejemplo. Es decir, se trata de una réplica o espejo no verificado de un modelo oficial, lo que debe tenerse en cuenta antes de cualquier uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `deepseek_v4` (MoE; inferido de las opciones `--enable-expert-parallel` y `--moe-backend` de la receta vLLM) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (la model card indica "far smaller activated parameter count" que DeepSeek-V4-Pro, sin cifra) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp8, 8-bit (según tags del repositorio); la receta vLLM usa `--kv-cache-dtype fp8` y `use_fp4_indexer_cache` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 166,9 GB |
| Librería | transformers |
| Pipeline | text-generation |
| Decodificación especulativa | DSpark, integrada en el mismo checkpoint (`num_speculative_tokens: 7`, `draft_sample_method: greedy`) |

## Arquitectura y entrenamiento

La información disponible identifica la arquitectura como `deepseek_v4`, con evidencias claras de un diseño Mixture-of-Experts: las instrucciones de vLLM emplean `--enable-expert-parallel` y `--moe-backend deep_gemm_mega_moe`, y la model card compara el modelo con DeepSeek-V4-Pro atendiendo a su "activated parameter count", lo que confirma que solo una fracción de los parámetros se activa por token. No se han publicado en la información disponible el número total de parámetros, el número de expertos, la dimensión de la capa ni la longitud de contexto.

El elemento técnico más destacable es el módulo de decodificación especulativa DSpark, que se distribuye dentro del mismo checkpoint que los pesos objetivo (en SGLang se indica explícitamente que no se configure `--speculative-draft-model-path`). Se activa con una única opción en vLLM (`--speculative-config`) y con `--speculative-algorithm DSPARK` en SGLang, con 7 tokens especulativos y muestreo greedy del draft. La model card también describe un parámetro `reasoning_effort` con tres niveles (`low`, `high`, `max`) que controla la deliberación previa a la respuesta, y un sistema de plantilla de chat propio basado en scripts Python en la carpeta `encoding` en lugar de una plantilla Jinja.

No hay datos disponibles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Generación de texto en modo conversacional multi-turno, con soporte de campo `reasoning_content` para el contenido de razonamiento separado de la respuesta final.
- Razonamiento con esfuerzo configurable mediante `reasoning_effort` en tres niveles: `low`, `high` y `max`.
- Capacidades agénticas avanzadas: la model card reporta resultados en Terminal Bench 2.1, Toolathlon-Verified, Agents' Last Exam y AutomationBench Public, todos ellos benchmarks de agentes y uso de herramientas.
- Uso de herramientas y function calling: la receta de vLLM enlazada incluye la característica `tool_calling`, y el formato de mensajes es compatible con OpenAI.
- Ingeniería de software y tareas de código agéntico: evaluación en DeepSWE, NL2Repo, Cybergym y conjuntos internos DSBench-FullStack y DSBench-Hard.
- Decodificación especulativa DSpark para reducir latencia en inferencia.
- Capacidades multilingües: no disponible (el campo de idiomas del repositorio no está informado).
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de terminal y automatización de sistemas: el modelo obtiene 82,7 en Terminal Bench 2.1, por lo que es adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores en entornos de shell. Se usaría con el framework de agente DeepSeek Harness en modo `max` de esfuerzo de razonamiento.
- Desarrollo full-stack asistido por agente: con 68,7 en DSBench-FullStack y 59,6 en DSBench-Hard, el modelo puede abordar tareas de generación y modificación de código en repositorios completos, integrándose en pipelines de CI/CD como generador de parches que luego pasan pruebas automáticas.
- Automatización de flujos de trabajo con herramientas: con 70,3 en Toolathlon-Verified y 25,1 en AutomationBench Public, encaja en orquestadores que encadenan llamadas a APIs externas y requieren decidir la siguiente acción a partir de la observación previa.
- Auditoría de seguridad y análisis de código ofensivo/defensivo: la puntuación de 76,7 en Cybergym sugiere utilidad en tareas de identificación de vulnerabilidades y generación de pruebas de concepto en entornos controlados.
- Asistente de programación conversacional: el soporte de `reasoning_content` y de tres niveles de esfuerzo permite ajustar el coste de deliberación según la dificultad de la consulta, usando `low` para autocompletado y `max` para depuración de fallos complejos.
- Servicio de inferencia de baja latencia: la decodificación especulativa DSpark con 7 tokens de draft y muestreo greedy está pensada para reducir el tiempo por token en despliegues con vLLM o SGLang, lo que lo hace apto para aplicaciones interactivas con requisitos de latencia estrictos.
- Evaluación comparativa de modelos propietarios: dado que la model card lo compara con GLM-5.2 y Opus-4.8, puede emplearse como referencia abierta en procesos internos de selección de modelo para tareas de código y agentes.

## Benchmarks y rendimiento

Datos tomados de la model card del repositorio. Las tareas de Code Agent se evaluaron con el modo minimal de DeepSeek Harness, `reasoning_effort` en `max`, `temperature = 1.0` y `top_p = 0.95`.

| Benchmark | DeepSeek-V4-Flash-0731 | DeepSeek-V4-Flash (Preview) | DeepSeek-V4-Pro (Preview) | GLM-5.2 | Opus-4.8 |
|---|---:|---:|---:|---:|---:|
| Terminal Bench 2.1 | 82,7 | 61,8 | 72,1 | 81,0 | 85,0 |
| NL2Repo | 54,2 | 39,4 | 38,5 | 48,9 | 69,7 |
| Cybergym | 76,7 | 38,7 | 52,7 | - | 83,1 |
| DeepSWE | 54,4 | 7,3 | 12,8 | 46,2 | 58,0 |
| Toolathlon-Verified | 70,3 | 49,7 | 55,9 | 59,9 | 76,2 |
| Agents' Last Exam | 25,2 | 15,8 | 16,5 | 23,8 | 25,7 |
| AutomationBench Public | 25,1 | 10,8 | 12,8 | 12,9 | 27,2 |
| DSBench-FullStack † | 68,7 | 37,0 | 41,8 | 61,8 | 71,6 |
| DSBench-Hard † | 59,6 | 25,8 | 31,1 | 54,5 | 71,7 |

† Conjuntos de evaluación internos: DSBench-FullStack es un test de desarrollo full-stack y DSBench-Hard un conjunto de problemas difíciles de agentes de código.

No se han publicado en la información disponible resultados de benchmarks clásicos como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada. El repositorio ocupa 166,9 GB en pesos fp8/8-bit, por lo que la carga completa de pesos requiere al menos esa cantidad de memoria agregada; a ello hay que sumar la caché KV, que la receta de vLLM configura en fp8 con `--block-size 256`.
- GPU recomendadas: la receta oficial de vLLM apunta a un nodo de 4×GB300 con `--data-parallel-size 4` y expert parallelism. La receta de SGLang enlazada cubre configuraciones con GB300, variante flash-official, cuantización fp4 y estrategia low-latency en un solo nodo.
- GPU de consumo: no disponible. Con 166,9 GB de pesos en el repositorio, no es esperable que quepa en GPUs de consumo individuales (RTX 4090 de 24 GB u similares) sin un esquema de descarga por capas o cuantización adicional no documentada.
- Opciones de despliegue: vLLM (con `--speculative-config` para DSpark, `--moe-backend deep_gemm_mega_moe`, `--kv-cache-dtype fp8` y `use_fp4_indexer_cache`), SGLang (con `--speculative-algorithm DSPARK`). No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles como cifras. La decodificación especulativa DSpark con 7 tokens de draft está orientada a reducir la latencia por token, pero no se publican mediciones concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Terminal Bench 2.1 | DeepSWE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-V4-Flash-0731 | no disponible (activos "far smaller" que Pro) | no disponible | 82,7 | 54,4 | MIT | Réplica en `mrt1227`, original en `deepseek-ai` |
| DeepSeek-V4-Pro (Preview) | no disponible | no disponible | 72,1 | 12,8 | no disponible en la información | DeepSeek |
| GLM-5.2 | no disponible | no disponible | 81,0 | 46,2 | no disponible en la información | no disponible en la información |
| Opus-4.8 | no disponible | no disponible | 85,0 | 58,0 | propietaria (inferido del nombre) | servicio propietario |

La comparativa se limita a los benchmarks reportados por la propia model card; no se dispone de datos de parámetros, contexto ni licencia de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio consultado pertenece al usuario `mrt1227`, no a la organización oficial `deepseek-ai` que aparece en la model card y en los comandos de ejemplo. Tiene 0 descargas y 0 likes, por lo que debe tratarse como una réplica no verificada hasta confirmar su procedencia.
- Los benchmarks reportados provienen de la model card del autor y no han sido reproducidos de forma independiente en la información disponible. Además, dos de los conjuntos (DSBench-FullStack y DSBench-Hard) son internos.
- Las evaluaciones de agentes de código se realizaron con el framework DeepSeek Harness en modo minimal, que según la model card está "to be released"; los resultados pueden no ser reproducibles con otros frameworks.
- No se ha publicado la longitud de contexto, lo que impide planificar tareas que dependan de ventanas largas.
- No hay información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación.
- La licencia es MIT, lo que permite uso comercial sin restricciones de atribución más allá de la propia licencia, pero la procedencia no verificada del repositorio introduce riesgo legal y de seguridad en producción.
- El modelo no incluye plantilla de chat en formato Jinja; requiere usar los scripts de la carpeta `encoding` para serializar mensajes y parsear la salida, lo que añade complejidad de integración.
- El despliegue documentado asume hardware de gama muy alta (nodo de 4×GB300), lo que restringe el acceso a la inferencia a infraestructuras con capacidad de memoria agregada muy elevada.
- No se dispone de datos de entrenamiento ni de alineamiento, por lo que no es posible evaluar riesgos de contenido ni de comportamiento en dominios sensibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mrt1227/DeepSeek-V4-Flash-0731
- Repositorio oficial referenciado en la model card: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Modelo relacionado (DSpark): https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-DSpark
- Informe técnico: https://arxiv.org/abs/2606.19348
- Página de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Organización DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek: https://twitter.com/deepseek_ai
- Receta de vLLM: https://recipes.vllm.ai/deepseek-ai/DeepSeek-V4-Flash?hardware=b300&features=tool_calling,reasoning
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/DeepSeek/DeepSeek-V4#hw=gb300&variant=flash-official&quant=fp4&strategy=low-latency&nodes=single
