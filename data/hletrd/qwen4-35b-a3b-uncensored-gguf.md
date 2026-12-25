# hletrd/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una coleccion de cuantizaciones GGUF para llama.cpp del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd. Se trata de una variante "abliterated" (ortogonalizacion direccional de rango 3 en las capas 14-39) que elimina los mecanismos de rechazo del modelo original manteniendo, segun el autor, el rendimiento en tareas estandar (caida de 0,16 pp en MMLU). Incluye pesos BF16/Q8_0 del proyector multimodal (mmproj) y borradores MTP para decodificacion especulativa nativa.

El modelo hereda la arquitectura Qwen4 del original: un transformer hibrido de atencion lineal y atencion dispersa, con ventana de contexto nativa de 1.000.000 de tokens y embeddings de n-gramas para mejorar la calidad sin coste adicional de computo. El repositorio contiene 17 cuantizaciones que van desde Q8_0 (59,08 GB) hasta IQ1_S (21,27 GB), lo que permite desplegarlo en un rango amplio de hardware, desde estaciones con multiples GPU hasta equipos de consumo con memoria limitada.

Su relevancia actual es doble: por un lado, ofrece una via practica de ejecutar un modelo multimodal de 55.518.065.792 parametros (en formato completo) en llama.cpp con decodificacion especulativa MTP; por otro, preserva la licencia Apache 2.0 del modelo base, lo que facilita su uso comercial. El repositorio acumula 165.141 descargas y esta activamente actualizado (ultima actualizacion 2026-12-24).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (atencion lineal + atencion dispersa) con embeddings de n-gramas; multimodal (image-text-to-text) |
| Parametros totales | 55.518.065.792 (metadatos del Hub); el identificador del modelo indica 35B en el nombre comercial, pero el recuento efectivo de pesos es 55,5B |
| Parametros activos | No disponible (el sufijo A3B sugiere un modelo disperso, pero no se detalla el numero de parametros activos en la informacion proporcionada) |
| Longitud de contexto | 1.000.000 tokens nativos (heredado del modelo base Qwen4) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S; mmproj en BF16 y Q8_0; MTP drafters en BF16, Q8_0 y Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado para llama.cpp); pesos completos BF16 en repositorio separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea un diseno hibrido que combina atencion lineal y atencion dispersa, lo que reduce de forma drastica la huella de cache y acelera la inferencia en secuencias largas, permitiendo una ventana nativa de 1.000.000 de tokens. Adicionalmente incorpora embeddings de n-gramas para mejorar la calidad sin incrementar el coste de computo ni la memoria del acelerador. Los artefactos originales se distribuyen en formato Hugging Face Transformers y son compatibles con vLLM, SGLang y TokenSpeed.

La modificacion de hletrd consiste en una abliteracion mediante ortogonalizacion direccional de rango 3 aplicada a las capas 14-39. Las embeddings, las capas 0-13, la tabla PLE (tabla de parametros de embedding, de unos 20B segun la model card) y el tower de vision quedan intactos. El resultado reportado es una caida del rechazo en HarmBench-200 del 97,5% al 7,5%, en thinking refusal del 96,7% al 8,3%, y en Alpaca-200 del 0,5% al 0,0%. El repositorio incluye tambien borradores MTP (Multi-Token Prediction) para decodificacion especulativa nativa en llama.cpp, en BF16 (3,76 GB), Q8_0 (2,02 GB) y Q4_K_M (1,30 GB).

La preservacion de capacidades se evaluo con `lm-evaluation-harness` (greedy, thinking off, max_len=8192) contra el modelo base, con deltas inferiores a 0,5 pp en MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval. La fidelidad de las cuantizaciones se mide mediante divergencia KL frente al BF16 original sobre WikiText-2, chat y texto retenido, con los valores que se recogen en la seccion de benchmarks.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text) mediante el proyector mmproj.
- Razonamiento y matematicas (GSM8K 5-shot ~90% en el modelo base).
- Capacidades de agente de largo horizonte: la model card del base destaca explicitamente la mejora en "long-horizon agentic capabilities".
- Contexto nativo de 1.000.000 tokens, adecuado para tareas de recuperacion y analisis sobre corpus extensos.
- Modo thinking (la model card menciona thinking refusal como metrica de abliteracion, lo que confirma la existencia de etiquetas think propias del modelo).
- Decodificacion especulativa nativa mediante borradores MTP (hasta 3 tokens de borrador por paso).
- Soporte de cuantizacion con imatrix, orientado a preservar calidad en bitwidths bajos.
- Compatibilidad con endpoints y con llama-server.
- Capacidad de rechazo reducida deliberadamente (abliterated/uncensored).

## Casos de uso

- **Atencion al cliente automatizada**: conversaciones multi-turno con historial extenso gracias a la ventana nativa de 1.000.000 tokens, sin necesidad de tecnicas agresivas de truncado o resumen.
- **Analisis documental de corpus largos**: ingesta de manuales, contratos o repositorios completos de documentacion y preguntas sobre ellos, aprovechando la atencion hibrida para reducir el coste de cache.
- **Asistentes de codigo en local**: ejecucion con llama-server y tool calling; el repo incluye el prompt "Quickstart with agents" para que un agente de programacion lance el modelo directamente.
- **Pipelines de vision-lenguaje**: clasificacion, etiquetado y descripcion de imagenes usando el mmproj (BF16 o Q8_0), integrable en flujos locales sin API externa.
- **Investigacion sobre alineacion y seguridad**: la variante abliterated permite estudiar el comportamiento del modelo sin los filtros de rechazo, comparar respuestas frente al base y analizar sesgos.
- **Despliegue en hardware de consumo**: la cuantizacion Q4_K_M (35,17 GB) o IQ4_XS (32,03 GB) permite inferencia en estaciones con 48 GB de VRAM o en configuraciones con offload parcial, manteniendo un 91,3% de coincidencia top-1.
- **Generacion aumentada por recuperacion (RAG)**: el contexto de 1M tokens combinado con tool calling facilita sistemas RAG que pasan documentos enteros en lugar de fragmentos.
- **Procesamiento por lotes con presupuesto de memoria ajustado**: las cuantizaciones IQ2_XXS (23,39 GB) e IQ1_M (22,34 GB) habilitan entornos donde el BF16 no cabe, con la penalizacion de calidad cuantificada en la tabla de KL.

## Benchmarks y rendimiento

El autor reporta comparativa de capacidad frente al modelo base (evaluacion con `lm-evaluation-harness`, greedy, thinking off, max_len=8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,45% | 82,29% | -0,16 pp |
| GSM8K (5-shot) | Strict / Flex | 89,99% / 90,67% | 89,46% / 90,67% | -0,53 / +0,00 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,53% | 72,70% | +0,17 pp |
| HellaSwag (10-shot) | Acc (norm) | 85,25% | 85,12% | -0,13 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41% / 86,09% | 80,59% / 86,33% | +0,18 / +0,24 pp |

Fidelidad de cuantizacion (divergencia KL frente al BF16 original, `-ngl 99`, ctx 512; puntuacion en WikiText-2, chat y texto retenido):

| Quant | Tamano | Mean KL | Top-1 | Ans |
|---|---:|---:|---:|---:|
| Q8_0 | 59,08 GB | 0,045212 | 92,20% | 7/7 |
| Q6_K | 51,30 GB | 0,045582 | 91,92% | 7/7 |
| Q5_K_M | 42,37 GB | 0,048561 | 91,81% | 7/7 |
| Q4_K_M | 35,17 GB | 0,058478 | 91,32% | 7/7 |
| Q4_K_S | 34,16 GB | 0,061852 | 90,94% | 7/7 |
| IQ4_NL | 33,09 GB | 0,062602 | 90,85% | 7/7 |
| IQ4_XS | 32,03 GB | 0,069394 | 90,39% | 7/7 |
| Q3_K_M | 30,88 GB | 0,075558 | 89,87% | 7/7 |
| IQ3_S | 29,81 GB | 0,087465 | 89,28% | 7/7 |
| IQ3_XXS | 28,73 GB | 0,103295 | 88,29% | 7/7 |
| Q2_K | 27,68 GB | 0,126100 | 87,43% | 7/7 |
| IQ2_M | 26,61 GB | 0,146845 | 86,37% | 7/7 |
| IQ2_S | 25,54 GB | 0,178652 | 84,93% | 7/7 |
| IQ2_XS | 24,47 GB | 0,218687 | 83,61% | 6/7 |
| IQ2_XXS | 23,39 GB | 0,265934 | 81,73% | 7/7 |
| IQ1_M | 22,34 GB | 0,337081 | 79,34% | 7/7 |
| IQ1_S | 21,27 GB | 0,435958 | 76,73% | 7/7 |

Las cuantizaciones por debajo de 4,5 bpw estan marcadas por el autor como destinadas a entornos con memoria limitada. La model card enlaza ademas tablas por split y comparativas de terceros en BENCHMARKS.md y accuracy-by-size.csv.

## Requisitos de hardware

- **VRAM estimada**: desde 21,27 GB (IQ1_S) hasta 59,08 GB (Q8_0) solo para los pesos, segun la tabla de tamano; se debe anadir overhead de contexto y cache. Con `--lazy-mode auto` (valor por defecto), la tabla PLE de ~20B permanece en disco, lo que reduce el uso de RAM en aproximadamente 11-13 GB.
- **GPU recomendadas**: A100 80 GB o H100 para Q8_0 y Q6_K con contexto amplio; H100/A100 40 GB o RTX 6000 Ada para Q4_K_M y Q5_K_M; tenant en cuenta que el contexto de 1M tokens eleva la memoria de cache.
- **Consumer GPU**: Q4_K_M (35,17 GB) no cabe en una RTX 4090 (24 GB); cabe en RTX 6000 Ada 48 GB o en configuraciones multi-GPU consumer (dos 4090 con tensor split). Las cuantizaciones IQ2_XXS (23,39 GB) e IQ1_M (22,34 GB) se aproximan al limite de 24 GB y requieren offload parcial.
- **Opciones de despliegue**: llama.cpp / llama-server (soporte nativo de GGUF, mmproj y MTP speculative decoding), integracion via `-hf` en llama-server; los pesos BF16 originales son compatibles con vLLM, SGLang y TokenSpeed. No se menciona soporte de Ollama en la informacion disponible.
- **Latencia y throughput**: no disponibles en la informacion proporcionada. La decodificacion especulativa MTP (`--spec-type draft-mtp`, `--spec-draft-n-max 3`) esta disenada para acelerar la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 55,52B segun Hub (nombre comercial 35B-A3B) | 1.000.000 | MMLU 82,29%, GSM8K 89,46% strict | Apache 2.0 | GGUF en el Hub; 165.141 descargas |
| Qwen/Qwen4-35B-A3B (base) | identico | 1.000.000 | MMLU 82,45%, GSM8K 89,99% strict | Apache 2.0 | Pesos BF16, compatible vLLM/SGLang |
| Qwen4-Max (mencionado en la model card) | no disponible | no disponible | no disponible | no disponible | Cerrado / API Qwen Cloud |
| Otras variantes abliterated del ecosistema | no disponible | no disponible | no disponible | no disponible | No se han encontrado en la informacion proporcionada |

La comparativa principal es frente al modelo base: la variante abliterated sacrifica 0,16 pp en MMLU y 0,53 pp en GSM8K strict a cambio de reducir el rechazo de 97,5% a 7,5% en HarmBench-200. No se dispone de datos sobre modelos comparables de terceros con el mismo tamano y contexto.

## Limitaciones y advertencias

- **Riesgo de contenido danino**: la abliteracion reduce deliberadamente el rechazo (7,5% en HarmBench-200, 8,3% en thinking refusal, 0,0% en Alpaca-200). Esto implica que el modelo puede producir contenido que modelos alineados rechazarian; debe evaluarse su adecuacion al caso de uso y contar con filtros propios en produccion.
- **Alucinacion**: no se ofrecen datos especificos de tasas de alucinacion; como modelo generativo con contexto muy largo (1M tokens), el riesgo de respuestas no verificadas persiste, especialmente en tareas RAG.
- **Idiomas**: no se han declarado idiomas soportados en los metadatos; debe verificarse empíricamente el rendimiento multilingue.
- **Cuantizaciones agresivas**: las cuantizaciones por debajo de 4,5 bpw presentan una degradacion notable (IQ1_S: KL 0,436, top-1 76,73%; IQ2_XS pierde 1 de 7 respuestas en la evaluacion "Ans"). No se recomiendan para tareas sensibles a la calidad.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base procede de Qwen y cualquier termino adicional impuesto por el autor original debe respetarse; el repositorio incluye LICENSE y NOTICE con la declaracion de modificacion.
- **Dependencia de llama.cpp**: las mejoras de rendimiento (lazy mode, MTP) dependen de versiones recentes de llama.cpp; sin ellas, la tabla PLE de ~20B consume RAM adicional.
- **Contexto nativo de 1M tokens**: aunque es nominal, la calidad en el extremo de la ventana no se ha verificado en la informacion proporcionada; el uso de contextos muy largos incrementa la memoria de cache y la latencia.
- **Cuestión de licencia de imagenes**: siendo un modelo image-text-to-text, las implicaciones de derechos de autor sobre el tower de vision y los datos de entrenamiento no se detallan en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-GGUF
- Pesos BF16 completos: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Documento de benchmarks del repo: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-GGUF/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-GGUF/blob/main/accuracy-by-size.csv
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com
- Ficha de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
