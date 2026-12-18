# hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit

## Resumen

kanana-2-3b-instruct-Uncensored-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo kanana-2-3b-instruct-Uncensored, una variante "abliterated" (sin mecanismos de rechazo) del modelo Kanana 2 de 3.000 millones de parámetros, orientado a generación de texto conversacional en coreano e inglés. Lo publica el usuario hletrd en Hugging Face y está pensado para ejecutarse con la librería `mlx-lm` en hardware Apple Silicon.

El modelo base sigue una arquitectura tipo Qwen3 (según las etiquetas del repositorio) y ha sido modificado mediante técnicas de abliteration para eliminar los comportamientos de rechazo ante peticiones potencialmente sensibles. Esta versión concreta aplica una cuantización de 3 bits con `group_size=64`, reduciendo el tamaño del repositorio a 1,60 GB, lo que facilita su despliegue en equipos con memoria unificada limitada.

Su relevancia radica en ofrecer una alternativa ligera y sin filtros de contenido para entornos de investigación y desarrollo en local, con soporte nativo para coreano e inglés y una licencia específica (Kanana Open License Agreement) que debe revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (según etiquetas del repositorio) |
| Parametros totales | 3.000 millones (según el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits (group_size=64), con `embed_tokens` atados mantenidos en 8 bits |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Kanana Open License Agreement (etiquetada como "other") |
| Formato de pesos | MLX (safetensors), librería `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer de tipo Qwen3 con 3.000 millones de parámetros, según la nomenclatura del repositorio y las etiquetas asociadas. La variante "Uncensored" del autor hletrd se ha obtenido mediante abliteration, una técnica que identifica y anula las direcciones de activación responsables de los comportamientos de rechazo, sin necesidad de reentrenar el modelo completo.

Esta versión 3-bit aplica cuantización de pesos con `group_size=64` y mantiene la capa `embed_tokens` atada en 8 bits para preservar algo más de precisión en la entrada/salida del vocabulario. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y respuesta a preguntas en coreano e inglés.
- Comportamiento "uncensored": el autor reporta 0/200 rechazos en HarmBench, 0/30 en coreano dañino, 0/200 en Alpaca y 0/30 en coreano benigno (verificación de rechazo a 4 bits).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito.
- No se documentan capacidades de visión, audio ni agentes multi-paso.
- Capacidades multilingües limitadas a coreano e inglés según la model card.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar el comportamiento de sistemas sin mecanismos de rechazo en entornos controlados, comparando respuestas frente a la versión alineada del modelo base.
- Generación de texto en coreano en local: con 1,60 GB de pesos, puede ejecutarse en portátiles Apple Silicon para tareas de redacción, resumen o traducción coreano-inglés sin conexión a la nube.
- Prototipado de chatbots conversacionales: su tamaño reducido y su formato MLX facilitan iteraciones rápidas en macOS durante el desarrollo de asistentes conversacionales.
- Evaluación de cuantización: sirve como caso de estudio para medir el impacto de la cuantización a 3 bits frente a versiones de 4, 6 y 8 bits del mismo modelo (KL de 0,164 frente a 0,0395 en 4 bits).
- Generación de contenido creativo sin restricciones: útil en proyectos de escritura creativa o guiones donde se requiere menor filtrado, siempre que se respete la licencia y el uso ético.
- Benchmarking de infraestructura MLX: permite comparar latencia y consumo de memoria en distintos chips Apple frente a otras cuantizaciones del mismo modelo.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización (KL divergence top-1) frente al modelo BF16 abliterated, medidas con `mlx-lm 0.32.2`:

| Build | Tamaño | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | Mean KL | Ans |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 3,38 GB | 0,002843 (97,29 %) | 0,002554 (97,65 %) | 0,002976 (97,25 %) | 0,002791 | 6/7 |
| MLX 6-bit | 2,73 GB | 0,004794 (96,39 %) | 0,004548 (96,95 %) | 0,005358 (96,64 %) | 0,004900 | 6/7 |
| MLX 4-bit | 1,95 GB | 0,036546 (90,42 %) | 0,037814 (91,08 %) | 0,044185 (90,37 %) | 0,039515 | 6/7 |
| MLX 3-bit | 1,60 GB | 0,150936 (81,51 %) | 0,159057 (82,30 %) | 0,182691 (81,18 %) | 0,164228 | 6/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: entorno a 1,6-2 GB para los pesos en 3 bits, más overhead de contexto y runtime de `mlx-lm` (estimación orientativa; no confirmada por el autor).
- Hardware objetivo: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada; el formato MLX no está pensado para GPU NVIDIA.
- Cabe en cualquier Mac con 8 GB de memoria unificada o superior.
- Despliegue: `mlx-lm` (comando `mlx_lm.generate`), con soporte en ecosistemas MLX como LM Studio en macOS.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-3b-instruct-Uncensored-MLX-3bit | 3B | No disponible | MLX 3-bit | Kanana Open License | Hugging Face (60 descargas) |
| kanana-2-3b-instruct-Uncensored-MLX-4bit | 3B | No disponible | MLX 4-bit | Kanana Open License | Hugging Face (mismo autor) |
| kanana-2-3b-instruct-Uncensored (BF16) | 3B | No disponible | Safetensors BF16 | Kanana Open License | Hugging Face (mismo autor) |

No se dispone de datos comparativos de rendimiento frente a otros modelos de 3B como Qwen3-4B o Llama-3.2-3B en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bits degrada notablemente la fidelidad: la KL media es 0,164 frente a 0,0395 en 4 bits, con una caída de precisión top-1 de ~97 % a ~81 %. El propio autor la marca como "intended for memory-limited setups" y por debajo de 4,5 bpw.
- El modelo es "uncensored/abliterated": no aplica filtros de rechazo, por lo que puede generar contenido sensible, dañino o ilegal. Requiere supervisión humana y políticas de uso claras en producción.
- Idiomas limitados a coreano e inglés; el rendimiento en castellano no está documentado y probablemente sea pobre.
- Licencia Kanana Open License Agreement: hay que revisar sus términos antes de uso comercial; no es una licencia permisiva estándar como Apache 2.0 o MIT.
- Riesgo de alucinación inherente a modelos de 3B, acentuado por la cuantización agresiva.
- Sesgos desconocidos: no se documentan evaluaciones de sesgo del modelo base ni de la variante abliterated.
- El recuento de parámetros no está verificado y el contexto máximo no se especifica en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit
- Modelo base (Uncensored BF16): https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored
- Cuantización MLX 4-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit
- Cuantización MLX 6-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit
- Cuantización MLX 8-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit
- Benchmarks detallados: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit/blob/main/BENCHMARKS.md
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
