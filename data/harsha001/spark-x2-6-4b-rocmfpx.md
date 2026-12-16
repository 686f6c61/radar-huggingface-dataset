# Harsha001/Spark-X2.6-4B-ROCmFPX

## Resumen

Spark-X2.6-4B-ROCmFPX es una cuantización del modelo Spark-X2.6-4B de XHToken, publicada por el usuario Harsha001 en formato GGUF y orientada específicamente a hardware AMD (ROCm/HIP y Vulkan). El modelo base es un transformer de 4.112.079.360 parámetros (aproximadamente 4,1 mil millones) con soporte para inglés y chino, pensado para generación de texto conversacional y con modo de razonamiento activado por defecto mediante etiquetas think.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino una cuantización con tipos de peso de bajo bit específicos para AMD (ROCmFPX y ROCmFP4) generados con un fork de llama.cpp. El autor publica métricas de calidad frente al BF16 original (KLD y coincidencia de top-1) que sitúan la cuantización de 4 bits por encima de la cuantización estándar Q4_K_M en fidelidad a la distribución original, a un tamaño similar.

Es importante señalar que los ficheros solo cargan en el fork ROCmFPX de llama.cpp; llama.cpp estándar, LM Studio y Ollama no reconocen estos tipos. Además, el autor anunció el 13 de diciembre de 2026 que los ficheros del repositorio se eliminarán en una o dos semanas, manteniendo el README como documentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura `spark2_5` según el fork ROCmFPX) |
| Parametros totales | 4.112.079.360 (aproximadamente 4,1 B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits), Q4_0_ROCMFP4 (4 bits), con importance matrix (imatrix) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (solo compatible con el fork ROCmFPX de llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Spark-X2.6-4B pertenece a la arquitectura identificada en el fork como `spark2_5`, un transformer de aproximadamente 4,1 mil millones de parámetros. La información disponible no detalla el número de capas, dimensiones de atención, mecanismo de atención (estándar o lineal), ni el volumen o composición de los datos de entrenamiento del modelo original. Tampoco se documenta si hubo fases de RLHF, DPO u otro ajuste por preferencias.

El proceso de cuantización sí está documentado con detalle: se convirtió el modelo a BF16 GGUF con el script `convert_hf_to_gguf.py` de llama.cpp upstream (commit `f849095`), se calculó una importance matrix sobre 200 fragmentos del conjunto de entrenamiento de WikiText-2 (no del conjunto de test), y se cuantizó con `llama-quantize --imatrix` del fork ROCmFPX (commit `fb08d7c`), una ejecución por tipo de cuantización. Las evaluaciones de perplejidad y divergencia KL se realizaron en backend CPU. El chat template es el propio del modelo, con el modo de razonamiento activado por defecto (etiquetas think) y desactivable mediante `--chat-template-kwargs '{"enable_thinking": false}'`.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Modo de razonamiento (thinking) activado por defecto mediante etiquetas think, desactivable por configuración del chat template.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- Capacidad de seguir un chat template propio con plantilla Jinja (`--jinja`).
- No se documentan capacidades de visión, audio, tool calling, function calling ni uso como agente multi-paso en la información disponible.

## Casos de uso

- Despliegue local en equipos con GPU AMD (por ejemplo, Strix Halo): el modelo está cuantizado con tipos ROCmFPX/ROCmFP4 pensados para HIP/ROCm y Vulkan, lo que permite ejecutar un modelo de 4,1 B en iGPU o GPU AMD con 2,8 GB (Q4) o 4,2 GB (Q8) de pesos.
- Asistente conversacional en inglés o chino: el chat template propio y el modo de razonamiento permiten respuestas con cadena de pensamiento en aplicaciones de chat multi-turno, siempre que el contexto disponible lo permita (longitud de contexto no documentada).
- Prototipado de pipelines de generación de texto en entornos ROCm: útil para validar el fork ROCmFPX y comparar fidelidad de cuantización frente a tipos estándar antes de adoptar el formato en producción.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas KLD y coincidencia de top-1 frente al BF16, lo que permite usar estos ficheros como referencia en estudios de degradación por cuantización en backend CPU.
- Experimentación académica con modelos pequeños bilingües (en/zh) de 4 B: adecuado para pruebas de razonamiento y generación en entornos con recursos limitados.
- Inferencia en servidor con llama-server del fork ROCmFPX: el comando documentado (`llama-server -m ... -ngl 999 -fa on --jinja`) permite exponer el modelo como endpoint HTTP compatible con clientes de chat.

## Benchmarks y rendimiento

El autor publica métricas de calidad de cuantización sobre WikiText-2 test (100 fragmentos de 512 tokens, backend CPU), comparando con el BF16 original y con cuantizaciones estándar de referencia:

| Modelo | PPL | KLD | Same top |
|---|---:|---:|---:|
| BF16 (original) | 23,0696 | 0 | 100% |
| Q8_0_ROCMFPX | 22,6619 | 0,0208 | 93,49% |
| Q4_0_ROCMFP4 | 22,4672 | 0,1267 | 84,72% |
| Q8_0 (estándar, solo comparación) | 23,2565 | 0,0049 | 97,01% |
| Q4_K_M (estándar, solo comparación) | 28,5549 | 0,2104 | 80,13% |

Lectura de los datos según el autor: una perplejidad ligeramente inferior a la del original no implica mejor calidad; KLD y coincidencia de top-1 miden la fidelidad a la distribución original. En esas métricas, Q4_0_ROCMFP4 (KLD 0,1267, same top 84,72%) es más fiel que Q4_K_M estándar (KLD 0,2104, same top 80,13%) con un tamaño similar. Q8_0_ROCMFPX (KLD 0,0208) queda algo más lejos del original que Q8_0 estándar (KLD 0,0049). Los cinco ficheros respondieron igual a una prueba corta de chat.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,8 GB para el fichero Q4_0_ROCMFP4 y 4,2 GB para el Q8_0_ROCMFPX, más overhead de contexto KV y runtime (el contexto no está documentado).
- GPU recomendadas: el repositorio está orientado a AMD, con compilación Vulkan (`-DGGML_VULKAN=ON`) o HIP/ROCm con objetivo `gfx1151` (Strix Halo). No se mencionan GPU NVIDIA en la documentación.
- Cabe en iGPU y GPU de gama consumer con al menos ~4-6 GB de memoria disponible, en particular en plataformas AMD Strix Halo.
- Opciones de despliegue: exclusivamente el fork ROCmFPX de llama.cpp (compilando `llama-server`), con `-ngl 999 -fa on --jinja`. llama.cpp estándar, LM Studio y Ollama no soportan estos tipos de cuantización.
- Latencia y throughput: no disponibles. Las mediciones publicadas se hicieron en backend CPU para calidad, no para rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-ROCmFPX (esta ficha) | ~4,1 B | No disponible | GGUF ROCmFPX/ROCmFP4 (2,8-4,2 GB) | Apache-2.0 | Repo con eliminación anunciada de ficheros |
| XHToken/Spark-X2.6-4B (base) | ~4,1 B | No disponible | Pesos originales (BF16) | Apache-2.0 | Hugging Face |
| Cuantizaciones Q8_0 / Q4_K_M estándar del mismo base | ~4,1 B | No disponible | GGUF estándar | Apache-2.0 | Generables con llama.cpp estándar |

La comparativa se limita al propio modelo base y a cuantizaciones estándar del mismo, ya que la información disponible no incluye otros modelos de la misma categoría. En fidelidad medida, Q4_0_ROCMFP4 supera a Q4_K_M estándar en KLD y same top con tamaño similar; Q8_0_ROCMFPX es menos fiel que Q8_0 estándar pero mantiene una degradación moderada. La ventaja diferencial es la compatibilidad con hardware AMD mediante el fork ROCmFPX.

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros solo cargan en el fork ROCmFPX de llama.cpp; llama.cpp estándar, LM Studio y Ollama no reconocen los tipos ROCmFPX/ROCmFP4.
- Eliminación anunciada: el autor indicó el 13 de diciembre de 2026 que los ficheros se borrarán en una o dos semanas; solo permanecerá el README como documentación.
- Idiomas limitados a inglés y chino; no se documenta soporte para castellano.
- Longitud de contexto no documentada, lo que impide planificar aplicaciones con ventanas largas sin verificación previa.
- Riesgo de alucinación no evaluado en la información disponible; no hay benchmarks de tareas de razonamiento, código o matemáticas.
- La cuantización de 4 bits (Q4_0_ROCMFP4) presenta una coincidencia de top-1 del 84,72% frente al BF16, con KLD de 0,1267; puede degradar tareas sensibles a la distribución de tokens.
- Licencia Apache-2.0 heredada del modelo base, sin restricciones comerciales adicionales documentadas; todo el crédito del modelo corresponde a XHToken.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; no asumirlas en producción.
- El proceso de cuantización usa una importance matrix calculada sobre WikiText-2 train, lo que puede sesgar la fidelidad hacia ese dominio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Spark-X2.6-4B-ROCmFPX
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Fork ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Repositorio relacionado del autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
