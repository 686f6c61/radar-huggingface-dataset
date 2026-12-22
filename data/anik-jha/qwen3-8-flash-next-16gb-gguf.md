# anik-jha/Qwen3.8-Flash-Next-16GB-GGUF

## Resumen

`anik-jha/Qwen3.8-Flash-Next-16GB-GGUF` es una compilación GGUF cuantizada a 2 bits del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario anik-jha. El objetivo es permitir la ejecución de un modelo de mezcla de expertos (MoE) de gran tamaño en GPUs de 16 GB de VRAM, mediante una combinación de poda de expertos (expert pruning con método reap), cuantización de 2 bits y un adaptador LoRA de recuperación que corrige la pérdida de precisión introducida por la poda.

El modelo base es un transformer MoE con 512 expertos por capa, de los cuales se usan 10 por token. En esta versión se han eliminado tres cuartas partes de los expertos (se conservan 128 por capa, más 2 expertos recuperados y reentrenados, 130 en total). El resultado es un archivo de modelo de 12,1 GB más un adaptador de 1,8 GB que, junto con una tabla n-gram de 26,8 GB que permanece en disco, permite inferencia con contexto de 32K en aproximadamente 14,6 GB de VRAM.

La relevancia de esta ficha radica en que documenta una técnica práctica para llevar modelos MoE grandes a hardware de consumo mediante poda agresiva y recuperación con LoRA, con métricas concretas de rendimiento en tareas de código (LiveCodeBench, HumanEval+, MBPP+).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), 512 expertos por capa, 10 activos por token (en el modelo base) |
| Parametros totales | No disponible (el modelo base es Qwen3.8-Flash-Next; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 32K (medido con 8-bit KV cache); 128K soportado con 16,5 GB de VRAM |
| Tipos de cuantizacion | 2-bit (IQ2_XXS y Q2_0, 28% cada uno; media de 2,9 bits por peso en el archivo completo; pesos de expertos a 2,31 bits de media) |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en el repo) |
| Formato de pesos | GGUF (llama.cpp) + adaptador LoRA separado + tabla n-gram en archivo aparte |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de mezcla de expertos con 512 subredes expertas por capa, de las cuales se activan 10 por token. Esta versión aplica una poda de expertos mediante un método de ranking (reap) que conserva los 128 expertos mejor puntuados por capa; estos expertos conservados son idénticos byte a byte a los del GGUF UD-IQ1_M de unsloth. Sobre esa base podada se añaden dos expertos más por capa (130 en total) que se reentrenan, y un adaptador LoRA que se carga con `--lora-scaled` para acercar las salidas de las capas podadas a 2 bits a las del modelo sin podar a 4 bits.

El proceso de recuperación incluye tres componentes que deben usarse conjuntamente: el adaptador LoRA, dos flags de muestreo (`--presence-penalty 1.5 --repeat-last-n 20480`) para reducir la repetición de tokens, y un cliente de "stop and redraw" (`redraw.py`) que detiene y regenera respuestas que empiezan a repetirse, hasta tres intentos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en tareas de programación y resolución de problemas de competición.
- Generación de código en Python (evaluado en HumanEval+ y MBPP+).
- Razonamiento multi-paso con modo de pensamiento (etiquetas think), aunque la poda agresiva puede provocar bucles de repetición que requieren el cliente de redraw.
- Soporte de conversación multi-turno (pipeline text-generation, tag conversational).
- Compatible con endpoints (tag endpoints_compatible).
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- **Generación de código en GPUs de 16 GB**: el modelo resuelve el 85,4% de HumanEval+ (164 problemas) y el 72,5% de MBPP+ (378 problemas) con el cliente de redraw, lo que lo hace adecuado para asistentes de código locales en estaciones de trabajo con RTX 4080/4090 o similares.
- **Resolución de problemas de programación competitiva**: con 93 de 130 problemas de LiveCodeBench resueltos (85% del rendimiento del build de 24 GB), es viable para prácticas de algoritmia y generación de soluciones en entornos sin acceso a la nube.
- **Prototipado de agentes de código en local**: al soportar conversación multi-turno y contexto de 32K, permite mantener el historial de una sesión de depuración con varios archivos y mensajes.
- **Evaluación de técnicas de poda y cuantización**: el repo documenta el impacto de la poda (63 problemas resueltos con poda simple a 4 bits frente a 109 con recuperación) y de la cuantización (93 a 2 bits frente a 109 a 4 bits), lo que lo convierte en un caso de estudio reproducible para investigadores.
- **Despliegue en hardware con memoria unificada**: medido en NVIDIA DGX Spark con 23 tokens por segundo para un usuario, adecuado para entornos de desarrollo con memoria compartida CPU/GPU.
- **Inferencia con contexto largo en 16 GB**: con 128K de contexto y KV cache de 8 bits ocupa 16,5 GB de VRAM, lo que permite analizar repositorios o documentos extensos en una sola pasada.

## Benchmarks y rendimiento

| Benchmark | Resultado (este repo) | Referencia |
|---|---|---|
| LiveCodeBench (130 problemas, hasta 3 intentos) | 93 resueltos (85 en primer intento) | Build 24 GB: 109 (98) |
| LiveCodeBench, poda simple 4-bit | 63 (59) | — |
| HumanEval+ (164 problemas) | 85,4% con redraw, 81,7% primer intento | Build 24 GB: 147/164 |
| MBPP+ (378 problemas) | 72,5% con redraw, 70,6% primer intento | Build 24 GB: 285/378 |
| LiveCodeBench, problemas fáciles | 61 de 63 (igual que build 24 GB) | — |

## Requisitos de hardware

- VRAM estimada: 14,6 GB con contexto de 32K y KV cache de 8 bits; 15,1 GB con KV cache de 16 bits; 16,5 GB con contexto de 128K y KV cache de 8 bits.
- Archivo de modelo (12,1 GB) + adaptador (1,8 GB) cargados en GPU; tabla n-gram de 26,8 GB permanece en disco y se lee bajo demanda.
- RAM del proceso servidor: 0,9 GB tras una respuesta (contexto 32K, KV cache 8 bits).
- GPU recomendadas: cualquier GPU con al menos 16 GB de VRAM (RTX 4080, RTX 4090, A4000, etc.); medido en NVIDIA DGX Spark.
- Cabe en GPU de consumo con 16 GB o más.
- Opciones de despliegue: llama.cpp (servidor), con flags `--lora-scaled`, `--presence-penalty 1.5` y `--repeat-last-n 20480`, más el cliente `redraw.py`.
- Rendimiento: 23 tokens por segundo para un usuario en DGX Spark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LiveCodeBench (130) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (2-bit, 16 GB) | No disponible | 32K (128K con más VRAM) | 93 (85 primer intento) | qwen-community-1.0 | GGUF en HF |
| Build 24 GB del mismo autor (4-bit) | No disponible | No disponible | 109 (98) | qwen-community-1.0 | GGUF en HF |
| Poda simple 4-bit | No disponible | No disponible | 63 (59) | qwen-community-1.0 | No disponible |
| Poda simple 2-bit | No disponible | No disponible | 31 de 120 problemas | qwen-community-1.0 | No disponible |

## Limitaciones y advertencias

- La poda agresiva de expertos provoca tendencia a la repetición durante el razonamiento; es obligatorio usar el adaptador, los dos flags de muestreo y el cliente de redraw para obtener los resultados publicados.
- La cuantización a 2 bits reduce la precisión: 16 problemas menos resueltos en LiveCodeBench frente al build de 24 GB.
- La medición de VRAM se realizó en DGX Spark (memoria unificada CPU/GPU), no en una GPU de 16 GB dedicada; los valores pueden variar en hardware real.
- La tabla n-gram de 26,8 GB debe permanecer en disco; si se carga en memoria o se elimina, el comportamiento cambia.
- Licencia qwen-community-1.0: revisar las restricciones de uso comercial antes de desplegar en producción.
- Idiomas soportados no documentados.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones de sesgo.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anik-jha/Qwen3.8-Flash-Next-16GB-GGUF
- Build de 24 GB del mismo autor: https://huggingface.co/anik-jha/Qwen3.8-Flash-Next-24GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Paper de referencia (arXiv:2611.20419): https://arxiv.org/abs/2611.20419
