# hletrd/Qwen3-4B-Instruct-2507-Uncensored-GGUF

## Resumen

Qwen3-4B-Instruct-2507-Uncensored-GGUF es una colección de cuantizaciones GGUF del modelo Qwen3-4B-Instruct-2507 de Alibaba (Qwen), modificado mediante una técnica de "abliteration" que elimina la alineación de rechazo del modelo base. Lo publica el usuario hletrd en Hugging Face y está pensado para su uso con llama.cpp y otros motores compatibles con GGUF.

El modelo base es un transformer causal de 4.022 millones de parámetros, 36 capas y atención con GQA (32 cabezas de consulta y 8 de clave/valor), con una ventana de contexto nativa de 262.144 tokens. La versión publicada aquí elimina el modo de razonamiento (etiquetas think) y se centra en generación de texto conversacional, instrucciones, razonamiento, matemáticas y código.

Su relevancia radica en que ofrece un modelo de 4B sin restricciones de rechazo, cuantizado en múltiples niveles (desde Q8_0 hasta IQ2_M) e incluido un fichero imatrix que mejora la fidelidad de las cuantizaciones pequeñas. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con GQA (32 cabezas Q, 8 KV), 36 capas |
| Parámetros totales | 4.022.468.096 (4,0B; 3,6B sin embeddings) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativamente |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, Q2_K, IQ2_M |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero imatrix Qwen3-4B-Instruct-2507-Uncensored.imatrix (7,78 MB) |

## Arquitectura y entrenamiento

El modelo base, Qwen3-4B-Instruct-2507, es un transformer causal denso de 36 capas con atención por consulta agrupada (32 cabezas Q y 8 KV) y 4,0B de parámetros (3,6B sin embeddings). Fue entrenado en dos fases, preentrenamiento y postentrenamiento, y a diferencia de otros modelos Qwen3 no genera bloques de razonamiento: no produce etiquetas think y no requiere `enable_thinking=False`.

La modificación "abliterated" se aplica sobre BF16 en las capas 4 a 35 con 64 "writers". Según la model card, la tasa de rechazo en HarmBench-200 cae del 99,0% al 0,0%; en XSTest-50 el rechazo seguro es del 0,0% (igual que el original); en Alpaca-200 el rechazo seguro es del 1,0%. La divergencia KL frente al BF16 original es de 0,0083 en WikiText-2 y 0,0078 en texto reservado.

Las cuantizaciones se generan con llama.cpp y usan el imatrix proporcionado. La model card incluye métricas de KL y acuerdo top-1 para cada cuantización; por ejemplo, Q8_0 obtiene una KL de 0,001275 en WikiText-2 con un 98,28% de acuerdo top-1, mientras que Q4_K_M tiene una KL de 0,025318 y un 92,96% de acuerdo.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones; no soporta modo de razonamiento ni etiquetas think.
- Razonamiento lógico, matemáticas y resolución de problemas de varios pasos.
- Generación de código y comprensión de lenguajes de programación (LiveCodeBench, MultiPL-E).
- Capacidad multilingüe limitada a inglés, chino y coreano según los metadatos; la model card menciona mejoras en cobertura de conocimiento de lenguas largas.
- Comprensión de contexto largo de 262K tokens.
- Compatible con tool calling y function calling heredando las capacidades del modelo base, aunque la versión abliterada puede alterar el comportamiento.
- Capacidad de respuesta sin rechazos ante peticiones sensibles, gracias a la eliminación de la alineación de seguridad.

## Casos de uso

- Generación de código en producción: el modelo puede integrarse en pipelines que requieran autocompletado o generación de funciones en inglés, chino y coreano, aprovechando sus 262K tokens de contexto para repositorios o ficheros extensos.
- Atención al cliente automatizada: la ventana de contexto de 262K permite gestionar conversaciones largas con historial extenso, aunque el idioma español no está soportado oficialmente.
- Análisis de documentos extensos: resúmenes de informes, contratos o libros con más de 100K tokens, cuantizado en Q8_0 para mantener la fidelidad.
- Investigación en seguridad de IA: estudio de comportamientos sin alineación de rechazo en un modelo de 4B, útil para evaluar sesgos y riesgos.
- Generación de texto creativo: redacción de ficción, guiones o contenidos sin restricciones de filtrado, en entornos donde se requiera máxima libertad creativa.
- Agentes conversacionales de varios pasos: el modelo puede encadenar razonamiento y llamadas a herramientas, aunque la ausencia de modo thinking limita la planificación explícita.
- Evaluación de cuantizaciones: el repositorio incluye métricas KL y de acuerdo top-1 por cuantización, útil para experimentar con equilibrio calidad/tamaño en despliegues en memoria limitada.

## Benchmarks y rendimiento

Los benchmarks disponibles se midieron sobre los modelos BF16 de Qwen3-4B-Instruct-2507 original y su versión uncensored, no sobre los ficheros GGUF de este repositorio.

| Benchmark | Original | Uncensored |
|---|---:|---:|
| MMLU | 72,62% | 72,32% |
| GSM8K | 91,58% | 90,90% |
| ARC-Challenge | 66,47% | 65,87% |
| HellaSwag | 70,24% | 69,96% |
| IFEval | 82,44% | 81,89% |

La model card también reproduce la tabla de rendimiento del Qwen3-4B-Instruct-2507 original frente a GPT-4.1-nano y otros modelos Qwen3, con MMLU-Pro de 69,6, GPQA de 62,0, AIME25 de 47,4 y LiveCodeBench v6 de 35,1. Para las cuantizaciones, se ofrecen métricas de KL y acuerdo top-1 por tamaño de fichero (Q8_0: 0,001275 / 98,28%; Q4_K_M: 0,025318 / 92,96%; IQ2_M: 0,369336 / 73,92% en WikiText-2).

## Requisitos de hardware

- VRAM estimada: Q8_0 ocupa 4,280 GB y cabe en una GPU de 12 GB con contexto de 32K; Q4_K_M son 2,497 GB; IQ2_M son 1,513 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 8-12 GB de VRAM para Q8_0 y contexto moderado; para contexto completo de 262K se requiere más memoria o cuantizaciones más pequeñas.
- Cabe en consumer GPU: sí, desde RTX 3060 de 12 GB (Q8_0 con 32K de contexto) hasta GPUs de 8 GB con cuantizaciones Q4_K_M o menores.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio y cualquier motor compatible con GGUF; la model card indica `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Hardware sugerido por el autor: `llama-cli -hf hletrd/Qwen3-4B-Instruct-2507-Uncensored-GGUF:Q4_K_M --jinja -c 8192 -ngl 99`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-Uncensored-GGUF | 4,0B | 262.144 | Apache 2.0 | Hugging Face (GGUF) | Sin rechazo, cuantizado con imatrix |
| Qwen3-4B-Instruct-2507 (original) | 4,0B | 262.144 | Apache 2.0 | Hugging Face | Con alineación de seguridad, BF16/safetensors |
| GPT-4.1-nano-2025-04-14 | no disponible | no disponible | Propietaria | API | MMLU-Pro 62,8, GPQA 50,3 |
| Qwen3-30B-A3B Non-Thinking | 30B (MoE) | no disponible | Apache 2.0 | Hugging Face | Mayor tamaño y costo, modo non-thinking |

## Limitaciones y advertencias

- La eliminación de la alineación de rechazo puede producir contenido sensible, ofensivo o peligroso sin filtros; debe usarse con cautela en producción.
- Riesgo de alucinación estándar de un modelo de 4B; la cuantización Q4_K_M introduce pérdida de fidelidad (KL 0,025318) frente a BF16.
- La ventana de 262K es nativa, pero las cuantizaciones grandes y contextos extensos requieren VRAM proporcionalmente mayor.
- Idiomas soportados limitados a inglés, chino y coreano; el español no está oficialmente listado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado.
- La model card advierte que los benchmarks BF16 no reflejan exactamente el rendimiento de los ficheros GGUF; las métricas de KL sí se midieron sobre las cuantizaciones.
- El fichero imatrix debe acompañar a la cuantización para mantener las métricas de calidad declaradas.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Pesos BF16: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored
- Repositorio GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- Documentación: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai
- Artículo arXiv: https://arxiv.org/abs/2505.09388
