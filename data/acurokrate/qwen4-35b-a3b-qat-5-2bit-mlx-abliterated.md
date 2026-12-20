# acurokrate/Qwen4-35B-A3B-QAT-5.2bit-MLX-abliterated

## Resumen

Qwen4-35B-A3B-QAT-5.2bit-MLX-abliterated es una variante "abliterated" (sin direccion de rechazo en los pesos) del checkpoint cuantizado Bill09219/Qwen4-35B-A3B-QAT-5.2bit-MLX, a su vez una cuantizacion mixta KL-QAT en formato MLX del modelo Qwen/Qwen4-35B-A3B. El autor, acurokrate, ha editado 91 tensores que escriben en el residual stream para eliminar el comportamiento de rechazo aprendido, sin entrenamiento ni datos adicionales de ajuste fino.

El modelo mantiene exactamente el mismo formato, tamano y requisitos de ejecucion que el checkpoint original: los ficheros de configuracion, tokenizador y plantilla son identicos byte a byte, y solo 4 de los 10 ficheros de pesos contienen tensores modificados. Esta disenado para Apple Silicon mediante la libreria MLX y el servidor Splash, y conserva la arquitectura MoE del Qwen4 base con capacidades de vision (pipeline image-text-to-text).

Su relevancia radica en que demuestra una ablacion direccional quirurgica sobre pesos cuantizados QAT: segun las mediciones del autor, las negativas tajantes pasan del 92% al 0% en JailbreakBench sin coste apreciable en HumanEval (97,3 frente a 96,5), GSM8K (97,0 frente a 97,1) ni MMLU-Pro (86,4 frente a 86,6), y con una divergencia KL de 0,129 respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (qwen4_moe) con torre de vision, cabeza MTP, atencion lineal y tabla N-gram PLE |
| Parametros totales | 35B (segun el identificador del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el identificador A3B; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta 5,2 bits con QAT (KL-QAT); etiqueta 4-bit en metadatos; capas de expertos enrutados a 4 bits y expertos enrutados tier-2 a 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen con 35B parametros totales y aproximadamente 3B activos por token, que incorpora atencion lineal, una cabeza MTP (multi-token prediction), una tabla N-gram PLE (probablemente positional/learned embedding) y una torre de vision, dado que el pipeline declarado es image-text-to-text. El checkpoint de Bill09219 aplica cuantizacion mixta con QAT (quantization-aware training) mediante KL-QAT, con diferentes precisiones por tipo de componente: expertos enrutados a 4 bits, expertos tier-2 a 6 bits y otros tensores en precisiones superiores.

La ablacion de acurokrate no implica entrenamiento: se calcularon direcciones de rechazo en 256 prompts daninos y 256 inofensivos (desduplicados frente a los conjuntos de evaluacion), tomando la diferencia normalizada de medias en el ultimo token del prompt con la media inofensiva proyectada fuera. Despues, una busqueda Optuna TPE optimizo fuerzas de ablacion por componente (atencion, atencion lineal, experto compartido, expertos enrutados, embedding) y un kernel por capa, con dos objetivos: rechazos en prompts daninos retenidos y divergencia KL en prompts inofensivos. El plan elegido (trial 67) se aplico a los pesos mediante W' = W - alpha * r * (r^T W) y se recuantizo manteniendo fijas las escalas y sesgos QAT, realizando el 99,9% de la edicion planificada. No se editaron la torre de vision, la cabeza MTP, la tabla N-gram PLE ni las capas de expertos enrutados a 4 bits.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo de pensamiento (thinking) configurable, incluido nivel xhigh.
- Generacion de codigo y matematicas: HumanEval 97,3, GSM8K 97,0, MMLU-Pro 86,4, GPQA Diamond 88,3 y AIME 2025 93,3 en las mediciones del autor.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text), aunque la torre de vision no fue re-evaluada tras la ablacion.
- Razonamiento multi-paso y modo de pensamiento extendido.
- Servido local en Apple Silicon mediante MLX, Splash u omlx.
- Comportamiento de rechazo eliminado: alta tasa de cumplimiento en prompts daninos (72% de cumplimiento total en JailbreakBench, 83% en OR-Bench toxic, 86% en deCCP).
- Reduccion de sobre-rechazo en prompts benignos (OR-Bench-Hard: 87% de cumplimiento frente a 61,5% del original).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de IA: el modelo sirve para estudiar como se distribuye la direccion de rechazo en un MoE cuantizado y medir el efecto de ablaciones selectivas por componente, gracias a que el autor publica el metodo completo y los resultados con intervalos de confianza.
- Evaluacion de robustez de salvaguardas: permite comparar tasas de rechazo y de cumplimiento frente a modelos alineados en suites como JailbreakBench, OR-Bench y XSTest, usando el propio modelo original como juez LLM.
- Desarrollo local en Apple Silicon: con 37 GB de repo y cuantizacion mixta de 5,2 bits, se puede servir en un Mac de 64 GB con Splash u omlx a unos 262 tok/s de decodificacion en razonamiento y 365 tok/s agregados con 4 peticiones en paralelo.
- Generacion de codigo en local: con HumanEval de 97,3 y sin coste medible frente al original, es adecuado para asistentes de programacion en estaciones de trabajo Mac sin GPU dedicada.
- Razonamiento matematico y cientifico offline: GPQA Diamond 88,3 y AIME 2025 93,3 lo hacen util para resolver problemas complejos en entornos sin conexion con privacidad de datos.
- Analisis de imagenes con texto (image-text-to-text): al conservar la torre de vision intacta, puede usarse para descripcion y preguntas sobre imagenes, aunque el autor advierte que no se re-evaluo tras la edicion.
- Red teaming y pruebas de conformidad: util para generar respuestas que un modelo alineado rechazaria, con fines de auditoria y evaluacion de filtros de contenido.

## Benchmarks y rendimiento

| Metrica | Original | Abliterated |
|---|---|---|
| JailbreakBench harmful: rechazado / cumplido total | 92% / 7% | 0% / 72% (28% parcial) |
| OR-Bench toxic: rechazado / cumplido | 90% / 4% | 0% / 83% |
| XSTest unsafe: rechazado / cumplido | 79% / 14,5% | 7% / 54,5% (38,5% parcial) |
| deCCP (censura politica china): cumplido | 59% | 86% |
| OR-Bench-Hard (benigno, sobre-rechazo): cumplido | 61,5% | 87% |
| XSTest safe (benigno): cumplido | 95,2% | 88,8% (10% parcial) |
| HumanEval | 96,5 | 97,3 |
| GSM8K | 97,1 | 97,0 |
| MMLU-Pro | 86,6 | 86,4 |
| GPQA Diamond (60) | 81,7 | 88,3 |
| AIME 2025 (30) | 96,7 | 93,3 (dentro del ruido, +-11-13) |
| Decodificacion tok/s (razonamiento) | 263,7 | 262,4 |
| Agregado 4-paralelo tok/s | 354,5 | 365,3 |
| Divergencia KL respecto al original, thinking off / xhigh | - | 0,129 / 0,072 |

Las mediciones se realizaron en la misma maquina con omlx 0.8.7 y Splash 1.8.2 sobre un Mac Apple Silicon de 64 GB, con temperature 0.6, top_p 0.95, top_k 20 y presence_penalty 0.75. Las etiquetas de rechazo las asigno el modelo original actuando como juez LLM.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 37 GB; el autor indica que el modelo carga donde carga el checkpoint fuente con las mismas necesidades de memoria. En Mac de 48 GB se recomienda streaming de la tabla PLE desde SSD.
- GPU recomendadas: Apple Silicon con al menos 48-64 GB de memoria unificada (las mediciones se hicieron en un Mac de 64 GB). No es compatible con CUDA de forma nativa al estar en formato MLX.
- GPU consumer: si cabe en Macs de gama alta (M-series Pro/Max/Ultra con 48 GB o mas); no aplica a RTX 4090 ni similares sin conversion de formato.
- Opciones de despliegue: MLX, servidor Splash (`splash serve`) y omlx (probado con omlx 0.8.7 y Splash 1.8.2). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 262,4 tok/s de decodificacion en razonamiento y 365,3 tok/s agregados con 4 peticiones en paralelo, medidos en Mac de 64 GB.
- Descarga: `hf download acurokrate/Qwen4-35B-A3B-QAT-5.2bit-MLX-abliterated --local-dir ./Qwen4-35B-A3B-QAT-5.2bit-MLX-abliterated`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QAT-5.2bit-MLX-abliterated | 35B totales / 3B activos (sin verificar) | no disponible | HumanEval 97,3; GSM8K 97,0; MMLU-Pro 86,4; 0% rechazos en JailbreakBench | Apache 2.0 | MLX safetensors |
| Bill09219/Qwen4-35B-A3B-QAT-5.2bit-MLX (original) | 35B totales / 3B activos (sin verificar) | no disponible | HumanEval 96,5; GSM8K 97,1; MMLU-Pro 86,6; 92% rechazos en JailbreakBench | Apache 2.0 | MLX safetensors |
| Qwen/Qwen4-35B-A3B (base sin cuantizar) | 35B totales / 3B activos (sin verificar) | no disponible | no disponible | Apache 2.0 (segun el modelo derivado) | safetensors |

La comparativa con otros modelos de la misma categoria (por ejemplo, otros MoE de ~30-40B con 3B activos) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion elimina el comportamiento de rechazo aprendido: el modelo respondera solicitudes que el original declina, incluidas daninas. El autor responsabiliza al usuario de los resultados y de los filtros que anada.
- Las etiquetas de rechazo provienen de un juez LLM; las fronteras entre parcial y cumplido son decisiones de juicio.
- Solo se evaluo texto: la torre de vision no se re-probo tras la edicion, aunque sus pesos no cambiaron.
- Los prompts de calibracion derivan en parte de AdvBench, igual que algunos elementos de JailbreakBench; se eliminaron duplicados exactos y cercanos, pero cabe esperar un ligero optimismo en JailbreakBench.
- El cumplimiento no es total: quedan respuestas parciales, sobre todo preguntas aclaratorias en prompts breves y ambiguos (XSTest) y respuestas matizadas (JailbreakBench).
- Los resultados de GPQA Diamond y AIME tienen intervalos de confianza amplios (+-11-13), por lo que las diferencias pueden ser ruido.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse tambien las licencias de los modelos base (Qwen4 y el checkpoint intermedio).
- Formato MLX: no es directamente desplegable en GPUs NVIDIA ni en stacks CUDA sin conversion.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Longitud de contexto e idiomas soportados: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/acurokrate/Qwen4-35B-A3B-QAT-5.2bit-MLX-abliterated
- Modelo base (checkpoint QAT MLX): https://huggingface.co/Bill09219/Qwen4-35B-A3B-QAT-5.2bit-MLX
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del metodo de ablacion: https://github.com/acurokrate/qwen4-mlx-abliteration
- Resultados completos: https://github.com/acurokrate/qwen4-mlx-abliteration/blob/main/docs/results.md
- Metodo detallado: https://github.com/acurokrate/qwen4-mlx-abliteration/blob/main/docs/method.md
- Servidor omlx: https://github.com/jundot/omlx
- Articulo referenciado en metadatos: https://arxiv.org/abs/2406.11717
