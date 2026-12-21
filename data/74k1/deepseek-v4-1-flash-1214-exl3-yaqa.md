# 74k1/DeepSeek-V4.1-Flash-1214-EXL3-YAQA

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-YAQA es una cuantización EXL3 de 2,86 bits por peso (bpw) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario 74k1. El modelo base es un transformer de mezcla de expertos (MoE) con capacidad de visión (pipeline `image-text-to-text`) y 104.090.635.986 parámetros totales según los metadatos del Hub. La cuantización emplea la herramienta `exllamav3 1.7.4` con la receta Smart-YAQA + EAQ + selección selectiva de `w2`/`H_out`, y está diseñada específicamente para ejecutarse en dos nodos NVIDIA DGX Spark (GB10, `sm_121`, 128 GiB de RAM unificada cada uno) con tensor parallel TP=2.

El objetivo de esta ficha es distribuir los pesos del modelo base cuantizados a un tamaño manejable (193,98 GiB en disco, 96,99 GiB por Spark) preservando la torre de visión completa en BF16 (0,97 GB), el aligner 3x3 y los 43 vectores de sesgo de enrutamiento de imagen `gate.bias_vl` en F32. El runtime objetivo es TensorFold (`ashhart/TensorFold @ 0d6f7697`) con 14 parches propios que añaden visión nativa en CUDA, soporte RoCEv2, streaming, gestión de memoria y preservación de caché de prefijo para tool calling.

La relevancia de esta publicación radica en que demuestra que un MoE de ~104B parámetros con visión puede servirse en hardware de escritorio de gama alta (dos DGX Spark) con una ventana de contexto compartida de 4.194.304 tokens (4,19M) y 8 slots concurrentes, manteniendo 6,86 GiB / 8,35 GiB de memoria disponible tras el arranque. Es la primera publicación de cuantización del autor y se comparte abiertamente para que cualquiera con dos DGX Spark pueda reproducir el stack completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con torre de visión; `deepseek_v41` |
| Parametros totales | 104.090.635.986 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.194.304 tokens (pool KV MLA FP8 compartido, 8 slots); hasta ~5,5M–6,5M con todo cargado según el autor |
| Tipos de cuantizacion | EXL3 híbrido a 2,86 bpw (Smart-YAQA + EAQ + `w2`/`H_out` selectivo); sin capas de 2,0 bits; torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3), librería `exllamav3`; requiere runtime TensorFold + 14 parches |

## Arquitectura y entrenamiento

El modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` es un transformer de mezcla de expertos (MoE) con arquitectura `deepseek_v41`, según los tags del repositorio. La cuantización preserva la torre de visión completa en BF16 (0,97 GB), el aligner 3x3 y los 43 vectores `gate.bias_vl` en F32 que controlan el enrutamiento de tokens de imagen hacia los expertos. No se dispone de información sobre el número de parámetros activos por token, la composición del dataset de entrenamiento, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO, ya que la model card proporcionada se centra exclusivamente en el proceso de cuantización y despliegue.

La innovación técnica destacable de esta publicación no está en el entrenamiento del modelo base, sino en el stack de cuantización y serving. La receta EXL3 Smart-YAQA + EAQ logra 2,86 bpw efectivos sin ninguna capa a 2,0 bits. El runtime TensorFold con los 14 parches añade: visión nativa en CUDA en el rank 0 (parche 09, portado de `jayleaton/deepseek-v41-tensorfold-spark`), RoCEv2 Thread Domain y extended verbs con escrituras RC inline de 924 B (parches 10–14), chunking adaptativo de prefill (`TF_DSV41_PREFILL_DECODE_ROWS=512`), skip del indexer en contexto corto (`dsv41_iota_vis`, sub-buckets de 512/1024), top-k CUDA con `MAXEPT=45` (184.320 claves), preservación de caché de prefijo para tool calling DSML con 98,9% de reutilización de KV, y eviction de page-cache con `POSIX_FADV_DONTNEED` en `v1.4.7`. El modelo expone `input_types: ["text", "image"]` (PNG, JPEG, WebP) sobre APIs OpenAI y Anthropic.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `conversational`).
- Razonamiento y matemáticas (capacidad inferida del modelo base, no verificada en la información disponible).
- Generación de código y tool calling: soporte de DSML tool-call y `tool_choice="none"` con preservación de caché de prefijo (98,9% de reutilización de KV).
- Capacidades de visión: entrada de imagen (PNG, JPEG, WebP) mediante torre de visión BF16 nativa en CUDA, aligner 3x3 y enrutamiento de imagen por `gate.bias_vl`; 10/10 sondas visuales verificadas en vivo según el autor.
- Soporte de agentes y razonamiento multi-paso: inferido del soporte de tool calling y de la ventana de contexto de 4,19M tokens.
- Capacidades multilingües: no disponible (idiomas no declarados en los metadatos).
- Modo thinking: no disponible en la información proporcionada.
- Audio: no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su pool KV compartido de 4.194.304 tokens y 8 slots concurrentes, lo que permite mantener historiales extensos de cliente sin truncamiento.
- Análisis de documentos con imágenes: al soportar entrada de imagen (PNG, JPEG, WebP) junto con texto, es adecuado para extraer información de capturas, formularios escaneados o diagramas en flujos de procesamiento documental.
- Generación de código en producción con tool calling: el soporte de DSML tool-call y la preservación de caché de prefijo (98,9% de reutilización) permiten integrarlo en pipelines de CI/CD o asistentes de código que invocan herramientas externas de forma repetida.
- Agentes autónomos multi-paso: la combinación de ventana de 4,19M tokens, 8 slots concurrentes y tool calling lo hace apto para agentes que mantienen estado extenso entre pasos y llaman a múltiples herramientas.
- Despliegue en hardware de escritorio de gama alta: diseñado específicamente para 2x DGX Spark (GB10, 128 GiB unificados cada uno), permite servir un MoE de ~104B parámetros en un entorno de dos nodos con TP=2 y 96,99 GiB de pesos por nodo.
- Investigación en cuantización extrema: la receta Smart-YAQA + EAQ a 2,86 bpw sin capas de 2,0 bits sirve como referencia reproducible para estudiar el impacto de cuantizaciones agresivas en MoE con visión.
- Serving concurrente con APIs compatibles: expone endpoints OpenAI y Anthropic con streaming SSE acotado (`TF_SSE_PACE=1`), adecuado para integrarse en plataformas existentes sin adaptadores propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta 10/10 sondas visuales verificadas en vivo sobre el stack stock y `-Ablit`, y métricas de serving (4,19M tokens de KV compartido, 8 slots, 6,86 GiB / 8,35 GiB de memoria disponible tras el arranque, 98,9% de reutilización de KV en tool calling), pero no resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 96,99 GiB de pesos por Spark (193,98 GiB en disco total), más 0,97 GB de torre de visión BF16 y el pool KV FP8 MLA de 4.194.304 tokens compartido entre 8 slots.
- GPU recomendadas: 2x NVIDIA DGX Spark (GB10, `sm_121`, 128 GiB de RAM unificada cada uno) con TP=2; es el hardware objetivo declarado por el autor.
- Cabe en consumer GPU: no en una sola GPU de consumo; requiere dos nodos DGX Spark. No se indica compatibilidad con RTX 4090, A100 ni H100.
- Opciones de despliegue: runtime TensorFold (`ashhart/TensorFold @ 0d6f7697`) con 14 parches propios; librería `exllamav3`; APIs OpenAI y Anthropic compatibles. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El autor menciona chunking adaptativo de prefill (`TF_DSV41_PREFILL_DECODE_ROWS=512`), pacing SSE acotado y top-k CUDA con `MAXEPT=45` (184.320 claves), pero no cifras de latencia o tokens/s.
- Memoria disponible tras el arranque: 6,86 GiB (rank 0) / 8,35 GiB (rank 1) con Stock, `-Ablit` y visión nativa residentes; 10,11 GiB / 12,17 GiB con KV a 2,10M tokens; headroom para ~5,5M tokens con todo cargado y ~6,5M en modo solo texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-YAQA (este) | 104,09B totales (activos no disponibles) | 4,19M tokens (pool KV compartido) | MIT | Hugging Face, 545 descargas, 1 like | Cuantización EXL3 2,86 bpw para 2x DGX Spark TP=2 |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | 104,09B totales (según metadatos del cuantizado) | no disponible | MIT | Hugging Face (modelo base referenciado) | Pesos sin cuantizar; revisión `8108c1f477ea07125394e8be834696f6f9b13cfe` |
| 74k1/DeepSeek-V4.1-Flash-1214-EXL3-YAQA-ablit | no disponible | no disponible | MIT (según badge) | Hugging Face (overlay `r1__a2`, gated) | Variante overlay del mismo autor |
| Otras cuantizaciones EXL3 del mismo base | no disponible | no disponible | no disponible | no disponible | No se han identificado en la información proporcionada |

No se dispone de datos suficientes para comparar con alternativas de otros autores o familias (por ejemplo, otros MoE de ~100B con visión), ya que la información proporcionada solo cubre este repositorio y su modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación: no evaluado en la información disponible; no hay benchmarks de fidelidad ni de tasas de alucinación.
- Limitaciones de contexto o idioma: los idiomas soportados no están declarados en los metadatos. El contexto efectivo depende del pool KV compartido (4,19M tokens por defecto, hasta ~5,5M–6,5M según configuración) y de los 8 slots concurrentes, por lo que el contexto por slot se reduce al aumentar la concurrencia.
- Restricciones de licencia: licencia MIT según el repositorio y el modelo base; no se indican restricciones adicionales para uso comercial, pero conviene verificar la licencia del modelo base en su repositorio original.
- Caveat de producción: requiere el runtime TensorFold con 14 parches propios; no es un despliegue estándar con vLLM, llama.cpp u Ollama. La cuantización a 2,86 bpw es agresiva y no se han publicado evaluaciones de degradación de calidad frente al modelo base BF16.
- La torre de visión solo se ejecuta en el rank 0 (visión nativa en CUDA mediante el parche 09); el rank 1 no procesa imagen.
- El autor declara que la receta de cuantización, la serie de parches y el tooling se redactaron con "Gemini 4 Neon on `xhigh`", y que es su primera publicación de cuantización; no hay historial previo de validación del autor.
- El repositorio tiene 545 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No se han publicado resultados de benchmarks que permitan verificar la calidad del modelo cuantizado frente al base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/74k1/DeepSeek-V4.1-Flash-1214-EXL3-YAQA
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Overlay `-Ablit`: https://huggingface.co/74k1/DeepSeek-V4.1-Flash-1214-EXL3-YAQA-ablit
- Repositorio GitHub del autor (receta y parches): https://github.com/74k1/DeepSeek-V4.1-Flash-1214-EXL3-YAQA
- Parches TensorFold: https://github.com/74k1/DeepSeek-V4.1-Flash-1214-EXL3-YAQA/tree/master/patches/tensorfold
- README de parches TensorFold: https://github.com/74k1/DeepSeek-V4.1-Flash-1214-EXL3-YAQA/blob/master/patches/tensorfold/README.md
- Runtime TensorFold: https://github.com/ashhart/TensorFold
- Release TensorFold v1.4.7: https://github.com/ashhart/TensorFold/releases/tag/v1.4.7
- Repositorio de visión nativa portado: https://github.com/jayleaton/deepseek-v41-tensorfold-spark
- Repositorio MiaAI-Lab (v1.4–v1.5.2): https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks
- GitHub Sponsors del autor: https://github.com/sponsors/74k1
- Liberapay del autor: https://liberapay.com/74k1/
- Papers referenciados en los tags: arxiv:2505.22988, arxiv:2406.11235, arxiv:2402.04396, arxiv:2210.17323
