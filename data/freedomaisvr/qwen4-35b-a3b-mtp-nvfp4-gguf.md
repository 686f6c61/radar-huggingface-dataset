# FreedomAISVR/Qwen4-35B-A3B-MTP-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-MTP-NVFP4-GGUF es una cuantización en formato NVFP4 (FP4 de NVIDIA Blackwell) del modelo multimodal Qwen4-35B-A3B, publicada por FreedomAISVR para su uso con llama.cpp. El modelo base es un transformer de arquitectura MoE (Mixture of Experts) desarrollado por Qwen, con 35.000 millones de parámetros de los cuales se activan 3.000 millones por token, más 20.000 millones adicionales en embeddings n-gram y 2.000 millones en Multi-Token Prediction (MTP). Los metadatos del Hub cifran el total de pesos residentes en 56.376.691.111 parámetros.

La relevancia de esta ficha radica en que el archivo cuantizado ocupa 42,56 GB (6,0377 bits por peso) frente a los 113,6 GB del original en bf16, lo que permite ejecutar un modelo de ~57B parámetros en GPUs de consumo con 16 GB o más de VRAM mediante offload de expertos a RAM del sistema. El formato NVFP4 está diseñado específicamente para los tensor cores FP4 de las GPUs Blackwell (RTX 50), con valores E2M1 de 4 bits y una escala E4M3 por cada 16 valores, más una escala FP32 por tensor.

El modelo soporta entrada de imagen y texto (pipeline image-text-to-text) con un proyector visual F16 separado, y está orientado a conversación, razonamiento y despliegue en producción con llama.cpp. Su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4exp`) con Multi-Token Prediction (MTP) y proyector visual |
| Parametros totales | 56.376.691.111 (35B activados + 20B embedding n-gram + 2B MTP) |
| Parametros activos | 3B |
| Longitud de contexto | 128K (verificado en benchmarks a 131.072 tokens) |
| Tipos de cuantizacion | NVFP4 (6,0377 BPW), Q8_0 para embeddings y tensores 1-D, F32 para escalas complementarias, F16 para el proyector visual |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivo mmproj F16 para visión |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token, a los que se suman 20.000 millones de parámetros en un embedding n-gram y 2.000 millones en módulos de Multi-Token Prediction (MTP). La arquitectura interna identificada en el GGUF es `qwen4exp`, que incluye mecanismos de atención con selección QSA (Qwen Sparse Attention) y una convolución PLE (Positional Layer Embedding) gestionada mediante `ggml_conv_2d_dw_direct`. El modelo es multimodal: incorpora un proyector visual de arquitectura `clip` con `qwen3vl_merger` que procesa imágenes y las proyecta al espacio del modelo de lenguaje.

La cuantización NVFP4 convierte todos los tensores de pesos (no solo los expertos, a diferencia de los formatos MoE-mixtos), generando 551 tensores NVFP4 y 551 tensores complementarios `.scale` en F32 que el loader aplica durante la matmul. Los embeddings (`token_embd`, `per_layer_token_embd`) y los tensores 1-D permanecen en Q8_0 porque `GET_ROWS` no puede aplicar una escala. La convención de escala es `amax/2688` global por tensor (compatible con ModelOpt) con escalas de bloque E4M3. La generación fue 1 (recuantizado desde un intermedio Q8_0). Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Razonamiento y matemáticas (capacidades inferidas del modelo base Qwen4, sin datos específicos de benchmarks).
- Generación de código y soporte de tool calling / function calling (capacidad estándar de la familia Qwen, no verificada en la información disponible).
- Comprensión de imágenes (pipeline image-text-to-text) mediante el proyector visual F16 separado.
- Multi-Token Prediction (MTP) para decodificación especulativa: incluye 6 tensores `blk.40.nextn.*` que permiten predecir varios tokens por paso.
- Capacidades de agente y razonamiento multi-paso (inferidas del modelo base, no verificadas en la información disponible).
- Modo de pensamiento (thinking mode) no confirmado en la información disponible.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.

## Casos de uso

- **Atención al cliente automatizada**: el modelo puede gestionar conversaciones multi-turno con ventana de 128K tokens, lo que permite mantener historiales extensos y contexto de cliente sin truncar. Su licencia Apache 2.0 facilita el despliegue comercial.
- **Análisis de documentos con imágenes**: al soportar image-text-to-text, puede procesar capturas de pantalla, formularios escaneados o diagramas junto con texto, integrándose en pipelines de extracción de información.
- **Generación de código en producción**: con tool calling y una ventana de 128K, puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o asistencia en refactorización, siempre que se valide la salida.
- **Agentes autónomos multi-paso**: la combinación de MoE (3B activos, bajo coste por token), MTP (decodificación especulativa) y 128K de contexto lo hace adecuado para agentes que encadenan llamadas a herramientas y razonamiento extendido.
- **Despliegue en estaciones de trabajo con GPU Blackwell de 24 GB o más**: el formato NVFP4 aprovecha los tensor cores FP4 para maximizar throughput en GPUs RTX 50, con el modelo completo o casi completo residente en VRAM.
- **Prototipado e investigación en entornos con VRAM limitada**: en GPUs de 16 GB (RTX 5060 Ti) puede ejecutarse con `-ncmoe` para offload de expertos a RAM, permitiendo experimentar con un modelo de ~57B parámetros en hardware de consumo.
- **Traducción y asistencia bilingüe inglés-chino**: el soporte nativo de en y zh lo hace adecuado para tareas de traducción y atención bilingüe, aunque no cubre otros idiomas.

## Benchmarks y rendimiento

Mediciones en RTX 5060 Ti 16 GB (16.311 MiB), Ryzen 7 5700X, 64 GB DDR4-3800, `-fa on`, KV cache q8_0, `-np 1`, contexto 128K con `-ncmoe 20`:

| Metrica | Build antiguo `c3e91d61` (4 dic) | Build nuevo `279ba5e9` (9 dic), r=2 |
|---|---|---|
| Prefill pp512 | 584,44 t/s | 585,16 ± 2,4 t/s |
| Decode tg128 | 29,10 t/s | 42,31 ± 0,03 t/s (+45%) |

Barrido de `-ncmoe` a 128K de contexto (medido sobre el hermano MXFP4_MOE, misma geometría):

| `-ncmoe` | Prefill pp512 | Decode tg128 |
|---|---|---|
| 36 | 392,71 t/s | 18,40 t/s |
| 30 | 533,30 t/s | 24,55 t/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos numéricos son de throughput en llama.cpp.

## Requisitos de hardware

- **VRAM estimada**: el archivo NVFP4 ocupa 42,56 GB; el proyector visual F16 añade 0,90 GB. Con offload de expertos (`-ncmoe`) puede ejecutarse en 16 GB de VRAM dejando parte de los pesos en RAM del sistema.
- **GPU recomendadas**: Blackwell (RTX 50 series) con 24 GB o más es el objetivo previsto para aprovechar los tensor cores FP4. En RTX 5060 Ti 16 GB funciona con `-ncmoe` pero la ventaja FP4 se pierde en gran medida porque la mayoría de pesos residen en RAM.
- **Compatibilidad con consumer GPU**: sí, en RTX 5060 Ti 16 GB con offload de expertos; en GPUs Ada/Ampere/AMD/Intel carga por rutas CPU/Vulkan genéricas sin aceleración FP4, donde MXFP4_MOE es la opción recomendada.
- **Opciones de despliegue**: llama.cpp (obligatorio build de 2026-12-04 o posterior con soporte de escalas complementarias NVFP4; commit verificado `c3e91d61`, y se recomienda 2026-12-11 o posterior para el rendimiento de 42 t/s). No se mencionan vLLM, TGI ni Ollama.
- **Latencia y throughput**: 42,31 t/s de decode y 585 t/s de prefill a 128K en RTX 5060 Ti 16 GB con build reciente. El rendimiento varía significativamente con la presión de RAM del host (observado entre 29,10 y 42,31 t/s según carga).
- **Requisito crítico**: los archivos incluyen 551 tensores `.scale` F32 complementarios; un build de llama.cpp que ignore `qwen4exp` o estas escalas decodificará los pesos 2688× demasiado pequeños (ruido puro, sin mensaje de error).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MTP-NVFP4-GGUF (este) | 56,4B (3B activos) | 128K | NVFP4 GGUF, 42,56 GB | Apache 2.0 | Requiere Blackwell para ventaja FP4; build llama.cpp ≥ 2026-12-04 |
| Qwen4-35B-A3B-MTP-MXFP4-MOE-GGUF | 56,4B (3B activos) | 128K | MXFP4_MOE GGUF, 42,44 GB | Apache 2.0 | Portable a cualquier backend; mismo rendimiento a 16 GB (42,71 t/s) |
| Qwen4-35B-A3B (base, bf16) | 56,4B (3B activos) | 128K | safetensors, 113,6 GB | Apache 2.0 | Requiere hardware de datacenter; sin cuantizar |

No se dispone de datos de benchmarks de calidad para comparar rendimiento entre estas variantes; la comparativa se limita a formato, tamaño y throughput medido en llama.cpp.

## Limitaciones y advertencias

- **Requisito estricto de build de llama.cpp**: los archivos llevan 551 tensores `<name>.scale` F32 complementarios. Un build que no soporte `qwen4exp` o ignore estas escalas decodifica los pesos 2688× demasiado pequeños, produciendo ruido sin error. Usar build de 2026-12-04 o posterior; verificado `c3e91d61`, recomendado 2026-12-11 o posterior.
- **Rendimiento dependiente de la carga del host**: el mismo modelo y configuración se ha medido entre 29,10 y 42,31 t/s según la presión de RAM del sistema. Ejecutar benchmarks de uno en uno.
- **Ventaja FP4 limitada en VRAM baja**: en GPUs de 16 GB la mayoría de expertos residen en RAM del sistema, por lo que la aceleración FP4 se pierde en gran medida; el archivo no es más pequeño que MXFP4_MOE (42,56 vs 42,44 GB).
- **Idiomas limitados**: solo inglés y chino; no hay soporte declarado para español ni otros idiomas.
- **Riesgo de alucinación**: no se han publicado evaluaciones de calidad ni tasas de alucinación; el uso en producción requiere validación empírica.
- **Sesgos conocidos**: no disponibles en la información proporcionada.
- **MTP con pesos anteriores al 7 de diciembre**: los 6 tensores `blk.40.nextn.*` incluidos son de pesos previos al 7 de diciembre de 2026; consultar la sección MTP de la model card para caveats.
- **Recuantización**: la generación fue 1 (recuantizado desde un intermedio Q8_0), lo que puede introducir pérdida adicional de precisión frente a una cuantización directa desde bf16.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo base debe cumplir también su propia licencia.

## Enlaces

- Hugging Face: https://huggingface.co/FreedomAISVR/Qwen4-35B-A3B-MTP-NVFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MXFP4_MOE: https://huggingface.co/FreedomAISVR/Qwen4-35B-A3B-MTP-MXFP4-MOE-GGUF
- Perfil del autor: https://huggingface.co/FreedomAISVR
