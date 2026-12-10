# mradermacher/Tenet-4B-Qwen3-Unslop-v2-i1-GGUF

## Resumen

Tenet-4B-Qwen3-Unslop-v2-i1-GGUF es la distribucion en formato GGUF del modelo Tenet-4B-Qwen3-Unslop-v2, un ajuste fino de Qwen3 de 4.022 millones de parametros realizado por mr-andrey-isachenko y cuantizado por mradermacher. El modelo esta orientado a razonamiento (modo thinking), uso agentico, tool calling y generacion de codigo, y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Esta version concreta emplea cuantizaciones de tipo imatrix (i1), generadas a partir de un fichero imatrix propio, lo que mejora la calidad frente a las cuantizaciones estaticas del mismo tamano.

La relevancia de esta ficha radica en que ofrece un modelo de 4B con capacidades de razonamiento y agenticas en un rango de tamano que cabe en GPUs de consumo, con cuantizaciones que van desde 1,2 GB (IQ1_S) hasta 3,4 GB (Q6_K). El repositorio incluye ademas cuantizaciones estaticas en un repositorio hermano, y el modelo base esta pensado para despliegue con vLLM, llama.cpp y entornos compatibles con endpoints.

La informacion disponible no incluye la model card completa del modelo base (solo metadatos y la seccion de cuantizaciones), por lo que varios datos tecnicos como la longitud de contexto, la composicion exacta del dataset o los resultados de benchmarks no estan confirmados y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3); detalles no disponibles |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (imatrix); cuantizaciones estaticas en repositorio aparte |
| Idiomas soportados | en, zh, ru (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Qwen3 de 4B, una arquitectura transformer densa. Los tags del repositorio indican el uso de GRPO (Group Relative Policy Optimization) como tecnica de entrenamiento por refuerzo, ademas de un proceso denominado "unslop" (presumiblemente una fase de ajuste para reducir respuestas genericas o de baja calidad). Los datasets citados en los metadatos son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere fases de entrenamiento con datos de contraste, evaluacion tipo arena y tareas de SQL con RLVR (Reinforcement Learning with Verifiable Rewards). No se dispone del numero de tokens de entrenamiento ni de la composicion detallada del dataset.

La cuantizacion i1 ha sido generada con un fichero imatrix propio del modelo, lo que segun la model card mejora la calidad respecto a cuantizaciones estaticas de tamano similar. El repositorio incluye el fichero imatrix (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones. No se documentan innovaciones arquitectonicas adicionales (atencion lineal, decodificacion especulativa, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo thinking (etiquetas think), segun los tags reasoning y thinking.
- Generacion de codigo, incluyendo tareas de SQL (dataset Tenet-Incident-SQL-RLVR).
- Tool calling y function calling, orientado a flujos agenticos (tags agentic y tool-use).
- Razonamiento multi-paso y uso en pipelines de agentes.
- Capacidades multilingues limitadas a en, zh y ru segun metadatos.
- Compatible con endpoints (tag endpoints_compatible) y con despliegue en vLLM y OpenRouter segun tags.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Asistente de codigo en local: con cuantizaciones Q4_K_M de 2,6 GB, el modelo cabe en GPUs de consumo y puede integrarse en editores o CLI para autocompletado y generacion de funciones, aprovechando su entrenamiento en codigo y tool calling.
- Agente de automatizacion con tool calling: el modelo puede orquestar llamadas a funciones en flujos multi-paso, adecuado para tareas de integracion con APIs y sistemas internos.
- Generacion y depuracion de SQL: dado el dataset Tenet-Incident-SQL-RLVR, es apropiado para generar consultas, diagnosticar errores en consultas existentes y proponer correcciones en entornos de analitica.
- Razonamiento con modo thinking en entornos con recursos limitados: para problemas que requieren cadena de razonamiento, el modo thinking permite obtener trazas de razonamiento sin necesidad de GPUs de datacenter.
- Despliegue en vLLM para servicio de baja latencia: la version FP8 del modelo base y la compatibilidad con vLLM permiten servir el modelo en produccion con throughput razonable para un 4B.
- Prototipado rapido en Ollama o llama.cpp: las cuantizaciones GGUF permiten probar el modelo en portatiles y estaciones de trabajo sin GPU dedicada, usando Q4_K_S (2,5 GB) o IQ3_M (2,1 GB) para equipos modestos.
- Evaluacion comparativa de tecnicas de ajuste: al estar disponible el fichero imatrix y multiples cuantizaciones, sirve para estudiar el impacto de la cuantizacion en la calidad de un modelo de razonamiento de 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,6 GB para cuantizaciones IQ1/IQ2, 2,0-2,4 GB para IQ3, 2,5-2,7 GB para Q4, 2,9-3,0 GB para Q5 y 3,4 GB para Q6_K (mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas con 6 GB o mas usando Q4_K_M o inferiores; las cuantizaciones IQ2 permiten incluso GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (para el modelo base en FP8/safetensors), TGI no confirmado; el tag endpoints_compatible sugiere compatibilidad con APIs tipo OpenAI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-4B-Qwen3-Unslop-v2-i1-GGUF | 4,02B | no disponible | Apache 2.0 | GGUF | Ajuste fino de Qwen3 con GRPO y modo thinking |
| Qwen3-4B (base) | ~4B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo original sobre el que se ajusta Tenet |
| Otros 4B con razonamiento | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificados |

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- La model card del modelo base no esta incluida en la informacion disponible; faltan datos sobre sesgos, contexto maximo y evaluaciones de seguridad.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en tareas de razonamiento largo o dominios especializados.
- Idiomas soportados limitados a en, zh y ru; el rendimiento en castellano no esta documentado y podria ser inferior.
- Las cuantizaciones IQ1 e IQ2 (1,2-1,6 GB) degradan notablemente la calidad; la propia model card las describe como "for the desperate" o "mostly desperate".
- El modo thinking puede aumentar la latencia y el consumo de tokens; conviene desactivarlo en tareas simples.
- Aunque la licencia Apache 2.0 permite uso comercial, deben revisarse las condiciones del modelo base Qwen3 y de los datasets de entrenamiento citados.
- El repositorio tiene 48 GB y multiples ficheros; es necesario seleccionar la cuantizacion adecuada y, en algunos casos, concatenar ficheros multiparte.
- No hay garantias de soporte ni mantenimiento por parte del autor del ajuste fino.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Tenet-4B-Qwen3-Unslop-v2-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-4B-Qwen3-Unslop-v2
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Tenet-4B-Qwen3-Unslop-v2-GGUF
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Tenet-4B-Qwen3-Unslop-v2-i1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI: https://doi.org/10.5281/zenodo.24845085
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
