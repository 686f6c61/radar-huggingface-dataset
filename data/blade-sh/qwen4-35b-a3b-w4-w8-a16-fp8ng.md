# blade-sh/Qwen4-35B-A3B-W4-W8-A16-FP8NG

## Resumen

Qwen4-35B-A3B-W4-W8-A16-FP8NG es una cuantizacion weight-only del modelo Qwen/Qwen4-35B-A3B, publicada por Blade.sh. Se trata de un transformer MoE (Mixture of Experts) de 35.000 millones de parametros totales con 3.000 millones activos por token, cuantizado a int4 en los expertos enrutados y a int8 en el resto de capas lineales, manteniendo en BF16 los routers, embeddings, `lm_head`, encoder de vision y la tabla n-gram (PLE). El objetivo declarado es servir el contexto completo de 262.144 tokens con vision activada en dos GPU de 20 GB (2x RTX A4500 con tensor parallel 2).

La relevancia de esta ficha radica en que demuestra que es posible ejecutar un MoE de 35B con ventana de 262k en hardware de gama profesional de 20 GB por GPU, reduciendo los pesos a unos 58,9 GiB en disco (de los cuales 38,15 GiB corresponden a la tabla n-gram en BF16 que vLLM mantiene en RAM de host o disco, nunca en GPU). La cuantizacion se genera con las mismas reglas y funciones que la cuantizacion online de vLLM (`humming.utils.weight.quantize_weight`), por lo que los pesos servidos son bit-identicos a cuantizar el BF16 original en tiempo de carga.

El checkpoint se publica bajo licencia Apache-2.0, con el aviso de modificaciones de la seccion 4(b) de la licencia, e incluye el script `quantize_b48.py` que reproduce la build.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con Gated DeltaNet, atencion QSA, hyper-connections, PLE (n-gram) y modulo MTP |
| Parametros totales | 35B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo base; no verificado) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | int4 simetrico grupo 128 (expertos enrutados: 40 capas x 256 expertos + 256 expertos de la capa MTP); int8 simetrico grupo 128 (resto de lineales: atencion, Gated DeltaNet, experto compartido, PLE y proyecciones MTP); BF16 sin cambios (router `mlp.gate`, `shared_expert_gate`, indexer QSA, hyper-connections, encoder de vision, `lm_head`, embeddings, tabla n-gram PLE, normas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards; cuantizacion `humming`, pesos int32 empaquetados + escalas BF16) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer MoE con 40 capas y 256 expertos enrutados por capa, mas un experto compartido. Incorpora mecanismos propios de la familia Qwen4: Gated DeltaNet (atencion lineal/SSM hibrida), indexer QSA para atencion dispersa, hyper-connections y PLE (n-gram table) para prediccion de tokens. El checkpoint tambien incluye una capa MTP (Multi-Token Prediction) que habilita decodificacion especulativa; esta build conserva la MTP del commit `849378c8`, anterior a la actualizacion del modulo MTP del 2026-12-07.

La cuantizacion es weight-only, simetrica, con grupo de 128 pesos de entrada y escalas en BF16, aplicando redondeo round-to-nearest sin datos de calibracion (RTN). Los expertos enrutados se almacenan por experto (`mlp.experts.<e>.gate_proj`, `up_proj`, `down_proj`) en lugar de los tensores fusionados originales `gate_up_proj`/`down_proj`. El script `quantize_b48.py` aplica `humming.utils.weight.quantize_weight` (humming-kernels 0.1.20) a cada tensor BF16, la misma funcion que usa vLLM para cuantizacion online. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos, ni si se aplico RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (desactivable; los benchmarks se midieron con thinking off).
- Capacidades de vision integradas (encoder de vision en BF16) y procesamiento de video (existen `preprocessor_config.json` y `video_preprocessor_config.json`).
- Codigo y matematicas: evaluado en HumanEval y MATH-500.
- Tool calling / function calling: soportado via `--tool-call-parser qwen4 --enable-auto-tool-choice`.
- Razonamiento multi-paso y agentes: parser de razonamiento `--reasoning-parser qwen4`.
- Decodificacion especulativa mediante el modulo MTP incluido.
- Contexto largo de 262.144 tokens con prefix caching.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener historiales largos y documentacion de producto en la misma ventana sin truncar; el prefix caching de vLLM reduce el coste de prefijos repetidos.
- Generacion de codigo en produccion: soporta tool calling con parser `qwen4` y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o correccion automatica, con un rendimiento de 91,5 en HumanEval segun la evaluacion del autor.
- Analisis de documentos extensos con vision: al mantener el encoder de vision en BF16 y 262k de contexto, es adecuado para extraer informacion de PDFs escaneados, contratos o informes con tablas e imagenes en una sola pasada.
- Agentes autonomos multi-paso: el modo thinking y el parser de razonamiento permiten cadenas de tool calls con planificacion intermedia; el modulo MTP acelera la generacion en esos bucles.
- Razonamiento matematico asistido: con MATH-500 en 95,2 puntos (presupuesto de 16k), sirve para tutoria o resolucion de problemas con justificacion paso a paso.
- Despliegue en hardware limitado: con 10,72 GiB de pesos por GPU en TP=2 sobre 2x RTX A4500, permite ofrecer un modelo de 35B MoE con vision y contexto completo en infraestructura de 20 GB por GPU, con hasta 16 usuarios concurrentes dentro del SLO declarado (TTFT p95 <= 3 s y >= 20 tok/s por usuario).
- Procesamiento de video: los ficheros de preprocesado de video indican soporte para entrada de video, util en moderacion de contenido o resumen de grabaciones.

## Benchmarks y rendimiento

Evaluacion del autor contra el checkpoint oficial FP8 (`Qwen/Qwen4-35B-A3B-FP8` @ `96ea0a85`), con vision activada, TP=2 en 2x RTX A4500, greedy y thinking off. La rama b4-8 uso cuantizacion en tiempo de carga con las mismas reglas, con pesos bit-identicos a este checkpoint.

| Suite (n) | FP8 oficial | b4-8 | Delta puntos [IC 95 %] | McNemar p |
|---|---:|---:|---:|---:|
| GSM8K (100) | 97,0 | 97,0 | +0,0 [-4,8, +4,8] | 1,00 |
| IFEval prompt-strict (541) | 80,2 | 79,7 | -0,6 [-3,8, +2,7] | 0,82 |
| HumanEval (164) | 92,7 | 91,5 | -1,2 [-4,6, +2,2] | 0,73 |
| MATH-500, presupuesto 16k (500) | 94,4 | 95,2 | +0,8 [-1,6, +3,2] | 0,62 |

Caveat declarado: la referencia FP8 se ejecuto en otra build de vLLM y otro layout (4 GPU, DP=2 x TP=2 con expert parallelism). Una variante de 3 bits en los expertos con la misma receta fallo el gate (IFEval -4,1, p = 0,017); esta ficha corresponde a la variante de 4 bits.

Rendimiento medido en 2x RTX A4500 con ECC activado (19.190 MiB/GPU), greedy, prompts cortos:

| Metrica | 2x RTX A4500, ECC on |
|---|---:|
| Pesos por GPU | 10,72 GiB |
| KV pool (fp8) | 501.492 tokens (1,91 x 262.144) |
| Decode, 1 usuario | 101 tok/s |
| Usuarios dentro del SLO | 16 (limite `--max-num-seqs`) |

## Requisitos de hardware

- VRAM estimada para inferencia: 10,72 GiB de pesos por GPU en TP=2 (2x RTX A4500 con ECC, 19.190 MiB/GPU). El repo ocupa 42,7 GB en disco; los pesos completos unos 58,9 GiB, de los que 38,15 GiB son la tabla n-gram BF16 que vLLM mantiene en RAM de host o disco, nunca en GPU.
- GPU recomendadas: RTX A4500 (20 GB) en TP=2 es el objetivo declarado y probado; tecnicamente cualquier GPU Ampere sm86 o superior con soporte de los kernels humming.
- Cabe en consumer GPU: no disponible como dato explicito; el requisito declarado son dos GPU de 20 GB.
- Opciones de despliegue: vLLM con kernels humming y soporte Qwen4 (probado con vLLM `0.35.0rc1.dev267+g937ab3837` y humming-kernels 0.1.20). Builds sin humming no pueden cargar este formato. No se mencionan llama.cpp, Ollama ni TGI.
- Comando de servicio recomendado por el autor: `vllm serve blade-sh/Qwen4-35B-A3B-W4-W8-A16 --trust-remote-code --quantization humming --tensor-parallel-size 2 --max-model-len 262144 --gpu-memory-utilization 0.97 --max-num-seqs 16 --max-cudagraph-capture-size 64 --kv-cache-dtype fp8 --long-prefill-token-threshold 1024 --enable-prefix-caching --engram-config '{"disk_offload": true}' --reasoning-parser qwen4 --tool-call-parser qwen4 --enable-auto-tool-choice`. No debe definirse `VLLM_HUMMING_ONLINE_QUANT_CONFIG`.
- Latencia y throughput: 101 tok/s en decode con 1 usuario; 16 usuarios concurrentes dentro del SLO (TTFT p95 <= 3 s y decode >= 20 tok/s por usuario) en el hardware probado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4-W8-A16-FP8NG (este) | 35B totales / 3B activos | 262.144 | Apache-2.0 | Hugging Face (blade-sh) | Cuantizacion int4/int8 weight-only; requiere vLLM con kernels humming |
| Qwen/Qwen4-35B-A3B (BF16 original) | 35B totales / 3B activos | 262.144 | Apache-2.0 | Hugging Face | Pesos BF16 completos; mayor huella de VRAM |
| Qwen/Qwen4-35B-A3B-FP8 | 35B totales / 3B activos | 262.144 | Apache-2.0 | Hugging Face | Referencia de calidad en los benchmarks del autor; ejecutado en 4 GPU (DP=2 x TP=2) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere una build de vLLM con kernels humming y soporte Qwen4; builds estandar no pueden cargar el formato `humming`.
- El modulo MTP incluido es el del commit `849378c8`, anterior a la actualizacion del 2026-12-07 del repo base; solo afecta a la velocidad de decodificacion especulativa.
- La cuantizacion RTN sin calibracion puede degradar tareas sensibles; una variante de 3 bits con la misma receta fallo el gate de calidad (IFEval -4,1, p = 0,017), por lo que no se recomienda bajar de 4 bits en los expertos.
- Los pesos del modelo base estan sin verificar en cuanto a recuento de parametros; el tamano de 35B/3B proviene del nombre del modelo.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.
- La evaluacion de calidad se hizo con thinking off y prompts cortos; el rendimiento en modo thinking o con prompts largos no esta documentado.
- La comparativa FP8 se ejecuto en una build de vLLM y un layout de GPU distintos, lo que introduce un caveat metodologico declarado por el autor.
- Licencia Apache-2.0 con aviso de modificaciones (seccion 4(b)); los ficheros modificados y los cambios estan documentados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/blade-sh/Qwen4-35B-A3B-W4-W8-A16-FP8NG
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Script de cuantizacion incluido en el repo: `quantize_b48.py` (en la misma URL de Hugging Face)
