# intel-ai/Qwen4-35B-A3B-MXFP4-Tuning-AutoRound

## Resumen

Qwen4-35B-A3B-MXFP4-Tuning-AutoRound es una versión cuantizada a MXFP4 del modelo Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal con capacidad de entrada de imagen y texto y salida de texto. La cuantización la ha generado el equipo intel-ai mediante la herramienta auto-round, aplicando 200 iteraciones de ajuste SignRound sobre los expertos enrutados y sustituyendo la tabla de embeddings n-gram del PLE por una exportación MXFP8 del mismo modelo base.

El resultado reduce el tamaño del checkpoint de 113,65 GB en BF16 a 46,49 GB (14 shards safetensors, 63.720 tensores), lo que facilita el despliegue en GPUs con memoria limitada. La ficha es relevante porque documenta de forma transparente un intento de cuantización W4A4 sobre un MoE multimodal moderno, incluyendo los parches necesarios para servirlo con vLLM 0.34 y una evaluación comparativa frente al modelo BF16 original que concluye, con criterio de aceptación estricto, en un resultado NO-GO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4 MoE) con atención lineal Gated DeltaNet, atención dispersa Qwen con indexador, hiper-conexiones y capa MTP; torre de visión incluida |
| Parametros totales | No disponible de forma verificada (el recuento de parámetros del Hub no está verificado; el modelo base se denomina 35B-A3B) |
| Parametros activos | No disponible de forma verificada (denominación A3B del modelo base) |
| Longitud de contexto | No especificada en la model card; la evaluación se realizó con `max_model_len=4096` |
| Tipos de cuantizacion | MXFP4 W4A4 (E2M1, grupo 32, escalas E8M0) en proyecciones de expertos enrutados; MXFP8 (F8_E4M3 + escalas U8 E8M0, grupo 32) en la tabla PLE n-gram; resto en BF16; exportado a compressed-tensors en modo `mixed-precision` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (14 shards, 63.720 tensores, 46,49 GB) con configuración compressed-tensors |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Qwen con 40 capas de decodificador. La cuantización afecta únicamente a dos bloques: las proyecciones `mlp.experts.{i}.{gate,up,down}_proj` de las 40 capas (MXFP4, grupo 32) y la tabla de embeddings n-gram del PLE (128 tablas `ngram_embedding.shard_*` de forma `[1250028, 128]`, 20,48B parámetros, cuantizadas a MXFP8). Todo lo demás permanece en BF16: la capa MTP completa, la atención lineal Gated DeltaNet, la atención dispersa con indexador, el experto compartido, el router MoE, las hiper-conexiones, las proyecciones y normas del PLE, los embeddings de tokens, la LM head y la torre de visión.

El proceso de cuantización se realizó con intel/auto-round en dos pasos: primero, ajuste SignRound con 200 iteraciones sobre los expertos enrutados usando 128 muestras de calibración de `NeelNanda/pile-10k`; segundo, empalme de la tabla PLE MXFP8 procedente de la exportación model-free del mismo modelo base (revisión `c93e56b8`). El coste declarado es de aproximadamente 50 minutos de ajuste y 5 minutos de empalme. La model card advierte que, a diferencia de W4A16, MXFP4 también cuantiza activaciones y que el ajuste en el lado de los pesos no compensa el error introducido en las activaciones.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline declarado es `image-text-to-text`, por lo que acepta imágenes y texto como entrada.
- Razonamiento y matemáticas: evaluado con GSM8K en modo 5-shot estricto.
- Comprensión de lenguaje: evaluado con PIQA, HellaSwag y MMLU.
- Atención lineal (Gated DeltaNet) y atención dispersa con indexador, orientadas a eficiencia en contextos largos.
- Capa MTP (multi-token prediction) presente en el modelo base y conservada en BF16.
- Tabla PLE n-gram de gran tamaño (20,48B parámetros) que actúa como memoria de n-gramas.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modo de razonamiento activable.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de pipelines de cuantización: sirve como referencia reproducible para comparar MXFP4 con y sin ajuste SignRound frente a BF16 en un MoE multimodal, usando el mismo harness y nodo de evaluación.
- Despliegue en GPUs Blackwell (SM100+) con kernels nativos MXFP4: el checkpoint está pensado para ejecutarse con vLLM 0.34 y `CutlassExperts`, aprovechando el soporte nativo del formato.
- Investigación sobre cuantización W4A4 de activaciones: el caso muestra empíricamente que el ajuste de pesos no recupera el error de activación, lo que resulta útil para diseñar esquemas híbridos (MXFP4 + MXFP8) en modelos MoE.
- Servicio de inferencia multimodal con memoria restringida: la reducción de 113,65 GB a 46,49 GB permite cargar el modelo en nodos con menos VRAM que el original, aceptando una pérdida media de 0,74 puntos porcentuales.
- Reproducción de resultados de evaluación: la model card detalla harness (lm-evaluation-harness 0.4.13), versión de vLLM, semilla, backend y configuración, lo que facilita la réplica en otros entornos.
- Estudio de compatibilidad de formatos: permite analizar problemas de carga en compressed-tensors, como la necesidad de reutilizar literalmente el `quantization_config` de la exportación model-free para evitar que el PLE se cargue en BF16 de forma silenciosa.

## Benchmarks y rendimiento

Evaluación con lm-evaluation-harness 0.4.13 sobre vLLM 0.34 en un nodo B200 (TP=1, kernels nativos `CutlassExpertsMxfp4`), razonamiento desactivado, datasets completos, semilla 42, `language_model_only=true`, `max_model_len=4096`, `max_num_seqs=24`. La línea base es el BF16 original de la misma revisión, medido en el mismo nodo.

| Benchmark | BF16 | MXFP4 ajustado + PLE MXFP8 | Delta | Recuperación |
|---|---:|---:|---:|---:|
| PIQA (acc) | 79,98 | 79,43 | −0,55 pp | 99,31 % |
| HellaSwag (acc) | 65,31 | 64,25 | −1,06 pp | 98,38 % |
| MMLU (acc) | 81,74 | 81,16 | −0,58 pp | 99,29 % |
| GSM8K (strict, 5-shot) | 92,42 | 91,66 | −0,76 pp | 99,18 % |
| Media | 79,86 | 79,13 | −0,74 pp | 99,08 % |

Comparación con la exportación RTN model-free del mismo modelo base (mismo alcance, mismo harness, mismo nodo): PIQA 79,71 / HellaSwag 64,08 / MMLU 80,80 / GSM8K 92,80 (media 79,35). El ajuste intercambia +0,36 pp en MMLU y +0,17 pp en HellaSwag por −1,14 pp en GSM8K.

Criterio de aceptación (`max_accuracy_drop=0,01` por tarea): NO-GO, porque HellaSwag cae 1,06 pp.

Nota de la model card: la línea base BF16 se midió con `moe_backend=triton`, mientras que el checkpoint cuantizado usa la ruta nativa CUTLASS MXFP4; ambos kernels son deterministas de forma individual.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint ocupa 46,49 GB en disco en pesos MXFP4/MXFP8/BF16, por lo que la inferencia requiere al menos esa cantidad de memoria más overhead de activaciones y KV cache.
- GPU recomendadas: B200 (SM100+) con kernels nativos MXFP4 (`CutlassExperts`); en Hopper el backend cae a `MarlinExperts`, con resultados de evaluación distintos según la propia model card.
- GPU de consumo: no hay información sobre compatibilidad con GPUs consumer en la documentación disponible.
- Despliegue: vLLM 0.34.0 con dos parches locales (`patches/evaluate/vllm_qwen4_moe_mxfp8_ple.patch` y, solo para generar el checkpoint, `patches/quantize/autoround_qwen4_moe_ngram_mxfp8.patch`). Comando de servicio: `vllm serve <repo> --language-model-only --max-model-len 4096 --dtype bfloat16 --enforce-eager --no-enable-prefix-caching`.
- Backend MoE: dejar `--moe-backend auto`; Blackwell selecciona MXFP4 nativo y Hopper usa Marlin.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (BF16) | No verificado | No disponible | BF16, 113,65 GB | Apache 2.0 | Línea base; media 79,86 en la evaluación citada |
| intel-ai/Qwen4-35B-A3B-MXFP4-Tuning-AutoRound | No verificado | No especificado (evaluado a 4096) | MXFP4/MXFP8/BF16, 46,49 GB | Apache 2.0 | Media 79,13; NO-GO con criterio de 1 pp |
| Exportación RTN MXFP4 model-free del mismo base | No verificado | No especificado | MXFP4, mismo alcance | Apache 2.0 | Media 79,35; referencia sin ajuste |
| RadixArk/Qwen4-35B-A3B-NVFP4 | No verificado | No disponible | NVFP4/FP8 | No disponible | Referencia de alcance de módulos usada para este checkpoint |

## Limitaciones y advertencias

- Riesgo de alucinación: la model card advierte explícitamente que el modelo puede producir salida factualmente incorrecta y no debe usarse como fuente de información precisa.
- Sesgos y contenido ofensivo: se señala la posibilidad de generar salidas sesgadas, obscenas o ofensivas derivadas de los datos de preentrenamiento y ajuste; se recomienda realizar pruebas de seguridad antes de desplegar.
- Criterio de aceptación incumplido: con `max_accuracy_drop=0,01` por tarea, el resultado es NO-GO por la caída de 1,06 pp en HellaSwag.
- El ajuste SignRound no mejora MXFP4 de forma global: empeora GSM8K en 1,14 pp respecto a RTN, porque la cuantización MXFP4 afecta también a las activaciones.
- MXFP4 no es intercambiable con NVFP4: escalas más gruesas (grupo 32 + E8M0, sin escala global F32) y escalado de activaciones distinto.
- Dependencia de parches: requiere vLLM 0.34.0 con parches locales para cargar el PLE MXFP8 y el alias `Qwen4Moe` → `Qwen4Exp`.
- Riesgo de carga silenciosa incorrecta: si no se reutiliza literalmente el `quantization_config` de la exportación model-free, el PLE se carga en BF16 sin aviso.
- Resultados dependientes del backend: los kernels MXFP4 nativos (Blackwell) y Marlin (Hopper) no puntúan igual; hay que re-evaluar en el backend de despliegue.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- Restricciones de licencia: Apache 2.0, pero la model card remite a la licencia del modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/intel-ai/Qwen4-35B-A3B-MXFP4-Tuning-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio auto-round: https://github.com/intel/auto-round
- Referencia de alcance de módulos: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Paper citado en los tags (arXiv:2309.05516): https://arxiv.org/abs/2309.05516
- Dataset de calibración: https://huggingface.co/datasets/NeelNanda/pile-10k
