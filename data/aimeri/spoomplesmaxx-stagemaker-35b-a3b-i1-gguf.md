# aimeri/spoomplesmaxx-stagemaker-35B-A3B-i1-GGUF

## Resumen

spoomplesmaxx-stagemaker-35B-A3B-i1-GGUF es un conjunto de cuantizaciones GGUF con calibración imatrix del modelo Stagemaker, un ajuste fino de Qwen4-35B-A3B orientado a roleplay y escritura creativa. Lo publica el usuario aimeri bajo licencia Apache 2.0 y está pensado para su uso con llama.cpp y servidores compatibles (llama-server, Ollama, LM Studio). El modelo base es un Mixture of Experts de 256 expertos con aproximadamente 3.000 millones de parámetros activos por token, sobre el que se ha aplicado un ajuste específico para narrativa y personajes.

La relevancia de esta publicación está en el trabajo de cuantización: los ficheros i1 se han calibrado con unas 2.072 conversaciones del propio corpus de entrenamiento del modelo (1,93 millones de tokens a 4.096 de contexto), lo que produce cuantizaciones de 3 y 4 bits con una divergencia KL inferior a la de las cuantizaciones estáticas equivalentes. Además, la model card documenta con detalle el proceso, los tamaños, la calidad por tamaño y las necesidades de VRAM, algo poco habitual.

El modelo base incorpora una tabla de embeddings de n-gramas de 20.000 millones de parámetros (almacenada en IQ4_NL, 11,5 GB en cada fichero), lo que condiciona fuertemente los requisitos de memoria. La plantilla es ChatML sin modo de razonamiento y el modelo es solo texto e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), 256 expertos, con tabla de embeddings de n-gramas de 20B parámetros |
| Parámetros totales | 55.518.065.792 (metadatos del Hub); familia denominada 35B-A3B |
| Parámetros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible en la información proporcionada (los ejemplos de la model card usan 16.384 tokens) |
| Tipos de cuantización | IQ3_XXS, Q3_K_M, IQ4_XS, Q4_K_M (i1 imatrix); Q5_K_M y superiores en la variante estática; tabla de n-gramas en IQ4_NL; mezcladores hyper-connection en bf16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer MoE con 256 expertos y unos 3.000 millones de parámetros activos por token. Una particularidad destacable es la tabla de embeddings de n-gramas de 20.000 millones de parámetros, que en los GGUF se guarda en IQ4_NL y ocupa 11,5 GB en todos los ficheros; llama.cpp lee sus filas desde disco bajo demanda. El ajuste Stagemaker se ha entrenado sobre ese base para roleplay y escritura creativa, con plantilla ChatML sin modo de razonamiento.

La cuantización i1 se ha calibrado con unas 8 millones de caracteres, 2.072 conversaciones del split de entrenamiento renderizadas con la plantilla ChatML del modelo (1,93 millones de tokens a 4.096 de contexto). Se usa la receta por defecto de llama-quantize más la imatrix, con la tabla de n-gramas en IQ4_NL y los mezcladores hyper-connection en bf16. El fichero `imatrix.gguf` conserva los recuentos por experto para generar tamaños propios. Un detalle documentado: uno de los 10.240 slices de experto (en la capa 11) no recibió tokens de calibración, por lo que llama-quantize le asigna pesos uniformes. La KLD se mide contra el GGUF bf16 de estos pesos sobre 29 fragmentos de 4.096 tokens del split de validación del mix de entrenamiento.

## Capacidades

- Generación de texto para roleplay y escritura creativa, con permanencia en el personaje por diseño.
- Conversación multi-turno con plantilla ChatML (la plantilla va embebida en los ficheros).
- Sin modo de razonamiento: la model card indica explícitamente "ChatML with no thinking"; no se mencionan etiquetas think.
- Solo texto: no hay visión ni audio.
- Solo inglés: no se documenta soporte multilingüe.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Decodificación especulativa opcional mediante la cabeza de predicción multi-token (MTP) de Qwen4, publicada aparte como `mtp-spoomplesmaxx-stagemaker-35B-A3B.Q8_0.gguf` (2,0 GB); no fue entrenada con Stagemaker.

## Casos de uso

- Roleplay conversacional: el modelo está ajustado específicamente para mantener personajes y estilo narrativo, con plantilla ChatML embebida y muestreo recomendado (temperatura 1.0, top_k 20, top_p 0.95, min_p 0) que los ficheros ya incluyen en `general.sampling.*`.
- Escritura creativa asistida: generación de narrativa, diálogos y descripciones con respuestas de 512 tokens o más, tal como recomienda la model card.
- Prototipado local de asistentes de ficción: con i1-IQ3_XXS (25,9 GB) y la tabla de n-gramas en CPU, llama-server a 16K de contexto usa 14,5 GiB de VRAM, lo que permite desplegarlo en una GPU de 24 GB.
- Servicio de chat autoalojado: llama-server con `--jinja` y `-ot per_layer_token_embd=CPU` permite servir el modelo sin cargar la tabla de n-gramas en GPU, reduciendo el consumo de VRAM.
- Aceleración de decodificación en producción: añadiendo la cabeza MTP con `--spec-type draft-mtp --spec-draft-n-max 2`, la model card reporta en una H200 con Q4_K_M una aceptación del 47% de tokens redactados y un aumento de 157 a 188 tokens/s.
- Investigación sobre cuantización: el `imatrix.gguf` con recuentos por experto permite generar cuantizaciones propias y comparar KLD frente a las estáticas.
- Moderación y contenido para adultos: el modelo está declarado "for adults" y "stays in character by design", por lo que encaja en entornos donde el operador aporta su propia moderación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí publica métricas de calidad de cuantización:

| Fichero | Tamaño (GB) | KLD | Mismo token top | Nota |
|---|---|---|---|---|
| i1-IQ3_XXS | 25,9 | 0,0855 | 88,5% | El más pequeño |
| i1-Q3_K_M | 29,0 | 0,0471 | 91,6% | — |
| i1-IQ4_XS | 31,0 | 0,0255 | 93,8% | Mejor calidad por GB |
| i1-Q4_K_M | 33,4 | 0,0214 | 94,3% | Opción para GPU de 24 GB |
| Q4_K_M estático (referencia) | 33,4 | 0,0237 | No disponible | Mismo tamaño que el i1 |
| Q5_K_M estático (referencia) | 40,8 | 0,0115 | No disponible | Recomendado por encima de 4 bits |

La KLD se mide contra el GGUF bf16 de estos pesos sobre 29 fragmentos de 4.096 tokens del split de validación del mix de entrenamiento, sin filas en común con el texto de calibración pero de la misma distribución, lo que favorece a la imatrix por diseño.

## Requisitos de hardware

- VRAM con llama-server a 16K de contexto y la tabla de n-gramas en CPU (`-ot per_layer_token_embd=CPU`): 14,5 GiB para i1-IQ3_XXS, 17,5 GiB para i1-Q3_K_M, 19,2 GiB para i1-IQ4_XS y 21,5 GiB para i1-Q4_K_M.
- Los cuatro ficheros caben en GPU de consumo de 24 GB (por ejemplo, RTX 4090) si se mantiene la tabla de n-gramas en CPU; sin ese ajuste hay que sumar los 11,5 GB de la tabla.
- GPU profesionales: la model card cita una H200 para las pruebas de decodificación especulativa con Q4_K_M.
- Despliegue: llama.cpp (llama-server) con soporte de Qwen4 (build `0f8f3d7` o posterior; PR ggml-org/llama.cpp#33626, diciembre de 2026). No se documentan otras opciones como vLLM, TGI u Ollama en la información disponible.
- Throughput: con Q4_K_M en H200, 157 tokens/s en decodificación normal y 188 tokens/s con la cabeza MTP y `--spec-draft-n-max 2`. No se documenta latencia.
- Muestreo recomendado: temperatura 1.0, top_k 20, top_p 0.95, min_p 0; permitir respuestas de 512 tokens o más.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| spoomplesmaxx-stagemaker-35B-A3B-i1-GGUF | 55,5B totales, ~3B activos | No disponible | Apache 2.0 | GGUF | Roleplay y escritura creativa; cuantización imatrix |
| spoomplesmaxx-stagemaker-35B-A3B-GGUF (estático) | 55,5B totales, ~3B activos | No disponible | Apache 2.0 | GGUF | Misma base; Q4_K_M con KLD 0,0237 y Q5_K_M con 0,0115 |
| Qwen4-35B-A3B (base) | 55,5B totales, ~3B activos | No disponible | Apache 2.0 | Safetensors | Modelo base sin ajuste de roleplay; incluye la cabeza MTP |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Contenido para adultos: la model card indica explícitamente "For adults" y "bring your own moderation"; el operador debe aportar su propia moderación.
- Permanencia en el personaje por diseño: puede dificultar salir del rol o cambiar de tono en producción.
- Solo inglés: no hay soporte documentado de otros idiomas.
- Solo texto: sin visión ni audio.
- Sin modo de razonamiento ni etiquetas think: no está pensado para tareas de razonamiento explícito.
- No se documenta soporte de tool calling, function calling ni agentes.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos: no documentados en la información disponible.
- La tabla de n-gramas de 20B parámetros ocupa 11,5 GB en cada fichero y debe mantenerse en CPU con `-ot per_layer_token_embd=CPU` para no agotar la VRAM.
- Un slice de experto (capa 11) no recibió tokens de calibración, por lo que sus pesos se cuantizan de forma uniforme.
- La cabeza MTP no fue entrenada con Stagemaker; su uso es opcional y puede afectar a la calidad de las respuestas.
- Se requiere una build de llama.cpp con soporte de Qwen4 (diciembre de 2026 o posterior); versiones anteriores no cargarán el modelo.
- Licencia Apache 2.0: permite uso comercial, pero debe respetarse el enlace de licencia del modelo base Qwen4.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aimeri/spoomplesmaxx-stagemaker-35B-A3B-i1-GGUF
- Modelo base (ajuste Stagemaker): https://huggingface.co/aimeri/spoomplesmaxx-stagemaker-35B-A3B
- Cuantizaciones estáticas: https://huggingface.co/aimeri/spoomplesmaxx-stagemaker-35B-A3B-GGUF
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Soporte de Qwen4 en llama.cpp (PR #33626): https://github.com/ggml-org/llama.cpp/pull/33626
