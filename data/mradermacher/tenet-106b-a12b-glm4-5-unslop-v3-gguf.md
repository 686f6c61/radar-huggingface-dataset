# mradermacher/Tenet-106B-A12B-GLM4.5-Unslop-v3-GGUF

## Resumen

Tenet-106B-A12B-GLM4.5-Unslop-v3 es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por mr-andrey-isachenko y publicado en Hugging Face. Esta ficha concreta corresponde a la version cuantizada en formato GGUF realizada por mradermacher, un conocido cuantizador de la comunidad. El modelo parte de una base GLM-4.5 y ha sido sometido a un proceso de ajuste fino orientado a uso agentico, tool calling y generacion de codigo, con tecnicas de RL (GRPO) y decodificacion especulativa mediante MTP (multi-token prediction).

El modelo cuenta con aproximadamente 110.470 millones de parametros totales, de los cuales 12B estan activos por token (de ahi la denominacion A12B), lo que lo situa en la categoria de MoE de gran tamano pero con coste de inferencia contenido. Los idiomas declarados son ingles, chino y ruso. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta publicacion radica en dos factores: por un lado, la disponibilidad de cuantizaciones GGUF que permiten ejecutar un modelo de 106B en hardware mas modesto (desde 45 GB en Q2_K hasta 117 GB en Q8_0); por otro, el enfoque del autor en "unslop" (eliminacion de respuestas genericas o excesivamente verbosas) y en tareas de agente con tool use, lo que lo hace adecuado para pipelines de automatizacion. No se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en GLM-4.5, transformer con MTP (multi-token prediction) |
| Parametros totales | 110.468.824.832 (~110,5B) |
| Parametros activos | 12B (denominacion A12B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, FP8 (modelo base) |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (esta version); safetensors (modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura GLM-4.5, un transformer con mezcla de expertos (MoE) que activa 12B parametros de un total de 110,5B por token procesado. Incorpora MTP (multi-token prediction), una tecnica que permite decodificacion especulativa y mejora el throughput de generacion. El modelo base fue ajustado con tecnicas de RL (GRPO, Group Relative Policy Optimization) y entrenado sobre tres datasets propios del autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, orientados respectivamente a contraste de respuestas, evaluacion de calidad "unslop" y generacion de SQL en escenarios de incidentes.

El proceso de "unslop" hace referencia a la eliminacion de respuestas genericas, excesivamente verbosas o con muletillas tipicas de modelos alineados de forma superficial. El entrenamiento esta orientado a uso agentico, tool calling y coding, segun los tags del modelo. No se dispone de informacion detallada sobre el numero total de tokens de entrenamiento ni sobre la composicion exacta del dataset en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso.
- Razonamiento multi-paso y uso como agente (agentic).
- Tool calling / function calling.
- Generacion de codigo y tareas de programacion.
- Generacion de SQL en contextos de analisis de incidentes (dataset especifico de RLVR).
- Decodificacion especulativa mediante MTP, con mejora de latencia.
- Compatibilidad con vLLM y endpoints (tags del modelo).
- Formato FP8 disponible en el modelo base para despliegue eficiente.
- Modo de razonamiento: no confirmado en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles, chino y ruso, con soporte de tool calling para consultar sistemas internos (pedidos, estado de cuenta) y responder de forma concisa gracias al ajuste "unslop".
- Generacion de codigo en produccion: su soporte de tool calling y su orientacion a coding permiten integrarlo en pipelines de CI/CD para autocompletar, revisar o generar pruebas unitarias, invocando herramientas externas (linters, compiladores) mediante function calling.
- Agentes autonomos de resolucion de tareas: la combinacion de razonamiento multi-paso y tool use lo hace adecuado para orquestadores de agentes que descomponen tareas, llaman APIs y verifican resultados.
- Analisis de incidentes y generacion de SQL: el dataset Tenet-Incident-SQL-RLVR sugiere un entrenamiento especifico para traducir lenguaje natural a consultas SQL en contextos de diagnostico operativo, util para plataformas de observabilidad.
- Asistente de documentacion tecnica multilingue: con soporte de en, zh y ru, puede redactar y traducir documentacion tecnica manteniendo terminologia consistente.
- Despliegue en infraestructura propia con llama.cpp u Ollama: las cuantizaciones Q4_K_S (67 GB) y Q4_K_M (73 GB) permiten ejecutar el modelo en servidores con 2-4 GPUs de 24 GB o en configuraciones de CPU+GPU, reduciendo costes frente a APIs propietarias.
- Evaluacion comparativa de calidad de respuestas: el dataset Tenet-Unslop-Arena-Bench sugiere uso en tareas de evaluacion y ranking de respuestas generadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~45 GB, Q3_K_S ~52 GB, Q4_K_S ~67 GB, Q4_K_M ~73 GB, Q5_K_M ~83 GB, Q6_K ~99 GB, Q8_0 ~118 GB (tamanos de fichero; la VRAM necesaria es similar mas overhead de contexto).
- GPU recomendadas: para Q4_K_M, 2x A100 40 GB o 2x H100 40 GB; para Q8_0, 2x A100 80 GB o 1x H100 80 GB con margen limitado.
- Cabe en consumer GPU: parcialmente. Q2_K (45 GB) puede ejecutarse en 2x RTX 4090 (48 GB) con contexto reducido; Q4_K_M requiere 3-4x RTX 4090 o configuracion CPU+GPU.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (modelo base en FP8/safetensors), TGI (modelo base), endpoints compatibles.
- Latencia y throughput estimados: no disponibles. La decodificacion especulativa via MTP deberia mejorar el throughput respecto a un transformer denso equivalente, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-106B-A12B-GLM4.5-Unslop-v3 | ~110,5B | 12B | no disponible | Apache 2.0 | GGUF, safetensors |
| GLM-4.5 (base) | no disponible | no disponible | no disponible | no disponible | safetensors |
| DeepSeek-V3 | 671B | 37B | 128K | MIT | safetensors |
| Qwen2.5-72B | 72B | 72B (denso) | 128K | Apache 2.0 | safetensors, GGUF |

La comparativa con DeepSeek-V3 y Qwen2.5-72B es orientativa por categoria (modelos grandes open source); no se dispone de datos de rendimiento del modelo Tenet para comparar resultados. El modelo base GLM-4.5 no tiene ficha de especificaciones detallada en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre datos web, es probable que herede sesgos de esos corpus.
- Riesgo de alucinacion: presente como en cualquier LLM; el ajuste "unslop" reduce verbosidad pero no elimina la generacion de contenido falso.
- Limitaciones de contexto o idioma: solo se declaran en, zh y ru; no hay soporte declarado de castellano. La longitud de contexto no esta disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene verificar las condiciones del modelo base GLM-4.5 por si impusiera restricciones adicionales.
- Caveat para produccion: esta version es una cuantizacion GGUF estatica sin imatrix (el autor indica que las cuantizaciones ponderadas no estan disponibles); las cuantizaciones Q2_K y Q3_K_M pueden degradar notablemente la calidad. Para produccion se recomienda Q4_K_M o superior.
- El modelo tiene 0 likes y fue creado en noviembre de 2026, por lo que su validacion por la comunidad es limitada.
- No se dispone de informacion sobre contexto maximo, lo que dificulta planificar despliegues con ventanas largas.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Tenet-106B-A12B-GLM4.5-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-106B-A12B-GLM4.5-Unslop-v3
- Pagina de overview del cuantizador: https://hf.tst.eu/model#Tenet-106B-A12B-GLM4.5-Unslop-v3-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI (Zenodo): https://doi.org/10.5281/zenodo.24705758
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
