# asf0/Qwen4-35B-A3B-Strix-W4-G16

## Resumen

`asf0/Qwen4-35B-A3B-Strix-W4-G16` es una cuantizacion pura a 4 bits de los expertos enrutados del modelo MoE multimodal `Qwen/Qwen4-35B-A3B`, publicada por el usuario asf0 y orientada especificamente a aceleradores AMD Strix Halo (`gfx1151`). El checkpoint reduce los expertos enrutados (`gate_up_proj` y `down_proj`) a `W4A16` con rotaciones Walsh-Hadamard en linea de 128 puntos (`H128`), un codebook simetrico Lloyd-Max de 16 niveles (`LUT16`) y escalas empaquetadas con granularidad `group=16`, mientras mantiene en `bf16` la atencion, GDN, expertos compartidos, routers, hyper-connections, cabeza MTP y el codificador de vision.

El modelo resuelve un problema muy concreto: servir un MoE de 35B parametros totales con 3B activos en un equipo Strix Halo con memoria unificada, liberando 40,25 GiB de cache KV con `GPU_UTIL=0.80` (2,72M tokens, 20,74x a 131k). La relevancia practica es que la perdida de calidad frente al BF16 oficial es marginal en las metricas publicadas (WikiText-2 8k: +0,59% de perplejidad; GSM8K 97,6%; HumanEval 92,7%), lo que permite ejecutar un modelo de razonamiento multimodal en hardware de consumo de gama alta en lugar de en un servidor CUDA.

La contrapartida es que el checkpoint no es portable: requiere el fork `asf0/libstrix` (imagen `ghcr.io/asf0/strix-vllm:0.3.4`), y no funciona en vLLM upstream ni en ROCm estandar ni en CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4) con atencion, GDN, hyper-connections, cabeza MTP y codificador de vision; expertos enrutados cuantizados a 4 bits |
| Parametros totales | 35B (segun el nombre del modelo; recuento no verificado en el repo) |
| Parametros activos | 3B (segun el nombre del modelo; recuento no verificado en el repo) |
| Longitud de contexto | No disponible de forma explicita; los benchmarks cubren hasta 120k tokens (NIAH 120k) y la cache reportada permite 2,72M tokens a 131k |
| Tipos de cuantizacion | Solo INT4 W4A16 en expertos enrutados (`gate_up_proj`, `down_proj`), con GPTQ calibrado, `H128`, `LUT16` y `group=16`; resto de componentes en `bf16`; embeddings n-gram PLE en `float8_e4m3fn` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato `compressed-tensors`, libreria `vllm`) |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4 con 35B parametros totales y 3B activos, con codificador de vision (pipeline `image-text-to-text`), capas de atencion convencionales combinadas con GDN, hyper-connections, expertos compartidos, routers y una cabeza MTP (multi-token prediction) para decodificacion especulativa. La cuantizacion se aplica exclusivamente a los expertos enrutados; el resto de la red permanece en `bf16` para preservar la estabilidad numerica de routers, atencion y vision.

El proceso de cuantizacion es GPTQ calibrado sobre activaciones de enrutamiento capturadas por experto (196.608 tokens por capa, shrinkage `k=128.0`), con transformadas en linea `H128` de entrada e intermedias (rotaciones Walsh-Hadamard de 128 puntos), niveles simetricos `LUT16` (codebook Lloyd-Max gaussiano de 16 niveles), granularidad de escala `group=16` y embeddings n-gram PLE tomados del checkpoint oficial `Qwen/Qwen4-35B-A3B-FP8` en `float8_e4m3fn`. El autor recomienda `MTP=2` para decodificacion especulativa, cache KV en `fp8`, `--trust-remote-code`, `--engram-config={"disk_offload": false, "cpu_offload": false}` y `STRIX_LM_HEAD_W8=w4rescore`.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Razonamiento con modo thinking, evaluado en MATH-500 con 4096 tokens de presupuesto.
- Generacion de codigo (HumanEval 152/164) y matematicas (GSM8K 244/250).
- Seguimiento de instrucciones (IFEval 79,5% prompt / 85,4% instancia).
- Contexto largo verificado con NIAH al 100% en 32k, 64k y 120k tokens.
- Decodificacion especulativa mediante cabeza MTP (`MTP=2` reportado a 80,5 / 149,1 / 200,2 tok/s para `n=1 / 4 / 8`).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas del modelo no estan declarados.

## Casos de uso

- Asistente multimodal local en estacion de trabajo Strix Halo: el modelo procesa imagenes y texto con 35B parametros totales y 3B activos, cabe en memoria unificada con 40,25 GiB de cache KV libre y evita enviar datos a la nube.
- Analisis de documentos largos con recuperacion: la ventana verificada por NIAH hasta 120k tokens y la cache de 2,72M tokens permiten mantener varios documentos extensos en contexto simultaneamente para resumen y QA.
- Generacion de codigo en pipelines de desarrollo: con HumanEval al 92,7% y seguimiento de instrucciones del 79,5%, es adecuado para autocompletado, refactorizacion y generacion de tests en un entorno local sin GPU NVIDIA.
- Razonamiento matematico asistido: el modo thinking con 4096 tokens alcanza 67,4% en MATH-500, util para tutoria y resolucion de problemas paso a paso en local.
- Servicio de inferencia self-hosted con vLLM: el checkpoint esta empaquetado para `strix-vllm` con decodificacion especulativa MTP=2, lo que permite servir a varios usuarios concurrentes con throughput de hasta 200 tok/s por peticion.
- Prototipado de agentes sobre hardware AMD: al mantener routers, atencion y vision en bf16, el modelo conserva el comportamiento del base para experimentar con flujos multi-paso antes de desplegar en produccion.
- Evaluacion comparativa de cuantizacion: el repo publica KLD y perplejidad frente a BF16 y FP8, por lo que sirve como referencia reproducible para medir el impacto de W4 en MoE sobre ROCm.

## Benchmarks y rendimiento

Resultados publicados por el autor en AMD Strix Halo con cache KV `fp8`:

| Metrica | BF16 oficial | FP8 oficial | W4-G16 (este repo) |
|---|---|---|---|
| Cache KV libre (`GPU_UTIL=0.80`) | — | — | 40,25 GiB (2,72M tok, 20,74x a 131k) |
| Decode MTP=2 (`n=1 / 4 / 8`) | — | — | 80,5 / 149,1 / 200,2 tok/s |
| WikiText-2 8k KLD / PPL | Ref / 3,166 | 0,01939 / +0,70% | 0,02763 / +0,59% (3,185) |
| WikiText-2 32k KLD / PPL | Ref / 3,334 | 0,01555 / +0,29% | 0,02492 / -0,51% (Top-1 93,59%) |
| Multi-Domain 8k KLD / PPL | Ref / 1,460 | 0,01088 / -0,23% | 0,02534 / +0,41% (Top-1 97,30%) |
| GSM8K (`n=250`, greedy) | 240/250 (96,0%) | 239/250 (95,6%) | 244/250 (97,6%, p=0,219) |
| HumanEval (`n=164`) | 151/164 (92,1%) | 152/164 (92,7%) | 152/164 (92,7%, p=1,000) |
| IFEval (541 prompt / 834 inst) | 78,7% / 85,5% | 80,4% / 86,6% | 79,5% / 85,4% (p=0,712) |
| MATH-500 (thinking ON, 4096 tok) | 343/500 (68,6%) | 344/500 (68,8%) | 337/500 (67,4%, p=0,327) |
| NIAH (32k / 64k / 120k x 5) | 15/15 (100%) | 15/15 (100%) | 15/15 (100%) |

Las diferencias en GSM8K, HumanEval, IFEval y MATH-500 no son estadisticamente significativas segun los p-valores reportados; la unica degradacion apreciable es el KLD sobre WikiText-2 8k (0,02763 frente a 0,01939 del FP8).

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 48,9 GB en disco; el autor reporta 40,25 GiB de cache KV libre con `GPU_UTIL=0.80` en Strix Halo, lo que implica un consumo de pesos y overhead en torno a 40-50 GiB de memoria unificada.
- GPU recomendadas: exclusivamente AMD Strix Halo (`gfx1151`). No funciona en CUDA ni en ROCm upstream.
- GPU de consumo: si, en equipos con APU Strix Halo y memoria unificada suficiente; no cabe en GPUs NVIDIA de consumo con 24 GB.
- Despliegue: `strix-vllm` mediante la imagen `ghcr.io/asf0/strix-vllm:0.3.4` y la receta `qwen4-35b-a3b-int4.yaml` del repositorio `asf0/libstrix`. No compatible con llama.cpp, Ollama, TGI ni vLLM upstream.
- Latencia y throughput: 80,5 / 149,1 / 200,2 tok/s en decode con MTP=2 para `n=1 / 4 / 8`; latencia por token no reportada de forma independiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Qwen/Qwen4-35B-A3B` (BF16) | 35B totales / 3B activos | No disponible (NIAH hasta 120k) | Referencia | Apache-2.0 | Hugging Face, vLLM estandar |
| `Qwen/Qwen4-35B-A3B-FP8` | 35B totales / 3B activos | No disponible | +0,70% PPL en WikiText-2 8k; GSM8K 95,6% | Apache-2.0 | Hugging Face, vLLM estandar |
| `asf0/Qwen4-35B-A3B-Strix-Mixed16` | 35B totales / 3B activos | No disponible | 4/8 bits equilibrado; sin cifras publicadas | Apache-2.0 | Hugging Face, `strix-vllm` |
| `asf0/Qwen4-35B-A3B-Strix-W8` | 35B totales / 3B activos | No disponible | 8 bits casi sin perdida; sin cifras publicadas | Apache-2.0 | Hugging Face, `strix-vllm` |
| `asf0/Qwen4-35B-A3B-Strix-W4-G16` | 35B totales / 3B activos | No disponible (NIAH hasta 120k) | +0,59% PPL en WikiText-2 8k; GSM8K 97,6% | Apache-2.0 | Hugging Face, solo `strix-vllm` |

## Limitaciones y advertencias

- Portabilidad nula: requiere `asf0/libstrix` y la imagen `ghcr.io/asf0/strix-vllm:0.3.4`; no arranca en vLLM upstream, ROCm estandar ni CUDA.
- El recuento de parametros (35B totales / 3B activos) procede del nombre del modelo y no esta verificado en el repositorio; no debe usarse para estimar VRAM.
- La cuantizacion solo cubre los expertos enrutados; el resto de la red en bf16 implica que el ahorro de memoria es menor que en una cuantizacion completa.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion; el KLD de 0,02763 en WikiText-2 8k indica una deriva distribucional medible frente al BF16.
- Idiomas soportados no declarados; no hay garantia de rendimiento multilingue fuera de los idiomas evaluados implicitamente en los benchmarks.
- Tool calling y comportamiento agentico no documentados en la model card; deben validarse antes de usar en produccion.
- Configuracion de despliegue sensible: el autor exige `MTP=2`, `--kv-cache-dtype=fp8`, `--trust-remote-code`, `--engram-config={"disk_offload": false, "cpu_offload": false}` y `STRIX_LM_HEAD_W8=w4rescore`; desviarse de estos ajustes puede degradar calidad o impedir la carga.
- `--trust-remote-code` implica ejecutar codigo del repositorio; conviene auditar el checkpoint antes de desplegarlo.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y los pesos derivados deben conservar avisos de atribucion.
- Repositorio con 56 descargas y 0 likes en el momento de la consulta; ecosistema de soporte muy reducido y sin garantias de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/asf0/Qwen4-35B-A3B-Strix-W4-G16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 del que se toman los embeddings PLE: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Variante 4/8 bits: https://huggingface.co/asf0/Qwen4-35B-A3B-Strix-Mixed16
- Variante 8 bits: https://huggingface.co/asf0/Qwen4-35B-A3B-Strix-W8
- Repositorio de runtime: https://github.com/asf0/libstrix
- Imagen Docker: `ghcr.io/asf0/strix-vllm:0.3.4`
