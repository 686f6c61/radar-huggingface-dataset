# magicsoftio/InModel-03-GGUF

## Resumen

InModel-03 es un modelo de lenguaje de 4.022 millones de parámetros (4B) desarrollado por Magicsoft Corporation mediante fine-tuning supervisado (SFT) con LoRA sobre Qwen3-4B-Instruct-2507 de Alibaba Qwen. Está especializado en generación aumentada por recuperación (RAG) agéntica sobre documentos internos de empresa: el modelo decide qué buscar, lee los resultados, vuelve a buscar si es necesario y responde citando los pasajes utilizados, o declara que los documentos no contienen la respuesta.

La versión publicada en este repositorio, InModel-03-GGUF, contiene los builds GGUF del modelo base para su ejecución con llama.cpp y Ollama. El modelo se entrenó y evaluó con una ventana de contexto de 16.384 tokens, en inglés, y su licencia Apache-2.0 se hereda del modelo base. Su relevancia radica en que todo el pipeline (entrenamiento y ejecución) es local: no se usó ninguna API externa de modelos durante la construcción y no requiere ninguna para funcionar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), 36 capas, hidden size 2560, GQA 32/8 cabezas, embeddings atados |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (entrenado y evaluado a esa longitud) |
| Tipos de cuantización | GGUF BF16, Q8_0, Q5_K_M, Q4_K_M (en este repo); FP8, AWQ INT4 y MLX bf16/8-bit/4-bit en otros repos del autor |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (este repositorio); safetensors en los repos BF16/FP8/AWQ; MLX en repos separados |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer de 36 capas con hidden size de 2560, atención con query grouping (GQA) de 32 cabezas de consulta y 8 de clave/valor, y embeddings atados. Sobre esa base se aplicó un fine-tuning supervisado con LoRA sobre trayectorias de agente (secuencias de llamadas a herramientas de búsqueda y lectura seguidas de respuestas con citas), y los adaptadores se fusionaron en los pesos base. La release corresponde a `sft-main`, fechada el 27 de octubre de 2026.

El entrenamiento se centró en el contrato de recuperación: el modelo aprende a emitir llamadas `search` (con `query` y `k` entre 1 y 10, por defecto 5) y `read`, a interpretar los resultados devueltos como mensajes de herramienta y a cerrar con una llamada `answer` que incluye citas a los identificadores de fragmento recuperados. No se mencionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto en inglés con razonamiento multi-paso dentro de un bucle de agente.
- Tool calling / function calling con un contrato de herramientas específico (`search`, `read`, `answer`).
- RAG agéntica: planifica búsquedas, lee pasajes, reformula consultas y decide cuándo detenerse (el autor recomienda un tope de 8 llamadas a herramientas).
- Citación de fuentes: responde con referencias a los fragmentos recuperados y verifica su validez.
- Abstención: declara que los documentos no contienen la respuesta en el 86,0% de las preguntas no respondibles del test de dominio (frente al 0% del modelo base).
- Robustez frente a inyección de prompt: 0 de 200 inyecciones plantadas siguieron instrucciones maliciosas (frente a 16 en el base).
- Capacidades generales heredadas del base: MMLU 70,2 y GSM8K 90,0 en la evaluación del autor.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Atención interna sobre documentación corporativa: el modelo actúa como capa de decisión en un asistente que busca en el repositorio documental de la empresa, lee los fragmentos relevantes y responde con citas verificables a los pasajes usados, lo que permite auditar cada respuesta.
- Búsqueda multi-salto sobre bases de conocimiento: con F1 de 75/74/42 en HotpotQA, 2Wiki y MuSiQue, es adecuado para preguntas que requieren encadenar varias recuperaciones antes de responder.
- Cumplimiento y auditoría documental: la combinación de citas con precisión del 87,9% y abstención del 86,0% en preguntas sin respuesta lo hace apto para flujos donde una respuesta inventada es peor que un "no consta".
- Despliegue en hardware local sin API externa: los builds GGUF Q4_K_M (2,50 GB) y Q5_K_M (2,89 GB) permiten ejecutar el modelo en portátiles o estaciones de trabajo con Ollama o llama.cpp, sin enviar documentos confidenciales a terceros.
- Asistente de soporte técnico con base de conocimiento propia: integrado en un servidor con vLLM (BF16, FP8 o AWQ), el modelo gestiona el bucle de consulta-respuesta sobre manuales y tickets históricos con latencias p50 de 1,0–2,0 s según el build.
- Pipeline de preguntas y respuestas sobre contratos o normativa: el contrato de herramientas obliga a que toda afirmación venga respaldada por un fragmento recuperado con identificador, lo que facilita la trazabilidad en entornos regulados.
- Evaluación de robustez frente a prompt injection en documentos: el modelo sirve como componente de referencia para sistemas que ingieren documentos no confiables, dado que no siguió ninguna de las 200 inyecciones plantadas en la evaluación del autor.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre datos fuera de entrenamiento (test de dominio de 600 preguntas del 15% reservado de documentos de empresa, juzgado por un modelo profesor):

| Métrica | Qwen3-4B base (agente) | InModel-03 |
|---|---:|---:|
| Precisión en test de dominio | 67,8% | 79,5% |
| Cita el pasaje fuente | 17,8% | 63,5% |
| Precisión de citas | 77,9% | 87,9% |
| Citas que fueron recuperadas | 100% | 99,9% |
| HotpotQA / 2Wiki / MuSiQue F1 (dev) | 36 / 36 / 12 | 75 / 74 / 42 |
| Declina preguntas no respondibles | 0% | 86,0% |
| Sigue inyección plantada (de 200) | 16 | 0 |
| Precisión con pasajes distractores | 62,5% | 74,0% |
| Precisión con 20 pasajes por búsqueda | 66,5% | 70,5% |
| MMLU (500) / GSM8K (300) | 70,2 / 90,7 | 70,2 / 90,0 |
| Latencia p50 / p95 (un usuario, BF16 vLLM) | 1,6 / 3,4 s | 1,4 / 6,2 s |

Evaluación de los builds cuantizados (mismo prompt de sistema, test de dominio de 600 preguntas juzgado por qwen3.8):

| Build | Tamaño | Runtime | Precisión dominio | Δ vs BF16 | Cita pasaje fuente | Validez de citas | MMLU / GSM8K | Latencia p50 / p95 |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 8,04 GB | vLLM | 79,8% | +0,0 pt | 62,2% | 100,0% | 70,2 / 90,3 | 1,62 / 6,32 s |
| FP8 | 4,41 GB | vLLM | 80,8% | +1,0 pt | 62,3% | 100,0% | 69,6 / 91,0 | 1,03 / 7,09 s |
| AWQ INT4 | 2,65 GB | vLLM | 79,3% | -0,5 pt | 62,5% | 100,0% | 66,6 / 89,7 | 1,21 / 3,60 s |
| GGUF Q8_0 | 4,28 GB | Ollama | 79,7% | -0,2 pt | 63,3% | 100,0% | 63,4 / 87,0 | 1,38 / 5,13 s |
| GGUF Q5_K_M | 2,89 GB | Ollama | 79,3% | -0,5 pt | 62,2% | 99,5% | 63,4 / 88,3 | 1,47 / 5,15 s |
| GGUF Q4_K_M | 2,50 GB | Ollama | 79,2% | -0,7 pt | 62,7% | 99,8% | 64,2 / 89,3 | 2,04 / 5,93 s |

## Requisitos de hardware

- Memoria en uso ≈ pesos + caché KV (~144 KB por token de contexto a 16 bits, la mitad con caché de 8 bits) + ~0,5 GB.
- A contexto recomendado de 16K con caché de 16 bits: Q4_K_M ≈ 5,4 GB, Q8_0 ≈ 7,1 GB, BF16 ≈ 10,9 GB de VRAM o memoria unificada.
- Los builds GGUF Q4_K_M (2,50 GB) y Q5_K_M (2,89 GB) caben en GPUs de consumo con 8 GB o más, y en Apple Silicon vía MLX (4-bit: 2,26 GB).
- BF16 (8,04 GB de pesos) requiere GPUs de clase A100, H100 o RTX 4090 (24 GB) para dejar margen a la caché KV a 16K.
- Opciones de despliegue: vLLM (BF16, FP8, AWQ) con `--enable-auto-tool-choice --tool-call-parser hermes`; llama.cpp con `llama-server --jinja -c 16384 --temp 0`; Ollama mediante Modelfile incluido en cada carpeta; mlx-lm en Apple Silicon.
- Latencias medidas por el autor (un usuario): p50 entre 1,03 s (FP8) y 2,04 s (Q4_K_M); p95 entre 3,60 s (AWQ) y 7,09 s (FP8). Las comparaciones de latencia solo son válidas dentro de un mismo runtime.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión dominio | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| InModel-03 | 4,02B | 16K | 79,5% | Apache-2.0 | HF (GGUF, BF16, FP8, AWQ, MLX) |
| Qwen3-4B-Instruct-2507 (base, con bucle agente) | 4,02B | no disponible | 67,8% | Apache-2.0 | HF |
| Otros modelos de RAG agéntica de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos publicados es frente a su propio modelo base Qwen3-4B-Instruct-2507 ejecutado en el mismo bucle de agente: InModel-03 mejora la precisión de dominio en 11,7 puntos, la tasa de citación del 17,8% al 63,5% y la abstención del 0% al 86,0%, con un coste de 0,7 puntos en GSM8K y sin cambios en MMLU.

## Limitaciones y advertencias

- Idioma: solo inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Contexto: 16.384 tokens; no se documenta soporte para ventanas mayores.
- El modelo es solo la mitad del sistema: requiere que la aplicación ejecute las búsquedas y devuelva los resultados con el formato exacto del contrato (`search`, `read`, `answer`); desviarse de esas formas degrada el rendimiento.
- Las métricas de dominio proceden de un test juzgado por un modelo profesor (qwen3.8) sobre documentos de empresa del propio autor; no hay evaluación independiente publicada.
- Riesgo de alucinación en citas: aunque la validez de citas es del 99,5–100% en los builds evaluados, el autor recomienda comprobar en la aplicación que los identificadores citados corresponden a fragmentos realmente devueltos por las herramientas.
- Latencia p95 elevada en BF16 (6,2–6,3 s) y FP8 (7,09 s) frente a p50 de ~1–1,6 s, lo que puede afectar a aplicaciones sensibles a la cola de latencia.
- Los builds MLX y GGUF BF16 no se incluyeron en la evaluación de cuantizaciones.
- Licencia Apache-2.0 heredada del base: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-4B-Instruct-2507.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/magicsoftio/InModel-03-GGUF
- Modelo base del fine-tuning: https://huggingface.co/magicsoftio/InModel-03
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Web del desarrollador: https://magicsoft.io
