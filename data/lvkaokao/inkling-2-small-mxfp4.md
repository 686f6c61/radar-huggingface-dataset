# lvkaokao/Inkling-2-Small-MXFP4

## Resumen

Inkling-2-Small-MXFP4 es un checkpoint cuantizado en formato MXFP4 del modelo multimodal `thinkingmachines/Inkling-2-Small`, producido por el usuario `lvkaokao` mediante Intel Neural Compressor (`inc-quant`, rama `feat/inc-auto-quant`) y AutoRound 0.17.0 en modo *model-free*. El objetivo declarado es una conversión "on-par": transformar a MXFP4 exactamente los módulos de expertos que en el modelo de referencia están en NVFP4 (capas 0–39), manteniendo sin cambios las capas MXFP8 (40–47) y todos los módulos no expertos en BF16.

El modelo base es una arquitectura MoE multimodal de tipo `Inkling2ForConditionalGeneration` con 48 capas y 384 expertos por capa con top-8 de activación, orientada a tareas de *image-text-to-text* (pipeline `image-text-to-text`). El checkpoint resultante ocupa 374,77 GB (349,03 GiB) repartidos en 24 shards con 1610 tensores, lo que lo convierte en un modelo de gran escala que exige despliegues multi-GPU con paralelismo tensorial.

Su relevancia actual reside en el ecosistema de cuantización de precisión muy baja: MXFP4 (bloques de 32 elementos, escalas E8M0) reduce el coste de memoria de los expertos en comparación con el layout NVFP4/MXFP8 híbrido del original, aunque con una advertencia importante: el soporte en vLLM 0.36.0 requiere un parche que reescala los pesos MXFP4 a MXFP8 en carga, por lo que la ejecución en GPU no es W4A4 nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`Inkling2ForConditionalGeneration`), 48 capas, 384 expertos/capa, top-8 |
| Parametros totales | No disponible (el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 (group_size 32, simetrico, escalas uint8 E8M0) en expertos de capas 0-39; MXFP8 heredado en expertos de capas 40-47; BF16/F32 en modulos no expertos |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, formato `llm_compressor` / `compressed-tensors` (`mxfp4-pack-quantized`), 24 shards, 1610 tensores propios (más 1770 indexados en `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base `thinkingmachines/Inkling-2-Small`: un transformer multimodal con 48 capas y una capa MLP de tipo Mixture-of-Experts con 384 expertos por capa y selección top-8. El modelo base no es BF16 nativo: sus expertos usan NVFP4 en las capas 0–39 y MXFP8 en las capas 40–47, mientras que las proyecciones de atención, el router MoE (`mlp.gate`), las convoluciones de estado (`k_sconv`, `v_sconv`, `attn_sconv`), los embeddings (`embed`/`unembed`) y toda la torre visual (`model.visual.*`) permanecen en BF16/F32. Según la auditoría de exportación, los 1418 tensores no expertos protegidos no presentan discrepancias de nombre ni de tipo.

La conversión a MXFP4 se realizó con AutoRound en modo `model_free: true`, `iters: 0`, es decir, una conversión RTN (`round-to-nearest`) sin calibración por gradiente: `bits=4`, `act_bits=4`, `data_type="mx_fp"`, `group_size=32`, `act_group_size=32`, simétrico y con activaciones dinámicas. Se cuantizaron 80 objetivos explícitos (`model.llm.layers.{0..39}.mlp.experts.{w13_weight, w2_weight}`): 80 esperados, 80 empaquetados, sin módulos extra ni ausentes. El `kv_cache_scheme` es nulo. No se conoce información sobre el corpus de entrenamiento del modelo base, el número de tokens procesados ni sobre etapas de RLHF o DPO.

## Capacidades

- Generación de texto y respuestas conversacionales multi-turno (tag `conversational`).
- Procesamiento de imagen y texto combinados: el pipeline es `image-text-to-text`, con torre visual en BF16 conservada intacta.
- Razonamiento y razonamiento multi-paso, inherentes a los modelos de la familia Inkling según la arquitectura reportada por los módulos de atención y router MoE (no se detallan capacidades específicas en la información disponible).
- Capacidad multilingüe: no disponible (no se han publicado idiomas soportados).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente: no disponible.
- Modo "thinking": no disponible.
- Decodificación especulativa basada en el cabecero DSpark/MTP: **no incluida** en este export (se excluyeron los 82 tensores de `mtp.safetensors`).

## Casos de uso

- Atención al cliente multimodal automatizada: al aceptar imágenes y texto, el modelo puede gestionar conversaciones multi-turno con capturas de pantalla, recibos o documentos adjuntos. Es adecuado para asistentes de primer nivel siempre que el contexto soportado se haya validado con la ventana real del modelo base.
- Análisis documental con MoE de gran tamaño: la arquitectura de 384 expertos por capa permite especialización interna por tipo de entrada, por lo que puede integrarse en pipelines de extracción de información de facturas, tickets o contratos con OCR previo.
- Investigación en cuantización extrema: este checkpoint es un banco de pruebas reproducible de MXFP4 frente a NVFP4/MXFP8, con auditorías de exportación incluidas (`kernel_analysis.md`, `export_audit_onpar.json`), útil para quienes estudian degradación de precisión en modelos MoE multinivel.
- Evaluación comparativa de modelos cuantizados: al mantener la parte MXFP8 del original y solo convertir a MXFP4 las capas 0–39, sirve para medir el impacto aislado del cambio de formato en capas concretas con `lm-eval` 0.4.13.
- Generación visual asistida en entornos de alto presupuesto: la torre visual en BF16 permite tareas de descripción de imagen o VQA en un despliegue de 8× GPU con TP=8.
- Base para ajuste fino de precisión mixta: las proyecciones de atención, router y embeddings en BF16 permiten aplicar LoRA o adaptadores sobre módulos no cuantizados sin reconstruir los expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que la medición de divergencia KL y flip-rate con QDA no pudo ejecutarse porque el ejecutable `qda-kl` no estaba disponible. Tampoco se midió decodificación especulativa (deshabilitada tanto en baseline como en candidato).

## Requisitos de hardware

- VRAM estimada: no disponible como cifra explícita; el artefacto en disco ocupa 374,77 GB (349,03 GiB), por lo que el modelo no cabe en una sola GPU de consumo.
- Hardware medido por el autor: 8 × NVIDIA RTX PRO 6000 Blackwell Server Edition (SM120), con TP=8 obligatorio por el layout de memoria de expertos de esta configuración.
- GPU recomendadas: configuraciones multi-GPU de 80 GB o superior (H100, B200, RTX PRO 6000); para referencia, el entorno medido usó 8 GPU de esa clase.
- Opciones de despliegue: vLLM 0.36.0 con el parche 0002 del autor (reescala MXFP4→MXFP8 en carga y ejecuta el camino MXFP8 nativo de expertos); llama.cpp, Ollama o TGI no están documentados para este formato `compressed-tensors mxfp4-pack-quantized`.
- Latencia y throughput: no disponibles.
- Nota de plataforma: el entorno medido usa CUDA 13.2 con `runpod/pytorch:3.1.1-cu1320-torch2150-ubuntu2404` y `torch==2.14.0`, `vllm==0.36.0`, `auto-round==0.17.0`, `transformers==5.27.1`, `lm-eval==0.4.13`.

## Comparativa con modelos similares

| Modelo | Tipo/formato | Capas | Expertos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lvkaokao/Inkling-2-Small-MXFP4` | MoE multimodal, MXFP4 en capas 0-39, MXFP8 en 40-47 | 48 | 384 / top-8 | Apache-2.0 | Hugging Face |
| `thinkingmachines/Inkling-2-Small` (modelo base) | MoE multimodal, NVFP4 (0-39) + MXFP8 (40-47) | 48 | 384 / top-8 | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoría | No disponible | - | - | - | - |

El único comparable directo en la información disponible es el propio modelo base, del que este checkpoint difiere únicamente en el formato de los expertos de las capas 0–39 y en la exclusión del cabecero MTP.

## Limitaciones y advertencias

- **No es un checkpoint nativo FP4 en ejecución**: el soporte de vLLM 0.36.0 no contempla `mxfp4-pack-quantized` para `Inkling2`, y el parche del autor reescala (sin pérdida) a MXFP8 en la carga. La ejecución real en GPU es MXFP8, no W4A4.
- **Eliminación del cabecero MTP/DSpark**: no se incluyen los 82 tensores de `mtp.safetensors`, por lo que no está disponible la decodificación especulativa.
- **Sin métricas de calidad**: no se han recogido mediciones de divergencia KL ni de flip-rate, y no hay resultados de benchmarks publicados. No se conoce la degradación introducida por la cuantización MXFP4 RTN (`iters=0`).
- **Idiomas no declarados**: no hay lista oficial de idiomas soportados; no debe asumirse cobertura multilingüe en producción.
- **Riesgo de alucinación en modelos multimodales**: no hay información específica sobre mitigaciones; debe asumirse el comportamiento estándar de un modelo multimodal de gran tamaño.
- **Ventana de contexto desconocida**: la longitud de contexto no se declara en la información disponible; no es seguro asumir 32k, 128k ni ningún valor concreto.
- **Coste de despliegue elevado**: el artefacto ocupa 349,03 GiB en disco y requiere TP=8 en el entorno medido; no es viable en GPU de consumo.
- **Licencia Apache-2.0**: la del checkpoint; el modelo base declara también Apache-2.0, pero deben revisarse las condiciones del modelo original y cualquier dependencia de vLLM/Intel Neural Compressor en la rama `feat/inc-auto-quant`.
- **Reproducibilidad**: la cuantización depende de una rama en desarrollo de Intel Neural Compressor y de un parche específico (`Patch 0002`); otras versiones de vLLM pueden no cargar el checkpoint directamente.

## Enlaces

- Hugging Face: https://huggingface.co/lvkaokao/Inkling-2-Small-MXFP4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Intel Neural Compressor (rama `feat/inc-auto-quant`): https://github.com/intel/neural-compressor
- AutoRound (0.17.0): https://github.com/intel/auto-round
- vLLM (0.36.0, requerido con parche 0002): https://github.com/vllm-project/vllm
