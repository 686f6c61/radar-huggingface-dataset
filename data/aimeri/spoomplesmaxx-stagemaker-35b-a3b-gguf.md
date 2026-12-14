# aimeri/spoomplesmaxx-stagemaker-35B-A3B-GGUF

## Resumen

spoomplesmaxx-stagemaker-35B-A3B es un modelo de lenguaje especializado en roleplay y escritura creativa, desarrollado por el usuario aimeri sobre la base de Qwen4-35B-A3B. Se distribuye aquí como una colección de cuantizaciones GGUF estáticas, generadas con llama.cpp y pensadas para su despliegue local con llama-server o llama-cli. El modelo base emplea una arquitectura de mezcla de expertos (MoE) con 256 expertos y aproximadamente 3.000 millones de parámetros activos por token, sobre un total de 35.000 millones.

La relevancia de esta ficha radica en que documenta un caso práctico de cuantización de un modelo MoE de Qwen4 con una peculiaridad arquitectónica notable: una tabla de embeddings n-grama de 20.000 millones de parámetros que ocupa una fracción muy grande de cada archivo GGUF y que puede mantenerse en disco o en CPU mediante el flag `-ot per_layer_token_embd=CPU`. El modelo está afinado para mantener el personaje y generar respuestas largas (más de 512 tokens), con plantilla ChatML embebida y sin modo de razonamiento.

La licencia es Apache 2.0, el idioma declarado es únicamente inglés y el modelo es solo texto. El repositorio ocupa 186,7 GB e incluye cuatro cuantizaciones estáticas (Q4_K_M, Q5_K_M, Q6_K y Q8_0) más una cabeza de predicción multi-token opcional para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4), 256 expertos, con tabla de embeddings n-grama de 20B parámetros y mezcladores hyper-connection |
| Parametros totales | 55.518.065.792 (metadatos del Hub); ~35B en el modelo base declarado |
| Parametros activos | ~3B por token |
| Longitud de contexto | No especificada en la model card; el ejemplo de despliegue usa `-c 16384` |
| Tipos de cuantizacion | Q4_K_M (33,4 GB), Q5_K_M (40,8 GB), Q6_K (51,0 GB), Q8_0 (59,4 GB); existen cuantizaciones imatrix i1 en repo separado (i1-Q4_K_M, i1-IQ4_XS, i1-Q3_K_M, i1-IQ3_XXS) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen4-35B-A3B, un transformer de mezcla de expertos con 256 expertos y unos 3.000 millones de parámetros activos por token. La innovación arquitectónica más destacable es la incorporación de una tabla de embeddings n-grama de 20.000 millones de parámetros, que el modelo consulta por filas y que en la práctica domina el tamaño de los archivos GGUF: 11,5 GB en IQ4_NL, 15,4 GB en Q5_1, 21,8 GB en Q8_0. Además, el modelo incluye mezcladores hyper-connection, que en esta receta de cuantización se mantienen en bf16 para preservar calidad.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El autor indica que el modelo fue ajustado para roleplay y escritura creativa manteniendo el personaje por diseño, con plantilla ChatML sin modo de pensamiento. La receta de cuantización parte de los valores por defecto de llama-quantize con dos modificaciones: los tipos de la tabla n-grama y los mezcladores hyper-connection en bf16. La calidad se midió con divergencia KL frente al GGUF bf16 sobre 29 fragmentos de 4.096 tokens del split de validación del mix de entrenamiento, sin los marcadores ChatML.

## Capacidades

- Generación de texto orientada a roleplay y escritura creativa, con respuestas largas (el autor recomienda permitir 512 o más tokens de respuesta).
- Mantenimiento de personaje por diseño, con finalización autónoma del turno mediante el token `<|im_end|>`.
- Conversación multi-turno con plantilla ChatML embebida en los archivos GGUF.
- Decodificación especulativa opcional mediante la cabeza de predicción multi-token (MTP) incluida como archivo separado.
- No soporta visión, audio ni otras modalidades: es un modelo solo texto.
- No dispone de modo de razonamiento (thinking): la plantilla es ChatML sin etiquetas think.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: únicamente inglés declarado.

## Casos de uso

- Roleplay conversacional local: el modelo está afinado para mantener el personaje y cerrar turnos de forma autónoma, por lo que encaja en frontends como SillyTavern con la configuración de sampler recomendada (temperatura 1.0, top_k 20, top_p 0.95, min_p 0).
- Escritura creativa asistida: la ventana de contexto de 16K usada en el ejemplo permite mantener tramas y fichas de personaje extensas dentro del prompt, con respuestas de hasta 751 tokens observadas en las pruebas del autor.
- Despliegue en hardware de consumo: con Q4_K_M y `-ot per_layer_token_embd=CPU`, llama-server a 16K de contexto consume 21,5 GiB de VRAM, lo que cabe en una GPU de 24 GB.
- Servicio de inferencia con llama.cpp: el autor documenta el arranque con `llama-server -m ... --jinja -c 16384 -ot per_layer_token_embd=CPU`, adecuado para prototipos y entornos de investigación.
- Aceleración de decodificación en servidores: con la cabeza MTP y `--spec-type draft-mtp --spec-draft-n-max 2` sobre una H200 con Q4_K_M, se aceptó el 47% de los tokens propuestos y la decodificación pasó de 157 a 188 tokens/s.
- Evaluación de cuantizaciones: los valores de KLD y de coincidencia de token superior (94,0% en Q4_K_M, 95,8% en Q5_K_M, 96,7% en Q6_K, 97,7% en Q8_0) permiten elegir el compromiso calidad/tamaño para experimentos controlados.
- Generación de narrativa por lotes: el modelo finaliza cada respuesta con `<|im_end|>` sin tokens especiales internos, lo que facilita el parseo automático en pipelines de generación masiva de texto creativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí publica métricas de fidelidad de cuantización frente al bf16:

| Archivo | Tamano (GB) | KLD | Coincidencia token superior |
|---|---|---|---|
| Q4_K_M | 33,4 | 0,0237 | 94,0% |
| Q5_K_M | 40,8 | 0,0115 | 95,8% |
| Q6_K | 51,0 | 0,0074 | 96,7% |
| Q8_0 | 59,4 | 0,0047 | 97,7% |

El autor señala que en 4 bits o menos conviene usar las cuantizaciones imatrix del repositorio i1: i1-Q4_K_M ocupa los mismos 33,4 GB con KLD de 0,0214 frente a 0,0237, e i1-IQ4_XS queda en 31,0 GB con KLD de 0,0255. También se documenta un throughput de decodificación de 157 tokens/s con Q4_K_M en una H200, que sube a 188 tokens/s con decodificación especulativa MTP.

## Requisitos de hardware

- VRAM estimada con `-ot per_layer_token_embd=CPU` a 16K de contexto: 21,5 GiB para Q4_K_M, 24,7 GiB para Q5_K_M, 28,2 GiB para Q6_K y 35,9 GiB para Q8_0.
- GPU de consumo: Q4_K_M cabe en una tarjeta de 24 GB (por ejemplo, RTX 4090) manteniendo la tabla n-grama en CPU o en disco.
- GPU de centro de datos: el autor reporta pruebas en H200; A100 y H100 son opciones razonables para las cuantizaciones mayores, aunque no se detallan mediciones concretas.
- Despliegue: llama.cpp (llama-server y llama-cli) con soporte de Qwen4 (build `0f8f3d7` o posterior, PR ggml-org/llama.cpp#33626, diciembre de 2026). vLLM, TGI, Ollama y otros motores: no disponible en la información proporcionada.
- Throughput: 157 tokens/s con Q4_K_M en H200; 188 tokens/s con decodificación especulativa MTP (47% de aceptación de tokens propuestos).
- Almacenamiento: el repositorio completo ocupa 186,7 GB; cada archivo individual va de 33,4 GB a 59,4 GB, más 2,0 GB para la cabeza MTP.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento de tareas ni comparaciones con otros modelos de roleplay o de la familia Qwen4, por lo que no es posible establecer una comparativa rigurosa con alternativas.

## Limitaciones y advertencias

- Contenido para adultos: el autor indica explícitamente que el modelo es para adultos y que mantiene el personaje por diseño, por lo que el usuario debe aportar su propia moderación.
- Idioma: solo inglés declarado; el rendimiento en castellano u otros idiomas no está documentado.
- Alucinación: no se han publicado evaluaciones de fidelidad factual; en un modelo orientado a ficción, la invención de detalles es esperable y debe asumirse en producción.
- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Longitud de respuesta: las respuestas superan el valor por defecto de 300 tokens de SillyTavern; conviene configurar al menos 512 tokens para evitar cortes.
- Dependencia de build: requiere una versión de llama.cpp con soporte de Qwen4; builds anteriores no cargarán el modelo.
- Tabla n-grama: sin `-ot per_layer_token_embd=CPU`, la tabla de 20B parámetros consume VRAM adicional y puede impedir el despliegue en GPUs de consumo.
- Cabeza MTP: fue entrenada con el modelo base, no con Stagemaker; su uso es opcional y su tasa de aceptación (47%) puede variar según la carga.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el contenido generado ni sobre el cumplimiento normativo en despliegues públicos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/aimeri/spoomplesmaxx-stagemaker-35B-A3B-GGUF
- Modelo base: https://huggingface.co/aimeri/spoomplesmaxx-stagemaker-35B-A3B
- Cuantizaciones imatrix: https://huggingface.co/aimeri/spoomplesmaxx-stagemaker-35B-A3B-i1-GGUF
- Licencia del modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
