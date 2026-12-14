# flyingturtleboop/ministral-3-8b-libero-t3p

## Resumen

Ministral 3 8B LIBERO policy (T3') es un ajuste fino del modelo multimodal MistralAI Ministral-3-8B-Instruct-2512-BF16, desarrollado por el usuario flyingturtleboop para la competición White Circle Halo (pista ft-mistral). El modelo está especializado en control robótico simulado: en cada turno lee dos fotogramas de cámara y el estado del brazo robótico, razona y emite una única acción en formato JSON que el simulador LIBERO ejecuta. No es un modelo de propósito general, sino una política entrenada para el bucle de texto de FlashRobo sobre el entorno de manipulación LIBERO.

El ajuste se realizó mediante dos pasadas de LoRA fusionadas en los pesos: primero con 3.542 filas de trayectorias LIBERO (fusión a 0,9) y después con 1.453 filas de respuestas correctas del propio modelo base (fusión a 0,5) para preservar capacidades generales. Los datos de entrenamiento provienen de los turnos de FlashRobo-27B sobre 16 tareas de LIBERO-90 sin solapamiento de objetivos con las tareas de evaluación, incluyendo episodios exitosos propios y tomas de control sobre episodios iniciados por un modelo estudiante anterior (T2).

La relevancia del modelo es acotada pero clara: demuestra que un LLM multimodal de 8B parámetros puede actuar como política robótica zero-shot en simulación, con una tasa de éxito del 9,8% en LIBERO held-out (frente al 0% del base y 5,4% de T2) y del 7,6% en LIBERO-Pro. Es un artefacto de investigación para la competición, no un producto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Mistral 3 |
| Parametros totales | no disponible (el autor indica que el recuento no está verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 17,9 GB |
| Modelo base | mistralai/Ministral-3-8B-Instruct-2512-BF16 |
| Pipeline | robotics (image-text-to-text) |
| Dataset de entrenamiento | flyingturtleboop/ministral-3-8b-libero-t3p-data |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Ministral-3-8B-Instruct-2512-BF16, un transformer multimodal capaz de procesar entradas de imagen y texto. El ajuste fino no modifica la arquitectura: se aplican dos pasadas de LoRA que se fusionan posteriormente en los pesos, de modo que el checkpoint final es un modelo denso estándar cargable con transformers. La primera pasada usa 3.542 filas de LIBERO con un factor de fusión de 0,9; la segunda usa 1.453 filas de respuestas correctas del modelo base con factor 0,5, con el objetivo de mitigar el olvido catastrófico de habilidades generales.

Los datos de entrenamiento son turnos generados por FlashRobo-27B sobre 16 tareas de LIBERO-90 que no comparten objetivo con las tareas de evaluación. Incluyen episodios exitosos del propio FlashRobo-27B y tomas de control (takeovers) en las que este termina episodios iniciados por el estudiante anterior T2. El bucle de inferencia es textual: el modelo recibe dos fotogramas de cámara más el estado del brazo, razona y emite una acción JSON. No se documenta el número total de tokens de entrenamiento ni la composición completa del dataset más allá de las filas indicadas. La herramienta de entrenamiento es Halo (repositorio whitecircle/halo, rama ft-mistral-submit).

## Capacidades

- Control robótico simulado: genera acciones JSON a partir de dos fotogramas de cámara y el estado del brazo en el entorno LIBERO.
- Razonamiento multimodal: procesa imagen y texto conjuntamente en cada turno del bucle de control.
- Razonamiento multi-paso: el bucle de FlashRobo encadena turnos de percepción, razonamiento y acción.
- Capacidades generales heredadas del base: GSM8K (0,920), MMLU-Pro subset (0,652), IFEval prompt-level strict (0,621) y aritmética con herramientas (0,970).
- Seguimiento de instrucciones: mantiene un nivel de IFEval ligeramente superior al base (0,621 frente a 0,597).
- No se documenta soporte explícito de tool calling, agentes genéricos, audio ni modo thinking.

## Casos de uso

- Investigación en políticas robóticas basadas en LLM: sirve como punto de partida para estudiar cómo un modelo de 8B puede emitir acciones de manipulación en simulación, con receta y datos públicos para reproducir el ajuste.
- Evaluación comparativa en LIBERO: útil como baseline T3' en experimentos que comparen estudiantes destilados de un profesor mayor (FlashRobo-27B) frente a políticas entrenadas desde cero.
- Destilación de profesores grandes: el par (datos de FlashRobo-27B, estudiante Ministral-8B) ejemplifica una receta de destilación de políticas robóticas que puede replicarse con otros profesores o entornos.
- Estudio de olvido catastrófico: la segunda pasada de LoRA sobre respuestas correctas del base permite analizar el equilibrio entre especialización robótica y retención de habilidades generales (GSM8K, MMLU-Pro).
- Benchmarking de robustez multimodal: los fotogramas de cámara y el estado del brazo permiten probar la sensibilidad del modelo a variaciones visuales y de estado en tareas de manipulación.
- Docencia y divulgación: como ejemplo reproducible de ajuste fino multimodal para robótica con licencia Apache 2.0 y datos publicados.

## Benchmarks y rendimiento

| Benchmark | Base | T2 | Este modelo (T3') |
|---|---|---|---|
| LIBERO held-out, semillas 0-5 (480 ejecuciones) | 0 | 26 (5,4%) | 47 (9,8%) |
| LIBERO-Pro, semillas 0-5 (288 ejecuciones) | 0 | 13 (4,5%) | 22 (7,6%) |
| LIBERO held-out, semillas 0-8 (720 ejecuciones) | no ejecutado en 6-8 | 44 (6,1%) | 66 (9,2%) |
| LIBERO-Pro, semillas 0-8 (432 ejecuciones) | no ejecutado en 6-8 | 19 (4,4%) | 32 (7,4%) |
| IFEval prompt-level strict | 0,597 | 0,619 | 0,621 |
| Aritmética con herramientas (300) | 0,477 | 0,996 | 0,970 |
| GSM8K (1.319) | 0,927 | 0,926 | 0,920 |
| MMLU-Pro subset (500) | 0,644 | 0,620 | 0,652 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 17,9 GB en BF16; se requiere al menos ~18 GB de VRAM para cargar los pesos en BF16, más overhead de activaciones y del procesador de visión.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16; GPUs de 16 GB solo con cuantización, que no está publicada en el repo.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16; en GPUs de 16 GB requeriría cuantización no disponible en el repositorio.
- Opciones de despliegue: transformers (librería declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al ser un modelo multimodal con bucle de control específico, el despliegue estándar no cubre el pipeline robótico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LIBERO held-out (semillas 0-5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 8B LIBERO T3' (este) | no disponible | no disponible | 47/480 (9,8%) | Apache 2.0 | Hugging Face |
| Ministral 3 8B LIBERO T2 | no disponible | no disponible | 26/480 (5,4%) | no disponible | no disponible |
| Ministral-3-8B-Instruct-2512-BF16 (base) | no disponible | no disponible | 0/480 (0%) | Apache 2.0 | Hugging Face |
| FlashRobo-27B (profesor) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no se ha probado en un robot real.
- Tasas de éxito bajas: 9,8% en LIBERO held-out y 7,6% en LIBERO-Pro; no es apto para uso productivo.
- Sesgos conocidos: no documentados; al derivar de un LLM general, puede heredar sesgos del base.
- Riesgo de alucinación: el modelo emite acciones JSON; una acción mal formada o incoherente puede hacer fallar el episodio, y no se documenta validación de esquema.
- Limitaciones de contexto e idioma: no se especifican longitud de contexto ni idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo está entrenado para un entorno simulado concreto y su uso comercial fuera de ese contexto no está validado.
- Caveat de producción: el recuento de parámetros no está verificado por el autor y no debe inferirse el tamaño de pesos ni la VRAM a partir de él; además, el modelo depende del bucle de texto de FlashRobo y del formato de acción JSON, por lo que no es un chat genérico.
- Datos de entrenamiento acotados: 16 tareas de LIBERO-90 sin solapamiento con evaluación, lo que limita la generalización a otras tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flyingturtleboop/ministral-3-8b-libero-t3p
- Dataset: https://huggingface.co/datasets/flyingturtleboop/ministral-3-8b-libero-t3p-data
- Writeup: https://huggingface.co/spaces/flyingturtleboop/ministral-3-8b-libero-t2-writeup
- Repositorio Halo (rama ft-mistral-submit): https://github.com/Ehdunhackme/halo
- Repositorio Halo (organización White Circle): https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
