# IteraCompute/Qwen3-32B-NVFP4

## Resumen

IteraCompute/Qwen3-32B-NVFP4 es una cuantizacion en formato NVFP4 (W4A16) del modelo denso Qwen/Qwen3-32B, publicada por IteraCompute. El objetivo es reducir el peso del checkpoint de 61,02 GiB en BF16 a 19,25 GiB (-68,5 %), de modo que un modelo de 32.800 millones de parametros pueda servirse en una unica GPU de 24-32 GB (RTX 4090, L4, RTX 5090 o RTX PRO 6000) mediante vLLM.

La cuantizacion aplica FP4 E2M1 con `group_size=16` y escalas de bloque FP8-E4M3 a las 448 proyecciones lineales densas de las 64 capas, manteniendo en BF16 nativo las capas sensibles: `embed_tokens`, `lm_head`, las 128 QK-Norms y las 129 RMSNorms. El autor reporta una fidelidad media de 20,466 dB de SQNR (RMSE aproximado del 9,48 %).

Es relevante porque permite desplegar un modelo de razonamiento y codigo de la familia Qwen3 en hardware consumer de gama alta, algo inviable con el checkpoint BF16 original, y porque el pipeline de cuantizacion y las sumas SHA256 se publican de forma abierta bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3ForCausalLM), 64 capas, hidden_size=5120, intermediate_size=25600 |
| Parametros totales | 32,8B (modelo base Qwen3-32B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el ejemplo de despliegue con vLLM (contexto nativo del modelo base no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | NVFP4 W4A16 (FP4 E2M1, group_size=16, escalas FP8-E4M3); capas sensibles en BF16 |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (compressed-tensors), 5 shards, 1.603 tensores, 19,25 GiB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen3-32B, un transformer denso de 64 capas con `hidden_size=5120` e `intermediate_size=25600`. IteraCompute cuantiza las 448 proyecciones lineales densas con NVFP4 E2M1 y `group_size=16`, usando escalas de bloque FP8-E4M3 y una `weight_global_scale` co-fusionada de forma identica para los pares `gate_proj`/`up_proj` y `q_proj`/`k_proj`/`v_proj`. Las capas consideradas sensibles (embeddings de 152K, `lm_head`, QK-Norms y RMSNorms) se conservan en BF16 nativo.

El checkpoint se construyo a partir del commit fijado `9216db5781bf21249d130ec9da846c4624c16137` del modelo base, con verificacion estructural previa (`scripts/validate_artifact.py`), `SHA256SUMS` bit-exacto y un `quantization-run.json` que documenta la ejecucion. El pipeline es abierto y esta en el repositorio `IteraCompute/qwen4-35b-a3b-quant`. No se proporcionan datos sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional y razonamiento, segun las etiquetas del modelo (`reasoning`, `conversational`).
- Generacion y asistencia de codigo (`coding`).
- Capacidades multilingues: ingles, chino y otros idiomas.
- Compatible con vLLM como libreria de inferencia y con `compressed-tensors` para carga cuantizada.
- Modo de razonamiento del modelo base Qwen3 (etiquetas think), heredado del checkpoint original.
- Capacidades de tool calling y agentes: no disponible en la informacion proporcionada para esta cuantizacion concreta.

## Casos de uso

- Despliegue en GPU consumer de gama alta: servir un modelo de 32,8B en una RTX 4090 o RTX 5090 de 24-32 GB con vLLM, usando `--max-model-len 32768` y KV cache en FP8, algo imposible con el checkpoint BF16 de 61 GiB.
- Asistente de codigo en local: el modelo puede integrarse en un IDE o pipeline de revision de codigo, aprovechando su capacidad de generacion de codigo y su contexto de 32K tokens para analizar ficheros y diffs completos.
- Razonamiento multi-paso en entornos con privacidad de datos: al ejecutarse en una sola GPU local, permite procesar documentacion sensible sin enviar datos a APIs externas.
- Servicio de chat multilingue: soporta conversaciones en ingles, chino y otros idiomas, adecuado para atencion al usuario en entornos con requisitos de soberania de datos.
- Prototipado e investigacion: el checkpoint cuantizado y el pipeline abierto permiten reproducir y comparar tecnicas de cuantizacion NVFP4 frente a MXFP4 en el mismo modelo base.
- Evaluacion de calidad de cuantizacion: con 20,466 dB de SQNR medio y RMSE del 9,48 %, sirve como referencia para medir el impacto de NVFP4 en tareas de razonamiento y codigo antes de adoptarlo en produccion.
- Inferencia por lotes en una unica GPU: con `--enable-prefix-caching` y `--gpu-memory-utilization 0.90`, puede atender cargas de generacion de texto con prefijos repetidos (por ejemplo, prompts de sistema largos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio (lineales) | 20,466 dB |
| SQNR minimo | 20,41 dB |
| RMSE aproximado | 9,48 % |
| Tamano del checkpoint | 19,25 GiB (frente a 61,02 GiB en BF16, -68,5 %) |
| Capas cuantizadas | 448 proyecciones lineales en 64 capas |
| Capas en BF16 nativo | `embed_tokens`, `lm_head`, 128 QK-Norms, 129 RMSNorms |

## Requisitos de hardware

- VRAM estimada para inferencia: 19,25 GiB de pesos mas overhead de KV cache y activaciones; el autor indica que cabe en una GPU de 24-32 GB.
- GPU recomendadas: RTX 4090 (24 GB), L4 (24 GB), RTX 5090 (32 GB), RTX PRO 6000 (32 GB) y A100 (80 GB). Las etiquetas del modelo mencionan Blackwell y RTX 5090 para el kernel NVFP4.
- Cabe en GPU consumer: si, en RTX 4090 y RTX 5090; el modelo base BF16 requeria 1x 80 GB A100/H100 o 2x 48 GB.
- Opciones de despliegue: vLLM (libreria declarada), con `--tensor-parallel-size 1`, `--enable-prefix-caching`, `--max-model-len 32768`, `--gpu-memory-utilization 0.90` y `--kv-cache-dtype fp8`. Otras opciones como llama.cpp u Ollama no estan indicadas en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano checkpoint | SQNR medio | Licencia | Notas |
|---|---|---|---|---|---|---|
| IteraCompute/Qwen3-32B-NVFP4 | 32,8B densos | 32K en ejemplo vLLM | 19,25 GiB | 20,466 dB | Apache-2.0 | NVFP4 W4A16, group_size=16, escalas FP8-E4M3; orientado a Blackwell |
| IteraCompute/Qwen3-32B-MXFP4 | 32,8B densos | no disponible | 18,34 GiB | 18,922 dB | Apache-2.0 | Build hermana en OCP MXFP4 (group_size=32, E8M0); compatible con Marlin, Blackwell y AMD ROCm |
| Qwen/Qwen3-32B (BF16) | 32,8B densos | no disponible | 61,02 GiB | referencia | Apache-2.0 | Requiere 1x 80 GB o 2x 48 GB |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision: RMSE aproximado del 9,48 % en las proyecciones lineales; el impacto en tareas de razonamiento y codigo no esta medido con benchmarks en la informacion disponible.
- El kernel NVFP4 esta orientado a NVIDIA Blackwell; en arquitecturas anteriores el rendimiento y la compatibilidad pueden variar.
- Riesgo de alucinacion inherente al modelo base Qwen3-32B; no se han publicado evaluaciones especificas para esta version cuantizada.
- Sesgos conocidos del modelo base no documentados en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-32B.
- El contexto practico depende de la configuracion de vLLM y de la VRAM disponible; el ejemplo usa 32.768 tokens con KV cache en FP8.
- El recuento de descargas (62) y likes (0) indica un modelo reciente y poco validado por la comunidad; conviene evaluar su calidad antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Qwen3-32B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Build hermana MXFP4: https://huggingface.co/IteraCompute/Qwen3-32B-MXFP4
- Coleccion de modelos FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio del pipeline de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
