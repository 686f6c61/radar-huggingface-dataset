# maxlion85/Agnes-3.1-Pro-GGUF

## Resumen
Agnes-3.1-Pro-GGUF es una cuantización comunitaria en formato GGUF del modelo Agnes-3.1-Pro, desarrollado por Agnes-AI y convertido por el usuario maxlion85. El modelo original es un Mixture of Experts (MoE) multimodal de 198B parámetros: aproximadamente 146,5B de backbone, 51B de una tabla PLE de n-gramas y 0,45B correspondientes a un torre de visión ViT. Admite entrada de imagen y texto («image-text-to-text») y dispone de un modo de razonamiento explícito que antepone un bloque con etiquetas think a la respuesta.

Esta versión concreta aplica una receta de cuantización Q5_K_M mixta (Q8_0 fijado para la tabla PLE de 51,2B, los embeddings de entrada/salida y ciertas capas de la capa 1) y ocupa 154,9 GiB (166,3 GB). Es relevante porque permite ejecutar en llama.cpp un modelo de casi 200B parámetros fuera del ecosistema de código cerrado, con atención híbrida de tipo delta recurrente y decodificación soportada por la arquitectura `qwen4exp` de llama.cpp.

La model card detalla una corrección crítica de metadatos: el conversor escribió `qwen4exp.attention.recurrent_layers` como todo falso, pero Agnes usa nombres de capa `agnes_delta_attention`, por lo que se parcheó a un patrón de 42 capas con atención completa cada 4 capas. Sin esta corrección falla la validación PLE-on-linear al cargar. El tower de visión (mmproj, F16, 0,84 GiB) no se incluye en esta subida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con atención híbrida delta recurrente (arquitectura `qwen4exp` en llama.cpp) |
| Parametros totales | 198B (~146.5B backbone + 51B tabla PLE n-gram + 0.45B ViT) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 en ejemplo; KV cache ~57 KB/token; soporta hasta 1M (57 GiB KV) |
| Tipos de cuantizacion | Q5_K_M mixto: backbone/MoE en Q5_K_M, PLE en Q8_0, `token_embd`/`output` en Q8_0, `blk.1.ple_key`/`ple_value` en Q8_0, `blk.1.ple_conv1d` en F16 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | other |
| Formato de pesos | GGUF (154,9 GiB / 166,3 GB) |

## Arquitectura y entrenamiento
El modelo base Agnes-3.1-Pro es un Mixture of Experts de 198B parámetros con una mezcla de capas de atención completa y capas de atención delta recurrentes (patrón: atención completa cada 4 capas, sobre un total de 42 capas). Incorpora una tabla PLE (per-layer embedding) de n-gramas de 51,2B parámetros cuya recuperación es O(1) mediante gather, y un torre de visión ViT de 0,45B parámetros. El pipeline es image-text-to-text y la librería es gguf.

Esta cuantización se generó con llama.cpp master (b13880-era) desde BF16 usando el mapeo `AgnesProForConditionalGeneration → qwen4exp`. La tabla PLE se fijó en Q8_0 mediante `--tensor-type` para preservar calidad en la recuperación O(1), y no se usó imatrix al no ser necesario para cuantizaciones K-quants. El entrenamiento original (datos, número de tokens, composición de dataset, RLHF/DPO) no está disponible en la información proporcionada.

## Capacidades
- Generación de texto y razonamiento con modo explícito (bloque con etiquetas think antes de la respuesta).
- Razonamiento multi-paso orientado a problemas complejos (el autor lo describe como «reasoner»).
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text), aunque el mmproj/tower de visión no viene en esta upload.
- Capacidad experimental de contexto largo (hasta 1M tokens según el cálculo de KV cache de la model card, a ~57 KB/token).
- Soporte de cuantización PLE-on-linear (requiere la corrección de metadatos de `recurrent_layers`).
- Idiomas: inglés y chino.
- No se documenta explicitamente soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de audio ni de agentes en la información disponible.

## Casos de uso
- Inferencia local/on-premise de un MoE de casi 200B con llama.cpp: el GGUF de 154,9 GiB y la receta mixta Q5_K_M/Q8_0 permiten desplegar el modelo en hardware propio con control total sobre pesos y tokenizador, algo inviable con pesos BF16 completos.
- Razonamiento multi-paso con contexto largo: la ventana de hasta 1M tokens (asumiendo ~57 GiB de KV) y el modo think lo hacen adecuado para análisis de documentos extensos, revisión de código y tareas de planificación en una sola pasada.
- Asistencia sobre documentación técnica en inglés/español intermedio: aunque solo en y zh están declarados oficialmente, el modelo sirve para tareas técnicas con documentación en esos idiomas, con evaluación previa en castellano.
- Procesamiento image-text-to-text (con el mmproj apropiado): análisis de capturas, diagramas o documentos escaneados combinados con preguntas textuales, siempre que se descargue el tower de visión (0,84 GiB F16) por separado.
- Despliegue en servidor con llama-server y offloading de la tabla PLE a RAM: el patrón documentado (`-ot per_layer_token_embd.weight=CPU`, `-ngl 22 -c 32768 --load-mode none --jinja`) ahorra ~51 GiB de VRAM, permitiendo servir el modelo en estaciones con GPU de 24-48 GiB.
- Experimentación en investigación: la publicación de la corrección de metadatos de `recurrent_layers` (atención completa cada 4 capas) resulta útil para quienes integren Agnes en otros backends y necesiten validar el patrón de capas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM para inferencia: el GGUF completo ocupa 154,9 GiB (166,3 GB). Con la tabla PLE (51,2B parámetros) en CPU/RAM se liberan ~51 GiB de VRAM, dejando el backbone en GPU con `-ngl 22`.
- KV cache: ~57 KB/token; 32k tokens ≈ 1,9 GiB; 1M tokens ≈ 57 GiB.
- Configuración de ejemplo del autor: `llama-server -m Agnes-3.1-Pro-Q5_K_M.gguf -ot "per_layer_token_embd.weight=CPU" -ngl 22 -c 32768 --load-mode none --jinja`.
- GPU recomendadas: no especificadas en la información disponible; el offloading documentado de 22 capas y PLE en CPU sugiere GPUs de gama profesional (por ejemplo A100/H100 o varias GPUs de clase RTX 4090 trabajando juntas) para la parte offloaded.
- Consumer GPU: no cabe en una sola RTX 4090 (24 GiB) ni en GPUs de consumo con menos VRAM si se carga completo; es viable en configuraciones multi-GPU con soporte de memoria unificada/offloading.
- Opciones de despliegue: llama.cpp/llama-server (soportado y documentado), conversión GGUF. No se documenta vLLM, TGI ni Ollama.
- La latencia y el throughput no están disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Agnes-3.1-Pro-GGUF (este) | 198B MoE (146,5B backbone + 51B PLE + 0,45B ViT) | 32k por defecto; hasta 1M (KV ~57 KB/token) | other | Hugging Face (GGUF, 154,9 GiB) |
| Agnes-3.1-Pro (BF16 original) | 198B MoE | no disponible en esta ficha | other (base_model) | Hugging Face (Agnes-AI/Agnes-3.1-Pro) |
| Modelos comparables de ~200B MoE | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo identifica el modelo base Agnes-AI/Agnes-3.1-Pro como referente directo; no se incluyen otros modelos comparables ni métricas cruzadas.

## Limitaciones y advertencias
- Sesgos conocidos: no hay información específica en la ficha sobre sesgos; los idiomas oficiales son solo en y zh, sin evaluación declarada en castellano.
- Riesgo de alucinación: se trata de un modelo con modo de razonamiento (bloque think); el autor advierte de que el modelo «es un reasoner», pero no se documentan tasas de alucinación.
- El IViT (tower de visión, mmproj F16, 0,84 GiB) no viene incluido en esta upload: para tareas image-text-to-text es necesario obtener el mmproj por separado; sin él la entrada multimodal no funciona.
- La cuantización Q5_K_M requiere la corrección de metadatos de `recurrent_layers` (patrón de 42 capas, atención completa cada 4); si se usa una versión no parcheada falla la validación PLE-on-linear al cargar.
- La licencia es «other»: es necesario revisar los términos exactos del modelo base Agnes-AI/Agnes-3.1-Pro antes de uso comercial o redistribución.
- El modelo base es en/zh; el uso en otros idiomas es experimental.
- Consumo de recursos: 154,9 GiB de pesos en GGUF y KV cache de 57 KB/token implican planificar VRAM y RAM con cuidado (32k tokens ≈ 1,9 GiB; 1M ≈ 57 GiB).
- La model card no indica soporte de tool calling, function calling ni de agentes; no asumir estas capacidades sin verificación empírica.
- Es una cuantización comunitaria (autor maxlion85, 0 descargas, 0 likes al momento de la ficha): conviene validar calidad frente al BF16 antes de producción.

## Enlaces
- Hugging Face (esta cuantización): https://huggingface.co/maxlion85/Agnes-3.1-Pro-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro
