# INCModel4/gemma-4-26B-A4B-MXFP8-FP8KV-FP8Attn-CT-RTN-AutoRound

## Resumen

Este repositorio contiene una versión cuantizada en MXFP8 del modelo multimodal google/gemma-4-26B-A4B, publicada por el usuario INCModel4 (vinculado al ecosistema de Intel Neural Compressor y AutoRound). Se trata de un checkpoint de pesos comprimidos que preserva la arquitectura original de Gemma 4 (transformer con mezcla de expertos, con 25.805.936.377 parámetros totales) pero reduce el coste de memoria y cómputo mediante cuantización de pesos y activaciones a 8 bits en formato MXFP8 con grupo de 32, caché KV en FP8 estático y atención también en FP8.

El problema que resuelve es el de servir un modelo multimodal de gran tamaño con un consumo de VRAM notablemente menor que su versión BF16, manteniendo prácticamente intacta la calidad. Según la evaluación del autor, la recuperación media frente a BF16 es del 99,95 % en PIQA, HellaSwag, MMLU y GSM8K, lo que lo hace atractivo para despliegues en producción con vLLM donde el presupuesto de memoria es la restricción principal.

Es relevante ahora porque Gemma 4 introduce una variante MoE con solo 4B de parámetros activos (A4B), y esta cuantización MXFP8 permite exprimir ese diseño eficiente en hardware con soporte de FP8, sin renunciar a la torre de visión ni a las capacidades image-text-to-text del modelo base. El repo pesa 28,4 GB y se distribuye bajo licencia Apache 2.0 según los metadatos, aunque la model card remite a la licencia específica de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y torre de visión; pesos en MXFP8 (W8A8, group_size 32) |
| Parametros totales | 25.805.936.377 |
| Parametros activos | 4B (variante A4B del modelo base; dato inferido del nombre, no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (W8A8) en expertos enrutados y atención; BF16 en MLP compartido, router, embeddings, torre de visión y proyección de visión; FP8 estático en caché KV y atención |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia específica de Gemma 4) |
| Formato de pesos | safetensors (compressed-tensors / llm_compressor), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B es un transformer con mezcla de expertos: de los ~25,8B parámetros totales, solo una fracción (~4B, según la denominación A4B) se activa por token, lo que reduce el coste de cómputo en inferencia. Incluye además una torre de visión y una proyección multimodal, lo que habilita la tarea image-text-to-text. La model card no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; esa información corresponde al modelo original y no se reproduce aquí.

La innovación de este checkpoint es puramente de compresión: se generó con intel/auto-round aplicando el esquema MXFP8 con algoritmo RTN (round-to-nearest, sin optimización iterativa, `--iters 0`), cuantizando expertos enrutados y atención, manteniendo en BF16 las capas sensibles (router, embeddings, MLP compartido, visión) y fijando en FP8 estático tanto la caché KV como la atención. El resultado se empaqueta en formato compressed-tensors/llm_compressor para su carga directa en vLLM.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Gemma 4.
- Comprensión de imágenes y respuesta en texto (pipeline image-text-to-text) gracias a la torre de visión conservada en BF16.
- Razonamiento matemático y resolución de problemas tipo GSM8K, con recuperación del 99,08 % frente a BF16.
- Conocimiento general y respuesta a preguntas evaluados en MMLU (74,41 en MXFP8).
- Razonamiento de sentido común (PIQA, HellaSwag) con recuperación superior al 100 % en la evaluación del autor.
- Soporte de tool calling y function calling: no confirmado explícitamente en la model card; debe validarse contra el modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking u otras capacidades especiales: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue de un asistente multimodal en producción con vLLM: la combinación de MXFP8 en pesos, FP8 en KV cache y FP8 en atención reduce la huella de VRAM frente a BF16, permitiendo servir el modelo en GPUs con soporte FP8 y mayor concurrencia por nodo.
- Análisis de documentos con imágenes: al conservar la torre de visión en BF16 y la proyección multimodal, el modelo puede recibir capturas, diagramas o páginas escaneadas y devolver descripciones o extracciones en texto, integrándose en pipelines de digitalización.
- Generación de código asistida: con MMLU y GSM8K prácticamente intactos, es viable integrarlo en asistentes de programación o revisión de parches, siempre que se valide el soporte de tool calling del modelo base.
- Razonamiento matemático en entornos educativos o de análisis: GSM8K retiene el 99,08 % de la calidad BF16, suficiente para tutores automáticos o verificación de cálculos paso a paso.
- Clasificación y moderación de contenido multimodal: el modelo puede etiquetar imágenes y texto combinados en flujos de moderación, aprovechando la ventana de contexto del modelo base (no especificada aquí) para lotes largos.
- Evaluación comparativa de cuantizaciones: este checkpoint sirve como referencia para medir el impacto real de MXFP8 + FP8 KV + FP8 attention en tareas downstream, útil para equipos que deciden entre BF16, FP8 y otras variantes.
- Investigación en eficiencia de inferencia: al estar generado con AutoRound y empaquetado en compressed-tensors, es un caso de estudio reproducible para experimentar con RTN, group_size y capas ignoradas.

## Benchmarks y rendimiento

| Benchmark | BF16 | MXFP8 | Recuperacion |
|---|---:|---:|---:|
| PIQA | 82,32 | 82,75 | 100,53 % |
| HellaSwag | 63,32 | 63,40 | 100,13 % |
| MMLU | 74,40 | 74,41 | 100,02 % |
| GSM8K | 74,37 | 73,69 | 99,08 % |
| Media | 73,60 | 73,57 | 99,95 % |

Los datos proceden de la model card del autor. No se han publicado resultados adicionales (HumanEval, MMMU u otros benchmarks multimodales) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 28,4 GB en safetensors; con overhead de activaciones, caché KV en FP8 y buffers de vLLM, se recomienda al menos 32-40 GB de VRAM para una sola instancia.
- GPU recomendadas: H100, H200 y B200 (soporte nativo FP8 y MXFP8); A100 y L40S pueden ejecutar FP8 con conversión, con rendimiento inferior.
- GPU de consumo: una RTX 4090 (24 GB) no cabe con los pesos completos en FP8; sería necesario cuantizar más agresivamente (p. ej. INT4) o usar offload, no soportado de forma nativa por este checkpoint.
- Opciones de despliegue: vLLM 0.29.0 con `--attention-backend TRITON_ATTN --language-model-only --dtype bfloat16 --kv-cache-dtype fp8`, tal como indica la model card. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (gemma-4-26B-A4B MXFP8) | 25,8B totales / ~4B activos | no disponible | MXFP8 + FP8 KV + FP8 attn | apache-2.0 | Hugging Face, vLLM |
| google/gemma-4-26B-A4B (BF16) | 25,8B totales / ~4B activos | no disponible | BF16 | licencia Gemma 4 | Hugging Face |
| Otras cuantizaciones del mismo base (INT4/AWQ/GPTQ) | 25,8B totales | no disponible | INT4 / otras | según autor | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- El modelo puede producir salidas factualmente incorrectas; no debe usarse como fuente de verdad sin verificación.
- Riesgo de generar contenido sesgado, ofensivo o inapropiado, heredado del modelo base y de sus datasets de entrenamiento y ajuste.
- La cuantización MXFP8 con RTN (`--iters 0`) es la variante más rápida de AutoRound; aunque la recuperación media es del 99,95 %, GSM8K pierde un 0,92 %, y tareas no evaluadas podrían degradarse más.
- La caché KV y la atención en FP8 estático pueden introducir errores numéricos en contextos muy largos; conviene validar en la longitud de contexto real de despliegue.
- El modelo requiere vLLM 0.29.0 y el backend TRITON_ATTN; no se garantiza compatibilidad con otras versiones o backends.
- La licencia Apache 2.0 indicada en los metadatos convive con el enlace a la licencia específica de Gemma 4; es imprescindible revisar esta última antes de un uso comercial.
- No hay información sobre idiomas soportados ni sobre el tamaño de contexto; ambos deben consultarse en la documentación del modelo base.
- El autor declina responsabilidad sobre el uso por terceros y recomienda asesoría legal antes de explotación comercial.

## Enlaces

- Hugging Face: https://huggingface.co/INCModel4/gemma-4-26B-A4B-MXFP8-FP8KV-FP8Attn-CT-RTN-AutoRound
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- AutoRound (GitHub): https://github.com/intel/auto-round
- AutoRound (paper): https://arxiv.org/abs/2309.05516
- Intel Neural Compressor: https://github.com/intel/neural-compressor
