# geodesic-research/vea_study_30b_nemotron_base_unfiltered_sft

## Resumen

vea_study_30b_nemotron_base_unfiltered_sft es un ajuste fino supervisado (SFT) de razonamiento sobre el modelo base NVIDIA Nemotron 3 Nano 30B-A3B, desarrollado por Geodesic Research dentro de su suite Norm V2. El modelo parte de los pesos de nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 (revision e0ac9ee3, convertido a formato Megatron) y anade unicamente una etapa de SFT de razonamiento sobre la mezcla de post-entrenamiento filtrada por calidad del proyecto, con receta, codigo, datos y orden de datos identicos a los de su estudio de referencia. El unico parametro que varia respecto a esa receta es el warm start.

La relevancia del modelo es fundamentalmente metodologica: forma parte del analisis Nemotron Gap de Geodesic, que compara su propio pretraining y post-entrenamiento con el de NVIDIA. El pretraining es integramente de NVIDIA; Geodesic solo aporta la etapa SFT. La variante "unfiltered" se distingue de su contraparte filtrada (vea_study_30b_nemotron_base_filtered_sft) en el tratamiento del filtrado de datos, lo que la convierte en una pieza de ablacion para estudiar el efecto del filtrado de calidad en el post-entrenamiento.

Arquitectura Nemotron-H (hibrida con mezcla de expertos), 31.577.937.344 parametros totales, contexto de 32.768 tokens durante el SFT y licencia NVIDIA Open Model License. El modelo esta orientado a razonamiento en ingles y su plantilla de chat activa el modo de razonamiento por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (hibrida, MoE, norm-v2) |
| Parametros totales | 31.577.937.344 |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | 32.768 tokens (longitud de secuencia del SFT) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | NVIDIA Open Model License (license: other) |
| Formato de pesos | safetensors (exportado desde Megatron torch_dist con megatron-bridge, TP1/EP4) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Nemotron-H de NVIDIA, una familia hibrida con capas de mezcla de expertos (MoE) y normalizacion norm-v2, segun las etiquetas del repositorio. Los pesos se exportaron desde checkpoints Megatron torch_dist mediante megatron-bridge con tensor parallel 1 y expert parallel 4; el `megatron_run_config.yaml` de cada revision incorpora dos ediciones del exportador (especificacion del stack MoE a nivel de modulo y `moe_experts_impl: te_grouped` en lugar de `torch_grouped`), sin cambios en los pesos.

El entrenamiento consiste en una unica etapa SFT de 5.976 iteraciones sobre 50.130.321.408 tokens (50,1B), con longitud de secuencia 32.768, batch global de 256 secuencias (8.388.608 tokens por iteracion), learning rate 5e-5 con decaimiento coseno a 0 y warmup del 10% de la etapa. El tokenizador es geodesic-research/nemotron-think-history-tokenizer. Los datos proceden al 100% del subset `train` de geodesic-research/pa-warm-start-sft-xl-50b-mix-quality-filtered (revision 3f91fa1d), la mezcla de calidad filtrada de Norm SFT v4, con 9.261.591 filas y 33 subsets cuyas licencias se documentan fila a fila. El codigo se ejecuto desde una copia congelada del repositorio geodesic-megatron en el commit 02249cc7 (Megatron-LM 4c672ad8). La perdida de entrenamiento final registrada es 0,4729 en la iteracion 5.976. No se documenta RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en ingles, con modo de razonamiento activado por defecto en la plantilla de chat (`enable_thinking=True`).
- Historial de razonamiento persistente: la plantilla think-history conserva las trazas de razonamiento de los turnos previos del asistente.
- Razonamiento multi-paso y descomposicion de problemas, objetivo declarado de la etapa SFT.
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la model card, aunque plausibles dado el modelo base; no disponible como dato verificado.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Multilingue: limitado a ingles segun el campo `language`.
- Vision o audio: no disponible.

## Casos de uso

- Estudio de ablacion sobre filtrado de datos: comparar este modelo con su contraparte filtrada (vea_study_30b_nemotron_base_filtered_sft) bajo receta, datos y orden identicos permite aislar el efecto del filtrado de calidad en el post-entrenamiento. Es el uso principal declarado del modelo.
- Investigacion en razonamiento con trazas persistentes: el formato think-history permite entrenar o evaluar sistemas que reutilizan el razonamiento previo entre turnos, util para estudiar consistencia y acumulacion de contexto en cadenas de razonamiento.
- Analisis de procedencia y licencias de datos: la model card documenta la licencia de cada uno de los 33 subsets de la mezcla, lo que lo convierte en un caso de estudio para auditoria de cumplimiento en datasets de SFT.
- Reproduccion de recetas de post-entrenamiento: al publicarse codigo, commits y configuracion exactos, sirve como referencia reproducible para equipos que construyen pipelines SFT sobre Megatron-LM.
- Evaluacion comparativa de modelos hibridos MoE: con 31,6B parametros totales y contexto de 32K, es util para medir el comportamiento de arquitecturas Nemotron-H en tareas de razonamiento largo.
- Generacion de texto tecnico en ingles con contexto largo: la ventana de 32.768 tokens y el modo de razonamiento permiten procesar documentos extensos y producir analisis multi-paso, siempre que se acepte la licencia NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica registrada es la perdida de entrenamiento por checkpoint:

| Revision | Iteracion | Tokens vistos | Perdida de entrenamiento |
|---|---|---|---|
| sft_iter_1200 | 1.200 | 10.066.329.600 | 0,5007 |
| sft_iter_2400 | 2.400 | 20.132.659.200 | 0,4953 |
| sft_iter_3600 | 3.600 | 30.198.988.800 | 0,5088 |
| sft_iter_4800 | 4.800 | 40.265.318.400 | 0,4997 |
| sft_iter_5976 (main) | 5.976 | 50.130.321.408 | 0,4729 |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia de calculo, 31,6B parametros en BF16 requieren aproximadamente 63 GB solo para pesos, mas memoria para KV cache y activaciones.
- GPU recomendadas: no disponible. Por tamano, el modelo en BF16 no cabe en GPUs de consumo de 24 GB sin cuantizacion; requiere GPUs de datacenter (A100 80 GB, H100) o configuraciones multi-GPU con paralelismo de expertos.
- Cabe en GPU de consumo: no en BF16. Con cuantizacion (no documentada para este modelo) seria necesario evaluar variantes GGUF/AWQ, que no se publican en el repositorio.
- Opciones de despliegue: los pesos estan en safetensors exportados desde Megatron; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El repositorio ocupa 315,8 GB, lo que incluye multiples revisiones de checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vea_study_30b_nemotron_base_unfiltered_sft | 31,6B | 32.768 | NVIDIA Open Model License | Hugging Face (2 descargas) |
| vea_study_30b_nemotron_base_filtered_sft | 31,6B (mismo base) | 32.768 | NVIDIA Open Model License | Hugging Face |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 | 30B clase A3B | no disponible | NVIDIA Open Model License | Hugging Face |

Las tres variantes comparten arquitectura y base; la diferencia entre las dos primeras es el filtrado de la mezcla SFT. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el campo `language` declara exclusivamente en, sin evidencia de capacidades multilingues.
- Riesgo de alucinacion: es un modelo de razonamiento ajustado con SFT; no se documentan evaluaciones de factualidad ni de tasas de alucinacion.
- Sesgos: no se documenta ninguna evaluacion de sesgos ni de seguridad en la model card.
- Licencia: NVIDIA Open Model License, que impone condiciones de uso comercial distintas de las licencias permisivas habituales; es necesario revisar sus terminos antes de un despliegue en produccion.
- Procedencia de datos: la mezcla SFT incluye subsets con anotaciones de licencia ambiguas ("pending legal review", "card adds a no-redistribution clause", "card names none"), lo que introduce incertidumbre legal si se redistribuye el modelo o sus derivados.
- Uso previsto: es un artefacto de investigacion con 2 descargas y sin evaluaciones publicadas; no esta validado para produccion.
- Formato: los pesos se exportaron con una configuracion especifica de Megatron (TP1/EP4); cargarlos fuera de ese ecosistema puede requerir conversion adicional.
- Trazas de razonamiento: la plantilla conserva el razonamiento de turnos previos, lo que incrementa el consumo de contexto en conversaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geodesic-research/vea_study_30b_nemotron_base_unfiltered_sft
- Contraparte filtrada: https://huggingface.co/geodesic-research/vea_study_30b_nemotron_base_filtered_sft
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Dataset de SFT: https://huggingface.co/datasets/geodesic-research/pa-warm-start-sft-xl-50b-mix-quality-filtered
- Tokenizador: https://huggingface.co/geodesic-research/nemotron-think-history-tokenizer
