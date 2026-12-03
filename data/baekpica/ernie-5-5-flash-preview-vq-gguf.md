# Baekpica/ERNIE-5.5-Flash-Preview-VQ-GGUF

## Resumen

ERNIE-5.5-Flash-Preview-VQ-GGUF es una cuantización experimental de baja precisión del checkpoint Baidu ERNIE-5.5-Flash-Preview, un modelo de mezcla de expertos (MoE) de 280B parámetros totales y 14B activos. Lo publica el usuario Baekpica, no Baidu, y su interés reside en la técnica de compresión: los expertos enrutados, que concentran la mayor parte de los pesos, se almacenan a 2,63 bits por peso mediante cuantización vectorial de 8 dimensiones con una etapa residual, muy por debajo de los cuantizados GGUF de 4 bits habituales. El resultado reduce un checkpoint FP8 de 282 GB a 107 GB de partes GGUF.

El modelo base emplea una arquitectura híbrida de 43 capas con atención HCA (ventana de 128 tokens más una entrada comprimida por cada 128 tokens) en 37 capas y MLA con DSA en las 6 restantes, además de un cabezal de decodificación especulativa DSpark. Mantiene el contexto nativo de 1.048.576 tokens del checkpoint original y está pensado para ejecutarse en una única DGX Spark de 128 GB.

La relevancia de esta ficha es doble: documenta una técnica de cuantización poco común (hVQ con matrices de importancia) y sirve como referencia práctica para desplegar modelos MoE de gran tamaño en hardware de memoria unificada. La licencia Apache-2.0 del modelo base permite uso comercial, aunque la naturaleza experimental del release exige validación propia antes de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE latente: 43 capas, 37 capas HCA y 6 capas MLA + DSA, FFN denso SiTU-GLU en capa 0, MoE multi-router en capas 1-42, mHC ×4 |
| Parámetros totales | 280B (8.185.980.767 según safetensors del repo, dato inconsistente con la model card) |
| Parámetros activos | 14B (280B-A14B según la model card) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | Expertos enrutados a 2,63 bits/peso (VQ de 13 bits + etapa residual de 8 bits); cuerpo Q8_0; routers, compresor, indexer y gates en BF16; embeddings en BF16 |
| Idiomas soportados | Inglés y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (partes separadas, incluida una parte propia para embeddings) |

## Arquitectura y entrenamiento

El backbone consta de 43 capas con dimensión oculta 4.096. La capa 0 aloja un FFN denso SiTU-GLU; las capas 1 a 42 usan un MoE latente multi-router con 512 expertos enrutados (top-10) más un experto compartido, cada uno con FFN SiTU-GLU de 2.048 a 2.048 en un latente de 2.048 dimensiones. La atención se reparte entre 37 capas HCA, que combinan una ventana de 128 tokens con una entrada comprimida por cada 128 tokens, y 6 capas MLA con DSA (índice relámpago que selecciona 2.048 tokens junto a una ventana de 128). El vocabulario es de 201.216 tokens y el cabezal de salida es MultiMax.

El checkpoint base es la primera versión post-entrenada de ERNIE 5.5 Flash, con pesos ajustados para chat, modo thinking y tool calling. Incluye un cabezal borrador DSpark compuesto por tres bloques MoE de atención de ventana con 512 expertos enrutados cada uno, una proyección de características sobre tres capas del backbone, un cabezal Markov de rango 256 y un cabezal de confianza; sustituye a la capa ECHO del checkpoint Base. La cuantización aplica hVQ: los libros de códigos se obtienen por Lloyd ponderado por calibración y los índices y ganancias por realimentación de error estilo GPTQ a través del segundo momento de entrada de cada experto, tanto en la etapa principal como en la residual. La fidelidad medida frente al original, con teacher forcing sobre el conjunto reservado, es KL 0,019 y 95,0 % de coincidencia en el siguiente token en las posiciones generadas por un turno de asistente; sobre las 115.688 posiciones totales, KL 0,263 y 88,8 %.

## Capacidades

- Generación de texto conversacional con plantilla de chat propia entrenada.
- Modo thinking (razonamiento explícito) heredado del post-entrenamiento del checkpoint base.
- Tool calling y function calling.
- Razonamiento multi-paso y flujos de agente.
- Decodificación especulativa mediante el cabezal DSpark, que acelera la generación.
- Contexto extremo de 1.048.576 tokens para documentos largos y sesiones extensas.
- Capacidades multilingües limitadas a inglés y chino.
- Procesamiento de documentos completos sin troceado en una sola ventana.

## Casos de uso

- Análisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir un árbol de código extenso y responder preguntas transversales sin recuperación externa, aprovechando además el tool calling para consultar ficheros.
- Agentes autónomos de larga duración: el soporte de function calling y razonamiento multi-paso permite mantener bucles de agente con historial extenso dentro de una sola ventana, evitando la pérdida de contexto entre turnos.
- Asistencia sobre documentación técnica masiva: manuales, normativas o contratos de cientos de miles de tokens se procesan en una pasada, con citas verificables dentro del propio contexto.
- Atención al cliente bilingüe inglés-chino: conversaciones multi-turno con historial largo y llamadas a herramientas internas para consultar pedidos o cuentas.
- Generación de código en pipelines internos: integrable mediante servidor compatible con el runtime ds4-dfm-rs, con tool calling para ejecutar tests o consultar APIs.
- Investigación sobre cuantización: el release sirve como banco de pruebas reproducible para evaluar hVQ y decodificación especulativa en hardware de memoria unificada.
- Despliegue en un único DGX Spark: escenarios de prototipado o inferencia interna donde no se dispone de un clúster multi-GPU pero se necesita un modelo de 280B con contexto de 1M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta métricas de fidelidad de la cuantización frente al checkpoint original:

| Métrica | Posiciones generadas (15.585) | Todas las posiciones (115.688) |
|---|---|---|
| KL divergencia | 0,019 | 0,263 |
| Coincidencia top-1 | 95,0 % | 88,8 % |
| Referencia: VQ sin calibración | KL 0,026 / 94,6 % | no disponible |

## Requisitos de hardware

- VRAM estimada: 107 GB de pesos GGUF más el contrato KV; el motor declara 105,64 GiB para un banco de contexto nativo con DSpark, chunks de 512 filas y un margen de 2 GiB de memoria libre.
- Caché KV: 5,07 GiB por banco de 1M tokens (5.024 GiB según el motor con chunks de 512 filas), con filas HCA comprimidas en BF16, claves del indexador DSA en FP8 (132 B/token) y latente MLA fp8_ds_mla (656 B/token) residentes.
- GPU recomendada: una DGX Spark (GB10, 128 GB de memoria unificada). No cabe en GPUs de consumo de 24 GB ni en configuraciones de 48 GB.
- Despliegue: CLI, servidor y benchmark en Rust con CUDA del proyecto ds4-dfm-rs; no se documenta soporte para vLLM, llama.cpp u Ollama.
- Los embeddings se leen por filas desde SSD (8.192 B por token), por lo que se requiere almacenamiento rápido.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-VQ-GGUF | 280B totales / 14B activos | 1.048.576 | 2,63 bits (VQ) | Apache-2.0 | Público en HF |
| baidu/ERNIE-5.5-Flash-Preview (FP8) | 280B / 14B activos | 1.048.576 | FP8 e4m3, 128×128 | Apache-2.0 | Público en HF |
| ERNIE-5.5-Flash-Base VQ | 280B / 14B activos | no disponible | VQ hVQ | Restrictiva (privado) | No público |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes; la comparación se limita a formato, tamaño y licencia.

## Limitaciones y advertencias

- Release experimental: los expertos están a 2,63 bits por peso, con pérdida medible frente al original (KL 0,263 y 88,8 % de coincidencia top-1 sobre todas las posiciones).
- Los ficheros pueden cambiar; para builds reproducibles hay que fijar una revisión concreta al descargar.
- Solo inglés y chino; no hay soporte declarado de castellano.
- El runtime es específico (ds4-dfm-rs con CUDA en Rust) y no se documenta integración con ecosistemas estándar como vLLM o llama.cpp.
- El hardware objetivo es una DGX Spark de 128 GB; el despliegue en otras plataformas no está validado.
- Riesgo de alucinación inherente al modelo base, agravado por la cuantización agresiva en los expertos.
- Sesgos del checkpoint original de Baidu no documentados en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero la falta de benchmarks y la naturaleza experimental desaconsejan producción sin evaluación propia.
- El dato de parámetros del campo safetensors (8,18B) contradice los 280B de la model card; conviene verificar el tamaño real antes de planificar hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Baekpica/ERNIE-5.5-Flash-Preview-VQ-GGUF
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Edición FP8 del modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-FP8/tree/be26a1d08b6153aed72a047e8690e1df2d02843b
- Runtime ds4-dfm-rs: https://github.com/Baekpica/ds4-dfm-rs
