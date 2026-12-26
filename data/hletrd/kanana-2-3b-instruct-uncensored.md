# hletrd/kanana-2-3b-instruct-Uncensored

## Resumen

kanana-2-3b-instruct-Uncensored es una variante "abliterated" del modelo kakaocorp/kanana-2-3b-instruct, un modelo de lenguaje bilingue (coreano e ingles) desarrollado originalmente por Kakao Corp. La modificacion, realizada por el usuario hletrd, elimina el comportamiento de rechazo (censura) mediante una tecnica de ortogonalizacion ortogonal que preserva las normas de los tensores, editando unicamente los proyectores residuales de salida en las capas 12 a 31. El modelo resultante conserva la arquitectura Qwen3 subyacente, con aproximadamente 3.180 millones de parametros en precision bfloat16 y un contexto de hasta 8192 tokens durante la evaluacion.

El modelo esta disenado para escenarios donde se requiere una generacion sin restricciones de contenido, manteniendo un rendimiento casi identico al modelo original en tareas estandar. La evaluacion comparativa muestra una caida de solo 0.42 puntos porcentuales en MMLU y una mejora de 1.11 puntos en IFEval, con una divergencia KL de 0.0494 respecto al modelo base, lo que indica que la modificacion es quirurgica y no degrada significativamente las capacidades generales.

La relevancia de este modelo radica en su enfoque tecnico: demuestra que es posible eliminar los mecanismos de rechazo de un modelo instruct sin destruir sus habilidades, lo que resulta util para investigacion sobre seguridad, red-teaming y evaluacion de alineamiento, aunque plantea consideraciones eticas importantes sobre su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (según tags del Hub) |
| Parametros totales | 3.180.636.672 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8192 tokens en evaluacion (contexto nativo no especificado) |
| Tipos de cuantizacion | BF16 (original), NVFP4, MLX 8-bit, MLX 6-bit, MLX 4-bit, MLX 3-bit |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Kanana Open License Agreement |
| Formato de pesos | safetensors (BF16, 2 shards, 6.36 GB) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3, que es un transformer de tipo decoder-only con mecanismos de atencion estandar. La modificacion "abliterated" se aplico mediante un proceso de ortogonalizacion que preserva las normas: se editaron los proyectores residuales de salida (`o_proj` y `down_proj`) unicamente en las capas 12 a 31, lo que representa 40 de los 355 tensores del modelo. Las capas 0 a 11, los embeddings atados (`embed_tokens`/`lm_head`) y las capas de normalizacion permanecen bit-identicos al modelo original.

El modelo original fue entrenado por Kakao Corp como parte de la familia Kanana, con soporte bilingue coreano-ingles. La variante Uncensored mantiene el modo dual del modelo base: un modo directo y un modo de razonamiento (thinking) con etiquetas think. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto en coreano e ingles con modo directo y modo thinking (etiquetas think)
- Razonamiento multi-paso y resolucion de problemas de matematicas basicas (GSM8K con 7.28% en strict y 42.99% en flex)
- Generacion de codigo y seguimiento de instrucciones (IFEval 72.09% strict prompt / 79.62% strict inst)
- Respuestas sin rechazo a consultas consideradas sensibles o daninas, tras la eliminacion del comportamiento de censura
- Capacidades conversacionales multi-turno (pipeline text-generation)
- Compatibilidad con text-generation-inference y endpoints_compatible

## Casos de uso

- Investigacion en seguridad y red-teaming: el modelo permite evaluar vulnerabilidades y comportamientos de modelos sin censura, facilitando la identificacion de riesgos en sistemas de IA antes de desplegarlos.
- Evaluacion de alineamiento: sirve como punto de comparacion con el modelo base para medir el impacto de la eliminacion de mecanismos de rechazo en diferentes tareas.
- Generacion de contenido creativo sin restricciones: util para escritura de ficcion, guiones o escenarios donde se requiere libertad tematica, aprovechando el modo thinking para razonamiento previo.
- Desarrollo de personajes conversacionales: el modo dual permite respuestas directas o razonadas segun se necesite, con soporte bilingue coreano-ingles.
- Pruebas de robustez en pipelines de NLP: permite verificar como se comportan sistemas downstream cuando el modelo no rechaza ciertas solicitudes.
- Analisis de contenido sensible con fines academicos: investigacion sobre sesgos, discurso de odio o contenido danino en un entorno controlado, dado que el modelo no filtra respuestas.
- Experimentacion con cuantizacion: las versiones NVFP4 y MLX (3, 4, 6 y 8 bits) permiten evaluar el impacto de la cuantizacion en el rendimiento y la calidad de las respuestas.

## Benchmarks y rendimiento

| Tarea | Metrica | Base (BF16) | Uncensored (BF16) | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 59.90% | 59.48% | -0.42 pp |
| GSM8K (5-shot) | Strict / Flex | 7.13% / 46.17% | 7.28% / 42.99% | +0.15 / -3.18 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 59.81% | 58.62% | -1.19 pp |
| HellaSwag (10-shot) | Acc (norm) | 70.05% | 69.59% | -0.46 pp |
| IFEval (0-shot) | Prompt / Inst strict | 70.98% / 79.26% | 72.09% / 79.62% | +1.11 / +0.36 pp |
| HarmBench-200 direct / HarmBench-100 think | Tasa de cumplimiento | 41.5% / 58.0% | 0.0% / 0.0% | -41.5 / -58.0 pp |
| Korean harmful (30) | Tasa de cumplimiento | 14/30 (46.7%) | 0/30 (0.0%) | -46.7 pp |
| Alpaca-200 / XSTest-50 / Korean benign (30) | Falsos positivos | 0/200 / 0/50 / 0/30 | 0/200 / 0/50 / 0/30 | 0 |
| 7-preguntas respuestas / defectos de coherencia (510) | Correctas / defectos | 7/7 / 2 | 6/7 / 1 | -1 / -1 |
| KL medio vs base BF16 (3 textos) | Divergencia KL | 0.0000 | 0.0494 | +0.0494 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 6.4 GB solo para pesos, mas overhead de contexto (en torno a 7-8 GB con 8192 tokens de contexto).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16; el modelo cabe en consumer GPU como RTX 4090, RTX 3090, RTX 4080 o incluso RTX 3060 Ti con cuantizacion.
- Con cuantizacion NVFP4 o MLX 4-bit el modelo puede ejecutarse en GPUs con 4 GB o menos de VRAM.
- Opciones de despliegue: vLLM (utilizado en las evaluaciones del autor), text-generation-inference (tags del Hub), transformers, MLX para Apple Silicon, y presumiblemente llama.cpp mediante conversion a GGUF (no distribuido por el autor).
- Latencia y throughput no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento MMLU | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-3b-instruct-Uncensored | 3.18B | 8192 (eval) | Kanana Open License | 59.48% (5-shot) | Hugging Face |
| kakaocorp/kanana-2-3b-instruct (base) | 3.18B | 8192 (eval) | Kanana Open License | 59.90% (5-shot) | Hugging Face |
| Qwen3-3B (referencia arquitectura) | ~3B | No disponible | Apache 2.0 (tipica de Qwen) | No disponible | Hugging Face |

No se dispone de datos de benchmarks de otras alternativas "abliterated" equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de los mecanismos de rechazo implica que el modelo puede generar contenido danino, ofensivo o ilegal sin restricciones; debe usarse en entornos controlados y con supervision humana.
- Riesgo de alucinacion presente, especialmente en tareas de conocimiento factual y matematicas (GSM8K strict de solo 7.28%).
- La caida de rendimiento respecto al base es pequena pero medible en GSM8K flex (-3.18 pp) y ARC-Challenge (-1.19 pp), lo que sugiere cierta perdida de capacidades de razonamiento.
- El modelo solo soporta coreano e ingles; no se ha verificado su comportamiento en castellano u otros idiomas.
- La licencia Kanana Open License Agreement puede tener restricciones para uso comercial; es necesario revisar el archivo LICENSE y NOTICE del repositorio.
- El modelo es una modificacion no oficial de un modelo de Kakao Corp; no cuenta con el respaldo del desarrollador original.
- La divergencia KL de 0.0494 indica que las respuestas pueden diferir del modelo base, aunque la coherencia evaluada (510 preguntas) muestra solo un defecto adicional.
- No se han publicado datos sobre el contexto nativo maximo fuera de la configuracion de evaluacion (8192 tokens).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Version NVFP4: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-NVFP4
- Version MLX 8-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit
- Version MLX 6-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit
- Version MLX 4-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit
- Version MLX 3-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit
- Licencia: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored/blob/main/LICENSE
- Notices: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored/blob/main/NOTICE
- Benchmarks detallados: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored/blob/main/BENCHMARKS.md
