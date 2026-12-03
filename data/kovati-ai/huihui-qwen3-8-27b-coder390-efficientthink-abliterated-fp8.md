# kovati-ai/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated-FP8

## Resumen

Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated-FP8 es una cuantización block-wise en FP8 (e4m3) del modelo huihui-ai/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated, publicado por el usuario kovati-ai. El modelo base es a su vez una versión "abliterated" (sin rechazos) del finetune nerkyor/Qwen3.8-27B-Coder390-EfficientThink, construido sobre la familia Qwen3.8 de 27B parámetros. Esta ficha describe exclusivamente el checkpoint FP8, que reduce el peso de 52 GB en BF16 a 30,9 GB manteniendo el mismo conjunto de capas sin cuantizar que el Qwen3.8-27B-FP8 oficial.

El interés principal de esta versión es práctico: permite desplegar un modelo de 27B con ventana de contexto de 131.072 tokens en GPUs Ampere (RTX 30xx, A-series) mediante la ruta Marlin FP8 de vLLM, algo que la cuantización dinámica `--quantization fp8` no consigue por la forma de las proyecciones Gated DeltaNet. Incluye una torre de visión (pipeline image-text-to-text) y capa MTP, y conserva la licencia Apache-2.0 del modelo fuente.

Se trata de un modelo orientado a código y razonamiento con modo "thinking" eficiente, sin censura de rechazos, lo que exige controles de seguridad propios en cualquier despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención Gated DeltaNet (linear attention) y capa MTP; incluye torre de visión |
| Parametros totales | 27.781.427.952 (27,78B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (según ejemplo de despliegue de vLLM) |
| Tipos de cuantizacion | FP8 e4m3 block-wise 128×128, escalas de activación dinámicas; capas selectivas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8 + BF16 mixto), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo abliterated de huihui-ai, que a su vez deriva del finetune Coder390 de nerkyor sobre Qwen3.8-27B. La arquitectura combina capas de atención estándar con proyecciones Gated DeltaNet (`linear_attn.in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), una torre de visión y una capa MTP (multi-token prediction). El proceso de cuantización afecta a 407 tensores: `q/k/v/o_proj`, `linear_attn.in_proj_qkv`, `in_proj_z`, `out_proj` y `mlp.gate/up/down_proj` en las 64 capas del decodificador y en la capa MTP. Se mantienen en BF16 `linear_attn.in_proj_a/b`, `conv1d`, `A_log`, `dt_bias`, todas las normalizaciones, `embed_tokens`, `lm_head`, la `fc` de MTP y la torre de visión completa.

La cuantización es weight-only, sin calibración: cada bloque de 128×128 se redondea con `scale = block_absmax / 448` y las activaciones se escalan dinámicamente en tiempo de ejecución. El error relativo de pesos es ‖W − Ŵ‖ / ‖W‖ ≈ 0,026 (peor tensor 0,0265). El `quantization_config` se copia literalmente del Qwen3.8-27B-FP8 oficial, incluyendo `modules_to_not_convert`, y se verificaron nombres, dtypes y formas de todos los tensores. El script de conversión (`convert-fp8-block.py`, solo CPU, sin datos de calibración) tarda unos 12 minutos en 16 hilos de CPU. No se detallan en la información disponible los datos de entrenamiento del modelo fuente (número de tokens, composición del dataset, uso de RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento con modo "thinking" eficiente (etiquetas think), con parser de razonamiento `qwen3` en vLLM.
- Generación de código, con soporte específico de tool calling mediante el parser `qwen3_coder`.
- Entrada de imágenes: pipeline image-text-to-text con torre de visión incluida (activable omitiendo `--language-model-only`).
- Capacidades matemáticas y aritméticas (verificadas en la sanity check del autor junto con código y explicaciones breves).
- Soporte de tool calling / function calling integrado en vLLM con `--enable-auto-tool-choice`.
- Compatible con despliegue en endpoints (`endpoints_compatible` en los tags).
- Modelo abliterated: no presenta rechazos ante peticiones que el original declinaría.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Generación de código en producción: el modelo soporta tool calling con el parser `qwen3_coder` y puede integrarse en pipelines de CI/CD o asistentes de IDE que necesiten invocar funciones y editar ficheros, con contexto de 131k tokens para repositorios medianos.
- Despliegue en GPUs Ampere de gama profesional: gracias a la ruta Marlin FP8 de vLLM, un clúster de 4× RTX A5500 24 GB puede servir el modelo con TP=2 y PP=2, algo imposible con la cuantización dinámica estándar por el tamaño de las proyecciones Gated DeltaNet.
- Asistente de análisis de documentos largos: la ventana de 131k tokens permite procesar informes, contratos o bases de código extensas en una sola pasada, con caché KV de hasta 184k tokens en TP=2.
- Procesamiento de capturas y diagramas: al conservar la torre de visión, puede extraer texto de imágenes, interpretar diagramas de arquitectura o revisar interfaces en flujos de documentación técnica.
- Investigación sobre alineación y seguridad: al ser un modelo abliterated, sirve como referencia para estudiar el comportamiento sin rechazos y diseñar capas de filtrado propias en aplicaciones de investigación.
- Razonamiento multi-paso con modo thinking: útil en tareas de depuración compleja o planificación de refactorizaciones donde conviene exponer la cadena de razonamiento al usuario.
- Servicio de chat técnico interno: con throughput de ~41 tok/s por petición en TP=2 y soporte de prefix caching, adecuado para equipos pequeños de desarrollo que necesiten un asistente privado autoalojado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ejecutó ninguna suite de benchmarks sobre este checkpoint.

Los únicos datos de rendimiento publicados son de despliegue en 4× RTX A5500 24 GB con vLLM 0.23.0:

| Configuración | Pesos / GPU | Caché KV | Decode, 1 petición |
|---|---|---|---|
| TP=2, un par NVLink, `--gpu-memory-utilization 0.92` | 14,3 GiB | 184k tokens | ~41 tok/s |
| TP=2 × PP=2, cuatro GPUs, `0.82` | 7,2 GiB | 608k tokens | ~41 tok/s |
| BF16 fuente, TP=2 × PP=2, mismas GPUs | ~13,5 GiB | — | ~24 tok/s |

## Requisitos de hardware

- VRAM estimada: 30,9 GB de pesos en FP8; con TP=2 en GPUs de 24 GB cada una se usan 14,3 GiB por GPU a `--gpu-memory-utilization 0.92`.
- GPU recomendadas: 4× RTX A5500 24 GB (probado); cualquier GPU Ampere (SM 8.6) o superior con soporte Marlin FP8; GPUs con FP8 nativo (Hopper, Ada) también pueden servirlo.
- Cabe en consumer GPU: no en una sola tarjeta de 24 GB con contexto completo; con TP=2 en dos RTX 3090/4090 de 24 GB es viable (el autor advierte que a `0.84` de utilización el contexto de 131k no cabe y hay que bajar a 98.304 tokens).
- Opciones de despliegue: vLLM (probado, kernel `MarlinFP8ScaledMMLinearKernel`), transformers; llama.cpp/Ollama no están documentados para este checkpoint FP8.
- Latencia y throughput: ~41 tok/s en decodificación con una petición en TP=2, frente a ~24 tok/s del BF16 fuente en las mismas GPUs.
- Nota de configuración: no pasar `--quantization` a vLLM; se lee de `config.json`. Usar `--language-model-only` para omitir la torre de visión y ahorrar memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (kovati-ai, FP8) | 27,78B | 131.072 | FP8 e4m3 block-wise | Apache-2.0 | Hugging Face, vLLM |
| huihui-ai/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated (BF16) | 27,78B | no disponible | BF16 | Apache-2.0 | Hugging Face, transformers |
| Qwen3.8-27B-FP8 oficial | 27B (aprox.) | no disponible | FP8 e4m3 block-wise | Apache-2.0 (según fuente) | Hugging Face, vLLM |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estos modelos. La diferencia documentada es de formato y velocidad de decodificación: el FP8 alcanza ~41 tok/s frente a ~24 tok/s del BF16 en el mismo hardware.

## Limitaciones y advertencias

- Modelo abliterated: el comportamiento de rechazo ha sido eliminado, por lo que cumplirá peticiones que el modelo original declinaría. La responsabilidad de filtrado y uso recae en el desplegador.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; como todo modelo generativo, puede producir código o afirmaciones incorrectas, especialmente en contextos largos.
- Sin benchmarks: la calidad es la del modelo fuente menos el redondeo FP8 (error relativo ≈ 0,026); no hay mediciones objetivas que la respalden.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe uniforme.
- Contexto: 131k tokens solo caben con suficiente VRAM; a `--gpu-memory-utilization 0.84` en TP=2 hay que reducir a 98.304 tokens.
- Compatibilidad limitada a vLLM con kernel Marlin en GPUs sin FP8 nativo; otros runtimes (llama.cpp, Ollama) no están documentados.
- La cuantización la realiza Kovati, no huihui-ai; los problemas del conversion FP8 deben reportarse al repositorio de Kovati, no upstream.
- Licencia Apache-2.0 permite uso comercial, pero las advertencias de uso del modelo original siguen aplicando sin cambios.

## Enlaces

- Checkpoint FP8: https://huggingface.co/kovati-ai/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated-FP8
- Modelo base abliterated (BF16): https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated
- Revisión del modelo base usada: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated/commit/14c13fcf593d692a5b96f29afecca6fe2fc030e6
- Finetune Coder390 de nerkyor: https://huggingface.co/nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2
- Repositorio de abliteration (remove-refusals-with-transformers): https://github.com/Sumandora/remove-refusals-with-transformers
- Perfil del autor de la cuantización: https://huggingface.co/kovati-ai
- Perfil de huihui-ai: https://huggingface.co/huihui-ai
- Perfil de nerkyor: https://huggingface.co/nerkyor
- Organización Qwen: https://huggingface.co/Qwen
