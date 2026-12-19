# IteraCompute/GLM-4.5-Air-MXFP4

## Resumen
IteraCompute/GLM-4.5-Air-MXFP4 es una version cuantizada en OCP MXFP4 del modelo zai-org/GLM-4.5-Air, un transformer MoE de 106B parametros totales y 12B activos con 46 capas de backbone mas una capa MTP (multi-token prediction) inline y 128 expertos. La cuantizacion reduce el checkpoint de 205,77 GiB en BF16 a 69,27 GiB (-66,3%), lo que permite ejecutar el modelo completo en una unica GPU de 80-96 GB (H100/A100 con Marlin, RTX PRO 6000 Blackwell o AMD ROCm MI350X/MI355X).

El trabajo lo firma IteraCompute y se apoya en el formato `compressed-tensors` con cuantizacion W4A16 (pesos MXFP4 con escalas E8M0 por bloque de 32 y activaciones en BF16). La atencion, los expertos compartidos, los routers, los embeddings y la capa 46 de MTP se mantienen en BF16 nativo, de modo que la perdida de fidelidad se concentra en las 17.283 matrices de expertos enrutados y MLP de la capa 0. La licencia MIT y la compatibilidad con vLLM lo hacen relevante para despliegues de modelos grandes en hardware de gama alta pero asequible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Glm4MoeForCausalLM), 46 capas de backbone + 1 capa MTP inline |
| Parametros totales | 106B (modelo base); 12B activos |
| Parametros activos | 12B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 W4A16 (grupo 32, escalas E8M0), expertos y MLP en MXFP4; atencion, expertos compartidos, routers, MTP, embeddings y lm_head en BF16 |
| Idiomas soportados | en, zh, multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors (16 shards, 35.612 tensores), compatible con `compressed-tensors` y vLLM |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos con 128 expertos enrutados por capa, 46 capas de backbone y una capa 46 adicional de multi-token prediction (MTP) usada como cabeza especulativa. La cuantizacion de IteraCompute aplica MXFP4 solo a las 17.283 matrices de expertos enrutados y al MLP de la capa 0 (49,37 GiB cuantizados), dejando 19,89 GiB en BF16 nativo: las 46 capas de atencion (`self_attn.*`), los 45 expertos compartidos, los 45 routers MoE, toda la capa 46 de MTP (`model.layers.46.*`, `eh_proj`, `shared_head.head`) y `embed_tokens`/`lm_head`.

El metodo de cuantizacion realiza una busqueda MSE por bloque de 32 pesos entre tres candidatos de exponente E8M0 (`E_base - 1`, `E_base`, `E_base + 1`), obteniendo un SQNR medio de 18,999 dB (minimo 18,13 dB, RMSE aproximado del 11,22%). El checkpoint se construyo desde el commit fijado `a24ceef6ce4f3536971efe9b778bdaa1bab18daa` de zai-org/GLM-4.5-Air, con validacion estructural (`scripts/validate_artifact.py`), `SHA256SUMS` y `quantization-run.json`. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el proceso de RLHF/DPO del modelo base en la documentacion proporcionada.

## Capacidades
- Generacion de texto conversacional y de proposito general en ingles, chino y otros idiomas (etiqueta multilingue).
- Razonamiento (etiqueta `reasoning`): el modelo base GLM-4.5-Air incorpora modo de razonamiento con etiquetas think.
- Generacion de codigo (etiqueta `coding`).
- Uso agentico y razonamiento multi-paso (etiqueta `agentic`).
- Decodificacion especulativa mediante la capa 46 de MTP preservada en BF16.
- Compatibilidad con tool calling / function calling: no disponible explicito en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso
- Asistente de codigo en produccion: el modelo puede integrarse en pipelines de revision y generacion de codigo en ingles y chino, aprovechando su tamano activo de 12B para mantener latencia baja en una unica GPU de 80 GB.
- Agentes autonomos multi-paso: la etiqueta `agentic` y la cabeza MTP permiten planificacion y ejecucion de tareas encadenadas con decodificacion especulativa, reduciendo el coste por token en flujos de agentes.
- Razonamiento tecnico y matematico: el modo de razonamiento del modelo base es adecuado para resolver problemas complejos con trazas intermedias, desplegado en vLLM con `--tensor-parallel-size 1`.
- Atencion al cliente bilingue (ingles/chino): el soporte multilingue permite atender conversaciones multi-turno en ambos idiomas sin cambiar de modelo.
- Investigacion sobre cuantizacion FP4: este checkpoint sirve como referencia reproducible (MIT, SHA256SUMS, `quantization-run.json`) para estudiar el impacto de MXFP4 W4A16 en modelos MoE grandes.
- Despliegue en hardware AMD: la compatibilidad con ROCm MI350X/MI355X permite servir un modelo de 106B en infraestructura AMD sin depender de GPUs NVIDIA.
- Evaluacion comparativa NVFP4 vs MXFP4: permite medir en produccion la diferencia de fidelidad (18,999 dB frente a 20,437 dB del gemelo NVFP4) y el ahorro de ~3 GiB de KV cache.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento proporcionados son de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio (MSE) | 18,999 dB |
| SQNR minimo | 18,13 dB |
| RMSE aproximado | 11,22% |
| Tamano del checkpoint | 69,27 GiB (74,37 GB) |
| Reduccion frente a BF16 | -66,3% (205,77 GiB -> 69,27 GiB) |

## Requisitos de hardware
- VRAM estimada para inferencia: el checkpoint pesa 69,27 GiB, por lo que se necesita una GPU de al menos 80 GB para pesos mas overhead de KV cache; con 96 GB queda margen adicional (~3 GiB extra de KV headroom frente al gemelo NVFP4).
- GPU recomendadas: 1x H100 80 GB o A100 80 GB con kernels Marlin; 1x RTX PRO 6000 Blackwell 96 GB; AMD ROCm MI350X/MI355X. El modelo BF16 original requeria 4x H100/A100 de 80 GB o 2x H200 de 141 GB.
- Cabe en GPU consumer: no, el checkpoint de 69,27 GiB excede la VRAM de cualquier GPU consumer actual (maximo 48 GB en RTX 6000 Ada / RTX 4090 24 GB).
- Opciones de despliegue: vLLM (libreria declarada, con `--tensor-parallel-size 1`), kernels Marlin para H100/A100, soporte Blackwell y AMD ROCm. No se menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano checkpoint | SQNR | Licencia | Hardware |
|---|---|---|---|---|---|
| zai-org/GLM-4.5-Air (BF16) | 106B totales / 12B activos | 205,77 GiB | Referencia | MIT | 4x H100/A100 80 GB o 2x H200 141 GB |
| IteraCompute/GLM-4.5-Air-MXFP4 | 106B totales / 12B activos | 69,27 GiB | 18,999 dB | MIT | 1x 80-96 GB (Blackwell, Marlin, ROCm) |
| IteraCompute/GLM-4.5-Air-NVFP4 | 106B totales / 12B activos | 72,17 GiB | 20,437 dB | MIT | 1x 80-96 GB H100 / RTX PRO 6000 |

La version MXFP4 prioriza compatibilidad amplia (NVIDIA Marlin, Blackwell y AMD ROCm) y ~3 GiB extra de KV headroom, mientras que NVFP4 ofrece mayor fidelidad (+1,5 dB de SQNR) con escalas FP8-E4M3 y grupo 16, limitado a NVIDIA Blackwell.

## Limitaciones y advertencias
- La cuantizacion MXFP4 introduce un error medio de cuantizacion de 18,999 dB SQNR (RMSE ~11,22%), con un minimo de 18,13 dB; puede degradar tareas sensibles a precision numerica como matematicas o codigo complejo.
- El modelo base puede presentar sesgos conocidos y riesgo de alucinacion; no se han publicado evaluaciones de seguridad ni de sesgo en la informacion disponible.
- Longitud de contexto no documentada en la ficha; no se puede garantizar el rendimiento en ventanas largas.
- Soporte de idiomas limitado principalmente a ingles y chino; el rendimiento en castellano no esta verificado.
- Licencia MIT: permite uso comercial sin restricciones, pero el usuario debe verificar el cumplimiento de la licencia del modelo base zai-org/GLM-4.5-Air.
- Requiere hardware de 80-96 GB por GPU; no es desplegable en GPUs consumer.
- El recuento de parametros de la ficha de Hugging Face esta marcado como no verificado; los datos de tamano provienen de la model card del autor.
- Compatibilidad de despliegue limitada a vLLM y kernels especificos (Marlin, Blackwell, ROCm); no hay soporte documentado para llama.cpp, Ollama o TGI.

## Enlaces
- Hugging Face: https://huggingface.co/IteraCompute/GLM-4.5-Air-MXFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.5-Air
- Gemelo NVFP4: https://huggingface.co/IteraCompute/GLM-4.5-Air-NVFP4
- Coleccion HF de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
