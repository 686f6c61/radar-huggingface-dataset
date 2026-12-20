# keptn/nemochonk-nano-95B-a7b-uncensored-ktq

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored (KTQ-v1 for Radiance) es una cuantizacion de tipo "Knapsack Trellis Quant" (KTQ-v1) del checkpoint OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, publicada por el usuario keptn. El modelo es un transformer de mezcla de expertos (MoE) con torre de vision Pixtral de 30 capas en BF16, orientado a tareas de imagen-texto-a-texto y a despliegue en GPUs AMD RDNA 4 (gfx1201) mediante el runtime Radiance y el plugin radiance-ktq.

Su relevancia practica reside en la compresion: el contenedor `.rad` ocupa 50,93 GiB frente a los 59,05 GiB del checkpoint de referencia con expertos nativos OCP MXFP4, y permite mantener una ventana de contexto completa de 1.048.576 tokens en "All-VRAM" sobre dos tarjetas de 32 GiB (R9700) con tensor parallelism 2. Incluye ademas una cabeza MTP (multi-token prediction) de borrador de 98.304 filas en 2 bits con rerank exacto en int8.

El modelo base pertenece a la familia Mistral-5 y se distribuye bajo la licencia mistral-5-ecosystem-open-weight-license, con la variante "uncensored" del finetune de OpenUncensored. No hay datos publicados sobre numero de parametros activos, idiomas soportados ni resultados de benchmarks estandar (MMLU, HumanEval, GSM8K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de vision Pixtral de 30 capas (BF16) y cabeza MTP de borrador |
| Parametros totales | 95B (segun el nombre del modelo; no se detalla desglose) |
| Parametros activos | 7B (segun el nombre del modelo; no se detalla desglose) |
| Longitud de contexto | 1.048.576 tokens (1M), con perfiles alternativos de 640K |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant), formato `.rad`; expertos en MXFP4 nativo en el checkpoint base; cabeza MTP en 2 bits; KV cache en BF16 o FP8 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Contenedor `.rad` (Radiance); el checkpoint base usa safetensors con expertos MXFP4 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de la familia Mistral-5, con expertos enrutados almacenados en formato OCP MXFP4 nativo en lugar de pesos BF16 completos. La torre de vision es una Pixtral de 30 capas en BF16 que se conserva íntegra en el contenedor cuantizado. La cuantizacion KTQ-v1 comprime el trunk y los expertos mediante una representacion trellis con asignacion tipo knapsack, reduciendo el tamano de 59,05 GiB a 50,93 GiB.

El checkpoint incorpora una cabeza MTP de borrador de 98.304 filas en 2 bits con rerank exacto en int8, pensada para decodificacion especulativa. Segun la model card, los modelos Mistral-5 se post-entrenan enmascarando la perdida dentro de los tramos de control `[INST] ... [/INST]`, `[SYSTEM_PROMPT] ... [/SYSTEM_PROMPT]` y `[MODEL_SETTINGS] ... [/MODEL_SETTINGS]` (etiquetas Tekken v15 3/4, 17/18 y 36/37). No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana de hasta 1.048.576 tokens.
- Comprension de imagen y texto (pipeline image-text-to-text) mediante torre de vision Pixtral de 30 capas en BF16.
- Soporte de tool calling estructurado: la model card reporta una prueba funcional de llamada a herramienta `get_weather` superada.
- Capacidades de agente: evaluacion `openuncensored-agent-eval` con 93,64% de acierto global (103/110 items) en tareas de `answer_rate`, `agent_next_step` y `loop_recovery`.
- Cumplimiento de rol de sistema (prueba `KESTREL` superada en el smoke gate).
- Decodificacion especulativa mediante cabeza MTP de borrador de 98.304 filas.
- Variante "uncensored": el finetune base elimina filtros de contenido, segun la denominacion del checkpoint.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar hasta 1M tokens de contexto en All-VRAM sobre 2x R9700, lo que permite ingerir manuales tecnicos, informes o expedientes completos con figuras y diagramas sin troceado.
- Atencion al cliente multimodal: la combinacion de torre Pixtral y contexto de 1M permite conversaciones multi-turno con capturas de pantalla o fotos de producto, manteniendo el historial completo en memoria.
- Agentes autonomos con tool calling: la evaluacion de agente reporta 83,33% en `agent_next_step` y 95% en `loop_recovery`, adecuado para pipelines donde el modelo debe decidir la siguiente accion y recuperarse de bucles.
- Generacion de codigo asistida por imagenes: al aceptar entrada imagen-texto, puede transcribir diagramas de arquitectura o capturas de errores y generar codigo asociado en un flujo de desarrollo.
- Procesamiento por lotes en infraestructura AMD: el contenedor esta optimizado para ROCm y RDNA 4 (gfx1201), lo que lo hace adecuado para despliegues en centros de datos con GPUs AMD Radeon AI PRO R9700.
- Investigacion sobre cuantizacion de MoE: los datos de KLD (0,009524 en wikitext-2 frente a la referencia) permiten usarlo como caso de estudio reproducible de KTQ-v1 con recetas y checksums publicados.
- Despliegue de modelos sin filtros de contenido: la variante uncensored esta pensada para entornos de investigacion donde se requiere evaluar el comportamiento del modelo sin capas de rechazo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son metricas de fidelidad de cuantizacion y evaluacion de agente:

| Metrica | Valor |
|---|---|
| wikitext-2 Mean KLD (vs. referencia MXFP4) | 0,009524 |
| wikitext-2 Top-1 | 95,70% (-4,30 pp) |
| wikitext-2 PPL | 7,8456 (referencia 7,8157; 1,0038x) |
| eval160_v2 clean Mean KLD | 0,006182 |
| eval160_v2 clean Top-1 | 96,83% |
| eval160_v2 all positions Mean KLD | 0,136723 |
| eval160_v2 all positions Top-1 | 90,43% |
| openuncensored-agent-eval total | 93,64% (103/110) |
| answer_rate | 98,33% (59/60) |
| agent_next_step | 83,33% (25/30) |
| loop_recovery | 95,00% (19/20) |

## Requisitos de hardware

- VRAM estimada: 50,93 GiB para el contenedor `.rad` completo; el perfil recomendado usa 2x 32 GiB (R9700) en All-VRAM con contexto de 1M y `max-num-batched-tokens: 4096`.
- GPU recomendadas: AMD Radeon AI PRO R9700 (gfx1201, RDNA 4) en configuracion TP2. La model card no menciona soporte para NVIDIA ni para GPUs consumer de gama alta.
- Cabe en consumer GPU: no hay datos; el modelo requiere 50,93 GiB de pesos, por lo que no cabe en una GPU consumer de 24 GiB.
- Opciones de despliegue: runtime Radiance `stilldeadcode/radiance:2.11.0` con plugin `keptn42/radiance-ktq` version `ktq-2.11.0-r0.7.1` o superior; perfiles YAML para 1M lossless, 1M fast-prefill (`tp-wire: wht6`) y 640K multi-session.
- Requisitos adicionales: 32 GiB+ de RAM de sistema; opcion `p2p: off` para sistemas sin PCIe peer-to-peer; variable `KTQI_MOE_H_A8=1` para kernels all-reduce por host-mailbox.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| keptn/nemochonk-nano-95B-a7b-uncensored-ktq | 95B totales / 7B activos (segun nombre) | 1.048.576 | `.rad` (KTQ-v1) | mistral-5-ecosystem-open-weight-license | Cuantizado, 50,93 GiB, orientado a AMD RDNA 4 |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales / 7B activos (segun nombre) | No disponible | safetensors con expertos MXFP4 | No disponible | Checkpoint base, 59,05 GiB |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se han identificado modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; la variante "uncensored" implica ausencia deliberada de filtros de contenido, lo que aumenta el riesgo de generar material inapropiado.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; el KLD de 0,009524 frente a la referencia indica una degradacion pequena pero medible en la distribucion de predicciones.
- Limitaciones de idioma: los idiomas soportados no estan disponibles; la tokenizacion Tekken v15 y el post-entrenamiento con etiquetas de control sugieren un enfoque principal en ingles.
- Restricciones de licencia: la mistral-5-ecosystem-open-weight-license impone condiciones especificas para uso comercial que deben revisarse antes de produccion.
- Dependencia de hardware: el despliegue requiere GPUs AMD RDNA 4 y el runtime Radiance con plugin radiance-ktq; no hay soporte documentado para CUDA, vLLM, llama.cpp ni Ollama.
- Caveat de evaluacion: en los tramos de prompt, sistema y configuracion enmascarados durante el post-entrenamiento, la perplejidad de la referencia sin cuantizar es de 1167,24, por lo que las metricas KLD sobre esas posiciones no son interpretables como calidad de generacion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/keptn/nemochonk-nano-95B-a7b-uncensored-ktq
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq (release): https://codeberg.org/keptn42/radiance-ktq/releases/tag/ktq-2.11.0-r0.7.1
- Perfil 1M lossless: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/nemochonk-nano-tp2-1m.yaml
- Perfil 1M fast-prefill: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/nemochonk-nano-tp2-fast.yaml
- Perfil 640K multi-session: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/nemochonk-nano-tp2-640k.yaml
