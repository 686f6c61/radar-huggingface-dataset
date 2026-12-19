# magicsoftio/InModel-03-AWQ

## Resumen

InModel-03-AWQ es la build cuantizada en AWQ INT4 (W4A16, grupo de 128) de InModel-03, un modelo de 4.022.468.096 parámetros desarrollado por Magicsoft Corporation como fine-tune de Qwen3-4B-Instruct-2507. Está diseñado específicamente para RAG agéntico: el modelo decide qué buscar, cuándo parar y responde citando los fragmentos recuperados, en lugar de responder de memoria. La build AWQ ocupa 2,65 GB en disco y está pensada para servir con vLLM.

La relevancia de esta versión radica en que mantiene prácticamente intacta la precisión del modelo BF16 de referencia: 79,3 % de accuracy en el test de dominio frente al 79,8 % del BF16 (una caída de 0,5 puntos), con una latencia p95 de 3,60 s frente a 6,32 s del BF16 en vLLM. El modelo base tiene 36 capas, dimensión oculta 2560, atención GQA con 32 cabezas de consulta y 8 de clave/valor, y embeddings atados. El contexto de entrenamiento y evaluación es de 16.384 tokens y el idioma soportado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), 36 capas, hidden 2560, GQA 32/8 cabezas, embeddings atados |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (entrenado y evaluado a esa longitud) |
| Tipos de cuantizacion | AWQ INT4 W4A16 con grupo de 128 (esta build); el proyecto publica tambien BF16, FP8 W8A8, GGUF (BF16, Q8_0, Q5_K_M, Q4_K_M) y MLX (bf16, 8-bit, 4-bit) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (compressed-tensors) para esta build AWQ |

## Arquitectura y entrenamiento

InModel-03 parte de Qwen3-4B-Instruct-2507 y se ha afinado mediante LoRA SFT sobre trayectorias de agente, con los adaptadores fusionados en los pesos base. El entrenamiento se centró en el bucle de RAG agéntico: el modelo emite llamadas a herramientas `search` y `read`, recibe los resultados como mensajes `tool` y finalmente invoca `answer` con citas a los fragmentos recuperados. El contrato de recuperación está fijado por el prompt de sistema y el esquema de herramientas que acompañan a cada carpeta de la build.

La evaluación se realizó sobre datos no vistos: un test de dominio de 600 preguntas procedentes del 15 % retenido de documentos de empresa, evaluado por un modelo profesor contra respuestas de referencia, más conjuntos públicos de multi-hop (HotpotQA, 2Wiki, MuSiQue). El modelo se entrenó y evaluó a 16.384 tokens de contexto. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto en inglés con modo de razonamiento y respuestas en frases completas.
- RAG agéntico multi-paso: decide qué consultas lanzar, cuándo leer fragmentos y cuándo responder.
- Tool calling estructurado con las herramientas `search`, `read` y `answer`, compatible con el parser `hermes` de vLLM.
- Citación de fuentes: el 63,5 % de las respuestas cita el pasaje fuente, con una precisión de cita del 87,9 % y un 99,9 % de citas efectivamente recuperadas.
- Abstención ante preguntas no respondibles: declina el 86,0 % de las preguntas de dominio sin respuesta (frente al 0 % del Qwen3-4B base en el mismo bucle de agente).
- Robustez frente a inyección de prompt: 0 de 200 inyecciones plantadas seguidas (frente a 16 del base).
- Razonamiento multi-hop: F1 de 75 en HotpotQA, 74 en 2Wiki y 42 en MuSiQue (dev).
- Capacidades generales heredadas del base: MMLU 70,2 y GSM8K 90,0.
- No soporta visión ni audio según la información disponible.

## Casos de uso

- Atención sobre documentación interna: el modelo orquesta búsquedas y lecturas sobre el corpus de la empresa y responde citando los fragmentos, lo que permite verificar cada afirmación contra la fuente. El contrato de recuperación (prompt de sistema + `tools.json`) está incluido en la build.
- Asistentes de soporte con base de conocimiento: al declinar el 86 % de las preguntas no respondibles, reduce las respuestas inventadas en consultas fuera de cobertura, un fallo habitual en atención al cliente automatizada.
- Pipelines de compliance y auditoría documental: la combinación de citas verificables (99,9 % de citas recuperadas) y precisión de cita del 87,9 % permite generar informes trazables sobre normativa o contratos.
- Búsqueda multi-hop en bases de conocimiento: los F1 de 75/74/42 en HotpotQA, 2Wiki y MuSiQue lo hacen adecuado para preguntas que requieren encadenar varias consultas antes de responder.
- Despliegue local en hardware modesto: con 2,65 GB de pesos y aproximadamente 5,4 GB de memoria total a 16K de contexto con caché de 16 bits, cabe en GPUs de consumo como una RTX 4090 o incluso tarjetas de 8 GB con contexto reducido.
- Agentes de consulta sobre repositorios o wikis: el bucle de tool calling con tope de 8 llamadas (recomendado por el autor) encaja en flujos de pregunta-respuesta sobre documentación técnica versionada.
- Evaluación de robustez frente a prompt injection: el resultado de 0/200 inyecciones seguidas lo convierte en candidato para entornos donde los documentos recuperados pueden contener instrucciones maliciosas.

## Benchmarks y rendimiento

Resultados de la build AWQ INT4 comparados con el BF16 de referencia y otras cuantizaciones, sobre el test de dominio de 600 preguntas (vLLM para BF16/FP8/AWQ, Ollama para GGUF):

| Build | Tamano | Runtime | Domain accuracy | Delta vs BF16 | Cita pasaje | Validez cita | MMLU / GSM8K | Latencia p50 / p95 |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 8,04 GB | vLLM | 79,8 % | +0,0 pt | 62,2 % | 100,0 % | 70,2 / 90,3 | 1,62 / 6,32 s |
| FP8 | 4,41 GB | vLLM | 80,8 % | +1,0 pt | 62,3 % | 100,0 % | 69,6 / 91,0 | 1,03 / 7,09 s |
| AWQ INT4 | 2,65 GB | vLLM | 79,3 % | -0,5 pt | 62,5 % | 100,0 % | 66,6 / 89,7 | 1,21 / 3,60 s |
| GGUF Q8_0 | 4,28 GB | Ollama | 79,7 % | -0,2 pt | 63,3 % | 100,0 % | 63,4 / 87,0 | 1,38 / 5,13 s |
| GGUF Q5_K_M | 2,89 GB | Ollama | 79,3 % | -0,5 pt | 62,2 % | 99,5 % | 63,4 / 88,3 | 1,47 / 5,15 s |
| GGUF Q4_K_M | 2,50 GB | Ollama | 79,2 % | -0,7 pt | 62,7 % | 99,8 % | 64,2 / 89,3 | 2,04 / 5,93 s |

Comparación con el modelo base en el mismo bucle de agente (InModel-03 BF16 frente a Qwen3-4B-Instruct-2507):

| Metrica | Qwen3-4B base | InModel-03 |
|---|---:|---:|
| Domain test accuracy | 67,8 % | 79,5 % |
| Cita el pasaje fuente | 17,8 % | 63,5 % |
| Precision de cita | 77,9 % | 87,9 % |
| Citas recuperadas | 100 % | 99,9 % |
| HotpotQA / 2Wiki / MuSiQue F1 (dev) | 36 / 36 / 12 | 75 / 74 / 42 |
| Declina preguntas no respondibles | 0 % | 86,0 % |
| Sigue inyeccion plantada (de 200) | 16 | 0 |
| Accuracy con pasajes distractores | 62,5 % | 74,0 % |
| Accuracy con 20 pasajes por busqueda | 66,5 % | 70,5 % |
| MMLU (500) / GSM8K (300) | 70,2 / 90,7 | 70,2 / 90,0 |
| Latencia p50 / p95 (BF16 vLLM) | 1,6 / 3,4 s | 1,4 / 6,2 s |

## Requisitos de hardware

- Memoria en uso aproximada: pesos + caché KV (~144 KB por token de contexto a 16 bits, la mitad con caché de 8 bits) + ~0,5 GB. A 16K de contexto con caché de 16 bits, la build AWQ de 2,65 GB queda en torno a 6 GB totales; el autor reporta 5,4 GB para Q4_K_M, 7,1 GB para Q8_0 y 10,9 GB para BF16.
- GPU recomendadas: vLLM es el runtime de la build AWQ; funciona en A100, H100 y GPUs de consumo compatibles con AWQ (RTX 4090, etc.). Por el tamaño, cabe en tarjetas de 8 GB con contexto reducido o en 12-16 GB a contexto completo.
- Despliegue: vLLM (`vllm serve ./InModel-03-AWQ --max-model-len 16384 --enable-auto-tool-choice --tool-call-parser hermes`), llama.cpp, Ollama y mlx-lm (estos tres para las builds GGUF y MLX, no para la AWQ).
- Latencia reportada para esta build AWQ en vLLM: p50 1,21 s y p95 3,60 s (usuario único, test de dominio). El throughput no está disponible en la información proporcionada.
- Las builds MLX y GGUF BF16 no se incluyeron en la evaluación de cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Domain accuracy (RAG) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| InModel-03-AWQ | 4,02 B | 16.384 | 79,3 % | Apache-2.0 | HF (vLLM) |
| InModel-03 BF16 | 4,02 B | 16.384 | 79,8 % | Apache-2.0 | HF (vLLM, transformers) |
| Qwen3-4B-Instruct-2507 (base, bucle agente) | 4,02 B | No disponible en la info | 67,8 % | Apache-2.0 | HF |
| InModel-03 GGUF Q4_K_M | 4,02 B | 16.384 | 79,2 % | Apache-2.0 | HF (Ollama, llama.cpp) |

La comparativa directa disponible es con el propio modelo base y con las otras cuantizaciones del mismo proyecto; no se han publicado comparaciones con modelos de terceros de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo está entrenado y evaluado únicamente en inglés; el rendimiento en castellano u otros idiomas no está medido.
- Depende del contrato de recuperación: el modelo es la mitad de un sistema; requiere que la aplicación ejecute las búsquedas y devuelva los resultados como mensajes `tool`. Sin ese bucle, su comportamiento no está garantizado.
- Contexto limitado a 16.384 tokens: no se ha entrenado ni evaluado por encima de esa longitud.
- Alucinación: aunque declina el 86 % de preguntas no respondibles y cita fuentes en el 63,5 % de los casos, un 36,5 % de respuestas no cita pasaje, y la precisión de cita es del 87,9 %, por lo que la verificación de citas en la aplicación sigue siendo necesaria (el autor recomienda comprobar que los chunk ids citados fueron devueltos por las herramientas).
- La accuracy cae con distractores (74,0 % frente a 79,5 % sin ellos) y con 20 pasajes por búsqueda (70,5 %), lo que debe tenerse en cuenta al diseñar la recuperación.
- La cuantización AWQ reduce MMLU a 66,6 (frente a 70,2 del BF16), aunque mantiene GSM8K en 89,7.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base Qwen3-4B-Instruct-2507 y conviene revisar sus términos.
- El recuento de parámetros no está verificado por Hugging Face; las cifras de VRAM son estimaciones del autor.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/magicsoftio/InModel-03-AWQ
- Modelo base del fine-tune: https://huggingface.co/magicsoftio/InModel-03
- Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Web del desarrollador: https://magicsoft.io
