# NateqApp/Nateq-7B-v1-Preview-looped

## Resumen
Nateq-7B-v1-Preview-looped es un modelo de generación de texto de 7B construido por NateqApp sobre humain-ai/ALLaM-7B-Instruct-preview, adaptado a una arquitectura recurrente en profundidad (ELR, depth-recurrent) y distribuido en formato MLX cuantizado a 4 bits. La innovación principal es que las capas 0–7 se ejecutan una vez, el bloque compartido 8–23 se ejecuta `k` veces con cachés KV independientes por bucle, y las capas 24–31 se ejecutan una vez; el número de bucles `k` se elige en tiempo de inferencia (con `max_loops=4`).

El objetivo es explorar el cómputo adaptativo por profundidad en un modelo árabe-inglés de 7B con ventana de 65.536 tokens (YaRN con factor 16), ofreciendo la posibilidad de aumentar el razonamiento efectivo sin aumentar el número de parámetros. Es relevante ahora porque demuestra una vía práctica de depth-recurrence sobre un transformer Llama existente y porque publica evaluaciones comparativas frente al modelo base y a su versión estática.

Es un checkpoint de previsualización (v1), alojado en MLX y con licencia Apache 2.0. Su adopción está condicionada por una limitación importante: la arquitectura de bucle personalizada no se ejecuta en llama.cpp ni en LM Studio estándar, sino mediante el runner incluido `ask_looped.py`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama con recurrencia en profundidad (ELR): capas 0–7 una vez, bloque compartido 8–23 repetido `k` veces, capas 24–31 una vez |
| Parametros totales | 7B (según denominación del modelo y base ALLaM-7B; recuento de parámetros no verificado en la información disponible) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 65.536 tokens (`max_position_embeddings=65536`), extensión YaRN con factor 16 |
| Tipos de cuantizacion | 4 bits en MLX (~4,5 bits por peso, ~4 GB); el checkpoint bf16 fusionado se usó como origen |
| Idiomas soportados | Árabe (ar) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX 4 bits) + `loop_control.safetensors` + `elr_meta.json` / `fuse_info.json` |

## Arquitectura y entrenamiento
La arquitectura es un transformer Llama modificado con recurrencia en profundidad explícita. Las capas 0–7 se ejecutan una sola vez; el bloque compartido de capas 8–23 se ejecuta `k` veces, con una caché KV independiente por cada bucle, acondicionamiento FiLM por bucle, puertas delta adaptativas por dimensión (β≈0,37), sesgos de capa por bucle y embeddings de índice y total de bucle. Las capas 24–31 se ejecutan una vez. Con `k=1`, por construcción, el modelo coincide en la inicialización con el modelo base con YaRN-16. Los metadatos indican `loop_start=8`, `loop_end=24` y `max_loops=4`.

La receta de entrenamiento (stage8, la versión "equilibrada" final) parte de stage7 y aplica 120 pasos con longitud máxima de 8192 tokens, mezcla de datos `sftc:0.35, sft:0.35, longctx_lc:0.2, rlvr:0.1`, distribución de profundidades `k-probs 1:0.3, 2:0.45, 3:0.25`, tasa de aprendizaje 2e-6 (2e-4 para el controlador), semilla 53 y YaRN-16 a 64K. El currículo previo descrito incluye adaptación stage1, SFT de profundidades mixtas stage2, RLVR con muestras de rechazo, destilación de profundidad, contexto largo (4K–32K con entropía cruzada segmentada), RLVR ronda 2 y un pulido de recuperación de traducción.

## Capacidades
- Generación de texto conversacional en árabe e inglés.
- Razonamiento y matemáticas básicas (el prompt de ejemplo del autor pide calcular el 15% de 240).
- Generación y edición de código en tareas acotadas, con resultados medidos en HumanEval+, MBPP+, LiveCodeBench y BigCodeBench-Hard.
- Seguimiento de instrucciones evaluado con IFEval e IFBench.
- Capacidad de contexto largo verificada por el autor en pruebas needle/list (E1–E5) con ventana de hasta 65.536 tokens.
- Cómputo adaptativo en tiempo de inferencia: el usuario elige la profundidad `k` (1, 2, 3, ...), lo que permite intercambiar latencia por calidad en razonamiento.
- Traducción y tareas multilingües árabe-inglés (el autor menciona mejoras frente al base en herramientas, IFEval y traducción a `k=2`).
- No se documentan capacidades de visión, audio, tool calling explícito, modo "thinking" ni agentes multi-paso nativos; en particular, no se mencionan etiquetas think en la model card.

## Casos de uso
- Atención al cliente en árabe e inglés: con ventana de 65.536 tokens puede gestionar conversaciones multi-turno con historial amplio y mantener el contexto de idioma y estilo.
- Cálculo y razonamiento aritmético en asistentes: el modo con `k=2` o superior puede invocarse cuando la consulta requiere más pasos de razonamiento dentro de un mismo bloque recurrente, aceptando el coste adicional de cómputo.
- Generación de código de baja complejidad: resultados moderados en HumanEval+ y MBPP+ lo hacen útil para autocompletado, explicación o generación de funciones pequeñas en entornos de desarrollo, no para tareas de ingeniería compleja.
- Procesamiento de documentos largos en árabe (contratos, informes, transcripciones): extracción, resumen y preguntas y respuestas sobre documentos de hasta decenas de miles de tokens aprovechando YaRN con factor 16.
- Evaluación e investigación en arquitecturas recurrentes: el checkpoint permite experimentar con profundidades `k` variables y comparar su efecto frente a la versión estática del mismo modelo, un caso de uso directo para investigadores de eficiencia computacional.
- Traducción árabe-inglés en pipelines de contenido: integrable en flujos batch mediante el runner MLX, con la capacidad de ajustar la profundidad recurrente según la exigencia de calidad.
- Filtrado y clasificación de texto con seguimiento de instrucciones: uso de IFEval/IFBench como métrica de referencia para una clasificación guiada por consignas estrictas.

## Benchmarks y rendimiento
Mediciones del propio autor con decodificación voraz (temperature=0), mismas consignas y límites de tokens, ejecutadas en MLX sobre M1 Ultra de 128 GB. "Base" es humain-ai/ALLaM-7B-Instruct-preview con YaRN-16 a 64K; "Static" es Nateq-7B-v1-Preview (bf16); "ELR looped (k=2)" es stage8 en bf16. El checkpoint subido a este repositorio es 4 bits y puede diferir ligeramente.

| Benchmark | Base | Static | ELR looped (k=2) |
|---|---|---|---|
| MATH-500 | 11,6% (58/500) | 15,6% (78/500) | 9,6% (48/500) |
| GSM8K | 47,1% (621/1319) | 52,2% (688/1319) | 42,3% (558/1319) |
| AIME 2025 | 0,0% (0/30) | 0,0% (0/30) | 0,0% (0/30) |
| GPQA Diamond | 14,6% (29/198) | 14,1% (28/198) | 19,2% (38/198) |
| HumanEval+ | 12,2% (20/164) | 25,0% (41/164) | 18,3% (30/164) |
| MBPP+ | 17,7% (67/378) | 37,3% (141/378) | 22,2% (84/378) |
| LiveCodeBench (test6) | 1,1% (2/175) | 3,4% (6/175) | 2,3% (4/175) |
| BigCodeBench-Hard | 0,0% (0/148) | 0,0% (0/148) | 0,7% (1/148) |
| IFEval (strict / loose) | 51,6 / 56,8 | 56,0 / 59,0 | 50,3 / 52,9 |
| IFBench (strict / loose) | 16,3 / 20,3 | 18,0 / 20,7 | 17,7 / 21,3 |
| SWE-bench Verified (subconjunto de 12 tareas) | 0/12 | 0/12 | 0/12 |
| Terminal-Bench 2 (subconjunto de 10 tareas) | 0/10 | 0/10 | 0/10 |

Conclusión declarada por el autor: la variante recurrente `k=2` supera al base en 6 tareas (GPQA, HumanEval+, MBPP+, LiveCodeBench, BigCodeBench-Hard, IFBench), empata en 3 (AIME 2025, SWE-bench, Terminal-Bench) y retrocede en 3 (MATH-500, GSM8K, IFEval). La versión estática supera a la recurrente en la mayoría de las tareas de matemáticas, GSM8K y buena parte de programación e IFEval. AIME 2025 fue 0/30 en todos los modelos. SWE-bench Verified (12 tareas) y Terminal-Bench 2 (10 tareas) son subconjuntos locales diagnósticos con un agente bash de 10 rondas sin Docker, no resultados de adjudicación oficial: se aplicaron parches en 12/12 tareas de SWE pero no pasaron las pruebas F2P, y no se resolvió ninguna tarea de TB. IFEval e IFBench son precisión a nivel de petición (strict/loose) con evaluación determinista. BigCodeBench-Hard es el conjunto difícil oficial (148 tareas) de v0.1.4 Instruct.

## Requisitos de hardware
- VRAM/RAM estimada: ~4 GB en la cuantización 4 bits MLX incluida en el repositorio (tamaño del repo 3,9 GB); en bf16, aproximadamente 14–15 GB para un modelo de 7B, cifra estimada no publicada por el autor.
- Plataforma de ejecución: MLX, lo que implica Apple Silicon; el autor reporta mediciones en un M1 Ultra de 128 GB.
- GPU recomendadas: para el checkpoint 4 bits MLX, un Mac con Apple Silicon (M1/M2/M3/M4 con 8 GB unificados o más es suficiente para caber en memoria, aunque el rendimiento real no está documentado); para la versión bf16, Apple Silicon con 16 GB o más.
- En GPU NVIDIA no está soportado de forma directa: la arquitectura de bucle personalizada no corre en llama.cpp ni en LM Studio estándar, por lo que no hay rutas triviales con vLLM, TGI o llama.cpp. Para esos entornos el autor remite al export estático `NateqApp/Nateq-7B-v1-Preview` y su repo `-GGUF`.
- Opciones de despliegue: `ask_looped.py` y `mlx_looped.py` (requieren `mlx-lm` y `mlx`), modo interactivo o con `--k` y `--max-new`. No se documentan despliegues en vLLM, Ollama, TGI ni llama.cpp para este checkpoint concreto.
- Latencia y throughput: no disponibles; el coste de inferencia crece aproximadamente con `k` veces la ejecución del bloque recurrente 8–23.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad / rendimiento |
|---|---|---|---|---|
| Nateq-7B-v1-Preview-looped | 7B (ELR, `k` configurable) | 65.536 tokens | Apache 2.0 | MLX 4 bits, runner propio; ver tabla de benchmarks |
| Nateq-7B-v1-Preview (estático) | 7B | 65.536 tokens (YaRN-16) | Apache 2.0 | Export Llama compatible con LM Studio y GGUF; mejor en matemáticas, GSM8K, parte de programación e IFEval que la variante loopeada |
| humain-ai/ALLaM-7B-Instruct-preview (base) | 7B | 65.536 con YaRN-16 según el autor | No consta en la información disponible para este modelo base | Punto de partida; por debajo de la estática y de la loopeada en la mayoría de las métricas evaluadas |
| Modelos árabes de ~7B alternativos | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

## Limitaciones y advertencias
- Compatibilidad: la arquitectura de bucle personalizada no funciona en LM Studio ni en llama.cpp estándar; requiere `ask_looped.py` y MLX. Para herramientas basadas en GGUF hay que usar el export estático.
- Estado de previsualización: es un v1 con 0 descargas y 0 likes en el momento de la información, sin validación comunitaria independiente.
- Matemáticas y seguimiento de instrucciones: la variante loopeada empeora frente al base en MATH-500 (9,6% frente a 11,6%) y GSM8K (42,3% frente a 47,1%), y también en IFEval (50,3 frente a 51,6); la versión estática obtiene mejores números en esas tareas.
- Tareas de agente e ingeniería de software: resultados 0/12 en SWE-bench Verified y 0/10 en Terminal-Bench 2, aunque sobre subconjuntos diagnósticos locales; no se recomienda para tareas autónomas de ingeniería.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de sesgos; el modelo base y el ajuste conversacional son proclives a la generación no fiable sin datos que lo acoten.
- Idiomas: solo árabe e inglés; sin soporte documentado para otras lenguas, incluido el castellano.
- Licencia: Apache 2.0 permite uso comercial, pero las condiciones del modelo base humain-ai/ALLaM-7B-Instruct-preview deberían revisarse por separado; no constan en la información disponible.
- Recuento de parámetros no verificado en la información de Hugging Face; las cifras de VRAM y latencia son estimaciones, no mediciones publicadas.
- Contexto largo: las pruebas needle/list son internas del autor (E1–E5); no hay evaluaciones independientes a 65.536 tokens.

## Enlaces
- Hugging Face: https://huggingface.co/NateqApp/Nateq-7B-v1-Preview-looped
- Modelo base: https://huggingface.co/humain-ai/ALLaM-7B-Instruct-preview
- Export estático (citado en la model card): `NateqApp/Nateq-7B-v1-Preview` y su repositorio `-GGUF` (URLs exactas no disponibles en la información proporcionada)
- Artículos, papers y repositorios adicionales: no disponibles en la información proporcionada
