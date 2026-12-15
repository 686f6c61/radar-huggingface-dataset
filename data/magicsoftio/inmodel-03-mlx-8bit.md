# magicsoftio/InModel-03-MLX-8bit

## Resumen

InModel-03-MLX-8bit es la conversión cuantizada a 8 bits en formato MLX de InModel-03, un modelo de 4.022 millones de parámetros (4,022,468,096) desarrollado por Magicsoft Corporation mediante fine-tuning con LoRA SFT sobre Qwen3-4B-Instruct-2507 de Alibaba. Está diseñado específicamente para generación aumentada por recuperación (RAG) agéntica sobre documentación interna de empresa: el modelo decide qué buscar, lee los resultados, vuelve a buscar si es necesario y responde citando los fragmentos utilizados, o declara explícitamente que los documentos no contienen la respuesta.

La relevancia de esta variante MLX-8bit radica en que permite ejecutar el modelo íntegramente en hardware Apple Silicon mediante `mlx-lm`, sin depender de APIs externas. El modelo base fue entrenado y evaluado con una ventana de contexto de 16.384 tokens, en inglés, y hereda la licencia Apache-2.0 de Qwen3-4B. Su propuesta diferencial no es el rendimiento generalista (MMLU 70,2 y GSM8K 90,0, prácticamente idénticos al modelo base), sino la fiabilidad en el bucle agéntico: la precisión en el dominio evaluado sube del 67,8% al 79,5%, la tasa de citación del 17,8% al 63,5% y la capacidad de rechazar preguntas sin respuesta pasa del 0% al 86,0%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), 36 capas, hidden size 2560, GQA 32/8 cabezas, embeddings atados |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (entrenado y evaluado a esa longitud) |
| Tipos de cuantizacion | 8-bit MLX (esta build); el modelo base ofrece BF16, FP8, AWQ INT4, GGUF Q8_0/Q5_K_M/Q4_K_M y MLX bf16/8-bit/4-bit |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors en formato MLX (8-bit) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 36 capas con hidden size 2560, atención con query grouping (GQA) de 32 cabezas de consulta y 8 de clave/valor, y embeddings atados. Sobre esa base, Magicsoft aplicó un fine-tuning supervisado (SFT) con LoRA sobre trayectorias agénticas, posteriormente fusionado en los pesos base. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, aunque la model card indica que el modelo fue entrenado sobre exactamente dos herramientas (`search` y `read`) con formas de resultado concretas, y que el prompt de sistema y el esquema de herramientas forman parte del contrato de entrenamiento.

La innovación principal no es arquitectónica sino de comportamiento: el modelo aprende un contrato de recuperación estricto en el que cada llamada a herramienta devuelve fragmentos identificados por chunk id, y la respuesta final debe citar esos identificadores. Además, el entrenamiento incluye ejemplos de preguntas sin respuesta en los documentos, lo que explica que la tasa de rechazo correcto pase del 0% en el modelo base al 86,0% en InModel-03. También se reporta resistencia a inyección de prompt: de 200 inyecciones plantadas, el modelo base siguió 16 y InModel-03 ninguna.

## Capacidades

- Generación de texto en inglés con razonamiento multi-paso dentro de un bucle de herramientas.
- Llamada a herramientas (tool calling) con un esquema fijo de dos herramientas: `search` (argumentos `query` y `k`, entre 1 y 10) y `read`, más una llamada final `answer`.
- RAG agéntica: el modelo formula consultas, lee pasajes, reformula búsquedas y decide cuándo detenerse.
- Citación de fuentes: devuelve chunk ids de los pasajes utilizados, con una precisión de cita del 87,9% según la evaluación del autor.
- Rechazo de preguntas sin respuesta: declara explícitamente que los documentos no contienen la información en el 86,0% de los casos evaluados.
- Razonamiento multi-hop (HotpotQA, 2Wiki, MuSiQue) con F1 de 75, 74 y 42 respectivamente en dev.
- Capacidades generales heredadas del base: MMLU 70,2 y GSM8K 90,0.
- No dispone de visión, audio ni modo de razonamiento extendido según la información disponible.

## Casos de uso

- Asistente interno de documentación corporativa: el modelo se integra en un bucle donde la aplicación ejecuta las búsquedas sobre el índice de la empresa y devuelve los fragmentos; el modelo decide qué consultar y responde con citas verificables, lo que permite auditar cada afirmación contra el documento original.
- Cumplimiento normativo y auditoría: al exigir chunk ids en cada respuesta y comprobar que esos ids provienen de las herramientas, se puede construir un registro trazable de qué pasaje sustentó cada afirmación, adecuado para entornos regulados.
- Atención al cliente de nivel 2 sobre base de conocimiento: el modelo gestiona preguntas de soporte con múltiples saltos (por ejemplo, localizar una política y luego su excepción) y rechaza con claridad cuando la documentación no cubre el caso, evitando respuestas inventadas.
- Búsqueda jurídica o técnica multi-documento: la mejora en HotpotQA/2Wiki/MuSiQue (F1 de 75/74/42 frente a 36/36/12 del base) lo hace apto para preguntas que requieren combinar información de varios pasajes.
- Despliegue local en estaciones de trabajo Apple Silicon: la build MLX-8bit (4,27 GB de pesos) permite ejecutar el modelo en un Mac con `mlx-lm`, útil para prototipado y entornos donde los datos no pueden salir de la máquina.
- Evaluación de pipelines RAG: sirve como componente de referencia para medir la calidad de un índice de recuperación, ya que su comportamiento agéntico y su tasa de rechazo son métricas observables y reproducibles.
- Filtrado de prompt injection en documentos recuperados: su resistencia reportada (0 de 200 inyecciones seguidas) lo hace adecuado como capa de defensa cuando los documentos indexados pueden contener texto malicioso.

## Benchmarks y rendimiento

Datos publicados por el autor sobre conjuntos retenidos de entrenamiento. La prueba de dominio consta de 600 preguntas del 15% retenido de documentos de empresa, evaluadas por un modelo profesor contra respuestas de referencia.

| Metrica | Base Qwen3-4B (agente) | InModel-03 |
|---|---:|---:|
| Precisión en dominio | 67,8% | 79,5% |
| Cita el pasaje fuente | 17,8% | 63,5% |
| Precisión de cita | 77,9% | 87,9% |
| Citas que fueron recuperadas | 100% | 99,9% |
| HotpotQA / 2Wiki / MuSiQue F1 (dev) | 36 / 36 / 12 | 75 / 74 / 42 |
| Rechaza preguntas sin respuesta | 0% | 86,0% |
| Sigue inyección plantada (de 200) | 16 | 0 |
| Precisión con pasajes distractores | 62,5% | 74,0% |
| Precisión con 20 pasajes por búsqueda | 66,5% | 70,5% |
| MMLU (500) / GSM8K (300) | 70,2 / 90,7 | 70,2 / 90,0 |
| Latencia p50 / p95 (un usuario, BF16 vLLM) | 1,6 / 3,4 s | 1,4 / 6,2 s |

La model card advierte que el exact match es cercano a cero en ambos modelos porque las respuestas son frases completas, por lo que las métricas relevantes son el token F1 y la precisión juzgada.

Evaluación de builds cuantizadas (mismo prompt de sistema, prueba de dominio de 600 preguntas juzgada por qwen3.8):

| Build | Tamano | Runtime | Precision dominio | Delta vs BF16 | Cita fuente | Validez de cita | MMLU / GSM8K | Latencia p50 / p95 |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 8,04 GB | vLLM | 79,8% | +0,0 pt | 62,2% | 100,0% | 70,2 / 90,3 | 1,62 / 6,32 s |
| FP8 | 4,41 GB | vLLM | 80,8% | +1,0 pt | 62,3% | 100,0% | 69,6 / 91,0 | 1,03 / 7,09 s |
| AWQ INT4 | 2,65 GB | vLLM | 79,3% | -0,5 pt | 62,5% | 100,0% | 66,6 / 89,7 | 1,21 / 3,60 s |
| GGUF Q8_0 | 4,28 GB | Ollama | 79,7% | -0,2 pt | 63,3% | 100,0% | 63,4 / 87,0 | 1,38 / 5,13 s |
| GGUF Q5_K_M | 2,89 GB | Ollama | 79,3% | -0,5 pt | 62,2% | 99,5% | 63,4 / 88,3 | 1,47 / 5,15 s |
| GGUF Q4_K_M | 2,50 GB | Ollama | 79,2% | -0,7 pt | 62,7% | 99,8% | 64,2 / 89,3 | 2,04 / 5,93 s |

Nota del autor: las builds MLX y GGUF BF16 no se incluyeron en la evaluación anterior. La latencia solo es comparable dentro de un mismo runtime.

## Requisitos de hardware

- Tamano de pesos de esta build MLX-8bit: 4,27 GB (el repositorio ocupa 4,3 GB).
- Memoria en uso estimada por el autor: pesos + caché KV (~144 KB por token de contexto a 16 bits, la mitad con caché de 8 bits) + ~0,5 GB. A 16K de contexto con caché de 16 bits: Q4_K_M ≈ 5,4 GB, Q8_0 ≈ 7,1 GB, BF16 ≈ 10,9 GB.
- Cabe en GPU de consumo: sí. La build MLX-8bit está pensada para Apple Silicon mediante `mlx-lm`. Las builds GGUF Q4_K_M y Q5_K_M (2,50 y 2,89 GB) caben en GPUs de consumo con 6-8 GB de VRAM.
- GPU recomendadas: no hay recomendaciones específicas en la información disponible. Para las builds vLLM (BF16, FP8, AWQ) se requiere hardware compatible con vLLM; para MLX, Apple Silicon.
- Opciones de despliegue: `mlx_lm.server` para MLX en Apple Silicon; `vllm serve` para BF16, FP8 y AWQ; `llama-server` y `ollama create` para GGUF.
- Latencia y throughput: latencia p50/p95 de 1,62/6,32 s para BF16 en vLLM con un usuario. No se reporta throughput (tokens/s) ni latencia de la build MLX-8bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión en dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InModel-03 (BF16) | 4.022 M | 16.384 | 79,5% | Apache-2.0 | Hugging Face (magicsoftio) |
| Qwen3-4B-Instruct-2507 (base, agente) | ~4.000 M | no disponible en esta ficha | 67,8% | Apache-2.0 | Hugging Face (Qwen) |
| InModel-03-MLX-8bit | 4.022 M | 16.384 | no evaluada en la tabla del autor | Apache-2.0 | Hugging Face (magicsoftio) |

La comparativa más directa es contra el propio modelo base Qwen3-4B-Instruct-2507 en el mismo bucle agéntico: InModel-03 mejora la precisión de dominio en 11,7 puntos, la tasa de citación en 45,7 puntos y el rechazo de preguntas sin respuesta en 86 puntos, mientras mantiene prácticamente igual el rendimiento generalista (MMLU 70,2 en ambos; GSM8K 90,0 frente a 90,7). No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Idioma: solo inglés. No hay soporte multilingüe declarado, por lo que su uso en castellano no está validado.
- Contexto limitado a 16.384 tokens, entrenado y evaluado a esa longitud; no se garantiza comportamiento fuera de ese rango.
- Dependencia del contrato de herramientas: el modelo fue entrenado con exactamente las herramientas `search` y `read` y sus formas de resultado. Cambiar nombres, argumentos o formato degradará el rendimiento.
- Alucinación: aunque la precisión de cita es del 87,9% y el 99,9% de las citas corresponden a fragmentos recuperados, existe un margen de error; la aplicación debe verificar que los chunk ids citados provienen de las herramientas.
- Rechazo imperfecto: el 86,0% de rechazo en preguntas sin respuesta implica que un 14% de esos casos no se detecta correctamente.
- Exact match prácticamente nulo: las respuestas son frases completas, lo que complica la evaluación automática y exige métricas de F1 o juicio humano.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base Qwen3-4B.
- La build MLX-8bit no aparece en la tabla de evaluación de builds cuantizadas del autor, por lo que su precisión en dominio no está verificada de forma independiente.
- Latencia p95 de 6,2 s en BF16 con un solo usuario: puede ser insuficiente para aplicaciones interactivas de baja latencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación comunitaria muy limitados.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/magicsoftio/InModel-03-MLX-8bit
- Modelo base InModel-03: https://huggingface.co/magicsoftio/InModel-03
- Modelo base original Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Web del desarrollador: https://magicsoft.io
