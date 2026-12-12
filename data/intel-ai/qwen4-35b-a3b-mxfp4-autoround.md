# intel-ai/Qwen4-35B-A3B-MXFP4-AutoRound

## Resumen

Qwen4-35B-A3B-MXFP4-AutoRound es una versión cuantizada del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el equipo de Intel AI (intel-ai) el 11 de diciembre de 2026. Se trata de un checkpoint de pesos en precisión mixta generado con la herramienta auto-round de Intel en modo RTN (round-to-nearest) sin datos de calibración, y exportado al formato compressed-tensors. El modelo conserva la arquitectura original MoE con atención híbrida (Gated DeltaNet lineal y atención dispersa Qwen) y una torre de visión, por lo que mantiene la capacidad image-text-to-text del modelo base.

La relevancia de esta ficha reside en el ahorro de memoria: el checkpoint ocupa 46,49 GB frente a los 113,65 GB del original en BF16, lo que facilita su despliegue en GPUs con menos VRAM. La cuantización aplica MXFP4 (E2M1 con grupo de 32 y escalas E8M0) a las proyecciones de los expertos enrutados de las 40 capas del decodificador, y MXFP8 a la tabla de embeddings n-gram PLE de 20,48B parámetros. El resto de componentes (capa MTP, atención lineal, atención dispersa, experto compartido, router, torre de visión, embeddings y LM head) se mantiene en BF16.

El modelo está pensado para servir con vLLM 0.34 sobre hardware Blackwell (SM100+) con kernels nativos MXFP4, y conserva la licencia Apache 2.0 del modelo base. Su tasa de recuperación media respecto al BF16 es del 99,36% en los benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida: Gated DeltaNet (atención lineal) + atención dispersa Qwen; incluye capa MTP y torre de visión |
| Parametros totales | 40.717.134.483 (40,72B) |
| Parametros activos | no disponible (el nombre del modelo sugiere ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | no disponible en la model card; la configuración de evaluación usa max_model_len=4096 |
| Tipos de cuantizacion | MXFP4 W4A4 (grupo 32, escalas E8M0) en expertos enrutados; MXFP8 (grupo 32, E8M0) en tabla PLE; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 63.720 tensores), formato compressed-tensors (mixed-precision) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas de decodificador. Combina atención lineal Gated DeltaNet con atención dispersa Qwen más un indexer, e incorpora componentes adicionales: experto compartido, router MoE, hyper-connection, capa MTP (multi-token prediction), proyecciones PLE (n-gram embeddings) y una torre de visión para entrada image-text-to-text. Esta versión cuantizada no ha sido reentrenada: es una conversión de pesos en modo model-free RTN mediante auto-round, sin calibración con datos.

La cuantización sigue el ámbito de módulos del checkpoint RadixArk/Qwen4-35B-A3B-NVFP4, sustituyendo NVFP4/FP8 por MXFP4/MXFP8. Se cuantizan a MXFP4 las proyecciones `gate`, `up` y `down` de los expertos enrutados en las 40 capas, y a MXFP8 la tabla de embeddings n-gram PLE (128 tablas `ngram_embedding.shard_*` de forma [1250028, 128], 20,48B parámetros) almacenada como F8_E4M3 con escalas E8M0 por cada 32 columnas. El resto de módulos permanece en BF16. La conversión se apoya en el método de redondeo con descenso de gradiente firmado descrito en el paper de auto-round (arXiv:2309.05516).

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento image-text-to-text: la torre de visión se conserva en BF16, por lo que mantiene la entrada multimodal del modelo original.
- Razonamiento matemático y resolución de problemas (GSM8K evaluado en 92,80 en modo strict 5-shot).
- Conocimiento general y comprensión lectora (MMLU 80,80; HellaSwag 64,08; PIQA 79,71).
- Capacidad de predicción multi-token mediante la capa MTP conservada en BF16 (aunque la decodificación especulativa no fue validada según la model card).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking: la evaluación se realizó con thinking off; no se detalla el soporte de etiquetas think en esta versión.

## Casos de uso

- Despliegue de un modelo multimodal de gran tamaño en GPUs con VRAM limitada: al reducir el checkpoint de 113,65 GB a 46,49 GB, permite servir un MoE de 40B con torre de visión en nodos que no admitirían el BF16, usando vLLM 0.34 y kernels MXFP4 en Blackwell.
- Evaluación comparativa de cuantización: útil para investigadores que quieran medir el impacto de MXFP4 frente a NVFP4 o BF16 en un mismo modelo base, con la tabla de recuperación publicada como referencia (99,36% de media).
- Procesamiento de documentos con imagen y texto: la torre de visión en BF16 permite tareas de image-text-to-text como descripción de imágenes o extracción de información de capturas y documentos escaneados.
- Razonamiento matemático en producción: con GSM8K de 92,80 en strict 5-shot, adecuado para asistentes de resolución de problemas paso a paso donde el coste de memoria es crítico.
- Clasificación y respuesta a preguntas sobre conocimiento general: MMLU de 80,80 y HellaSwag de 64,08 lo hacen viable para sistemas de QA y moderación de contenido con requisitos de latencia moderados.
- Investigación en eficiencia de inferencia: sirve como banco de pruebas para comparar el rendimiento de kernels CutlassExperts (Blackwell) frente al fallback MarlinExperts (Hopper), ya que la model card advierte que la precisión depende del backend.
- Servicio de inferencia con contexto corto: la configuración validada con max_model_len=4096 y max_num_seqs=24 encaja en pipelines de generación de texto con prompts moderados.

## Benchmarks y rendimiento

Evaluación con lm-evaluation-harness 0.4.13 sobre vLLM 0.34 en un nodo B200 (TP=1, kernels nativos MXFP4 CutlassExperts), thinking off, datasets completos, seed 42, language_model_only=true, max_model_len=4096, max_num_seqs=24. La línea base es el BF16 original de la misma revisión.

| Benchmark | BF16 | MXFP4 + MXFP8 PLE | Delta | Recuperación |
|---|---:|---:|---:|---:|
| PIQA (acc) | 79,98 | 79,71 | −0,27 pp | 99,66% |
| HellaSwag (acc) | 65,31 | 64,08 | −1,23 pp | 98,12% |
| MMLU (acc) | 81,74 | 80,80 | −0,94 pp | 98,85% |
| GSM8K (strict, 5-shot) | 92,42 | 92,80 | +0,38 pp | 100,41% |
| Media | 79,86 | 79,35 | −0,52 pp | 99,36% |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 46,49 GB en disco; en GPU, los pesos MXFP4 y MXFP8 PLE se mantienen residentes, por lo que se necesita al menos ~48 GB de VRAM solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: B200 (Blackwell, SM100+) con kernels nativos CutlassExperts; en Hopper se usa el fallback MarlinExperts, con precisión potencialmente distinta.
- ¿Cabe en GPU de consumo? No de forma holgada: una RTX 4090 (24 GB) no puede alojar los 46,49 GB de pesos; haría falta una GPU de 48 GB o superior, o bien multi-GPU.
- Opciones de despliegue: vLLM 0.34.0 con los dos parches locales indicados en la model card (alias Qwen4Moe→Qwen4Exp, shim de padding de hyper-connection y loader MXFP8 PLE). No se mencionan llama.cpp, Ollama ni TGI para este checkpoint.
- Configuración de servicio validada: `--language-model-only --max-model-len 4096 --dtype bfloat16 --enforce-eager --no-enable-prefix-caching`, con `--moe-backend auto`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| intel-ai/Qwen4-35B-A3B-MXFP4-AutoRound | 40,72B | no disponible | MXFP4 + MXFP8 PLE | Apache 2.0 | Hugging Face, vLLM 0.34 con parches |
| Qwen/Qwen4-35B-A3B (base) | 40,72B | no disponible | BF16 (113,65 GB) | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | no disponible | no disponible | NVFP4 + FP8 | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento de alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- MXFP4 no es intercambiable con NVFP4: las escalas son más gruesas (grupo 32 con E8M0 y sin escala global F32) y el escalado de activaciones difiere, lo que produce distinta precisión.
- La precisión depende del kernel: la ruta nativa CutlassExperts (Blackwell) y el fallback MarlinExperts (Hopper) no puntúan igual, por lo que hay que revalidar en el backend que se despliegue realmente.
- La capa MTP está en BF16 y la decodificación especulativa no fue validada; además, auto-round divide los expertos MTP fusionados en lineales BF16 por experto, alterando el layout respecto al checkpoint NVFP4 de referencia.
- El PLE MXFP8 solo está validado con la tabla residente en dispositivo (`pinned=False`); las búsquedas descomprimen las filas seleccionadas.
- El modelo puede generar salidas factualmente incorrectas y no debe usarse como fuente de información fiable; la model card advierte de posibles sesgos y contenido ofensivo por las limitaciones del modelo preentrenado y sus datasets de ajuste.
- No se dispone de información sobre idiomas soportados ni sobre rendimiento multilingüe.
- La licencia Apache 2.0 no constituye asesoramiento legal; la model card recomienda consultar a un abogado antes de un uso comercial.
- El despliegue requiere parches locales sobre vLLM 0.34, lo que añade complejidad operativa y riesgo de incompatibilidad con versiones futuras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/intel-ai/Qwen4-35B-A3B-MXFP4-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de referencia NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Repositorio auto-round: https://github.com/intel/auto-round
- Intel Neural Compressor: https://github.com/intel/neural-compressor
- Paper de auto-round: https://arxiv.org/abs/2309.05516
