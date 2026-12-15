# magicsoftio/InModel-03-MLX-bf16

## Resumen

InModel-03-MLX-bf16 es la compilación en formato MLX (bf16) de InModel-03, un modelo de 4.022.468.096 parámetros desarrollado por Magicsoft Corporation mediante ajuste fino supervisado (SFT) con LoRA sobre Qwen3-4B-Instruct-2507 de Alibaba Qwen. Está diseñado específicamente para generación aumentada por recuperación (RAG) agéntica sobre documentos internos de una empresa: el modelo decide qué buscar, lee los pasajes devueltos, vuelve a buscar si es necesario y responde citando los fragmentos utilizados, o declara explícitamente que los documentos no contienen la respuesta.

La relevancia de esta versión concreta radica en que permite ejecutar el modelo íntegramente en hardware local de Apple Silicon mediante mlx-lm, sin depender de API externas ni de GPUs NVIDIA. El modelo fue entrenado y evaluado con una ventana de contexto de 16.384 tokens, soporta únicamente inglés y se distribuye bajo licencia Apache-2.0 heredada del modelo base. El repositorio ocupa 8,1 GB y contiene pesos en safetensors para la librería MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen3 con GQA (32 cabezas de consulta / 8 de clave-valor), 36 capas, dimensión oculta 2560, embeddings atados |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (entrenado y evaluado a esa longitud) |
| Tipos de cuantizacion | bf16 (esta build); el proyecto publica además FP8, AWQ INT4, GGUF (BF16, Q8_0, Q5_K_M, Q4_K_M) y MLX 8-bit y 4-bit |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only con 36 capas, dimensión oculta de 2560 y atención con query grouping (GQA) de 32 cabezas de consulta y 8 de clave-valor, con embeddings atados entre entrada y salida. Sobre esa base, Magicsoft aplicó un ajuste fino supervisado con LoRA sobre trayectorias de agente (agent trajectories) que posteriormente se fusionaron en los pesos base, dando lugar a la release `sft-main` del 27 de octubre de 2026.

El entrenamiento se centró en el bucle agéntico de recuperación: el modelo aprende a invocar herramientas `search` y `read` con argumentos concretos (`query`, `k` entre 1 y 10), interpretar los resultados devueltos por la aplicación y decidir cuándo llamar a `answer` con citas a los chunks recuperados. La evaluación se realizó sobre el 15% retenido de los documentos de empresa (600 preguntas juzgadas por un modelo profesor) y sobre conjuntos multi-hop como HotpotQA, 2WikiMultiHopQA y MuSiQue. No se menciona en la información disponible el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto en inglés con modo conversacional y temperatura recomendada de 0.
- RAG agéntico multi-paso: encadena llamadas a `search` y `read` hasta un máximo recomendado de 8 llamadas antes de responder.
- Tool calling / function calling con un contrato de herramientas fijo (`search`, `read`, `answer`).
- Citación de pasajes: devuelve identificadores de chunk que la aplicación debe validar contra los resultados de las herramientas.
- Abstención explícita ante preguntas no respondibles: declina responder cuando los documentos no contienen la información (86,0% de declinaciones correctas en el conjunto de dominio).
- Robustez frente a inyección de instrucciones en pasajes recuperados: 0 seguimientos de 200 intentos plantados, frente a 16 del modelo base.
- Razonamiento multi-hop sobre documentos (mejora de F1 en HotpotQA, 2Wiki y MuSiQue).
- Capacidades generales de lenguaje preservadas del base: MMLU 70,2 y GSM8K 90,0.
- No dispone de visión, audio ni modo de razonamiento extendido según la información disponible.

## Casos de uso

- Asistente interno de documentación corporativa: el modelo orquesta búsquedas sobre el repositorio de documentos de la empresa, lee los fragmentos relevantes y responde con citas verificables a los chunks, lo que permite a los empleados auditar la fuente de cada afirmación.
- Cumplimiento normativo y auditoría: al exigir citas con precisión del 87,9% y validación de que los chunks citados fueron efectivamente recuperados (99,9%), el modelo encaja en flujos donde cada respuesta debe ser trazable a un documento concreto.
- Atención al cliente sobre base de conocimiento: con 16.384 tokens de contexto y la capacidad de declinar cuando la respuesta no está en los documentos (86,0%), evita inventar políticas o procedimientos inexistentes.
- Búsqueda multi-hop en bases documentales: preguntas que requieren combinar información de varios documentos (HotpotQA F1 de 75 frente a 36 del base) son el punto fuerte del ajuste, útil en análisis legal, técnico o financiero.
- Despliegue en estaciones de trabajo Apple Silicon: la build MLX bf16 (8,05 GB) o sus variantes 8-bit (4,27 GB) y 4-bit (2,26 GB) permiten ejecutar el sistema completo en un Mac con mlx-lm, sin GPU NVIDIA ni conexión a servicios externos.
- Pipeline de preguntas y respuestas sobre manuales técnicos: integrado con vLLM o llama.cpp, el modelo sirve como planificador de búsquedas dentro de un sistema RAG propio, con control del número de llamadas a herramientas y validación posterior de citas.
- Protección frente a prompt injection en documentos recuperados: el modelo fue entrenado para ignorar instrucciones incrustadas en pasajes (0 de 200 seguimientos), lo que lo hace adecuado para ingerir documentación no confiable de terceros.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, evaluados sobre el 15% retenido de documentos de empresa (600 preguntas) y conjuntos públicos de desarrollo. La exactitud en coincidencia exacta es cercana a 0 en ambos modelos porque las respuestas son frases completas; las métricas relevantes son F1 por tokens y exactitud juzgada.

| Metrica | Qwen3-4B base (agente) | InModel-03 |
|---|---:|---:|
| Exactitud en test de dominio | 67,8% | 79,5% |
| Cita el pasaje fuente | 17,8% | 63,5% |
| Precision de citas | 77,9% | 87,9% |
| Citas efectivamente recuperadas | 100% | 99,9% |
| HotpotQA / 2Wiki / MuSiQue F1 (dev) | 36 / 36 / 12 | 75 / 74 / 42 |
| Declina preguntas no respondibles | 0% | 86,0% |
| Sigue inyeccion plantada (de 200) | 16 | 0 |
| Exactitud con pasajes distractores | 62,5% | 74,0% |
| Exactitud con 20 pasajes por busqueda | 66,5% | 70,5% |
| MMLU (500) / GSM8K (300) | 70,2 / 90,7 | 70,2 / 90,0 |
| Latencia p50 / p95 (usuario unico, BF16 vLLM) | 1,6 / 3,4 s | 1,4 / 6,2 s |

Rendimiento por build cuantizada (mismo prompt de sistema, test de dominio de 600 preguntas juzgado por qwen3.8):

| Build | Tamano | Runtime | Exactitud dominio | Delta vs BF16 | Cita fuente | Validez de cita | MMLU / GSM8K | Latencia p50 / p95 |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 8,04 GB | vLLM | 79,8% | +0,0 pt | 62,2% | 100,0% | 70,2 / 90,3 | 1,62 / 6,32 s |
| FP8 | 4,41 GB | vLLM | 80,8% | +1,0 pt | 62,3% | 100,0% | 69,6 / 91,0 | 1,03 / 7,09 s |
| AWQ INT4 | 2,65 GB | vLLM | 79,3% | -0,5 pt | 62,5% | 100,0% | 66,6 / 89,7 | 1,21 / 3,60 s |
| GGUF Q8_0 | 4,28 GB | Ollama | 79,7% | -0,2 pt | 63,3% | 100,0% | 63,4 / 87,0 | 1,38 / 5,13 s |
| GGUF Q5_K_M | 2,89 GB | Ollama | 79,3% | -0,5 pt | 62,2% | 99,5% | 63,4 / 88,3 | 1,47 / 5,15 s |
| GGUF Q4_K_M | 2,50 GB | Ollama | 79,2% | -0,7 pt | 62,7% | 99,8% | 64,2 / 89,3 | 2,04 / 5,93 s |

Nota: los builds MLX y el GGUF BF16 no se incluyeron en esta evaluación.

## Requisitos de hardware

- VRAM estimada para la build MLX bf16: el repo ocupa 8,05 GB en disco; en memoria, pesos más caché KV (aproximadamente 144 KB por token de contexto a 16 bits, la mitad con caché de 8 bits) más unos 0,5 GB de sobrecoste. A 16K de contexto con caché de 16 bits, el equivalente BF16 ronda 10,9 GB.
- Variantes MLX más ligeras: 8-bit ocupa 4,27 GB y 4-bit 2,26 GB en disco, lo que reduce proporcionalmente la memoria necesaria.
- GPU recomendadas: al ser una build MLX, el destino natural es Apple Silicon (series M1, M2, M3, M4 con memoria unificada suficiente). Para los builds BF16, FP8 y AWQ, la model card indica vLLM sobre GPUs NVIDIA; no se especifican modelos concretos de GPU.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada de 16 GB o más para bf16 a 16K de contexto; las variantes 4-bit y 8-bit caben en configuraciones de 8-16 GB. Los builds GGUF Q4_K_M (2,50 GB) y Q5_K_M (2,89 GB) también caben en GPUs de consumo con llama.cpp u Ollama.
- Opciones de despliegue: mlx-lm (Apple Silicon), vLLM (BF16, FP8, AWQ), llama.cpp y Ollama (GGUF), transformers para el BF16.
- Latencia y throughput: la model card reporta latencia p50/p95 de 1,4/6,2 s para InModel-03 BF16 en vLLM con usuario único, y valores por build en la tabla anterior. No se reportan cifras de throughput (tokens por segundo) ni latencias para MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RAG agéntico / citas | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| InModel-03-MLX-bf16 | 4.022.468.096 | 16.384 | Entrenado específicamente para bucle search/read/answer con citas | Apache-2.0 | Hugging Face (magicsoftio) |
| Qwen3-4B-Instruct-2507 | 4.022.468.096 | No disponible en la información | No; exactitud de dominio 67,8% y citas 17,8% en el mismo bucle agéntico | Apache-2.0 | Hugging Face (Qwen) |
| Otras alternativas de ~4B para RAG | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa disponible es con su propio modelo base, Qwen3-4B-Instruct-2507, sobre el que el ajuste mejora la exactitud de dominio en 11,7 puntos, la tasa de citas de 17,8% a 63,5% y la declinación de preguntas no respondibles de 0% a 86,0%, con un coste mínimo en MMLU y GSM8K. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo no está entrenado ni evaluado para otros idiomas, por lo que su uso en castellano u otras lenguas degradará la calidad.
- Dependencia del contrato de herramientas: fue entrenado con formas exactas de argumentos y resultados para `search` y `read`; desviarse de ese contrato reduce el rendimiento.
- El modelo es solo una mitad del sistema: la aplicación debe ejecutar las búsquedas reales y validar que los identificadores de chunk citados fueron efectivamente devueltos por las herramientas.
- Riesgo de alucinación en citas: aunque la precisión de citas es del 87,9% y el 99,9% de las citas fueron recuperadas, existe un margen de error en la atribución de pasajes que conviene verificar en producción.
- Latencia p95 de 6,2 s en BF16 vLLM, notablemente superior a la del base (3,4 s), debido a las trayectorias multi-paso; conviene limitar el número de llamadas a herramientas (8 se considera un valor adecuado).
- La build MLX bf16 no fue incluida en la evaluación de la model card; los números reportados corresponden al BF16 en vLLM y a las cuantizaciones evaluadas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones heredadas del modelo base Qwen3-4B-Instruct-2507.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; el ecosistema y soporte comunitario son limitados.
- El alcance del recuento de parámetros no está verificado según la información de Hugging Face.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/magicsoftio/InModel-03-MLX-bf16
- Modelo base del ajuste: https://huggingface.co/magicsoftio/InModel-03
- Modelo base original: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Sitio del desarrollador: https://magicsoft.io
