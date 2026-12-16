# Jundot/Qwen3.8-Flash-Next-oQ3h-ngram-mtp

## Resumen

Qwen3.8-Flash-Next-oQ3h-ngram-mtp es una cuantización mixta en formato oQh trellis del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario Jundot dentro del ecosistema de su motor de inferencia oMLX. El modelo base es una vista previa experimental de la arquitectura que Qwen utilizará en Qwen4: un modelo de lenguaje y visión de tipo mixture-of-experts con 125.744B parámetros lógicos y 6B activados, que combina Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuerta (Gated Residual). A ellos se suma una tabla de embeddings n-gram de 51.200B parámetros y una cabeza MTP (multi-token prediction) de 2.607B parámetros, para un total de 180B parámetros lógicos.

La relevancia de esta ficha concreta es que demuestra una ruta de cuantización de muy baja precisión (3,756 bits/peso de media, excluyendo la tabla n-gram) que reduce drásticamente el peso en memoria del modelo a costa de una degradación de calidad medida por divergencia KL frente al original en BF16. El checkpoint conserva la tabla n-gram en BF16 (102,4 GB) y, con la opción SSD N-gram Offload de oMLX, esa tabla permanece en disco y solo se leen las filas necesarias por token, dejando unos 60,5 GB (56,3 GiB) de pesos residentes en memoria.

El modelo está pensado para inferencia local en Apple Silicon mediante MLX, no para despliegue en GPU NVIDIA convencional, y su licencia es la Qwen Community License 1.0 heredada del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts vision-language; Gated DeltaNet + Qwen Sparse Attention (QSA) + Gated Residual; cabeza MTP; tabla de embeddings n-gram |
| Parametros totales | 180.000B lógicos (125.744B LM + 51.200B n-gram + 0.449B visión + 2.607B MTP) |
| Parametros activos | 6B (según model card del base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQh trellis (3, 3.5, 4 y 6 bits con row scale), affine 4-bit group 64, affine 8-bit group 64/128, BF16 para la tabla n-gram; media efectiva 3,756 bits/peso sin n-gram y 7,239 bits/peso con ella |
| Idiomas soportados | No disponible |
| Licencia | Qwen Community License 1.0 (license: other) |
| Formato de pesos | safetensors (formato oQh trellis v2, librería mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es una arquitectura híbrida de tipo mixture-of-experts para visión y lenguaje. En lugar de un transformer denso clásico, combina capas de Gated DeltaNet (una variante de atención lineal con estado recurrente) con Qwen Sparse Attention (QSA), lo que permite atender contextos largos con coste subcuadrático, y utiliza flujos residuales con compuerta. Sobre el LM se añaden dos componentes: una tabla de embeddings n-gram de 51.200B parámetros que actúa como memoria léxica de grano fino, y una cabeza MTP de 2.607B parámetros que permite decodificación especulativa predictiva multi-token. El conjunto se completa con un codificador de visión de 0.449B parámetros.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La cuantización oQh, desarrollada en el repositorio omlx, sustituye los niveles uniformes por códigos trellis que conservan más calidad por bit, y un planificador oQ elige la precisión de cada tensor. Frente a la variante oQe, la oQh mantiene un tamaño en disco similar pero reduce la divergencia KL respecto al BF16: en el nivel oQ3 la Aya KL pasa de 0,06 a 0,0242 (-60%) y la KL de código de 0,0021 a 0,001 (-52%). El coste es una decodificación unos pocos por ciento más lenta que oQe.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y matemáticas: el modelo base es un MoE de 6B activos, orientado a tareas de razonamiento con coste de inferencia contenido.
- Generación de código: la cuantización se ha evaluado específicamente con 64 documentos Python y mantiene KL de 0,001 en oQ3h.
- Comprensión de imagen: pipeline image-text-to-text con codificador de visión de 0.449B parámetros.
- Decodificación especulativa mediante la cabeza MTP incluida en el checkpoint.
- Memoria n-gram: la tabla de 51.200B parámetros aporta coincidencias léxicas de grano fino, útil en generación con vocabulario técnico o repetitivo.
- Capacidades de agente y tool calling: no disponibles de forma explícita en la información proporcionada.
- Multilingüismo: no disponible; la evaluación Aya cubre 7 idiomas pero no se detalla el soporte oficial.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint está diseñado para oMLX 0.8.6rc2 o superior y permite ejecutar un MoE de 125B con 6B activos en un Mac con memoria unificada, dejando la tabla n-gram en SSD mediante SSD N-gram Offload (60,5 GB residentes).
- Asistente multimodal de escritorio: al incluir codificador de visión y pipeline image-text-to-text, puede responder preguntas sobre capturas, documentos escaneados o diagramas en un flujo conversacional local sin enviar datos a la nube.
- Generación de código asistida en IDE local: la baja KL en código (0,001 en oQ3h) y la cabeza MTP para decodificación especulativa lo hacen apto para autocompletado y refactorización en entornos con privacidad estricta.
- Prototipado de arquitecturas Qwen4: al ser una vista previa experimental de la arquitectura de Qwen4, sirve para investigar el comportamiento de Gated DeltaNet + QSA y del mecanismo de memoria n-gram antes de que existan modelos estables.
- Evaluación de técnicas de cuantización: la model card publica KL frente a BF16 por nivel (oQ2, oQ3, oQ4), lo que lo convierte en referencia para comparar esquemas trellis frente a affine en un MoE grande.
- Traducción y redacción multilingüe experimental: la evaluación Aya con 304 documentos en 7 idiomas sugiere uso en tareas multilingües, aunque el soporte oficial de idiomas no está declarado.
- Investigación en decodificación especulativa: la cabeza MTP de 2.607B parámetros permite medir ganancias de throughput frente a decodificación autoregresiva estándar en MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta divergencia KL frente al modelo BF16 en oMLX, con thinking desactivado:

| Nivel | Tamano oQe / oQh | Aya KL (oQe -> oQh) | Code KL (oQe -> oQh) |
|---|---|---|---|
| oQ2 | 48,93 GB (oQ2.5e) / 42,97 GB | 0,153 -> 0,0718 (-53%) | 0,0069 -> 0,0034 (-51%) |
| oQ3 | 58,16 GB (oQ3e) / 58,07 GB | 0,06 -> 0,0242 (-60%) | 0,0021 -> 0,001 (-52%) |
| oQ4 | 73,26 GB (oQ4e) / 73,17 GB | 0,0178 -> 0,0159 (-11%) | 0,0007 -> 0,0004 (-43%) |

Esta ficha (oQ3h con tabla n-gram en BF16) mide Aya KL 0,0221 y Code KL 0,001, prácticamente idénticos a la variante oQ3h-mtp con tabla n-gram de 4 bits (0,0242 y 0,001). Las mediciones excluyen la tabla n-gram y la cabeza MTP.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 60,5 GB (56,3 GiB) de pesos residentes con SSD N-gram Offload activado, más KV cache y buffers de runtime. Sin offload, el checkpoint completo ocupa 162,876 GB (151,691 GiB) en disco.
- GPU recomendadas: no aplica a GPU NVIDIA; el checkpoint es MLX y requiere Apple Silicon con memoria unificada suficiente (Mac Studio o MacBook Pro de gama alta con 64 GB o más).
- Cabe en GPU consumer: no en GPUs NVIDIA de consumo; en Apple Silicon de 64 GB o superior con offload de la tabla n-gram.
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2 o posterior. Versiones anteriores no pueden cargar el formato oQh trellis v2. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que la decodificación es unos pocos por ciento más lenta que oQe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-oQ3h-ngram-mtp (esta ficha) | 180B lógicos / 6B activos | No disponible | oQh trellis v2 (MLX) | Qwen Community License 1.0 | Hugging Face, solo oMLX |
| Qwen/Qwen3.8-Flash-Next (base) | 180B lógicos / 6B activos | No disponible | BF16 (safetensors) | Qwen Community License 1.0 | Hugging Face |
| Qwen3.8-Flash-Next oQ3e (misma familia) | 180B lógicos / 6B activos | No disponible | oQe (MLX estándar) | Qwen Community License 1.0 | Hugging Face, cualquier motor MLX compatible |
| Qwen3.8-Flash-Next oQ3h-mtp (tabla n-gram 4-bit) | 180B lógicos / 6B activos | No disponible | oQh trellis v2 (MLX) | Qwen Community License 1.0 | Hugging Face, solo oMLX |

La diferencia clave frente a oQ3e es el formato: oQe usa MLX estándar y es portable a otros motores MLX, mientras que oQh solo funciona en oMLX pero reduce la KL un 60% en Aya y un 52% en código a igual tamaño. Frente a oQ3h-mtp, esta ficha solo cambia la tabla n-gram a BF16, con calidad prácticamente idéntica y mayor tamaño en disco.

## Limitaciones y advertencias

- Es una vista previa experimental de la arquitectura de Qwen4, no un modelo de producción estable.
- Requiere oMLX 0.8.6rc2 o superior; versiones anteriores fallan al cargar el formato oQh trellis v2.
- No es portable a vLLM, llama.cpp, Ollama, TGI ni a GPUs NVIDIA; el despliegue queda restringido a Apple Silicon con MLX.
- La cuantización a 3,756 bits/peso introduce degradación medible: Aya KL de 0,0221 y Code KL de 0,001 frente al BF16, aceptable para muchas tareas pero no despreciable en razonamiento sensible.
- La tabla n-gram en BF16 ocupa 102,4 GB en disco; sin SSD N-gram Offload el modelo completo no cabe en la mayoría de equipos.
- Riesgo de alucinación no evaluado en la información proporcionada; no hay benchmarks de fidelidad factual.
- Idiomas soportados no declarados; la evaluación Aya cubre 7 idiomas pero no constituye una garantía de soporte oficial.
- Licencia Qwen Community License 1.0: es una licencia comunitaria con condiciones específicas, no una licencia permisiva tipo Apache 2.0; conviene revisar el archivo LICENSE antes de uso comercial.
- Longitud de contexto no disponible, lo que impide planificar aplicaciones de contexto largo con seguridad.
- El recuento de parámetros del repositorio no está verificado; los tamaños de pesos y VRAM deben tomarse de la model card, no de la metadata de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jundot/Qwen3.8-Flash-Next-oQ3h-ngram-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio oMLX: https://github.com/jundot/omlx
- Última release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
