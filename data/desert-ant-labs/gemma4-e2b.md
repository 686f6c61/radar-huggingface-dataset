# desert-ant-labs/gemma4-e2b

## Resumen
Gemma 4 E2B es un modelo de lenguaje compacto de Google DeepMind, de aproximadamente 2.000 millones de parámetros efectivos, pensado para inferencia local en dispositivos con poca memoria. Esta ficha describe la conversión que Desert Ant Labs publica del modelo upstream `google/gemma-4-E2B-it`, con pesos en formato `.antk` para su SDK multiplataforma (iOS, macOS, tvOS, visionOS, Android, Linux y Windows).

La relevancia de esta publicación no está en un entrenamiento propio, sino en el empaquetado: incluye dos ediciones cuantizadas (Silver sub-4-bit de 3,76 GB y Standard NL4 de 3,90 GB), dos cabezas de borrador para decodificación especulativa (Assistant MTP y EAGLE-3, de unos 50 MB cada una) y el tokenizador original. Con ello se consigue ejecutar el modelo en equipos con 6 GB o más de memoria y alcanzar velocidades de decodificación de 207 tokens/s en un Mac mini M6 y 874 tokens/s en una RTX 5090.

El estado declarado por el autor es Beta (versión de pesos v0.2.2), con licencia Apache-2.0 heredada del modelo base y soporte de backend Metal, CUDA, Vulkan y CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4); dispone de capas PLE y de atención con KV por capas, segun la descripcion de la cuantizacion |
| Parametros totales | no disponible (el autor indica 2B efectivos en el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Silver sub-4-bit (NL3/NL4 mixto: capas 0-14 y 34 en 4-bit, FFN interior 15-33 en 3-bit, atención 4-bit, proyecciones PLE 8-bit); Standard NL4 4-bit con embeddings y proyecciones PLE 8-bit; cabeza EAGLE-3 en 4-bit NL4 |
| Idiomas soportados | Inglés y multilingüe (etiquetas `en` y `multilingual`; lista de idiomas no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.antk` (formato propietario del SDK Desert Ant); tokenizador en `tokenizer.json` |

Tamaños de artefacto publicados: `ant/gemma4-e2b-silver.antk` 3,76 GB; `ant/gemma4-e2b-nl4.antk` 3,90 GB; `ant/gemma4-e2b-assistant-mtp.antk` 50,2 MB; `ant/gemma4-e2b-eagle3.antk` 48,9 MB; `tokenizer.json` 32,2 MB.

## Arquitectura y entrenamiento
El modelo subyacente es la variante instruct (`-it`) de Gemma 4 E2B de Google DeepMind, de unos 2.000 millones de parámetros efectivos. La ficha del repositorio no detalla la arquitectura interna, el número de capas, la dimensión oculta ni la ventana de contexto; la descripción de los ficheros confirma la existencia de 35 capas indexadas (0 a 34) con atención, capas FFN interiores y proyecciones PLE, además de capas de atención que mantienen KV cache. No se han publicado en la información disponible datos sobre tokens de entrenamiento, composición del dataset, ni sobre etapas de RLHF o DPO.

Desert Ant Labs no ha entrenado el modelo: ha convertido los pesos originales a `.antk` y ha añadido dos cabezas de borrador para decodificación especulativa, una Assistant MTP (multi-token prediction) de Google y otra EAGLE-3 en 4-bit NL4. La cuantización aplicada es no lineal: composición mixta de 3 y 4 bits en Silver, 4-bit uniforme en Standard, y 8 bits para embeddings por capa y proyecciones PLE en ambas ediciones.

## Capacidades
- Generación de texto conversacional y resúmenes en local, orientada a respuestas instantáneas.
- Modo de razonamiento explícito (thinking mode) documentado en la guía del SDK; la model card no literales de etiquetas think, solo menciona la función.
- Conversaciones multi-turno con sesiones gestionadas por el SDK (la longitud máxima de contexto no está publicada).
- Multiidioma: etiquetas `en` y `multilingual`; lista concreta de idiomas no disponible.
- Decodificación especulativa acelerada mediante cabezas MTP y EAGLE-3 incluidas en el repositorio.
- Ejecución en iOS, macOS, tvOS, visionOS, Android, Linux y Windows, con backends Metal, CUDA, Vulkan y CPU.
- No se mencionan visión, audio, tool calling, function calling ni agentes en la información disponible.

## Casos de uso
- Resúmenes locales en el dispositivo: el modelo está indicado explícitamente para sumarización; con 3,76 GB de pesos Silver cabe en móviles y portátiles de 6 GB o más, sin enviar datos a la nube.
- Chat integrado en aplicaciones iOS y Android: el SDK expone `LLM.load(.gemma4E2B)` en Swift y Kotlin con streaming por chunks, de modo que se puede insertar en una app nativa sin servidor.
- Automatización de portátiles sin GPU dedicada: en un Mac mini M1 (16 GB) alcanza 65,1 tokens/s, suficiente para asistentes interactivos locales.
- Procesamiento por lotes en estación de trabajo con GPU: en una RTX 5090 da 874 tokens/s (659 sin borrador), apto para tareas de clasificación, resumen y generación masiva.
- Prototipado en Android: la edición Silver mantiene un tamaño de 3,76 GB y el repositorio declara soporte de Android en el SDK, útil para demo de IA offline.
- Benchmarking de motores de inferencia: el repositorio publica script de banco (`da bench gemma-4-e2b --share`) y comparativa frente a llama.cpp y MLX, útil para reproducir mediciones en hardware propio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K y similares) en la información disponible. Sí hay datos de velocidad de decodificación en tokens/s, medidos con Desert Ant SDK 7.1.0 (cada motor generó 256 tokens tras cuatro prompts de código, matemáticas, JSON y prosa, greedy, sin token de parada; media de medianas):

| Dispositivo | Desert Ant | llama.cpp | MLX |
|---|---:|---:|---:|
| NVIDIA RTX 5090 (32 GB, CUDA) | 874 | 734 | no disponible |
| Mac Studio M3 Ultra (96 GB) | 342 | no disponible | no disponible |
| Mac mini M5 Pro (24 GB) | 249 | no disponible | no disponible |
| MacBook Pro M4 Max (36 GB) | 247 | no disponible | no disponible |
| Mac mini M6 (32 GB) | 207 | 158 | 93,6 |
| AMD Radeon 780M (30 GB, Vulkan) | 106 | 101 | no disponible |
| Mac mini M1 (16 GB) | 65,1 | no disponible | no disponible |
| iPad Pro 11-inch (M4) | 58,3 | no disponible | no disponible |
| iPhone 18 Pro | 46,0 | no disponible | no disponible |

Datos adicionales sin decodificación especulativa: 659 tokens/s en RTX 5090 (frente a llama.cpp Q4_K_M plano 411 y UD-Q3_K_XL plano 398) y 117 tokens/s en Mac mini M6. En iPhone e iPad el SDK usa por defecto decodificación sin borrador. La sección de condiciones de medición de la model card aparece truncada en la información disponible.

## Requisitos de hardware
- VRAM/espaciamiento para inferencia: 3,76 GB (Silver) o 3,90 GB (Standard NL4) solo de pesos, más KV cache y overhead del runtime. El autor indica que funciona en dispositivos con 6 GB o más de memoria.
- GPU recomendadas: NVIDIA RTX 5090 (874 tokens/s), series de escritorio NVIDIA con CUDA; AMD Radeon 780M mediante Vulkan (106 tokens/s); Apple Silicon M3 Ultra, M5 Pro, M4 Max, M6 y M1.
- Cabe en GPU de consumo: sí, cualquier GPU con 6 GB o más (por ejemplo una RTX 3060 de 12 GB quedaría sobrada frente a los 3,8 GB de pesos). También cabe en móviles y tablets modernos: iPhone 18 Pro (46 tokens/s) e iPad Pro M4 (58,3 tokens/s).
- Opciones de despliegue: SDK Desert Ant (CLI, Swift, Kotlin) con Metal, CUDA, Vulkan y CPU; como comparativa, el propio autor cita llama.cpp y MLX en sus mediciones.
- Latencia y throughput estimados: 874 tokens/s en RTX 5090, 342 en Mac Studio M3 Ultra, 100+ en Radeon 780M y 46-65 tokens/s en dispositivos móviles, según la tabla anterior. La latencia por token no se publica de forma separada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tabla | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| google/gemma-4-E2B-it (base) | ~2B efectivos | no disponible | no disponible | Apache-2.0 | Hugging Face |
| desert-ant-labs/gemma4-e2b (esta ficha) | ~2B efectivos | no disponible | 874 t/s en RTX 5090 | Apache-2.0 | Hugging Face, SDK Desert Ant |
| llama.cpp Q4_K_M con el mismo modelo (según el autor) | ~2B efectivos | no disponible | 411 t/s sin borrador en RTX 5090 | Apache-2.0 | llama.cpp |
| MLX del mismo modelo | ~2B efectivos | no disponible | 93,6 t/s en Mac mini M6 | Apache-2.0 | MLX |

No se dispone en la información proporcionada de comparaciones con otros modelos del mismo tamaño (por ejemplo, de otras familias de 2-3B) ni de métricas de calidad que permitan comparar.

## Limitaciones y advertencias
- Estado Beta según el propio autor y versión de pesos v0.2.2; el repositorio se describe como generado desde la documentación del proyecto `desert-ant-core`, por lo que la documentación del repo puede sobrescribirse.
- Los pesos dependen del SDK Desert Ant y del formato propietario `.antk`: no son ficheros safetensors ni GGUF, y no se pueden cargar directamente en vLLM, TGI, llama.cpp, Ollama u otras herramientas estándar.
- Riesgo de alucinación inherente a modelos de 2B parámetros; no se publican evaluaciones de calidad, sesgos ni tasas de error en la información disponible.
- Idiomas: la model card solo declara inglés y etiqueta genérica multilingüe; no hay lista verificable de idiomas ni evaluación de rendimiento en castellano.
- Licencia Apache-2.0; debe verificarse la procedencia y las condiciones de uso del modelo base `google/gemma-4-E2B-it` para uso comercial.
- Las mediciones de velocidad del autor incluyen configuraciones variables (borrador activado o no según dispositivo, runs distintos por motor); la sección de metodología está truncada, por lo que comparaciones entre motores deben tratarse con cautela.
- El SDK indica que en iPhone e iPad la decodificación usa configuración sin borrador, con lo que las cifras móviles no reflejan el modo especulativo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/gemma4-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Pesos v0.2.2: https://huggingface.co/desert-ant-labs/gemma4-e2b/tree/v0.2.2
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Guía LLM del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/llm.md
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- CLI: https://github.com/Desert-Ant-Labs/desert-ant-cli
- Instalador macOS/Linux: https://desertant.com/install.sh
- Instalador Windows: https://desertant.com/install.ps1
- Gráfico de velocidad: https://raw.githubusercontent.com/Desert-Ant-Labs/desert-ant-core/main/docs/models/assets/gemma4-e2b/speed-sdk-7.1.0.png
- Documento fuente de la model card: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/gemma4-e2b.md
