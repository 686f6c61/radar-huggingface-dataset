# moeshawky/qmd-query-expansion-LFM3-1.7b-GGUF

## Resumen

QMD Query Expansion — LFM3 1.7B GGUF es una colección de cuantizaciones GGUF de un modelo especializado de expansión de consultas (query expansion) construido sobre la arquitectura LiquidAI LFM3 de 1.73B parámetros. Lo desarrolla el usuario moeshawky y está diseñado para alimentar pipelines de búsqueda híbrida de estilo QMD: recibe una única consulta de búsqueda y la transforma en tres formulaciones complementarias etiquetadas (`lex:`, `vec:` y `hyde:`) que una capa de recuperación puede enrutar por canales independientes (BM25, similitud vectorial y HyDE).

El modelo está afinado específicamente para recuperación de conocimiento en psicología, ciencias del comportamiento e ingeniería social, aunque mantiene utilidad para expansión de consultas de propósito general. No es un asistente conversacional ni un modelo de instrucciones general: es un componente de un solo turno pensado para situarse aguas arriba de un pipeline RAG, antes de la recuperación y el reranking de candidatos.

Esta variante GGUF está pensada para ejecución local nativa mediante llama.cpp, incluyendo entornos orientados a CPU y arquitecturas ARM64 con recursos limitados. El repositorio incluye seis artefactos cuantizados (Q8_0, Q4_K_M, Q4_K_M-FT, IQ4_NL, IQ4_XS y Q4_0) generados con matrices de importancia nativas de llama.cpp, con métricas publicadas de perplejidad y de cumplimiento del formato de tres canales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 hybrid convolution/attention (LiquidAI) |
| Parametros totales | 1.728.801.600 (1.73B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q4_K_M-FT, IQ4_NL, IQ4_XS, Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | moeshawky/qmd-query-expansion-LFM3-1.7B (fine-tune fusionado) |
| Arquitectura original | LiquidAI/LFM3-1.7B |
| Tamano del repo | 7.2 GB |
| Libreria | llama.cpp |
| Pipeline | text-generation |
| Calibracion | imatrix nativa de llama.cpp (commit 0c8a9726c) |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura LFM3 de LiquidAI, descrita en la model card como híbrida de convolución y atención, con 1.73B parámetros. Sobre ese checkpoint original se realizó un fine-tune específico para la tarea de expansión de consultas en tres canales, cuyo resultado es el checkpoint fusionado `moeshawky/qmd-query-expansion-LFM3-1.7B`. Esta variante GGUF es una derivada cuantizada de ese checkpoint fusionado, no una cuantización del modelo de instrucciones original de Liquid AI.

Las cuantizaciones se generaron con matrices de importancia nativas de llama.cpp (`llama-imatrix`) sin reentrenamiento posterior. La model card documenta un experimento de calibración: dos checkpoints Q4_K_M generados con matrices de importancia distintas (una primaria de ~800 secuencias y ~89.088 tokens procesados, y otra basada en el corpus de fine-tuning con 3.633 secuencias y 390 fragmentos de calibración). La variante calibrada con el corpus de fine-tuning recuperó el cumplimiento del formato del 98,375% al 99,0%, igualando a Q8_0 en esa métrica con el mismo tamaño de almacenamiento Q4_K_M, aunque el autor advierte que el experimento no aísla la especialización de dominio de la mayor cobertura de calibración y que no se estableció significación estadística.

El entrenamiento produce salidas estructuradas de una línea por canal, que un consumidor filtra con la expresión regular `^(lex|vec|hyde):`. El ejemplo de la model card muestra el uso de la etiqueta de control `/no_think` en el turno de usuario y la plantilla de chat con `enable_thinking=false` para las mediciones.

## Capacidades

- Expansión de consultas de búsqueda en tres canales: `lex:` (formulación léxica corta para BM25), `vec:` (reformulación en lenguaje natural para similitud vectorial) y `hyde:` (pasaje de documento hipotético para recuperación HyDE).
- Generación de múltiples variantes por canal (el ejemplo muestra dos líneas `lex:` y dos `vec:` junto a una `hyde:`).
- Salida estructurada y filtrable por prefijo, pensada para consumo programático directo por una capa de recuperación.
- Especialización en recuperación de conocimiento de psicología, ciencias del comportamiento e ingeniería social.
- Expansión de consultas de propósito general, según indica el autor.
- Ejecución nativa en llama.cpp, incluyendo CPU y ARM64.
- No soporta tool calling ni function calling (no documentado; el modelo no es un asistente de instrucciones).
- No es un modelo de agente ni de razonamiento multi-paso.
- No es un modelo de embeddings, ni un reranker, ni un sistema RAG autónomo.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Búsqueda híbrida en pipelines RAG: el modelo se sitúa aguas arriba del recuperador y genera consultas `lex:` para el índice BM25, `vec:` para el índice vectorial y `hyde:` para recuperación por documento hipotético, permitiendo fusionar candidatos de canales independientes antes del reranking.
- Recuperación especializada en psicología y ciencias del comportamiento: una consulta como "annotation of facial expression" se expande a formulaciones con esquemas de codificación y tutoriales, adecuadas para bases de conocimiento académicas del dominio.
- Despliegue en infraestructura con recursos limitados: las variantes Q4 (aproximadamente 1,0-1,1 GB) permiten ejecutar la expansión de consultas en CPU o en nodos ARM64 sin GPU dedicada, gracias a la integración nativa con llama.cpp.
- Servicio de expansión de consultas de baja latencia: al ser un modelo de 1.7B con salidas cortas de pocas líneas, encaja como microservicio previo a la recuperación en buscadores internos o wikis corporativas.
- Enrutamiento multi-canal en motores de búsqueda empresarial: la salida etiquetada permite que un orquestador dirija cada formulación al backend correspondiente (Elasticsearch para `lex:`, base vectorial para `vec:`, recuperación densa con documento sintético para `hyde:`) sin post-procesado complejo.
- Investigación en ingeniería social y análisis de comportamiento: el ajuste de dominio facilita la construcción de corpus de recuperación sobre técnicas de persuasión, sesgos cognitivos y dinámicas de grupo, con formulaciones léxicas y semánticas adaptadas al vocabulario técnico.
- Evaluación de estrategias de expansión de consultas: las seis cuantizaciones publicadas con métricas de perplejidad y cumplimiento de formato permiten comparar el impacto del nivel de cuantización en la calidad estructural de la expansión antes de medir Recall@k o nDCG en el sistema completo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí publica métricas internas de cuantización medidas con `llama-perplexity` sobre 441 ejemplos de evaluación reservados y cumplimiento del formato de tres canales sobre 800 prompts de referencia (temperatura 0, semilla 1234, `enable_thinking=false`):

| Archivo | Formato | BPW | Tamano (bytes) | Perplejidad | vs FP16 (5,2333) | Cumplimiento 3 canales |
|---|---|---|---|---|---|---|
| qmd-lfm3-1.7b-Q8_0.gguf | Q8_0 | 8,5053 | 1.846.238.432 | 5,2152 | −0,3% | 99,0% (792/800) |
| qmd-lfm3-1.7b-Q4_K_M.gguf | Q4_K_M | 5,0503 | 1.099.627.744 | 5,4034 | +3,25% | 98,375% (787/800) |
| qmd-lfm3-1.7b-Q4_K_M-FT.gguf | Q4_K_M | 5,0503 | 1.099.627.744 | 5,4034 | +3,25% | 99,0% (792/800) |
| qmd-lfm3-1.7b-IQ4_NL.gguf | IQ4_NL | 4,8462 | 1.049.615.584 | 5,5196 | +5,5% | 98,125% (785/800) |
| qmd-lfm3-1.7b-IQ4_XS.gguf | IQ4_XS | 4,6410 | 1.003.794.656 | 5,5475 | +6,0% | 97,875% (783/800) |
| qmd-lfm3-1.7b-Q4_0.gguf | Q4_0 | 4,8326 | 1.052.564.704 | 5,7212 | +9,3% | 96,25% (770/800) |

Referencia FP16: perplejidad 5,2333 y cumplimiento de tres canales del 99,125% (793/800). El autor advierte que la perplejidad mide predicción de siguiente token sobre el texto de evaluación, no calidad de recuperación, y que el cumplimiento estructural no demuestra por sí solo efectividad de recuperación; ni la perplejidad ni el cumplimiento sustituyen a Recall@k, nDCG o MRR.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Por tamaño de archivo, las variantes Q4 requieren aproximadamente 1,0-1,1 GB de memoria para los pesos y Q8_0 unos 1,85 GB, más el overhead del contexto y del runtime.
- GPU recomendadas: no especificadas. El modelo está orientado a CPU y ARM64; cualquier GPU con soporte llama.cpp (por ejemplo, RTX 4090, A100, H100) podría ejecutarlo, pero no hay datos publicados de rendimiento por GPU.
- Cabe en GPU de consumo: sí, por tamaño; las variantes Q4 caben holgadamente en cualquier GPU consumer moderna, aunque el caso de uso declarado es CPU.
- Opciones de despliegue: llama.cpp nativo (librería declarada), con soporte de endpoints compatibles según los tags; otros runtimes (vLLM, TGI, Ollama) no están documentados en la información disponible.
- Latencia y throughput: no disponibles. La model card menciona una sección de metodología de calibración y compatibilidad cross-runtime que aparece truncada, sin cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar ni de comparaciones publicadas con modelos de expansión de consultas alternativos. A continuación se comparan características estructurales con el checkpoint base y con la referencia de arquitectura:

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| qmd-query-expansion-LFM3-1.7B-GGUF (este) | 1,73B | no disponible | Expansión de consultas en 3 canales | other | GGUF |
| moeshawky/qmd-query-expansion-LFM3-1.7B | 1,73B | no disponible | Expansión de consultas (checkpoint FP16 fusionado) | other | safetensors (no confirmado) |
| LiquidAI/LFM3-1.7B | 1,73B | no disponible | Modelo de instrucciones general | no disponible | no disponible |

No se identifican en la información proporcionada modelos comparables de expansión de consultas especializados con métricas publicadas.

## Limitaciones y advertencias

- No es un asistente conversacional ni un modelo de instrucciones general: usarlo como chatbot o para síntesis de respuestas produce resultados fuera de su propósito.
- No es un modelo de embeddings ni un reranker; no debe sustituir a esos componentes en un pipeline RAG.
- Solo genera salidas de un turno; no soporta razonamiento multi-paso ni uso de herramientas.
- El cumplimiento del formato del 99,0% implica que aproximadamente 1 de cada 100 prompts puede no producir los tres canales requeridos; el consumidor debe manejar salidas incompletas.
- La perplejidad y el cumplimiento estructural no garantizan calidad de recuperación; se recomienda validar con Recall@k, nDCG o MRR en el sistema completo.
- El experimento de calibración con corpus de fine-tuning no aísla la especialización de dominio de la mayor cobertura de calibración y carece de significación estadística establecida.
- La licencia es "other": no se detallan en la información disponible las restricciones para uso comercial; es necesario consultar los términos del autor y del modelo base LiquidAI/LFM3-1.7B antes de producción.
- Idiomas soportados no disponibles; el ajuste de dominio está orientado a contenido en inglés según los ejemplos de la model card.
- Riesgo de sesgo y alucinación no evaluado en la información disponible; al generar pasajes `hyde:` hipotéticos, el contenido sintético puede introducir afirmaciones no verídicas que conviene tratar solo como señal de recuperación, nunca como respuesta final.
- La especialización en ingeniería social y persuasión requiere consideraciones éticas en su despliegue.

## Enlaces

- Repositorio GGUF: https://huggingface.co/moeshawky/qmd-query-expansion-LFM3-1.7b-GGUF
- Checkpoint base fusionado: https://huggingface.co/moeshawky/qmd-query-expansion-LFM3-1.7B
- Modelo original de arquitectura: https://huggingface.co/LiquidAI/LFM3-1.7B
- llama.cpp: https://github.com/ggml-org/llama.cpp
