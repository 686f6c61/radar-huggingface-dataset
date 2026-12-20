# esatapedico/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NVFP4-MTP-GGUF

## Resumen

`esatapedico/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NVFP4-MTP-GGUF` es una familia de cuantizaciones GGUF en formato NVFP4 del modelo `Qwen4-35B-A3B` de Qwen, adaptado por DavidAU como `Turbo-Brilliance V2.0-200x` y reempaquetado por el usuario esatapedico para GPU Blackwell (`sm_120`). Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos, 40 capas, 256 expertos enrutados por capa mas un experto compartido por capa, y una arquitectura hibrida que combina Gated-DeltaNet con Qwen-Sparse-Attention.

La caracteristica diferencial de este empaquetado es que incrusta en el propio GGUF la cabeza de borrador MTP (multi-token prediction) para decodificacion especulativa, una tabla PLE de n-gramas de 10 millones de entradas, un sidecar de vision (`mmproj`) y la plantilla de razonamiento Turbo-Brilliance de DavidAU, que se activa mediante comandos como `{REASON:omni}` o `{REASON:help}` al inicio del primer mensaje. El modelo declara 1 millon de tokens de contexto nativo y soporte multimodal.

La familia se distribuye en seis niveles de precision (`LOW`, `MEDIUM`, `MID-HIGH`, `HIGH`, `VERY-HIGH` y `HIGHEST`) que comparten un backbone de expertos enrutados NVFP4 byte a byte identico de 16,88 GiB, y difieren en la precision del tronco, embeddings, tabla PLE y cabeza MTP. El repositorio ocupa 294,9 GB en total. Es relevante ahora porque permite ejecutar un MoE de 35B con contexto de 1M y vision en GPU Blackwell manteniendo la densidad nativa NVFP4 en los expertos, algo que no es posible con cuantizaciones GGUF convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated-DeltaNet + Qwen-Sparse-Attention, 40 capas, 256 expertos enrutados por capa + 1 experto compartido por capa |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 1M tokens (contexto nativo declarado) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q5_0, Q6_K, Q8_0, IQ4_XS, BF16, F32 (normas, escalas, sesgos y routers) |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + sidecar `mmproj` para vision |

## Arquitectura y entrenamiento

El modelo base `Qwen4-35B-A3B` es un transformer de mezcla de expertos con 40 capas, 256 expertos enrutados por capa y un experto compartido por capa, con 35B parametros totales y 3B activos. La arquitectura combina Gated-DeltaNet (un mecanismo de atencion lineal/SSM) con Qwen-Sparse-Attention, lo que reduce el coste computacional del contexto largo. Incluye una tabla PLE (per-layer token embedding) de n-gramas con 10 millones de entradas, que en BF16 ocupa 38,15 GiB y es obligatoria de cargar, y una cabeza de borrador MTP de una capa para decodificacion especulativa.

El empaquetado de esatapedico mantiene los 120 tensores de expertos enrutados en NVFP4 nativo (16,88 GiB) en todos los niveles, y varia la precision del tronco, embeddings, tabla PLE, cabeza MTP y atencion segun el nivel. Las proyecciones del indexador QSA permanecen en BF16, y las normas, escalas, sesgos y routers en F32. La cabeza MTP va incrustada en cada archivo (`blk.40.nextn.*`) y se habilita en llama.cpp con `--spec-type draft-mtp`. La plantilla de razonamiento Turbo-Brilliance de DavidAU se incrusta en el chat template y admite el parametro `reasoning_effort` con valores `xhigh`, `high`, `low` y `off` (por defecto `high`), asi como la variable de API `default_effort_override`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activable mediante la plantilla Turbo-Brilliance (comandos `{REASON:help}`, `{REASON:omni}` y similares).
- Generacion de codigo y matematicas (se mencionan MMLU y GSM8K como benchmarks medidos en el nivel MID-HIGH).
- Vision multimodal: el modelo incluye una torre de vision nativa que se carga como sidecar `mmproj-Qwen4-35B-A3B-NVFP4.gguf` mediante `--mmproj`.
- Decodificacion especulativa con cabeza MTP incrustada, sin necesidad de un drafter separado.
- Contexto largo de hasta 1M tokens nativo, soportado por la combinacion Gated-DeltaNet + Qwen-Sparse-Attention.
- Capacidades multilingues (etiqueta `multilingual`; el ingles es el idioma principal declarado).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- **Analisis de documentos largos y codigo base completo**: con 1M tokens de contexto nativo y atencion hibrida Gated-DeltaNet + QSA, el modelo puede procesar repositorios enteros o contratos extensos en una sola pasada sin troceado, algo inviable en modelos de 8K-32K.
- **Asistente de codigo en produccion**: el modelo puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y explicacion de errores, aprovechando el modo de razonamiento y la cabeza MTP para reducir latencia en generacion autoregresiva.
- **Aplicaciones multimodales en GPU Blackwell**: con el sidecar `mmproj` cargado via `--mmproj`, el modelo puede describir imagenes, extraer informacion de capturas o diagramas y responder preguntas sobre contenido visual en un unico flujo de texto.
- **Razonamiento de varios pasos con esfuerzo configurable**: la plantilla Turbo-Brilliance permite ajustar `reasoning_effort` entre `off`, `low`, `high` y `xhigh`, de modo que se puede usar `off` para respuestas rapidas en produccion y `xhigh` para tareas de analisis complejo.
- **Despliegue local en estaciones de trabajo con RTX 5090 o similar (sm_120)**: los niveles `LOW` (31,80 GB) y `MEDIUM` (42,89 GB) permiten ejecutar el modelo en una sola GPU consumer de gama alta con NVFP4 nativo, manteniendo los expertos en su densidad original.
- **Servicio de chat multilingue**: el modelo declara soporte multilingue y puede gestionar conversaciones multi-turno con contexto largo, util para atencion al cliente o asistencia tecnica en varios idiomas.
- **Generacion aumentada por recuperacion (RAG) sobre corpus extensos**: la ventana de 1M tokens permite inyectar muchos fragmentos recuperados sin truncar, reduciendo la perdida de contexto en dominios tecnicos o legales.

## Benchmarks y rendimiento

La model card menciona que se midieron perplejidad sobre un payload de texto diverso, y puntuaciones de tareas (MMLU-1000 con letter-logprob y GSM8K-200) en el nivel MID-HIGH con la plantilla Turbo-Brilliance activa. Sin embargo, los valores numericos concretos no aparecen en la informacion proporcionada (la model card se corta antes de mostrarlos y remite a la familia hermana `Qwen4-35B-A3B-NVFP4-MTP-GGUF`). No se han publicado resultados de benchmarks completos en la informacion disponible.

| Benchmark | Resultado | Notas |
|---|---|---|
| Perplejidad | No disponible | Medida por nivel, flags identicos, temp 0 / seed 42 |
| MMLU-1000 (letter-logprob) | No disponible | Medido en MID-HIGH con plantilla activa |
| GSM8K-200 | No disponible | Medido en MID-HIGH con plantilla activa |

## Requisitos de hardware

- **VRAM estimada para inferencia**: depende del nivel elegido. `LOW` ocupa 31,80 GB en disco; `MEDIUM` 42,89 GB; `MID-HIGH` 43,89 GB; `HIGH` 43,36 GB; `VERY-HIGH` 65,55 GB; `HIGHEST` 66,51 GB. A estos tamanos hay que sumar la VRAM de contexto KV y el sidecar de vision (0,90 GB). La tabla PLE es obligatoria de cargar y en BF16 ocupa 38,15 GiB, por lo que no existe un nivel de 16 GB en esta familia.
- **GPU recomendadas**: GPU Blackwell con `sm_120` (por ejemplo, RTX 5090 o B200) para aprovechar NVFP4 nativo. En GPU sin soporte NVFP4, los tensores NVFP4 se de-cuantizan o se ejecutan con menor eficiencia.
- **Cabe en consumer GPU**: los niveles `LOW` (~32 GB) y `MEDIUM` (~43 GB) pueden caber en GPU consumer de gama alta con 32-48 GB de VRAM; los niveles `VERY-HIGH` y `HIGHEST` (~66 GB) requieren GPU profesional o multi-GPU.
- **Opciones de despliegue**: llama.cpp (formato GGUF nativo, con `--spec-type draft-mtp` para la cabeza MTP y `--mmproj` para vision). No se mencionan vLLM, Ollama ni TGI en la informacion proporcionada.
- **Latencia y throughput estimados**: no disponible. La decodificacion especulativa con MTP incrustada esta pensada para reducir latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B Turbo-Brilliance NVFP4 MTP GGUF) | 35B totales / 3B activos | 1M | Apache 2.0 | Hugging Face (GGUF) | NVFP4 nativo, MTP incrustado, vision via mmproj |
| `Qwen/Qwen4-35B-A3B` | 35B totales / 3B activos | 1M | Apache 2.0 | Hugging Face | Modelo base original de Qwen |
| `DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x` | 35B totales / 3B activos | 1M | Apache 2.0 | Hugging Face | Adaptacion con plantilla Turbo-Brilliance, sin cuantizar a NVFP4 |
| `esatapedico/Qwen4-35B-A3B-NVFP4-MTP-GGUF` | 35B totales / 3B activos | 1M | Apache 2.0 | Hugging Face | Familia hermana NVFP4 con tensores byte-identicos; difiere en plantilla y nombre |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- **Sesgos conocidos**: no disponible. Al ser un modelo base de Qwen adaptado, hereda los sesgos del modelo original, pero no se documentan en la informacion proporcionada.
- **Riesgo de alucinacion**: no se aportan evaluaciones especificas; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en modo `reasoning_effort` bajo o `off`.
- **Limitaciones de contexto o idioma**: el ingles es el idioma principal declarado; el soporte multilingue se anuncia pero no se detalla su calidad por idioma. El contexto de 1M tokens es nativo, pero el rendimiento efectivo en ventanas muy largas no esta cuantificado.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial con atribucion. La plantilla Turbo-Brilliance es obra de DavidAU y la model card remite a la seccion de atribucion y procedencia; conviene revisar los terminos de esa plantilla antes de uso comercial.
- **Requisitos de hardware**: NVFP4 requiere GPU Blackwell (`sm_120`) para ejecutarse con eficiencia; en otras GPU el rendimiento puede degradarse. La tabla PLE es obligatoria de cargar y en BF16 ocupa 38,15 GiB, lo que impide niveles por debajo de ~32 GB.
- **Activacion de la plantilla**: el modo de razonamiento no se activa por defecto; hay que insertar el comando `{REASON:...}` al inicio del primer mensaje en un chat nuevo, y reiniciar el chat al cambiar de modo.
- **Cabeza MTP**: requiere `--spec-type draft-mtp` en llama.cpp; sin ese flag la cabeza incrustada no se usa.
- **Vision**: requiere cargar el sidecar `mmproj-Qwen4-35B-A3B-NVFP4.gguf` con `--mmproj`; sin el, el modelo funciona solo como text-generation.
- **Estado del repositorio**: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 20 de diciembre de 2026; es un empaquetado reciente sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/esatapedico/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NVFP4-MTP-GGUF
- Modelo base (DavidAU): https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x
- Modelo base original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Familia hermana NVFP4: https://huggingface.co/esatapedico/Qwen4-35B-A3B-NVFP4-MTP-GGUF
- Sitio del autor del empaquetado: https://www.esatapedico.com
