# Danielkgr/Muse-Glimmer-1.5-30B-Radiance

## Resumen

Muse-Glimmer 1.5 30B Radiance IQ8R es una conversión comunitaria, publicada por el usuario Danielkgr en Hugging Face, del modelo multimodal Muse Glimmer 1.5 30B de Meta Superintelligence Labs. El repositorio no distribuye los pesos originales, sino un único fichero RAD2 de 34,04 GiB cuantizado a IQ8R, pensado para ejecutarse con el runtime Radiance (versión 2.10.0 probada). El fichero integra en un solo artefacto el modelo objetivo en BF16 cuantizado, la torre de visión en BF16 y el modelo asistente DFlash2 para decodificación especulativa, además del tokenizador.

El problema que resuelve es doble: por un lado, hacer viable un modelo de 30 mil millones de parámetros multimodal con contexto de 262.144 tokens en tarjetas gráficas de consumo y estación de trabajo (dos tarjetas de 32 GiB); por otro, acelerar la inferencia mediante decodificación especulativa con el asistente DFlash2 integrado. Es relevante para desarrolladores que necesitan procesamiento de imágenes, vídeo y prompts de contexto muy largo (se ha verificado recuperación de claves a profundidades del 10 %, 50 % y 90 % en un prompt de más de 254.000 tokens) sin depender de aceleradores de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de visión y modelo asistente DFlash2 integrado |
| Parametros totales | 30 mil millones (aproximado por la denominación del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ8R (proyecciones del transformer), int8 sin rotar (cabeza de salida), 2-bit (cabeza del draft); existe variante IQ4R |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con política de uso heredada de Meta incluida en el repo) |
| Formato de pesos | RAD2 (fichero único de 34,04 GiB); el modelo base de Meta también se distribuye en GGUF INT4 QAT |

## Arquitectura y entrenamiento

La conversión combina dos artefactos de Meta en un solo fichero RAD2: el modelo objetivo Muse-Glimmer-1.5-30B (con proyecciones IQ8R y cabeza de salida en int8 sin rotar) y el modelo asistente DFlash2 (con proyecciones IQ8R y cabeza de borrador en 2 bits). Este asistente actúa como draft model para decodificación especulativa: en las mediciones publicadas, el 28,63 % de las propuestas del draft fueron aceptadas, con un límite de 15 tokens especulativos por paso. La plantilla de chat se adaptó a la implementación Jinja de Radiance y desactiva el modo de razonamiento (etiquetas think) en peticiones de chat simples, aunque existe un mapeo de nivel de razonamiento "max" a "xhigh".

La torre de visión se conserva en BF16 para mantener fidelidad en tareas multimodales. Sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no hay datos en la información disponible. La fidelidad de la cuantización se midió sobre 21.646 posiciones held-out: coincidencia del 97,67 % con la primera elección del BF16, perplejidad de 6,457 frente a 6,446 del BF16, y KL media de 0,01616 nats (con la limitación de que la cola agrupada puede subestimar la divergencia sobre vocabulario completo). Esta versión carece de la nueva ruta de pooling espacial de vídeo de Muse 1.5.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables, incluyendo modo de razonamiento alto ("xhigh") y desactivación de etiquetas think en chat simple.
- Comprensión multimodal: identificación de colores en imágenes fijas y orden temporal de colores en vídeo corto (verificado en las mediciones del autor).
- Contexto extremadamente largo: recuperación fiable de tres hechos clave en un prompt conjunto de 254.305 tokens a profundidades del 10 %, 50 % y 90 %.
- Tool calling: la sesión de prueba end-to-end fue una sesión de código con uso de herramientas, resolviendo la tarea a pesar de cuatro errores de ejecución de herramientas; se verificó la entrega completa de una llamada a herramienta en streaming.
- Decodificación especulativa DFlash2 integrada, con hasta 15 tokens propuestos por paso y 28,63 % de aceptación.
- Procesamiento por lotes de hasta 16.384 parches multimodales (mm-max-patches) según la configuración probada.
- Caché de prefijo de 4 GiB para acelerar prompts recurrentes.

## Casos de uso

- Sesiones de programación asistida de larga duración: la configuración probada ejecuta sesiones de código de más de 94.000 tokens con tool calling y streaming, manteniendo latencias de retorno de ~1,27 s en turnos repetidos gracias a la caché de prefijo.
- Análisis de documentos extensos: con 262.144 tokens de contexto, permite consultar contratos, bases de código completas o documentación técnica sin fragmentar, verificando la recuperación de información a distintas profundidades del prompt.
- Atención al cliente multimodal: puede procesar capturas de pantalla o imágenes enviadas por el usuario junto con conversaciones multi-turno largas, con throughput de ~49-53 tokens/s en doble GPU.
- Indexación y descripción de vídeo: identifica contenido y orden temporal en clips cortos; útil para catalogación automática de bibliotecas multimedia, aunque sin la ruta de pooling espacial completa de Muse 1.5.
- Agentes con herramientas en despliegues locales: soporta llamadas a herramientas completas en streaming y sesiones multi-step, adecuado para pipelines de automatización que requieren privacidad de datos.
- Razonamiento profundo bajo demanda: el mapeo de nivel de esfuerzo "max" a "xhigh" permite activar razonamiento extendido en tareas difíciles (matemáticas, planificación) y desactivarlo en consultas simples para ahorrar tokens.
- Prototipado en estación de trabajo AMD: la configuración probada usa Radeon AI PRO R9700, lo que lo hace atractivo para entornos sin hardware NVIDIA de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas mediciones son las del autor del repo sobre dos Radeon AI PRO R9700 (Radiance 2.10.0, TP2 exact, KV int8, contexto de 262.144 tokens, 8 slots, lotes de 2.048 tokens, límite de 15 tokens especulativos):

| Medición | IQ8R (Radiance, 2 tarjetas) |
|---|---:|
| Sesión de código end-to-end (94.901 tokens) | resuelta en 104,28 s |
| Primer prompt | 65,63 s |
| Prompt de retorno (mediana, 9 turnos) | 1,27 s |
| Generación agregada (1.326 tokens, 10 peticiones) | 48,74 tokens/s |
| Generación por petición (mediana) | 52,98 tokens/s |
| Aceptación de propuestas del draft | 28,63 % |
| VRAM pico por tarjeta | 26,33 y 26,28 GiB |

Comparativa con llama.cpp (GGUF INT4 QAT de Meta, una sola R9700, Vulkan, mismo contexto y muestreo; ejecuciones únicas):

| Configuración | Primer prompt | Retorno (mediana) | Generación agregada | Resolución de la tarea |
|---|---:|---:|---:|---:|
| Radiance IQ8R, 2 tarjetas | 65,63 s | 1,271 s | 48,74 tokens/s | 104,28 s |
| llama.cpp INT4 QAT, 1 tarjeta | 97,18 s | 0,423 s | 68,25 tokens/s | 119,47 s |

## Requisitos de hardware

- VRAM estimada: el fichero ocupa 34,04 GiB; la configuración probada usa dos tarjetas de 32 GiB con picos de ~26,3 GiB por tarjeta. La variante IQ4R del mismo autor cabe en una sola tarjeta de 32 GiB.
- GPU recomendadas: dos Radeon AI PRO R9700 (32 GiB) en paralelo de tensores (tp: 2, tp-wire: exact, PCIe 4.0 x16/x4 con comunicación por staging en host). La variante IQ4R permite una sola tarjeta de 32 GiB.
- Consumer GPU: cabe en dos tarjetas de 32 GiB (tipo RTX 5090 o R9700) con la configuración probada; en una única GPU de 32 GiB solo con la variante IQ4R. En tarjetas de 24 GiB no cabe esta versión IQ8R.
- Despliegue: servidor Radiance 2.10.0 (fichero RAD2 montado en solo lectura, KV cache int8, 8 slots concurrentes, caché de prefijo de 4 GiB). El modelo base de Meta también existe en GGUF INT4 QAT para llama.cpp (verificado con Vulkan en una tarjeta).
- Rendimiento: ~49-53 tokens/s en generación con doble R9700; primer prompt de ~66 s en sesiones de ~95.000 tokens; retornos medianos de ~1,27 s con caché de prefijo. El servidor usó 256 MiB de margen de GPU.

## Comparativa con modelos similares

| Característica | Muse-Glimmer 1.5 30B IQ8R (Radiance) | Muse-Glimmer 1.5 30B GGUF INT4 QAT (Meta) | Muse-Glimmer 1.5 30B IQ4R (mismo autor) |
|---|---|---|---|
| Parametros | 30 B | 30 B | 30 B |
| Cuantizacion | IQ8R + draft 2-bit | INT4 QAT | IQ4R |
| Contexto | 262.144 tokens | 262.144 tokens | no disponible |
| VRAM necesaria | 2 x 32 GiB (~26,3 GiB/tarjeta) | 1 x 32 GiB | 1 x 32 GiB |
| Runtime | Radiance 2.10.0 | llama.cpp (Vulkan) | Radiance |
| Generación medida | 48,74 tokens/s | 68,25 tokens/s | no disponible |
| Resolución de tarea de prueba | 104,28 s | 119,47 s | no disponible |
| Licencia | Apache 2.0 | no disponible (distribución separada de Meta) | Apache 2.0 |

Otros modelos multimodales de tamaño comparable no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Los datos de rendimiento son mediciones del autor del repo en ejecuciones únicas, no benchmarks independientes; la comparativa con llama.cpp cambia precisión, número de GPUs, slots, caché y runtime simultáneamente, por lo que no es controlada.
- La fidelidad de la cuantización se midió con KL de cola agrupada, que puede subestimar la divergencia real sobre el vocabulario completo.
- Esta versión carece de la nueva ruta de pooling espacial de vídeo de Muse 1.5, lo que puede limitar el análisis de vídeo respecto al modelo original.
- En la prueba de recuperación con llama.cpp INT4 QAT, un prompt de 254.302 tokens con límite de 256 tokens de respuesta no produjo respuesta final; se necesitaron 4.096 tokens de allowance. Conviene dimensionar los límites de salida en tareas de contexto ultra largo.
- Existe una variante "uncensored" (IQ4R) del mismo autor publicada por separado; el modelo original de Meta incluye una política de uso (USAGE_POLICY.md) que conviene revisar antes de desplegar en producción.
- No hay información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación; las comprobaciones de seguridad del autor (10/10 y 5/5) tienen cobertura estrecha.
- La licencia es Apache 2.0, apta para uso comercial, pero la política de uso de Meta se aplica al modelo base.
- La configuración YAML probada está orientada a dos tarjetas de 32 GiB y puede requerir ajustes en otros sistemas.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Danielkgr/Muse-Glimmer-1.5-30B-Radiance
- Modelo base de Meta (BF16): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo asistente DFlash2 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Variante IQ4R (una tarjeta de 32 GiB): https://huggingface.co/Danielkgr/Muse-Glimmer-1.5-30B-IQ4R-Radiance
- Variante uncensored IQ4R: https://huggingface.co/Danielkgr/Muse-Glimmer-1.5-30B-Uncensored-IQ4R-Radiance
- GGUF INT4 QAT oficial de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- llama.cpp (commit usado en las pruebas): https://github.com/ggml-org/llama.cpp/commit/e922afc6eaafefa3aafe1ef5a806643171b46841
- Resultados machine-readable: https://huggingface.co/Danielkgr/Muse-Glimmer-1.5-30B-Radiance/blob/main/results.json
