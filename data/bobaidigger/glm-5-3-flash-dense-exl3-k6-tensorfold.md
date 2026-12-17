# BobAIDigger/GLM-5.3-Flash-Dense-EXL3-K6-TensorFold

## Resumen

GLM-5.3-Flash-Dense-EXL3-K6-TensorFold es un paquete de cuantización complementario (add-on) para el modelo GLM-5.3-Flash de zai-org, publicado por el usuario BobAIDigger. No se trata de un modelo completo, sino de un conjunto de pesos cuantizados de 6,26 GiB que mejora las proyecciones densas y la cabeza de salida (`lm_head`) del checkpoint cuantizado Mia-AiLab/GLM-5.3-Flash-EXL3-4bpw-TensorFold, manteniendo intactos los expertos enrutados de 164 GiB.

El paquete cuantiza 316 módulos (1.264 tensores) a una media de 6,87 bpw mediante EXL3 (EAQ Dense v3), con calibración secuencial capa por capa sobre 327.680 tokens reales. Su propósito es servir al cargador opt-in `TF_GLM_DENSE_EXL3` de TensorFold, una implementación en Zig para despliegue en 2x NVIDIA DGX Spark (GB10, TP=2 sobre ConnectX-7 RoCE).

Es relevante porque demuestra paridad con BF16 en HumanEval (96,0% frente a 95,9%) con un tamaño de solo 6,26 GiB adicionales, y porque permite servir contexto de 512K con pool KV paginado FP8 en hardware de escritorio de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expertos enrutados (MoE) y proyecciones densas cuantizadas EXL3; detalles completos del modelo base no disponibles |
| Parametros totales | No disponible (el paquete add-on cubre 316 módulos densos; el modelo base no reporta total) |
| Parametros activos | No disponible |
| Longitud de contexto | 512K (servido con pool KV paginado FP8 en la verificación del autor) |
| Tipos de cuantizacion | EXL3 con codebook `mul1`, K=8 (8 bpw) para 119 proyecciones y K=6 (6 bpw) para 197 proyecciones; media 6,87 bpw |
| Idiomas soportados | No disponible (calibración multilingüe: código, wiki, C4, técnico y multilingüe) |
| Licencia | MIT |
| Formato de pesos | safetensors (`dense-exl3-eaq-v3.safetensors` 5,67 GiB y `dense-exl3-lmhead-eaq-v3.safetensors` 605,3 MiB) |

## Arquitectura y entrenamiento

El paquete es un add-on secuencial y alineado con expertos que cuantiza todas las proyecciones densas y el `lm_head` directamente desde los tensores BF16 del checkpoint `Mia-AiLab/GLM-5.3-Flash-EXL3-4bpw-TensorFold`. La captura de Hessian se realiza capa por capa a través de los expertos enrutados EXL3 de 4 bpw de Mia, con enrutamiento top-8 normal y texto de calibración real (160 × 2.048 = 327.680 tokens procedentes de código, wiki, C4, técnico y multilingüe, sin ruido sintético).

La cuantización emplea codebook `mul1`, reajuste conjunto de escalas `su`/`sv` (`refit_scales`) y preserva el camino de decodificación agrupado `tf_exl3_group5` de TensorFold, así como el prefill nativo en Tensor Cores `dsv41_pfdense_k{12,16}`. El paquete no duplica los expertos enrutados de 164 GiB ni introduce pesos densos de terceros: los 316 módulos (1.264 tensores con `trellis`, `suh`, `svh`, `mul1`) se reproducen íntegramente con `tools/quantize_dense_eaq_v3.py`.

## Capacidades

- Generación de texto y razonamiento en el modelo base GLM-5.3-Flash (capacidades detalladas del base no disponibles en la información proporcionada).
- Generación de código verificada en ejecución: HumanEval 96,0% (N=5, T=0,7) y 95,1% greedy (T=0).
- Razonamiento multi-paso con modo thinking (la verificación de benchmarks se ejecutó con thinking desactivado).
- Soporte multilingüe en calibración y evaluación (tareas de código en francés con 100% de acierto).
- Ejecución con contexto largo: 512K tokens con pool KV paginado FP8 (3.411 páginas, 3 streams concurrentes de 524K y 10 GiB de caché de prompt).
- Integración con TensorFold mediante el cargador opt-in `TF_GLM_DENSE_EXL3` y verificación especulativa byte-exacta.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión y audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de GLM-5.3-Flash en 2x DGX Spark: el add-on permite servir el modelo completo con expertos de 4 bpw más proyecciones densas de 6,87 bpw en un clúster de dos GB10 con TP=2 sobre ConnectX-7 RoCE, alcanzando 101 tok/s en decodificación estructurada y 50,1 tok/s en prosa en inglés.
- Asistentes de código en producción: con HumanEval al 96,0% (paridad BF16) y 65,1 tok/s en código francés, es adecuado para autocompletado y generación de funciones en pipelines de CI/CD donde se requiere fidelidad de código sin perder velocidad.
- Atención al cliente con contexto largo: el pool KV paginado FP8 permite 3 streams concurrentes de 524K tokens, útil para conversaciones multi-turno con historiales extensos o documentos adjuntos de gran tamaño.
- Procesamiento de documentación técnica multilingüe: la calibración incluye corpus wiki, C4 y técnico en varios idiomas, y la evaluación en francés alcanza 100%, lo que lo hace apto para resúmenes y extracción de información en entornos europeos.
- Investigación en cuantización: el paquete es reproducible con `tools/quantize_dense_eaq_v3.py` y publica métricas de error proxy por módulo (`proxy_err` medio 0,000052), lo que permite estudiar el impacto de K8 frente a K6 en proyecciones densas.
- Servido con caché de prompt de 10 GiB: útil para aplicaciones con system prompts largos y repetidos, donde la caché reduce la latencia de prefill en flujos de agentes o RAG.
- Evaluación comparativa de cuantizaciones: el autor publica NLL emparejado por token frente a baselines BF16/Q8/Q6, lo que permite reutilizar el paquete como referencia en estudios de degradación por cuantización.

## Benchmarks y rendimiento

Ejecución verificada en contenedor aislado `--network none`, thinking off, c=4:

| Benchmark | Muestras | EAQ Dense v3 (119× K8 / 197× K6) | Referencia (mismos expertos Mia 4bpw) | Delta (IC bootstrap 95%) |
|---|---:|---:|---:|---|
| HumanEval (N=5, T=0,7) | 820 | 96,0% | 95,9% (TensorFold BF16 dense) | +0,1 pts [-1,2, +1,5] |
| Código en francés (N=5, T=0,7) | 40 | 100,0% | 100,0% (TensorFold BF16 dense) | +0,0 pts [+0,0, +0,0] |
| Combinado 172 tareas (N=5) | 860 | 96,2% (857/860 stop, 96,6 tok/s agg) | 96,0% (TensorFold BF16 dense) | +0,1 pts [-1,2, +1,4] |
| HumanEval greedy (T=0) | 164 | 95,1% (100% FR, 95,3% all, 172/172 stop) | 95,7% (MiaAI HF card) | varianza de muestra única |

NLL emparejado por token frente a baselines MiaAI (`nllpaired.py`, 1.051 tokens, 12 dominios):

| Configuración vs MiaAI `baser7` (BF16/Q8) | NLL medio | Delta NLL emparejado ± SE | MAE por token | RMSE por token | Max abs(Delta NLL) |
|---|---:|---:|---:|---:|---:|
| MiaAI `baser7` (BF16/Q8) | 1,50609 | 0,00000 | 0,00000 | 0,00000 | 0,0000 |
| MiaAI `denseq6` (RTN Q6) | 1,50565 | -0,00043 ± 0,00550 | 0,08749 | 0,17812 | 1,8320 |
| EAQ Dense v2 (9× K8 + 307× K6) | 1,50926 | +0,00317 ± 0,00553 | 0,07856 | 0,17935 | 2,0582 |
| EAQ Dense v3 (119× K8 + 197× K6) | 1,50665 | +0,00056 ± 0,00470 (0,12 sigma) | 0,07150 (-18,3% vs Q6) | 0,15229 (-15,1% vs v2) | 1,3939 (-32,3% vs v2) |

Gate `quality.py` y `end_of_turn.py` en francés:

| Configuración | NLL 4 pasajes `quality.py` | 10 preguntas greedy | `end_of_turn` francés (48 ejecuciones) |
|---|---:|---:|---|
| MiaAI `1104` Q8 referencia | 0,75353 | 10/10 | BF16 ref: 1/48, P = 0,76; FP8: 1/48, P = 0,82 |
| MiaAI Q4 RTN (rechazado) | 0,80052 (+0,04699) | 9/10 (falla Q7) | 12/48, P = 0,55 |
| EAQ Dense v3 (K8/K6 + FP8 paged) | 0,74507 (mejora Q8) | 10/10 (stop limpio en 10) | 2/48, P medio 0,86 |

Throughput en 2x DGX Spark (TP=2 sobre ConnectX-7 RoCE):

| Métrica | EAQ Dense v3 (512K FP8 paged) | EAQ Dense v2 | MiaAI `1104` late-Nov TF 1.3.0 (q8) |
|---|---:|---:|---:|
| Decode estructurado (mediana de 3) | 101,0 tok/s | 104,5 tok/s | ~89,7 tok/s |
| Decode prosa EN (mediana de 3) | 50,1 tok/s | 52,4 tok/s | ~34,5-39,5 tok/s |
| Decode código FR (mediana de 3) | 65,1 tok/s | 66,4 tok/s | ~62,0 tok/s |

## Requisitos de hardware

- VRAM adicional para el add-on: 6,26 GiB en total (5,67 GiB proyecciones densas + 605,3 MiB `lm_head`).
- VRAM total del sistema: el checkpoint de expertos de Mia ocupa 164 GiB, por lo que el conjunto completo no cabe en una GPU consumer.
- Hardware verificado: 2x NVIDIA DGX Spark (GB10, `sm_121`), TP=2 sobre ConnectX-7 RoCE.
- GPU recomendadas: 2x DGX Spark (configuración del autor); no se han publicado requisitos para A100, H100 o RTX 4090.
- Cabe en consumer GPU: no disponible (los expertos de 164 GiB lo impiden en una sola GPU).
- Opciones de despliegue: TensorFold (Zig v1.3.8+) con el cargador opt-in `TF_GLM_DENSE_EXL3`, receta Zig para 2x DGX Spark; vLLM, llama.cpp, Ollama y TGI no disponibles en la información proporcionada.
- Latencia y throughput: 101,0 tok/s en decodificación estructurada, 50,1 tok/s en prosa EN y 65,1 tok/s en código FR (medianas de 3, TP=2 sobre ConnectX-7).
- Contexto servido: 512K con pool KV paginado FP8 (3.411 páginas, 3 streams concurrentes de 524K, 10 GiB de caché de prompt).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Dense-EXL3-K6-TensorFold (este) | Add-on de 316 módulos densos; base no disponible | 512K | HumanEval 96,0% (N=5), 95,1% greedy | MIT | Hugging Face (0 descargas, 0 likes) |
| Mia-AiLab/GLM-5.3-Flash-EXL3-4bpw-TensorFold | Expertos 164 GiB a 4 bpw | No disponible | HumanEval 95,7% greedy (según card MiaAI) | No disponible | Hugging Face |
| TensorFold BF16 dense (referencia interna) | Base en BF16 | No disponible | HumanEval 95,9% (N=5) | No disponible | Referencia del autor |
| MiaAI `denseq6` (RTN Q6) | Cuantización RTN Q6 | No disponible | NLL 1,50565; MAE 0,08749 | No disponible | Referencia del autor |

## Limitaciones y advertencias

- El paquete es un add-on: no funciona de forma autónoma y requiere el checkpoint `Mia-AiLab/GLM-5.3-Flash-EXL3-4bpw-TensorFold` y el cargador `TF_GLM_DENSE_EXL3` de TensorFold (PR #6249).
- El repositorio tiene 0 descargas y 0 likes, creado el 5 de diciembre de 2026: no existe validación comunitaria independiente.
- La evaluación se realizó con thinking desactivado; el rendimiento con modo thinking activado no está reportado.
- Los benchmarks se ejecutaron en un único entorno (2x DGX Spark, TP=2 sobre ConnectX-7); no hay datos para otras configuraciones de hardware.
- El delta de HumanEval (N=5) tiene un intervalo de confianza de [-1,2, +1,5] puntos, por lo que la paridad BF16 está dentro de la varianza estadística.
- La evaluación en francés `end_of_turn` muestra 2/48 fallos (P medio 0,86), frente a 1/48 en BF16 y FP8 de referencia.
- El modelo base GLM-5.3-Flash no tiene idiomas soportados documentados en la información disponible, lo que limita las garantías multilingües.
- La licencia MIT del add-on no especifica necesariamente las condiciones de uso del modelo base `zai-org/GLM-5.3-Flash`, cuyos términos no están disponibles en la información proporcionada.
- No se reportan sesgos conocidos ni tasas de alucinación en la información disponible.
- El despliegue está acoplado a TensorFold Zig v1.3.8+; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.

## Enlaces

- Hugging Face: https://huggingface.co/BobAIDigger/GLM-5.3-Flash-Dense-EXL3-K6-TensorFold
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Checkpoint cuantizado base: https://huggingface.co/Mia-AiLab/GLM-5.3-Flash-EXL3-4bpw-TensorFold
- TensorFold: https://github.com/ashhart/TensorFold
- PR de TensorFold: https://github.com/ashhart/TensorFold/pull/6249
- Receta Zig 2x DGX Spark: https://github.com/Alexbob0/glm53-flash-tensorfold-zig-2x-dgx-spark
