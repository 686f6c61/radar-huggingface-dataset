# Jlfn/gemma-4-26b-a4b-hvq-gguf

## Resumen

Gemma-4 26B A4B hVQ es una compilación cuantizada a 13 bits del modelo google/gemma-4-26B-A4B-it, publicada por el usuario Jlfn en Hugging Face. Se trata de una arquitectura de mezcla de expertos (MoE) con 26.000 millones de parámetros totales y 4.000 millones de parámetros activos por token, según la nomenclatura del modelo base, y una ventana de contexto nativa de 262.144 tokens. La cuantización emplea una técnica propietaria denominada hVQ (segundo momento, codebook E4M3FN) que comprime los expertos enrutados a 13 bits mientras mantiene las proyecciones densas y de atención en Q4_K y Q8_0.

El interés de esta ficha radica en que permite ejecutar un modelo de 26B con contexto de 262K en una única GPU de consumo de 12 GiB (RTX 4070 SUPER), con un rendimiento medido de 1.742 tokens/s en prefill y 45,8 tokens/s en decodificación a 131.072 tokens de contexto. También se ofrece una ruta de despliegue para DGX Spark que cubre la ventana nativa completa.

Es importante señalar que el artefacto es lossy y no ha sido validado con métricas de calidad (no se ejecutó ninguna prueba de logits, perplejidad o benchmarks). El formato GGUF es no estándar: requiere los binarios propios del runtime ds4 Gemma 4 incluidos en el repositorio, y no es compatible con llama.cpp, Ollama ni Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, modelo base Gemma 4 |
| Parametros totales | 26B (según nomenclatura del modelo base); 738.197.504 en safetensors del repo cuantizado |
| Parametros activos | 4B (A4B, según nombre del modelo base) |
| Longitud de contexto | 262.144 tokens nativos; 131.072 en la ruta GeForce de 12 GiB |
| Tipos de cuantizacion | hVQ 13-bit en expertos enrutados (codebook E4M3FN de 8.192 palabras, 12-bit stream + 1-bit plane, gain f16 por fila); Q4_K en atención y FFN densa; Q8_0 en matrices down densas; BF16 en norms, layer_scalar, router y tabla de tokens |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | Apache 2.0 (con license_link a ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | GGUF en directorio (tres partes, no un único fichero); no compatible con loaders estándar |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B-it es una arquitectura de mezcla de expertos con 26.000 millones de parámetros totales y 4.000 millones activos por token, diseñada para generación de texto. Esta release es una cuantización, no un checkpoint original ni un lanzamiento de Google: se produjo con la receta `gemma-4-26b-a4b-hvq` sobre la revisión `4d7ae4984b7db7de8f8457170b3f1a419ee76d52` del modelo base. No se dispone de información sobre el dataset de entrenamiento, el número de tokens o si hubo RLHF/DPO en la información proporcionada.

La innovación técnica principal es el método hVQ (segundo momento). Los expertos enrutados llevan una etapa hVQ de 13 bits: un codebook E4M3FN de 8.192 palabras, un stream de 12 bits más un plano de 1 bit, una ganancia f16 por fila y sin residual; la reconstrucción es `bf16(gain * C[i])`. Los índices de código y las ganancias de fila se reajustan a través del segundo momento de entrada de cada experto. La atención y las proyecciones FFN densas se mantienen en Q4_K, las matrices down densas en Q8_0, y las normas, `layer_scalar`, router y tabla de tokens en BF16. El runtime ds4 Gemma 4 incluye decodificación especulativa MTP con draft 2 y mantiene el drafter en el dispositivo.

## Capacidades

- Generación de texto en inglés y multilingüe.
- Razonamiento y conversación multi-turno con contexto de hasta 262.144 tokens.
- Modelo base orientado a instrucciones (sufijo `-it`), por lo que se espera soporte de diálogo asistido.
- Capacidad de servir como endpoint compatible con la API de OpenAI (model id `gemma-4-26b-a4b-hvq`).
- Decodificación especulativa MTP con draft 2 integrada en el runtime.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible; la model card lo describe como text-only.

## Casos de uso

- Asistencia conversacional de contexto largo: el modelo puede mantener conversaciones multi-turno con hasta 262.144 tokens de contexto en DGX Spark, lo que permite adjuntar documentación extensa o historiales completos sin truncar.
- Procesamiento de documentos largos en una sola GPU de consumo: con 131.072 tokens en una RTX 4070 SUPER de 12 GiB, es viable resumir o extraer información de contratos, informes o bases de código de gran tamaño.
- Generación de código en pipelines locales: un modelo de 26B con 4B activos y decodificación de 45,8 tokens/s permite integrarlo en herramientas de autocompletado o revisión en estaciones de trabajo con GPU de 12 GiB.
- Despliegue en el borde o en laboratorio: la ruta DGX Spark cubre la ventana nativa completa con 6,41 GiB de sesión además de los 7,29 GiB de pesos, adecuada para entornos de investigación con recursos limitados.
- Prototipado de aplicaciones con API OpenAI: el servidor expone `/v1` en los puertos 8100 (Spark) y 8099 (GeForce), lo que permite conectar clientes existentes sin cambios.
- Evaluación de cuantizaciones extremas: útil para investigadores que quieran medir el impacto de la compresión hVQ a 13 bits frente al modelo base, dado que la release documenta métricas de reconstrucción (relL2 39,91 %, coseno 0,9170).
- Servicio de chat interno con contexto masivo: el prefill de 929,37 tokens/s en DGX Spark permite ingerir prompts de cientos de miles de tokens con latencia de arranque aceptable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card indica explícitamente que no se ejecutó ninguna puerta de logits, perplejidad o benchmark para este artefacto.

Sí se documentan métricas de rendimiento y reconstrucción:

| Metrica | Valor |
|---|---|
| Tamano en disco | 7,29 GiB |
| Prefill en RTX 4070 SUPER (131.072 tokens) | 1.742 tokens/s |
| Decodificacion en RTX 4070 SUPER (131.072 tokens) | 45,8 tokens/s |
| Prefill en DGX Spark (262.144 tokens) | 929,37 tokens/s |
| Memoria de sesion en DGX Spark | 6,41 GiB (ademas de 7,29 GiB de pesos) |
| Reconstruccion en espacio de pesos (relL2 medio) | 39,91 % |
| Coseno sobre las 60 pilas de expertos enrutados | 0,9170 |
| Tiempo de arranque | 14 a 20 segundos |

## Requisitos de hardware

- VRAM estimada: 7,29 GiB de pesos; cabe en una GPU de 12 GiB (RTX 4070 SUPER verificada). En DGX Spark se suman 6,41 GiB de sesión para la ventana completa.
- GPU recomendadas: NVIDIA RTX 4070 SUPER (sm_89) para la ruta de 12 GiB; NVIDIA DGX Spark GB10 (sm_121) para la ventana nativa de 262.144 tokens.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GiB o más con compute capability sm_89; los binarios precompilados solo cubren sm_89 y sm_121a.
- Opciones de despliegue: exclusivamente el runtime ds4 Gemma 4 incluido en el repositorio (`deploy-linux-aarch64-sm121/` y `deploy-linux-x86_64-sm89/`). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 1.742 tokens/s y decodificación de 45,8 tokens/s en RTX 4070 SUPER a 131K; prefill de 929,37 tokens/s en DGX Spark a 262K. Arranque de 14 a 20 segundos.
- Variables de entorno relevantes: `CTX` (131072 o 262144), `FULL_KV` (bf16 o fp8), `VQ_FP8` (1 o 0 en la ruta GeForce).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad del modelo base ni de esta cuantización en la información proporcionada, por lo que no es posible establecer una comparativa rigurosa de rendimiento. A continuación se comparan características estructurales con alternativas de la misma categoría:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-4 26B A4B hVQ (esta ficha) | 26B | 4B | 262.144 | Apache 2.0 | GGUF no estándar (runtime ds4) |
| google/gemma-4-26B-A4B-it (base) | 26B | 4B | 262.144 | Apache 2.0 | safetensors |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa de rendimiento frente a otros modelos de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Cuantización lossy: la reconstrucción en espacio de pesos presenta un relL2 medio del 39,91 % y un coseno de 0,9170 sobre las 60 pilas de expertos enrutados, lo que implica una degradación medible respecto al modelo base.
- Sin puerta de calidad: no se ejecutaron pruebas de logits, perplejidad ni benchmarks; no hay garantía de que el comportamiento conversacional o de razonamiento se mantenga.
- Formato no estándar: los tres ficheros GGUF deben pasarse como directorio al runtime; llama.cpp, Ollama y Transformers no pueden cargarlos.
- Binarios específicos de arquitectura: los ejecutables precompilados solo funcionan en sm_89 (x86-64) y sm_121a (aarch64); para otras GPU hay que compilar desde fuente.
- Sesgos: no disponible en la información proporcionada; se heredan los del modelo base, no documentados aquí.
- Riesgo de alucinación: no cuantificado en esta release; al no haber evaluación de calidad, el riesgo es desconocido y potencialmente mayor que en el modelo base.
- Limitaciones de idioma: la model card declara inglés y multilingüe sin detallar cobertura; el rendimiento en castellano no está verificado.
- Restricciones de licencia: Apache 2.0 con enlace a la licencia de Gemma 4 de Google; conviene revisar los términos de uso comercial del modelo base antes de producción.
- No es un lanzamiento oficial de Google: es una cuantización de terceros, sin soporte del fabricante.
- El modelo se describe como text-only; no hay soporte de visión ni audio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jlfn/gemma-4-26b-a4b-hvq-gguf
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Documentación de descarga: https://huggingface.co/docs/huggingface_hub/guides/cli
