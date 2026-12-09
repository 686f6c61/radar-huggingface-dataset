# mradermacher/Tenet-32B-Qwen2.5-Unslop-v1-i1-GGUF

## Resumen

Tenet-32B-Qwen2.5-Unslop-v1-i1-GGUF es la versión cuantizada en formato GGUF, generada con método imatrix, del modelo Tenet-32B-Qwen2.5-Unslop-v1 publicado por mr-andrey-isachenko. La cuantización la firma mradermacher, un autor habitual de conversiones GGUF para llama.cpp. El modelo base parte de Qwen2.5-32B y se ha afinado con técnicas de RL (GRPO) orientadas a uso agéntico, tool calling y generación de código, además de un proceso denominado "unslop" que busca reducir respuestas vacías o de relleno.

El resultado es un modelo denso de 32.763.876.352 parámetros (aproximadamente 32,8 mil millones), licencia Apache 2.0 y pesos en safetensors en su versión original. Esta ficha se centra en el repositorio GGUF, que ofrece 24 cuantizaciones distintas (desde i1-IQ1_S de 7,4 GB hasta i1-Q6_K de 27,0 GB), pensadas para inferencia local con llama.cpp y compatibles con Ollama, LM Studio y otros runners basados en GGUF.

La relevancia actual del modelo radica en su orientación explícita a flujos agénticos (tags agentic, tool-use, coding) y en la disponibilidad de cuantizaciones agresivas que permiten ejecutarlo en GPUs de consumo, aunque con pérdida de calidad en los niveles más bajos. La información publicada es limitada: no hay benchmarks oficiales ni detalles completos de entrenamiento en la documentación disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-32B); detalles específicos no disponibles |
| Parámetros totales | 32.763.876.352 (~32,8 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (método imatrix) |
| Idiomas soportados | Inglés (en), chino (zh), ruso (ru) según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer denso derivado de Qwen2.5-32B, aunque la model card no detalla la arquitectura interna (número de capas, dimensión oculta, mecanismos de atención). El autor indica el uso de GRPO (Group Relative Policy Optimization) para el ajuste, junto con datasets propios orientados a tres ejes: contraste de anclajes (Tenet-Contrast-TriAnchor), evaluación de estilo "unslop" (Tenet-Unslop-Arena-Bench) e instrucciones SQL para respuesta a incidentes (Tenet-Incident-SQL-RLVR). Los tags incluyen fp8, vllm y openrouter, lo que sugiere despliegue previsto en infraestructura de inferencia de alto rendimiento.

El proceso "unslop" parece orientado a eliminar respuestas redundantes o evasivas típicas de modelos alineados de forma conservadora, aunque no se especifica la metodología exacta. No se documenta el número de tokens de entrenamiento, la composición completa del dataset ni si hubo fases de SFT, DPO o RLHF adicionales más allá de GRPO. La cuantización de este repositorio usa el método imatrix de llama.cpp, que calcula una matriz de importancia por tensor para mejorar la calidad de las cuantizaciones de baja precisión.

## Capacidades

- Generación de texto conversacional en inglés, chino y ruso.
- Razonamiento multi-paso y resolución de tareas agénticas (tag agentic).
- Tool calling y function calling (tag tool-use).
- Generación y edición de código, incluyendo SQL (dataset Incident-SQL-RLVR).
- Ajuste orientado a reducir respuestas de relleno ("unslop").
- Compatibilidad con vLLM y OpenRouter según los tags del repositorio.
- Soporte de despliegue en llama.cpp mediante GGUF, con cuantizaciones desde 1 bit hasta 6 bits.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Agentes de automatización de tareas: el modelo está afinado con GRPO para flujos agénticos y tool calling, por lo que puede encadenar llamadas a herramientas en pipelines de automatización (por ejemplo, consulta de APIs y ejecución de acciones).
- Asistente de código en IDE: con cuantización i1-Q4_K_M (20 GB) puede desplegarse en una estación de trabajo con GPU de 24 GB y ofrecer autocompletado y generación de funciones con contexto de repositorio.
- Generación y depuración de SQL: el dataset Incident-SQL-RLVR sugiere especialización en consultas SQL y respuesta a incidentes de bases de datos; útil en herramientas de observabilidad o asistentes de DBA.
- Chatbot de atención al cliente multilingüe: cubre inglés, chino y ruso, lo que permite atender a usuarios de esas comunidades con un único modelo desplegado en vLLM.
- Evaluación de calidad de respuestas: el dataset Unslop-Arena-Bench permite usar el modelo como generador o evaluador en pipelines de comparación de respuestas, aunque no hay métricas publicadas.
- Inferencia local en hardware de consumo: las cuantizaciones i1-IQ2_M (11,4 GB) o i1-IQ3_S (14,5 GB) permiten ejecución en GPUs de 12-16 GB con pérdida de calidad aceptable para prototipos.
- Procesamiento por lotes en servidores con vLLM: la versión fp8 del modelo base (según tags) encaja en despliegues de alta concurrencia con GPUs A100/H100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas comparativas, y el repositorio GGUF solo documenta tamaños de archivo y notas cualitativas sobre calidad relativa entre cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia (GGUF, según cuantización):
  - i1-IQ1_S / i1-IQ1_M: 7,4-8,0 GB (calidad muy degradada).
  - i1-IQ2_M / i1-Q2_K: 11,4-12,4 GB.
  - i1-IQ3_S / i1-Q3_K_M: 14,5-16,0 GB.
  - i1-IQ4_XS / i1-Q4_K_M: 17,8-20,0 GB.
  - i1-Q5_K_M / i1-Q6_K: 23,4-27,0 GB.
- GPU recomendadas: RTX 4090 (24 GB) para i1-Q4_K_M o i1-Q5_K_S; RTX 3090/4080 (16-24 GB) para i1-IQ3_M o i1-Q4_K_S; A100 40/80 GB o H100 para el modelo base en fp8 o bf16.
- Cabe en GPU de consumo: sí, desde una RTX 3060 12 GB con i1-IQ2_M (calidad reducida) hasta RTX 4090 con i1-Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y vLLM para el modelo base en safetensors/fp8.
- Latencia y throughput: no disponibles. Dependen de la cuantización y del hardware; a modo orientativo, un modelo denso de 32B en Q4_K_M suele requerir 20 GB de VRAM y ofrece decenas de tokens por segundo en una RTX 4090, pero no hay cifras oficiales para este modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tenet-32B-Qwen2.5-Unslop-v1 (este) | ~32,8 B | No disponible | Apache 2.0 | HF (GGUF + safetensors) | Afinado con GRPO para agentes y tool use |
| Qwen2.5-32B-Instruct | ~32,8 B | 128K (según documentación de Qwen) | Apache 2.0 | HF, vLLM, GGUF | Base del modelo; benchmarks públicos amplios |
| Qwen2.5-Coder-32B-Instruct | ~32,8 B | 128K | Apache 2.0 | HF, vLLM, GGUF | Especializado en código, benchmarks HumanEval públicos |
| Gemma-2-27B-it | ~27 B | 8K | Gemma license | HF, GGUF | Alternativa de tamaño similar, licencia más restrictiva |

La comparación con Qwen2.5-32B-Instruct es la más directa porque Tenet deriva de ella; sin embargo, no hay datos públicos que permitan afirmar mejoras medibles en benchmarks. La ventaja diferencial declarada es el ajuste agéntico y "unslop", no verificable con la información disponible.

## Limitaciones y advertencias

- No hay benchmarks publicados: el rendimiento real en MMLU, HumanEval o tareas agénticas es desconocido y debe validarse antes de producción.
- Las cuantizaciones de 1-2 bits (i1-IQ1_S, i1-IQ2_XXS) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- Idiomas limitados a inglés, chino y ruso según la model card; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a modelos de 32B sin datos de evaluación pública; el ajuste "unslop" no garantiza veracidad.
- Sesgos desconocidos: no se documenta la composición del dataset de entrenamiento ni procesos de mitigación de sesgos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5 tiene sus propios términos que conviene revisar.
- El repositorio pesa 351,5 GB por incluir todas las cuantizaciones; la descarga debe hacerse archivo por archivo.
- No se especifica la longitud de contexto soportada; asumir la de Qwen2.5-32B (128K) sin confirmación puede provocar errores en despliegues con prompts largos.
- El modelo tiene 0 likes y fecha de creación futura (2026-11-20) en los metadatos, lo que sugiere un repositorio reciente o con datos inconsistentes; verificar la integridad antes de confiar en él.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-32B-Qwen2.5-Unslop-v1-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen2.5-Unslop-v1
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Tenet-32B-Qwen2.5-Unslop-v1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Tenet-32B-Qwen2.5-Unslop-v1-i1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24705758
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
