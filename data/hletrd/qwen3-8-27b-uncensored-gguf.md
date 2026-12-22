# hletrd/Qwen3.8-27B-Uncensored-GGUF

## Resumen

Qwen3.8-27B-Uncensored-GGUF es una coleccion de cuantizaciones GGUF, publicada por el usuario hletrd, del modelo Qwen/Qwen3.8-27B, un modelo denso de 27.320.697.856 parametros con codificador de vision nativo. La variante "uncensored" elimina los rechazos del modelo de lenguaje mediante una proyeccion sin entrenamiento (abliteration), mientras que el codificador de vision se mantiene sin cambios y se distribuye como proyector multimodal `mmproj-Qwen3.8-27B-Uncensored-Q8_0.gguf` de 0,629 GB.

El modelo base Qwen3.8-27B es la generacion mas reciente de la familia abierta de Qwen y esta pensado para tareas de codigo, trabajo profesional, investigacion y tareas agenticas de largo horizonte. Su arquitectura combina capas Gated DeltaNet (atencion lineal) con capas Gated Attention clasicas en un patron hibrido de 64 capas, con una longitud de contexto nativa de 262.144 tokens extensible hasta 1.000.000.

La relevancia de esta ficha radica en que ofrece el modelo en diez builds GGUF (desde Q2_K hasta Q8_0) con metricas de degradacion medidas (KL y acuerdo top-1 frente al BF16 sin censura), lo que permite elegir el compromiso entre calidad y memoria en despliegues con llama.cpp, incluyendo GPUs de consumo de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido con Vision Encoder: 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)), 64 capas |
| Parametros totales | 27.320.697.856 (27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | Q2_K, IQ3_S, IQ3_M, Q3_K_M, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (con importance matrix) |
| Idiomas soportados | Ingles y coreano (segun metadatos del repo) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base upstream en formato Transformers |

## Arquitectura y entrenamiento

El modelo base es un modelo de lenguaje causal denso con codificador de vision, entrenado en dos fases (pre-entrenamiento y post-entrenamiento). La dimension oculta es de 5120, con embedding de tokens de 248.320 (con padding), 64 capas y una FFN de dimension intermedia 17.408. El layout hibrido intercala tres bloques de Gated DeltaNet por cada bloque de Gated Attention: el primero usa 48 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; el segundo usa 24 cabezas para Q y 4 para KV con dimension de cabeza 256 y RoPE de dimension 64. Ademas incorpora Multi-Token Prediction (MTP) entrenado con multiples pasos.

La variante publicada por hletrd aplica abliteration, es decir, una proyeccion sin entrenamiento que elimina las direcciones de rechazo del modelo de lenguaje, manteniendo intacto el codificador de vision. La cuantizacion se realiza con importance matrix (`Qwen3.8-27B-Uncensored.imatrix`) y se evalua con `llama-perplexity` frente al BF16 sin censura sobre WikiText-2 (80 chunks), chat (40 chunks) y texto reservado (40 chunks), con 512 tokens por chunk. Los detalles del metodo y las tasas de rechazo antes y despues estan en BENCHMARKS.md del repositorio.

## Capacidades

- Generacion de texto, razonamiento, codigo, matematicas y trabajo profesional.
- Comprension nativa de imagen y video (pipeline image-text-to-text): diagramas STEM, documentos y videos de hasta una hora.
- Control flexible de razonamiento: modo thinking activado por defecto, desactivable por peticion, con ajuste de profundidad mediante `reasoning_effort` y retencion de contexto de razonamiento historico con `preserve_thinking` (etiquetas think).
- Ejecucion agentica: planificacion autonoma y manejo de retroalimentacion del entorno para tareas multi-paso de largo horizonte.
- Compatibilidad con harnesses y herramientas de desarrollo populares.
- Capacidades multilingues limitadas a ingles y coreano segun los metadatos del repositorio.
- Comportamiento sin rechazos (uncensored) en el modelo de lenguaje, sin restricciones de contenido por alineacion.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a sus 262.144 tokens nativos, y el modo thinking desactivable permite reducir latencia en respuestas simples y activarlo en consultas complejas.
- Generacion de codigo en produccion: puede integrarse en pipelines de CI/CD y en harnesses de desarrollo para revision de codigo, generacion de tests y correccion de errores, con razonamiento multi-paso para tareas de refactorizacion complejas.
- Agentes autonomos de largo horizonte: su planificacion autonoma y manejo de feedback del entorno lo hacen adecuado para tareas multi-paso que requieren decenas de interacciones con herramientas, como investigacion web o automatizacion de flujos.
- Analisis de documentos y diagramas STEM: el codificador de vision nativo permite extraer informacion de tablas, graficos y figuras tecnicas, util en informes cientificos o documentacion de ingenieria.
- Analisis de video de larga duracion: el soporte de video de hasta una hora permite resumen y extraccion de eventos en grabaciones de reuniones, clases o vigilancia.
- Despliegue local en GPU de consumo: con el build Q4_K_M (16,876 GB) mas el proyector (0,629 GB) ocupa 17,5 GB, cabe en una GPU de 24 GB con margen para contexto, ideal para prototipado y uso personal sin infraestructura cloud.
- Investigacion sobre alineacion y seguridad: la version abliterated permite estudiar el comportamiento del modelo sin rechazos y comparar tasas de rechazo antes y despues del proceso, con metricas KL y top-1 publicadas.

## Benchmarks y rendimiento

Metricas de cuantizacion medidas con `llama-perplexity` frente al BF16 sin censura (WikiText-2 80 chunks, chat 40 chunks, texto reservado 40 chunks, 512 tokens por chunk). "Answers" cuenta respuestas correctas a siete prompts cortos en ingles y coreano.

| Build | Pesos (GB) | KL medio | Top-1 | Answers |
|---|---:|---:|---:|---:|
| Q2_K* | 10,803 | 0,133633 | 86,45% | 6/7 |
| IQ3_S* | 12,598 | 0,063002 | 91,32% | 7/7 |
| IQ3_M* | 13,117 | 0,051235 | 92,19% | 7/7 |
| Q3_K_M* | 13,355 | 0,048001 | 92,33% | 7/7 |
| Q4_K_S | 15,428 | 0,022991 | 94,91% | 7/7 |
| IQ4_XS | 15,545 | 0,023005 | 94,68% | 7/7 |
| Q4_K_M | 16,876 | 0,015501 | 95,95% | 7/7 |
| Q5_K_M | 19,866 | 0,005761 | 97,49% | 7/7 |
| Q6_K | 22,431 | 0,002642 | 98,06% | 7/7 |
| Q8_0 | 29,047 | 0,001366 | 98,92% | 7/7 |

\* Por debajo de 4,5 bpw; destinados a entornos con memoria limitada.

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) del modelo base Qwen3.8-27B; la seccion de benchmarks del README upstream aparece truncada.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~11 GB con Q2_K hasta ~29 GB con Q8_0, mas 0,629 GB del proyector de vision.
- Q4_K_M con proyector ocupa 17,5 GB, por lo que cabe en una GPU de 24 GB (RTX 3090, RTX 4090, RTX 5090) con margen para contexto.
- Builds Q5_K_M (19,866 GB) y Q6_K (22,431 GB) tambien caben en 24 GB con contexto reducido; Q8_0 (29,047 GB) requiere GPU de 32 GB o superior (A100 40 GB, H100) o descarga parcial a CPU.
- Builds por debajo de 4,5 bpw (Q2_K, IQ3_S, IQ3_M, Q3_K_M) destinados a entornos con memoria limitada, como GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de `-ngl 99 -fa on --jinja`; el modelo base upstream es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Comando de ejemplo: `llama-server -hf hletrd/Qwen3.8-27B-Uncensored-GGUF:Q4_K_M -ngl 99 -fa on --jinja` (la opcion `-hf` descarga tambien el proyector de vision).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-GGUF (este) | 27B denso | 262.144 (ext. 1M) | Si | Apache-2.0 | GGUF en HF, 16.712 descargas |
| Qwen/Qwen3.8-27B (base) | 27B denso | 262.144 (ext. 1M) | Si | Apache-2.0 | Transformers, vLLM, SGLang |
| Qwen3.5 / Qwen3.6 (generaciones previas) | No disponible | No disponible | No disponible | Apache-2.0 | HF |

No se dispone en la informacion proporcionada de datos de rendimiento de tareas para comparar con alternativas de la misma categoria; la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- La abliteration elimina los rechazos del modelo de lenguaje, lo que puede aumentar la generacion de contenido inapropiado, peligroso o ilegal; no es apta para despliegues publicos sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el modo thinking puede mitigarlo parcialmente, pero no lo elimina.
- Idiomas soportados limitados a ingles y coreano segun los metadatos; el rendimiento en castellano no esta garantizado ni evaluado.
- Las cuantizaciones por debajo de 4,5 bpw (Q2_K, IQ3_S, IQ3_M, Q3_K_M) degradan notablemente la calidad (KL medio entre 0,048 y 0,134; top-1 entre 86,45% y 92,33%).
- El proyector de vision se distribuye en Q8_0 y no ha sido modificado por el proceso de abliteration; el comportamiento multimodal puede diferir del modelo de lenguaje.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated en produccion.
- El repositorio tiene 170,6 GB en total; descargar todos los builds requiere espacio considerable.
- No se han publicado benchmarks de tareas del modelo base en la informacion disponible, por lo que las afirmaciones de rendimiento del README upstream no se pueden verificar con datos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Proyector de vision: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/blob/main/mmproj-Qwen3.8-27B-Uncensored-Q8_0.gguf
- BENCHMARKS.md: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/blob/main/accuracy-by-size.csv
- MANIFEST: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/blob/main/MANIFEST
- Importance matrix: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/blob/main/Qwen3.8-27B-Uncensored.imatrix
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com/models/qwen3.8-27b
