# atakans/Hy4.1-flash-NVFP4-Engram-FP8

## Resumen

Hy4.1-flash NVFP4 Engram FP8 es una cuantización derivada del modelo multimodal tencent/Hy4.1-flash, publicada por el usuario atakans y orientada a ejecutar el modelo en dos NVIDIA DGX Spark (2 x 128 GB) mediante vLLM con tensor parallelism y expert parallelism. El checkpoint aplica NVFP4 (NVIDIA ModelOpt) a los pesos expertos del bloque MoE y almacena las cuatro tablas Engram en FP8 E4M3 con una escala BF16 por fila, reduciendo el tamaño del repositorio hasta 164,9 GB frente a los 227 GB de la variante BF16 de RadixArk.

El modelo base es un MoE de 155.914.313.789 parámetros (según los metadatos del Hub) con pipeline image-text-to-text, es decir, entrada de imagen y texto. Esta variante mantiene los tensores BF16 y el drafter DFly sin cambios, y mueve la configuración de cuantización a un archivo `hf_quant_config.json` para evitar que el comprobador de DFly bloquee la carga por detectar pesos cuantizados en el drafter.

La relevancia de esta ficha es práctica: documenta una receta concreta y medida para servir un MoE multimodal de gran tamaño en hardware de escritorio de gama alta (dos DGX Spark), con cifras de decode, prefill y benchmarks de calidad (GPQA Diamond 85,4 %, IFEval 83,2 %) y una evaluación cualitativa con agentes de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como MoE; arquitectura exacta no especificada) |
| Parametros totales | 155.914.313.789 (metadatos del Hub); tamaño de repo 165,0 GB; checkpoint 164,9 GB tras cuantizar Engram |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configuración usada en la medición; contexto del base no confirmado) |
| Tipos de cuantizacion | NVFP4 en pesos expertos (NVIDIA ModelOpt 0.49); tablas Engram en FP8 E4M3 con escala BF16 por fila; resto de tensores y drafter en BF16 |
| Idiomas soportados | no disponible (la medición incluye prompts de código, JSON, reescritura, explicación, traducción e historia; no se lista el conjunto de idiomas oficial) |
| Licencia | tencent-hy-license (licencia "other", deriva de tencent/Hy4.1-flash vía RadixArk/Hy4.1-flash-NVFP4) |
| Formato de pesos | safetensors (indexado con `model.safetensors.index.json`), + `config.json`, `hf_quant_config.json`, `engram-fp8.json` |

## Arquitectura y entrenamiento

El modelo base es tencent/Hy4.1-flash, con etiqueta de arquitectura `hy_v4_flash` y bloque MoE (mixture of experts). La variante de atakans no entrena nada nuevo: es una cuantización post-entrenamiento derivada de RadixArk/Hy4.1-flash-NVFP4 con dos modificaciones explícitas. Primero, las cuatro tablas Engram (capas 2, 12, 22 y 32; 165M filas cada una) pasan de BF16 a filas FP8 E4M3 con una escala BF16 por fila, formato que el código Hy4.1 de vLLM lee con la opción `engram_fp8_embedding: true`; esto reduce el checkpoint de 227 GB a 164,9 GB. Segundo, la configuración de ModelOpt se traslada de `config.json` a `hf_quant_config.json` para que el comprobador de DFly no rechace la carga con el error de que DFly no soporta pesos de draft cuantizados; el drafter DFly permanece en BF16.

Los archivos modificados son los cuatro shards con las tablas Engram (`model-00001`, `model-00004`, `model-00007`, `model-00009`), `model.safetensors.index.json`, `config.json`, y los nuevos `hf_quant_config.json` y `engram-fp8.json`. Los pesos expertos NVFP4, los tensores BF16, el tokenizer, la plantilla de chat y la configuración de generación provienen sin cambios de RadixArk y Tencent. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO sobre el modelo base.

## Capacidades

- Generación de texto, razonamiento y código: el modelo completa tareas de código, JSON, reescritura, explicación y traducción con velocidades medidas entre 21,5 y 55,6 tok/s en la configuración de dos DGX Spark.
- Entrada multimodal imagen-texto: el pipeline es image-text-to-text, por lo que acepta imágenes acompañadas de texto en el prompt.
- Modo de razonamiento ("thinking") activado por defecto; se desactiva con `chat_template_kwargs: {"reasoning_effort": "no_think"}`. En GPQA Diamond, incluso con thinking off, el modelo razona dentro de la respuesta (media de 2.804 tokens por respuesta).
- Agentes y razonamiento multi-paso: evaluación con el agente Pi, en modo thinking, que construyó una app FastAPI + SQLite (16 tests visibles y 7 ocultos, 12 comprobaciones de página en Chrome) en 16 min 10 s y una web de reservas de restaurantes (20 tests visibles y 8 ocultos, 10 comprobaciones de página) en 13 min 7 s, con todos los tests superados.
- Decodificación especulativa con drafter DFly de 7 tokens, compatible con la cuantización NVFP4 del cuerpo.
- Contexto muy largo: se reporta servicio estable con 262.144 tokens de contexto y 6 GiB de KV cache.
- Multilingüe: no disponible más allá de las tareas de traducción medidas.

## Casos de uso

- Servicio local de alto rendimiento en dos DGX Spark: el checkpoint está dimensionado (164,9 GB) para caber en 2 x 128 GB con 13-14 GiB de memoria libre mínima durante carga y servicio; es la razón de ser de esta variante.
- Atención al cliente con contexto largo: las pruebas de prefill hasta 128K tokens (2.115 tok/s) y decode de 24,5-37,2 tok/s permiten conversaciones multi-turno con historiales largos y documentos adjuntos.
- Agente de programación autónomo: el benchmark con Pi demuestra que el modelo puede planificar y ejecutar tareas de desarrollo completas con tests automatizados y verificación en navegador, en decenas de minutos.
- Generación de JSON estructurado en pipelines: el prompt JSON midió 48,6 tok/s, adecuado para integraciones que requieren salida estructurada con baja latencia interactiva.
- Resumen y reescritura de documentación técnica: el prompt de reescritura midió 47,7 tok/s y el de explicación 34,9 tok/s, útil para asistentes internos de documentación.
- Traducción de documentos con contexto largo: la tarea de traducción midió 23,9 tok/s, suficiente para lotes de traducción con prompts de 32K-64K tokens.
- Evaluación con modo thinking desactivable: `reasoning_effort: no_think` permite ahorrar tokens en tareas simples; útil donde el coste por token sea crítico.
- Análisis de imágenes con texto: el pipeline image-text-to-text habilita casos como descripción de capturas, extracción de datos de documentos escaneados o soporte visual en agentes.

## Benchmarks y rendimiento

Calidad con thinking off (`reasoning_effort: no_think`), temperatura 0, hasta 16.384 tokens por respuesta:

| Benchmark | Puntuación | Media de tokens por respuesta |
|---|---|---|
| GPQA Diamond (198) | 85,4 % | 2.804 |
| IFEval (541 prompts) | 83,2 % | 520 |

Rendimiento en dos DGX Spark (vLLM `vllm/vllm-openai:hy41-flash`, TP=2 con EP sobre QSFP, DFly con 7 tokens de draft, contexto 262.144, 6 GiB de KV cache, 2026-12-24), 700 tokens de salida, temperatura 1,0, mediana de 3, thinking off:

| Prompt | Decode tok/s |
|---|---|
| Código | 55,6 |
| JSON | 48,6 |
| Reescritura | 47,7 |
| Explicación | 34,9 |
| Traducción | 23,9 |
| Historia | 21,5 |

| Profundidad de prompt | Prefill tok/s | Decode tok/s, primer turno | Decode tok/s, segundo turno |
|---|---|---|---|
| 32K | 2.203 | 33,5 | 35,0 |
| 64K | 2.788 | 25,5 | 37,2 |
| 128K | 2.115 | 24,5 | 31,5 |

Error relativo RMS de las filas FP8 frente a las tablas BF16: 2,58 % a 2,60 % en cada una de las cuatro tablas (capas 2, 12, 22 y 32; 165M filas cada una). No se han publicado resultados comparativos frente a otras cuantizaciones (BF16, FP8 completa) en la información disponible.

## Requisitos de hardware

- VRAM/ memoria: el checkpoint ocupa 164,9 GB; mínimo observado de memoria libre durante carga y servicio: 13-14 GiB en cada DGX Spark.
- Configuración probada: dos NVIDIA DGX Spark (2 x 128 GB) con vLLM, tensor parallelism 2 y expert parallelism sobre el enlace QSFP.
- Posible ejecución en una sola GPU: no disponible; no se ha probado ni documentado. Una NVIDIA H200 se menciona como plataforma de prueba de otra variante (Xylolabs/Hy4.1-flash-NVFP4), no de esta.
- GPU consumer: no disponible. Con 164,9 GB de pesos, no cabe en GPUs consumer individuales (RTX 4090 de 24 GB, etc.) según los tamaños publicados; no se ha probado en configuraciones multi-GPU consumer.
- Despliegue: vLLM (imagen recomendada `vllm/vllm-openai:hy41-flash`, versión vLLM 0.1.dev28226+gfb3ddf7fb), con receta `llm/hy4.1-flash-nvfp4-vllm-tp2` en github.com/atakann/dgx-spark-recipes. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia/rendimiento: prefill entre 2.115 y 2.788 tok/s según profundidad; decode entre 21,5 y 55,6 tok/s en prompts de 700 tokens; decode de 24,5-37,2 tok/s con prompts de 32K-128K.
- Memoria KV cache en la prueba: 6 GiB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| atakans/Hy4.1-flash-NVFP4-Engram-FP8 | 155.914.313.789 | 262.144 (config probada) | NVFP4 expertos + Engram FP8 | tencent-hy-license | Hugging Face (0 descargas, 0 likes en la fecha de creación) | Probado en 2 x DGX Spark; 164,9 GB |
| RadixArk/Hy4.1-flash-NVFP4 | no disponible | no disponible | NVFP4 expertos, Engram BF16 | tencent-hy-license (heredada) | Hugging Face | 227 GB; base de esta variante |
| Xylolabs/Hy4.1-flash-NVFP4 | no disponible | no disponible | NVFP4 + Engram FP8 | tencent-hy-license (heredada) | Hugging Face | Mismo tamaño que esta variante; cuantizado desde BF16 por Xylolabs y probado en H200; no probado en DGX Spark |
| tencent/Hy4.1-flash (base) | 155.914.313.789 | no disponible | BF16 original | tencent-hy-license | Hugging Face | Cualquier cuantización posterior parte de aquí |

## Limitaciones y advertencias

- Alucinaciones: no hay evaluación de tasas de alucinación en la información disponible; GPQA Diamond e IFEval son las únicas métricas de calidad publicadas.
- Con thinking off el modelo sigue razonando internamente en GPQA (2.804 tokens de media por respuesta), por lo que el coste por consulta no se reduce tanto como sugiere el nombre del modo.
- Error de cuantización: las tablas Engram en FP8 introducen un error relativo RMS de 2,58-2,60 % frente a BF16; puede afectar a tareas que dependan de recuperación de memoria a largo plazo.
- El modelo es un derivado modificado manualmente por un tercero (atakans) sobre RadixArk; los archivos modificados están listados, pero no hay revisión independiente de la cuantización.
- Licencia tencent-hy-license: hay que revisar los términos del archivo `LICENSE` antes de uso comercial; no se detalla en la información disponible si permite uso comercial sin restricciones.
- Conteo de descargas y likes en cero en el momento de la consulta: la variante es muy reciente y sin validación externa.
- Idiomas soportados no declarados en la model card; el comportamiento multilingüe más allá de la tarea de traducción medida no está verificado.
- Plataforma limitada: solo se documenta vLLM en dos DGX Spark con TP=2 y EP sobre QSFP; no hay recetas para otras topologías.
- Dependencia de una imagen concreta de vLLM (`vllm/vllm-openai:hy41-flash`, build dev) y de la funcionalidad DFly; versiones posteriores pueden no reproducir el mismo comportamiento.
- La configuración de cuantización se movió a `hf_quant_config.json` para evitar el bloqueo de DFly; herramientas que solo lean `config.json` pueden no detectar correctamente la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/atakans/Hy4.1-flash-NVFP4-Engram-FP8
- Base de la cuantización: https://huggingface.co/RadixArk/Hy4.1-flash-NVFP4
- Modelo original: https://huggingface.co/tencent/Hy4.1-flash
- Otra variante NVFP4 con Engram FP8: https://huggingface.co/Xylolabs/Hy4.1-flash-NVFP4
- Receta de despliegue en DGX Spark: https://github.com/atakann/dgx-spark-recipes (ruta `llm/hy4.1-flash-nvfp4-vllm-tp2`)
- Licencia: archivo `LICENSE` del repositorio (tencent-hy-license)
