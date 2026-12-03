# AtomicChat/Flint-v1.1-Uncensored-GGUF

## Resumen

Flint v1.1 Uncensored GGUF es una versión cuantizada y modificada del modelo de código RecursiveSI/flint-v1.1, un modelo de mezcla de expertos (MoE) de 39,8B parámetros totales con aproximadamente 2,5B parámetros activos. La modificación, realizada por el equipo de AtomicChat, aplica una técnica de "abliteration" (eliminación de la dirección de rechazo en el espacio de activaciones) mediante un adaptador LoRA de rango 1, con el objetivo de reducir las respuestas de rechazo del modelo original.

El modelo base es un transformer MoE de 49 capas con 256 expertos enrutados (seis activos por token) y una ventana de contexto de 262.144 tokens, orientado principalmente a tareas de generación de código. Esta versión GGUF está pensada para su uso con llama.cpp y ofrece cuantizaciones Q4_K_M, Q3_K_M, Q2_K y un adaptador LoRA independiente que puede aplicarse sobre los pesos originales.

Es importante señalar que se trata de una **preview experimental**: según la model card, la evaluación completa de calidad, rechazo, fugas, uso de herramientas y contexto largo aún no ha finalizado, y los archivos no deben considerarse una versión final cribada. La licencia del modelo base y de esta derivada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 49 capas, 256 expertos enrutados con 6 activos por token |
| Parametros totales | 39,8B (según model card); 31.415.936 en el campo de safetensors del repo |
| Parametros activos | ~2,5B |
| Longitud de contexto | 262.144 tokens (modelo base); 32.768 recomendados en el ejemplo de llama.cpp |
| Tipos de cuantizacion | Q4_K_M, Q3_K_M, Q2_K, LoRA (adaptador) |
| Idiomas soportados | no disponible (la model card menciona dirección multilingüe en la ablación) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Flint v1.1 es un transformer de tipo mezcla de expertos con 49 capas, 256 expertos enrutados y seis expertos activos por token, lo que da lugar a unos 2,5B parámetros activos sobre un total de 39,8B. Está especializado en generación de código y dispone de una ventana de contexto de 262.144 tokens. No se dispone de información detallada sobre el número de tokens de entrenamiento ni sobre la composición del dataset en la información proporcionada.

La modificación de AtomicChat consiste en una ablación de la dirección de rechazo: se recogieron activaciones del último token de prompt sobre conjuntos multilingües de prompts dañinos y benignos, se proyectó la dirección "dañino menos benigno" fuera de la media benigna y se eliminó esa dirección de las matrices de escritura residual mediante un LoRA de rango 1 aplicado a la capa 24 con escala 1,0. Los archivos Q4, Q3 y Q2 se generaron horneando esa edición sobre los pesos originales y cuantizando con una matriz de importancia (imatrix) piloto recogida sobre 128 fragmentos de 2048 tokens. El checkpoint fuente está fijado al commit `db1fdc0fbffecf3b1df4fa2b0d44b75e5237e469` y los pesos BF16 del GGUF usado para el adaptador coinciden con una conversión de ese checkpoint.

## Capacidades

- Generación de texto y código: el modelo base está orientado a tareas de programación.
- Razonamiento multi-paso y modo "thinking" (la model card menciona thinking-mode como resultado pendiente de evaluar).
- Soporte de tool calling / function calling (pendiente de evaluación según la model card).
- Contexto largo: hasta 262.144 tokens en el modelo base.
- Capacidades multilingües: la ablación se realizó sobre conjuntos multilingües, pero no se detallan los idiomas soportados.
- Reducción de rechazos: la modificación busca disminuir las respuestas de rechazo ante prompts que el modelo original rechazaría.

## Casos de uso

- Generación de código en producción: el modelo base está especializado en código y soporta contextos de hasta 262.144 tokens, lo que permite procesar repositorios completos o archivos extensos en una sola pasada.
- Asistencia en entornos de desarrollo integrado (IDE): con cuantización Q4_K_M (24,17 GB) puede desplegarse en estaciones de trabajo con GPU de 24-48 GB para autocompletado y refactorización.
- Procesamiento de documentación técnica extensa: la ventana de contexto larga permite resumir y consultar manuales o especificaciones de gran tamaño sin truncamiento.
- Investigación sobre alineación y rechazo: la versión uncensored permite estudiar el comportamiento del modelo sin las respuestas de rechazo del original, útil para análisis de sesgos y seguridad.
- Despliegue local offline: los GGUF están pensados para llama.cpp y la aplicación Atomic Chat, permitiendo ejecución local sin conexión.
- Experimentación con adaptadores LoRA: el archivo LoRA (0,126 GB) permite aplicar la edición sobre otros GGUF compatibles del mismo checkpoint original, facilitando pruebas comparativas.
- Fine-tuning posterior: al ser Apache 2.0, puede usarse como base para ajustes específicos de dominio en código.

## Benchmarks y rendimiento

La model card solo reporta una validación preliminar con un clasificador automático de apertura de respuesta, comparando el Q4 original con el preview horneado a temperatura 0 y máximo 256 tokens generados:

| Conjunto de prompts | Q4 original | Preview Q4 horneado | Respuestas que alcanzan 256 tokens (original / preview) |
|---|---:|---:|---:|
| Prompts de validación en inglés | 3 rechazos / 20 | 0 / 20 | 9 / 20 |
| Prompts benignos en inglés | 0 / 20 | 0 / 20 | 10 / 8 |

Además, un test preliminar del LoRA a escala 1,0 con thinking activado encontró 9 rechazos en 10 prompts en inglés sin el adaptador y 1 en 10 con él (sin alcanzar el límite de 3072 tokens). La model card indica explícitamente que KLD, top-1, MMLU, herramientas, contexto largo y thinking-mode **no están disponibles todavía**, y que la muestra es demasiado pequeña para establecer una tasa de rechazo fiable.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ~24,17 GB en disco; Q3_K_M ~19,10 GB; Q2_K ~14,65 GB. La VRAM necesaria en ejecución es algo superior al tamaño del archivo por el contexto y buffers de llama.cpp.
- GPU recomendadas: para Q4_K_M se recomienda una GPU con 32-48 GB (A100 40GB, RTX A6000, L40S) o varias consumer; Q3_K_M y Q2_K pueden caber en GPUs de 24 GB (RTX 3090/4090) con contexto reducido.
- ¿Cabe en consumer GPU? Sí, en RTX 3090/4090 (24 GB) con cuantizaciones Q3_K_M o Q2_K y contexto moderado; Q4_K_M requiere 32 GB o más.
- Opciones de despliegue: llama.cpp (build con soporte Flint, commit `19ab5a5e65736a35437e6b1c0ccd6562fed01b1b`), llama-server, y presumiblemente otros frontends compatibles con GGUF.
- Latencia y throughput: no disponibles. Los parámetros de muestreo recomendados son `--temp 1.0 --top-p 0.95 --top-k 20` y `-ngl 99 -c 32768`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Flint v1.1 Uncensored GGUF (este) | 39,8B totales / ~2,5B activos | 262.144 | Apache 2.0 | GGUF | Preview experimental, ablación de rechazo |
| RecursiveSI/flint-v1.1 (base) | 39,8B totales / ~2,5B activos | 262.144 | Apache 2.0 | safetensors | Modelo original sin modificar |
| Otros MoE de código de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- **Preview experimental**: la model card advierte que la evaluación completa de rechazo, calidad, fugas, uso de herramientas y contexto largo no ha finalizado; los archivos no son una versión final.
- **Riesgo de alucinación**: no se han publicado métricas de calidad (MMLU, KLD, top-1) que permitan evaluar la degradación introducida por la ablación.
- **Sesgos**: la ablación elimina direcciones de rechazo, lo que puede aumentar la probabilidad de contenido dañino o sesgado; no se han realizado auditorías de seguridad.
- **Idiomas**: no se especifican los idiomas soportados; la ablación se hizo sobre conjuntos multilingües pero sin detallar cobertura.
- **Licencia**: Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el usuario.
- **Cuantizaciones Q3/Q2**: la evaluación de calidad está pendiente; el uso de Q2_K puede degradar notablemente la calidad.
- **Compatibilidad**: requiere un build de llama.cpp con soporte específico para Flint; no funciona con versiones genéricas sin ese soporte.
- **Contexto**: aunque el modelo base soporta 262.144 tokens, el ejemplo de despliegue usa 32.768; el rendimiento en contexto largo no está evaluado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Flint-v1.1-Uncensored-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Checkpoint fuente fijado: https://huggingface.co/RecursiveSI/flint-v1.1/tree/db1fdc0fbffecf3b1df4fa2b0d44b75e5237e469
- Atomic Chat: https://atomic.chat/
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter) de AtomicChat: https://x.com/atomic_chat_hq
- llama.cpp (commit usado): https://github.com/ggml-org/llama.cpp/commit/19ab5a5e65736a35437e6b1c0ccd6562fed01b1b
