# IteraCompute/Qwen3-32B-NVFP4

## Resumen

IteraCompute/Qwen3-32B-NVFP4 es una version cuantizada en NVFP4 (W4A16) del modelo Qwen/Qwen3-32B de Alibaba, publicada por IteraCompute. El modelo base es un transformer denso de 32.800 millones de parametros con 64 capas, `hidden_size=5120` e `intermediate_size=25600`, disenado para razonamiento, generacion de codigo y tareas conversacionales multilingues (principalmente ingles y chino).

La aportacion de esta build es la compresion: reduce el checkpoint de 61,02 GiB en BF16 a 19,25 GiB (-68,5%), lo que permite servir el modelo en una unica GPU de 24-32 GB (RTX 4090, L4, RTX 5090 o RTX PRO 6000) mediante vLLM. La cuantizacion usa NVFP4 E2M1 con `group_size=16` y escalas de bloque FP8-E4M3 sobre las 448 proyecciones lineales densas, manteniendo en BF16 nativo las capas sensibles: `embed_tokens`, `lm_head`, las 128 QK-Norms y las 129 RMSNorms.

Es relevante porque demuestra que un modelo denso de 32B puede ejecutarse en hardware consumer de gama alta con una fidelidad de cuantizacion medida (20,466 dB de SQNR medio, RMSE aproximado del 9,48%), algo que antes requeria una A100/H100 de 80 GB o dos GPUs de 48 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3ForCausalLM), 64 capas, hidden_size=5120, intermediate_size=25600 |
| Parametros totales | 32.800 millones (32.8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32.768 tokens en la configuracion de servicio recomendada (`--max-model-len 32768`); el modelo base Qwen3-32B soporta contextos mayores, pero la model card no detalla el maximo nativo |
| Tipos de cuantizacion | NVFP4 (W4A16) con `group_size=16` y escalas FP8-E4M3; capas sensibles en BF16 nativo |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (5 shards, 1.603 tensores, 20,7 GB de repo) |

## Arquitectura y entrenamiento

El modelo base Qwen3-32B es un transformer decoder-only denso con 64 capas, dimension oculta de 5120 y dimension intermedia de 25600, con QK-Norm (`q_norm` y `k_norm`) en cada capa de atencion y RMSNorm en las capas de normalizacion. Esta build no modifica la arquitectura: sustituye las 448 proyecciones lineales densas (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) por versiones cuantizadas en NVFP4 E2M1 con escalas de bloque FP8-E4M3 y `group_size=16`, co-fusionando `weight_global_scale` de forma identica entre `gate_proj`/`up_proj` y entre `q_proj`/`k_proj`/`v_proj`.

Las capas consideradas sensibles se conservan en BF16 nativo: los 152K parametros no atados de `embed_tokens` y `lm_head`, las 128 QK-Norms y las 129 RMSNorms. El layout exacto del checkpoint es: 448 capas lineales cuantizadas (16,35 GiB) mas 2,90 GiB de tensores BF16 preservados, distribuidos en 5 shards. La cuantizacion se construyo desde el commit fijado `9216db5781bf21249d130ec9da846c4624c16137` del modelo base, con verificacion estructural previa (`scripts/validate_artifact.py`), `SHA256SUMS` bit-exacto y `quantization-run.json`. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset) ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, chino y otros idiomas.
- Razonamiento (modo thinking del modelo base Qwen3, con etiquetas think) y resolucion de problemas de varios pasos.
- Generacion de codigo y tareas de programacion.
- Matematicas y razonamiento logico.
- Soporte de tool calling y function calling heredado del modelo base Qwen3-32B.
- Capacidades de agente y razonamiento multi-paso (multi-step reasoning).
- Capacidades multilingues (en, zh y multilingue).
- Servido optimizado con vLLM, incluyendo prefix caching y KV cache en FP8.

## Casos de uso

- Asistente de codigo en local: el modelo puede ejecutarse en una RTX 5090 o RTX 4090 de 24 GB con vLLM, generando codigo y explicaciones sin depender de APIs externas, gracias a sus 32.8B de parametros densos y su soporte de tool calling.
- Atencion al cliente automatizada: con una ventana de 32.768 tokens configurada, puede gestionar conversaciones multi-turno largas con historial extenso y contexto de producto.
- Agentes autonomos con tool calling: integrado en un framework de agentes, el modelo puede planificar pasos, invocar herramientas y razonar sobre resultados intermedios en modo thinking.
- Analisis de documentos largos en chino e ingles: la ventana de contexto de 32K permite resumir, extraer informacion y responder preguntas sobre contratos, informes o documentacion tecnica.
- Generacion de codigo en pipelines de CI/CD: sirve como modelo de revision de codigo o generacion de tests en un runner con GPU de 24 GB, con latencia controlada mediante vLLM y prefix caching.
- Prototipado de investigacion en IA: al ser Apache-2.0 y caber en una sola GPU consumer, es adecuado para experimentos de fine-tuning ligero, evaluacion de tecnicas de cuantizacion o comparativas NVFP4 frente a MXFP4.
- Despliegue on-premise con requisitos de privacidad: empresas que no pueden enviar datos a la nube pueden servir el modelo en una estacion de trabajo con RTX PRO 6000 o RTX 5090.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Tamano del checkpoint | 19,25 GiB (20,67 GB) |
| Reduccion frente a BF16 | -68,5% (vs 61,02 GiB) |
| SQNR medio de capas lineales | 20,466 dB |
| SQNR minimo | 20,41 dB |
| RMSE aproximado | 9,48% |
| Capas lineales cuantizadas | 448 |
| Tensores BF16 preservados | 2,90 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: 19,25 GiB de pesos mas KV cache y overhead de vLLM; con `--gpu-memory-utilization 0.90` y KV cache en FP8, cabe en una GPU de 24 GB para contextos moderados y en 32 GB con mayor margen.
- GPU recomendadas: RTX 5090 (32 GB), RTX 4090 (24 GB), L4 (24 GB), RTX PRO 6000 (Blackwell), A100/H100 (80 GB) para mayor throughput o contextos mas largos.
- Cabe en GPU consumer: si, en RTX 4090 y RTX 5090; la build NVFP4 esta optimizada para Blackwell (RTX 5090, RTX PRO 6000, B200), mientras que la hermana MXFP4 cubre mejor Hopper/Ampere con Marlin y AMD ROCm.
- Opciones de despliegue: vLLM (libreria declarada, con ejemplo de `vllm serve`), tensor-parallel-size 1, prefix caching y KV cache FP8. No se mencionan otras opciones como llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano del checkpoint | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Qwen3-32B-NVFP4 | 32.8B denso | 32.768 tokens (configuracion recomendada) | 19,25 GiB | Apache-2.0 | Hugging Face, vLLM |
| IteraCompute/Qwen3-32B-MXFP4 | 32.8B denso | No disponible | 18,34 GiB | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-32B (BF16) | 32.8B denso | No disponible en la informacion | 61,02 GiB | Apache-2.0 | Hugging Face |

La build NVFP4 ofrece mayor fidelidad de cuantizacion (20,466 dB de SQNR frente a 18,922 dB de la MXFP4) a cambio de un tamano ligeramente mayor (19,25 GiB frente a 18,34 GiB). La MXFP4 es preferible en hardware Hopper/Ampere con Marlin o en AMD ROCm. Frente al BF16 original, la NVFP4 reduce el peso un 68,5% y permite servir en una sola GPU de 24-32 GB en lugar de requerir 80 GB o dos GPUs de 48 GB.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de precision (RMSE aproximado del 9,48% en las capas lineales); no se han publicado evaluaciones de tareas (MMLU, HumanEval, GSM8K) para verificar el impacto real en calidad frente al BF16.
- El modelo base Qwen3-32B puede alucinar y presenta sesgos propios de los datos de entrenamiento; la cuantizacion puede amplificar estos efectos en tareas sensibles.
- El soporte de idiomas se centra en ingles y chino; el rendimiento en castellano no esta documentado.
- Requiere hardware NVIDIA Blackwell para aprovechar al maximo el formato NVFP4; en arquitecturas anteriores puede requerir caminos de ejecucion alternativos no detallados en la model card.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de la licencia del modelo base Qwen3-32B.
- La model card no detalla el maximo de contexto nativo del modelo base ni datos de entrenamiento; la configuracion de 32.768 tokens es una recomendacion de servicio, no necesariamente el limite del modelo.
- El recuento de parametros de la ficha de Hugging Face aparece sin verificar; el dato de 32.8B proviene de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Qwen3-32B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Build hermana MXFP4: https://huggingface.co/IteraCompute/Qwen3-32B-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Pipeline de cuantizacion (GitHub): https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Sitio de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
