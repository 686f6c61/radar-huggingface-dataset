# gizai/Inkling-2-Mini-Gizlang-Q4

## Resumen

Inkling-2-Mini-Gizlang-Q4 es una cuantización en 4 bits (formato codebook `cb4` de Vok, con tamaño de grupo 128) del modelo multimodal Inkling-2-Mini de Thinking Machines, publicada por el usuario gizai en Hugging Face. Se distribuye como un repositorio de 15,5 GB que empaqueta los pesos cuantizados del modelo de lenguaje (14,48 GB), un encoder de visión ViT (636,6 MB), un drafter especulativo DFlash-2 (420,6 MB) y los ficheros de tokenizador y configuración (11 MB).

El modelo subyacente es un transformer con arquitectura MoE y mecanismo de bucles (*looped transformer*), con 26,4 mil millones de pesos totales de los que 3,4 mil millones se activan por token. La model card declara soporte de visión y texto, ventana de contexto configurable hasta 65.536 tokens en GPUs de 24 GB, y compatibilidad con APIs OpenAI, Anthropic nativo y MCP a través del motor local Vok (versión mínima 0.4.6).

La relevancia práctica de esta ficha es acotada pero clara: el repositorio no es directamente cargable con `transformers`, vLLM, SGLang ni llama.cpp, sino solo mediante Vok. Su interés radica en servir un MoE de 26,4 B con visión y decodificación especulativa integrada en una GPU de consumo de 24 GB (RTX 4090/5090) con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con looped transformer (según tags del repositorio) |
| Parametros totales | 26,4 mil millones (26,4 B) |
| Parametros activos | 3,4 mil millones (3,4 B) por token |
| Longitud de contexto | Hasta 65.536 tokens (configuración recomendada en 24 GB); 32.768 en 32 GiB AMD; 16.384 en 16 GB NVIDIA |
| Tipos de cuantizacion | Vok 4-bit codebook (`cb4`, group size 128) |
| Idiomas soportados | Inglés, chino, coreano, japonés y multilingüe |
| Licencia | Apache-2.0 (pesos, drafter y toolchain) |
| Formato de pesos | safetensors con layout Vok (`vok-sh/Inkling-2-Mini-Vok-Q4`, rama `cb4`) |

Datos adicionales del repositorio: ID `gizai/Inkling-2-Mini-Gizlang-Q4`, tamaño del repo 15,5 GB, 204 descargas, 0 likes, creado el 2026-12-07 y actualizado el 2026-12-31. Los metadatos del Hub indican 13.716.787.584 parámetros en los pesos completos, cifra que no coincide con los 26,4 B declarados en la model card; no hay explicación publicada de esa discrepancia.

## Arquitectura y entrenamiento

La información disponible describe un modelo de tipo *mixture of experts* con sparsity elevada (26,4 B totales, 3,4 B activos, es decir, aproximadamente un 13 % de los parámetros por token) y una variante de transformer con bucles (*looped transformer*), según las etiquetas del repositorio. El pipeline declarado es `image-text-to-text`, con un ViT que se carga bajo demanda (`visual.safetensors`) y puede desactivarse con `--no-vision`.

Incorpora un drafter de bloques DFlash-2 (`incoai/Inkling-2-Mini-DFlash2`, 420,6 MB) para decodificación especulativa: el drafter propone tokens y el modelo principal los verifica. El repositorio también soporta un parámetro `reasoning_effort` en las peticiones (nivel "medium" en el ejemplo de la model card), lo que indica un modo de razonamiento configurable, presumiblemente asociado a etiquetas think, aunque la model card no detalla su funcionamiento interno. No se publican en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni detalles del proceso de cuantización más allá del esquema `cb4` con tamaño de grupo 128.

## Capacidades

- Generación de texto y razonamiento, con nivel de esfuerzo configurable mediante `reasoning_effort`.
- Comprensión de imágenes y texto conjuntamente (vision-language), con encoder ViT separable y opción de modo texto puro.
- Capacidades multilingües: inglés, chino, coreano, japonés y etiqueta general "multilingual".
- Cumplimiento de la API OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`).
- API nativa de Anthropic (`/v1/messages`), con instrucciones para conectar Claude Code.
- Soporte de MCP (Model Context Protocol) en el endpoint `/mcp`.
- Decodificación especulativa mediante drafter DFlash-2 integrado (`--draft block` por defecto).
- Gestión de VRAM en caliente: `/v1/sleep` y `/v1/wake` en Linux CUDA y `/api/models/unload` en cualquier sistema.
- Atención multi-slot para concurrencia (parámetro `--slots`, hasta 8 en 24 GB).
- No se menciona soporte de audio, ni de *tool calling* explícito fuera de MCP y de las APIs compatibles.

## Casos de uso

- Asistentes de chat con imágenes para escritorio local: el modelo unifica texto y visión en un único servidor Vok con API OpenAI, y el ViT puede descargarse para liberar memoria cuando solo se necesita texto mediante `--no-vision`.
- Atención al cliente automatizada: con ventana de 65.536 tokens en 24 GB y 8 slots de concurrencia (`--slots 8 --context 65536`), permite gestionar conversaciones multi-turno con historial largo sin truncar el contexto.
- Integración en Claude Code: el soporte nativo de la API Anthropic (`vok connect claude`) permite usar el modelo como backend local de un agente de código sin salir del equipo.
- Orquestación de herramientas mediante MCP: el endpoint `/mcp` permite conectar el modelo a servidores de herramientas locales para tareas de automatización, consulta de ficheros o acceso a bases de datos.
- Análisis de documentos con imágenes: capturas de pantalla, diagramas o facturas se procesan conjuntamente con texto mediante el encoder ViT incluido, útil en flujos de extracción de información en local.
- Serving concurrente en un solo equipo: con 8 slots en una RTX 4090 o 5090 y el drafter activado, puede atender varias peticiones simultáneas en un entorno de desarrollo; a partir de concurrencia 8 la model card recomienda `--drafts 0`.
- Despliegue en placas semejantes a servidor pequeño: la model card cita Strix Halo con 32 GiB y ROCm con `--slots 4 --context 32768 --kv 4` como configuración verificada, útil para prototipos fuera de GPUs NVIDIA.
- Gestión dinámica de VRAM en equipos compartidos: `/v1/sleep` y `/v1/wake` permiten descargar el modelo durante tareas que necesiten la GPU (por ejemplo, entrenamiento o renders) y recuperarlo después.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explícitamente que VokBench no tiene aún ninguna ejecución registrada de este modelo ("No VokBench run of this model yet"), y que se midieron algunos datos antes de VokBench a una única petición con `temperature=0`, pero dichos datos no aparecen en la información proporcionada. No hay cifras de MMLU, HumanEval, GSM8K ni de velocidad (tokens/s) verificables.

## Requisitos de hardware

- VRAM recomendada: 24 GB (verificado por el autor en RTX 4090 y Strix Halo con 32 GiB o más).
- Ajuste tenso: 16 GB en NVIDIA sin pantalla conectada, con `--kv 4 --reserve 0 --slots 2 --context 16384`; el propio autor advierte que `--reserve 0` puede provocar OOM si el compositor de escritorio comparte la GPU.
- GPUs verificadas o reportadas por usuarios: RTX 5090, RTX 4090, RTX PRO 6000, H100, Strix Halo, RTX 5080, GTX 1080 Ti, RX 9070 XT, RX 6800, RTX 5060 Ti, RTX 3080 Ti, RTX 3060, A10, DGX Spark y M4 Pro.
- GPUs en uso diario sin ejecución pública: RTX 3090, RTX 4070 Ti SUPER, RTX 4080. Sin probar: RTX 5070 y 5070 Ti, RTX 4060 y 4070, RTX 3070 y 3080, RTX 20, GTX 16, A100, H200, B200, RX 9070, RX 7000, RX 6000, MI300X y Apple M1 a M5 salvo M4 Pro.
- No soportado aún: Intel Arc y Windows on ARM. Alpine Linux e Intel Mac usan solo CPU.
- Opciones de despliegue: únicamente el motor Vok (`vok >= 0.4.6`, Apache-2.0), disponible para Linux x86-64 y ARM64, macOS (Apple Silicon e Intel) y Windows x64. No es cargable directamente por `transformers`, vLLM, SGLang ni llama.cpp.
- Latencia y throughput: no hay cifras publicadas; la model card no incluye mediciones de tokens por segundo en la información disponible.

## Comparativa con modelos similares

No hay datos de rendimiento del modelo que permitan una comparativa cuantitativa. La única referencia disponible es el propio modelo base sin cuantizar:

| Modelo | Parámetros | Activos | Contexto | Cuantización | Licencia | Motor de ejecución |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-Gizlang-Q4 | 26,4 B | 3,4 B | Hasta 65.536 tokens | cb4 (4 bits) | Apache-2.0 | Solo Vok |
| thinkingmachines/Inkling-2-Mini | 26,4 B | 3,4 B | No disponible | Pesos originales | No disponible en la información | No disponible |
| incoai/Inkling-2-Mini-DFlash2 | Drafter DFlash-2 (420,6 MB) | No aplica | No disponible | No disponible | No disponible | Vok (integrado) |

Los metadatos del Hub registran 13.716.787.584 parámetros en los pesos del repositorio, frente a los 26,4 B declarados por la model card; esa diferencia no está explicada y conviene verificarla antes de dimensionar el despliegue.

## Limitaciones y advertencias

- El repositorio solo se ejecuta con Vok (`vok >= 0.4.6`); no es cargable con `transformers`, vLLM, SGLang ni llama.cpp, lo que lo excluye de la mayoría de pipelines estándar sin adaptación.
- Discrepancia no resuelta entre los 26,4 B declarados en la model card y los 13.716.787.584 parámetros de los metadatos del Hub; no hay aclaración publicada.
- Sin benchmarks publicados ni ejecuciones en VokBench: no existe evidencia pública de calidad frente a modelos comparables.
- La cuantización `cb4` de 4 bits implica una pérdida de precisión no cuantificada en la información disponible.
- El ajuste en 16 GB requiere `--reserve 0` y puede fallar por OOM si el escritorio comparte GPU.
- A partir de concurrencia 8 la model card recomienda desactivar el drafter (`--drafts 0`), lo que reduce la velocidad de decodificación.
- Idiomas soportados declarados: inglés, chino, coreano y japonés; no se menciona el español ni otros idiomas europeos, por lo que su rendimiento en castellano no está verificado.
- La model card no detalla sesgos, tasa de alucinación ni límites de seguridad; hay que asumir los del modelo base, no documentados aquí.
- Licencia Apache-2.0 en pesos, drafter y toolchain, sin restricciones comerciales publicadas.
- Las diferencias entre el repo de gizai y `vok-sh/Inkling-2-Mini-Vok-Q4` (referenciado en la model card) no están explicadas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Inkling-2-Mini-Gizlang-Q4
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DFlash-2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Repositorio Vok: https://github.com/vok-sh/vok
- Documentación del formato de pesos Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Descarga de paquetes y sumas SHA-256: https://vok.sh/packages
- Releases de Vok: https://github.com/vok-sh/vok/releases/latest
- VokBench: https://bench.vok.sh/llm
- Envío de resultados a VokBench: https://bench.vok.sh/submit
- Issue tracker de Vok: https://github.com/vok-sh/vok/issues
- Incidencia de Intel Arc: https://github.com/vok-sh/vok/issues/14
