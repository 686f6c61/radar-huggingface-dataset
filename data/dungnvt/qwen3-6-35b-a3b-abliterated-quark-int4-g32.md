# dungnvt/Qwen3.6-35B-A3B-abliterated-Quark-INT4-G32

## Resumen

Qwen3.6-35B-A3B-abliterated-Quark-INT4-G32 es un checkpoint cuantizado en INT4 (weight-only, W4A16, group_size=32) del modelo huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated, una variante "abliterated" del Qwen3.6-35B-A3B de Alibaba. Lo publica el usuario dungnvt, que actua unicamente como cuantizador mediante AMD Quark v0.13 en formato Safetensors `real_quantized`. El modelo base es un transformer MoE multimodal (image-text-to-text) con 30 capas Gated DeltaNet de atencion lineal y 10 capas de atencion completa, 256 expertos con Top-8 activos.

La relevancia de esta ficha esta en su perfil de despliegue: con 22,61 GiB en disco, esta pensado para inferencia en una unica GPU de 32 GB (por ejemplo, AMD Radeon AI PRO R9700 con ROCm) y para vLLM con backend Quark WNA16. Frente a la cuantizacion oficial G128, usa escalas por grupo cuatro veces mas finas (G32), lo que se traduce en una mejora marginal pero medible en GSM8K 5-shot sin pensar (90,83% flexible-extract frente a 90,37% del checkpoint oficial).

Conviene subrayar dos matices: el dato de parametros reales en safetensors es de 6.643.304.304, muy inferior al "35B-A3B" del nombre, lo que sugiere que el conteo publicado corresponde al modelo sin cuantizar y no al checkpoint empaquetado; ademas, la variante "abliterated" implica que se han eliminado direcciones de rechazo del modelo original, con las implicaciones de seguridad que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5MoeForConditionalGeneration (MoE con 30 capas Gated DeltaNet de atencion lineal + 10 capas de atencion completa) |
| Parametros totales | 6.643.304.304 en safetensors del checkpoint (el nombre comercial indica 35B-A3B para el modelo sin cuantizar) |
| Parametros activos | Top-8 de 256 expertos por token (conteo activo exacto no disponible) |
| Longitud de contexto | 262.144 tokens (256K) en configuracion de servicio con FP8 KV cache; 32.768 tokens en la configuracion de alto throughput |
| Tipos de cuantizacion | INT4 weight-only simetrica por grupo (group_size=32, round_method half_even, PerGroupMinMaxObserver), W4A16; modulos en FP16/BF16 sin cuantizar (lm_head, vision tower, routers MoE, shared experts, MTP) |
| Idiomas soportados | en, zh, vi, multilingual (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors `real_quantized` (pack_method="reorder", int32 empaquetado + escalas fp16) |

## Arquitectura y entrenamiento

El modelo base combina atencion lineal mediante Gated DeltaNet en 30 de sus 40 capas con atencion completa en las 10 restantes, dentro de un esquema MoE de 256 expertos y Top-8 activos. Incluye ademas una cabeza de prediccion multi-token (MTP) para decodificacion especulativa, un torre visual ViT para entrada image-text-to-text y routers MoE que se mantienen en precision completa. Esta mezcla busca reducir el coste de atencion en contextos largos manteniendo calidad en tareas de recuperacion de informacion.

Sobre el entrenamiento original no hay datos en la informacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF/DPO). Lo que si documenta la model card es el proceso de cuantizacion: AMD Quark v0.13 aplica INT4 simetrico por grupo de 32 con observador PerGroupMinMax sobre los expertos enrutados, dejando en FP16 el lm_head, el tower visual, los gates de los routers, los shared experts y la cabeza MTP. El resultado son 93.505 tensores y 22,61 GiB en disco, con 20,25 GiB residentes en VRAM en modo solo texto.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino, vietnamita y otros idiomas.
- Razonamiento matematico: 90,83% en GSM8K 5-shot (flexible-extract) con modo sin pensar.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante tower ViT en FP16.
- Tool calling y function calling, con parser `qwen3_coder` y `--enable-auto-tool-choice` en vLLM.
- Razonamiento agéntico multi-paso con ventana de hasta 256K tokens.
- Modo de razonamiento con etiquetas think, desactivable por peticion mediante el parser `qwen3`.
- Decodificacion especulativa mediante cabeza MTP incluida en el checkpoint.
- Capacidades multilingues declaradas: en, zh, vi y multilingue.

## Casos de uso

- Agentes de codigo en produccion: con tool calling nativo y parser `qwen3_coder`, se puede integrar en pipelines de CI/CD para revisar parches, ejecutar herramientas y encadenar pasos multi-paso con contexto de repositorio largo.
- Atencion al cliente automatizada: la ventana de 256K tokens con prefix caching permite mantener historiales de conversacion extensos y documentacion de producto en el mismo contexto, con 4-6 sesiones concurrentes en una GPU de 32 GB.
- Asistente documental multimodal: al aceptar image-text-to-text, puede extraer informacion de capturas, diagramas o PDFs rasterizados junto con texto en un mismo flujo.
- Razonamiento matematico por lotes: su rendimiento en GSM8K sin modo pensar (90,83%) lo hace apto para evaluacion automatica de problemas y generacion de soluciones paso a paso en pipelines offline.
- Despliegue en hardware AMD de gama profesional: es una de las pocas opciones documentadas para Radeon AI PRO R9700 (RDNA4, gfx1201) con ROCm y vLLM, util para equipos que no quieren depender de CUDA.
- Servidor de inferencia de bajo coste por token: con 20,25 GiB residentes en VRAM en modo solo texto y decodificacion de 267,64 tok/s a batch 64, encaja en entornos con una sola GPU y requisitos de throughput moderados.
- Prototipado de investigacion sobre alineacion y rechazo: la variante abliterated permite estudiar el comportamiento del modelo sin las direcciones de rechazo originales, siempre en entornos controlados.

## Benchmarks y rendimiento

Evaluacion con `lm-evaluation-harness` (gsm8k_nothink, 5-shot, 1.319 problemas) en una AMD Radeon AI PRO R9700 de 32 GB con EPYC 7402:

| Checkpoint | Group size | Tamano en disco | GSM8K flexible-extract | GSM8K strict-match | Prefill (bs=64) | Decode (bs=64) | Tiempo total |
|---|---|---|---|---|---|---|---|
| amd/Qwen3.6-35B-A3B-Quark-INT4-G128 | 128 | 20,78 GiB | 90,37% | 89,76% | 2.066,42 tok/s | 258,33 tok/s | 11m 02s |
| Este modelo (config vLLM por defecto) | 32 | 22,61 GiB | 90,60% | 90,07% | 1.840,71 tok/s | 227,01 tok/s | 12m 24s |
| Este modelo (config MoE ajustada para R9700) | 32 | 22,61 GiB | 90,83% | 90,45% | 2.180,86 tok/s | 267,64 tok/s | 10m 27s |

No hay resultados publicados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: 20,25 GiB residentes en modo solo texto con vLLM; 22,61 GiB de checkpoint en disco.
- GPU objetivo: AMD Radeon AI PRO R9700 de 32 GB (RDNA4, gfx1201) con ROCm; tambien GPUs NVIDIA y AMD soportadas por el backend Quark WNA16 de vLLM.
- En consumer GPU: requiere al menos 24 GB de VRAM para el modo solo texto con margen limitado; no cabe en GPUs de 16 GB ni en 8 GB.
- Despliegue: vLLM con `--quantization quark` (recomendado), o Transformers junto con AMD Quark. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Contexto largo: 256K tokens con `--kv-cache-dtype fp8`, `--kv-cache-memory-bytes 8500M` en Ubuntu nativo o 6G en WSL2, prefix caching y chunked prefill.
- Throughput medido: prefill de 2.180,86 tok/s y decode de 267,64 tok/s a batch 64 en la configuracion ajustada.
- Variables de entorno relevantes: `FLASH_ATTENTION_TRITON_AMD_ENABLE=TRUE`, `PYTORCH_HIP_ALLOC_CONF` con expandable_segments.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (flexible-extract) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3.6-35B-A3B abliterated Quark INT4 G32) | 6.643.304.304 en safetensors; 35B-A3B nominal | 262.144 | 90,83% | Apache 2.0 | Hugging Face, vLLM |
| amd/Qwen3.6-35B-A3B-Quark-INT4-G128 | 35B-A3B nominal | no disponible | 90,37% | no disponible en la informacion | Hugging Face, vLLM |
| huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated | 35B-A3B nominal | no disponible | no disponible | no disponible en la informacion | Hugging Face, Transformers |

No se dispone de datos de benchmarks ni de especificaciones completas de otras alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La variante abliterated elimina direcciones de rechazo del modelo original: puede producir contenido que el modelo base rechazaria, con riesgo para uso en produccion orientada al publico.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones de factualidad publicadas en la informacion disponible.
- La cuantizacion INT4 introduce perdida de precision frente al modelo en FP16/BF16; la model card solo documenta el impacto en GSM8K.
- El conteo de parametros en safetensors (6.643.304.304) no coincide con el nominal 35B-A3B, lo que puede complicar estimaciones de coste y planificacion de capacidad.
- Soporte de motores limitado a vLLM con Quark y Transformers con AMD Quark; no hay rutas documentadas para llama.cpp, Ollama o TGI.
- La ventana de 256K requiere FP8 KV cache y ajustes especificos de memoria; sin ellos el contexto efectivo baja a 32.768 tokens.
- Idiomas: solo en, zh y vi estan declarados; el rendimiento en castellano no esta evaluado.
- Licencia Apache 2.0 permite uso comercial, pero la cadena de modelos base (Qwen y huihui-ai) conviene verificarla antes de desplegar.
- Modelo con 62 descargas y 0 likes en el momento de la ficha: poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/dungnvt/Qwen3.6-35B-A3B-abliterated-Quark-INT4-G32
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated
- Checkpoint oficial de referencia: https://huggingface.co/amd/Qwen3.6-35B-A3B-Quark-INT4-G128
- AMD Quark: no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
