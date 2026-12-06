# 0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-NVFP4

## Resumen

Loop4-HC v3.0 es un adaptador de profundidad recurrente ("recurrent-depth adapter") de tipo zero-LoRA que se acopla al modelo multimodal Qwen4-35B-A3B para aumentar su capacidad de razonamiento sin modificar un solo peso del modelo base. Lo desarrolla el usuario 0xBakeer y se distribuye como un paquete listo para usar en formato NVFP4, pensado para motores de inferencia compatibles con el sidecar `loop4hc/` (vllm-loop4hc, SGLang, ExLlamaV3). El modelo base es un MoE de Qwen con 40 capas, `hidden_size` de 2048 y 256 expertos enrutados; el adaptador anade 17,41 millones de parametros (34,82 MB en BF16) que operan sobre un flujo residual de 4 vias de dimension 8192.

La innovacion principal es que las capas centrales del transformer (L12..27) se ejecutan de forma iterativa dos o tres veces por token, mientras que el preludio (L0..11) y la coda (L28..39) se ejecutan una sola vez. Los puentes Depth-AttnRes conectan las pasadas recurrentes mediante atencion de profundidad por flujo y un mezclador entre pasadas, todo en BF16/FP32 sin cuantizar. Esto permite ganancias medibles en razonamiento (por ejemplo, +7,1 puntos porcentuales en GPQA Diamond sin modo thinking) manteniendo intactos los pesos NVFP4 del modelo base.

El interes actual del modelo reside en que demuestra una via de escalado en inferencia (recurrencia en profundidad) que no requiere reentrenar el modelo base ni re-cuantizarlo, y que se puede aplicar de forma intercambiable sobre versiones BF16, FP8 y NVFP4 del mismo Qwen4-35B-A3B. El paquete ocupa 47 GB en el repositorio y esta verificado en una GPU Blackwell RTX Pro 6000 (SM120) con 22,81 GiB de memoria de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con recurrencia en profundidad (looped core L12..27), Gated DeltaNet + QSA, puentes Depth-AttnRes de 4 flujos |
| Parametros totales | 56.823.261.843 (modelo base + sidecar); sidecar Loop4-HC: 17,41 M |
| Parametros activos | no disponible (MoE con 256 expertos enrutados; el modelo base es 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4) en expertos, FP8 en PLE, BF16 en atencion/Gated DeltaNet/HyperConnection/shared experts/routers; sidecar en BF16/FP32 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards base + sidecar `loop4hc/` en safetensors BF16/FP32) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 40 capas con `hidden_size = 2048`, 256 expertos enrutados, `hc_count = 4` y PLE de 3-gramas en la capa L2, con mezcladores de atencion, Gated DeltaNet y HyperConnection. Loop4-HC v3.0 anade un adaptador de profundidad recurrente puro sin LoRA: el preludio L0..11 (incluida la busqueda PLE) y la coda L28..39 se ejecutan una vez por token, mientras que el nucleo central L12..27 (cuatro bloques de [3 GDN + 1 QSA]) itera T = 2 o T = 3 veces con estados KV y Gated DeltaNet independientes por pasada. Los puentes `DepthAttnResWorkspaceEntry` (rank 128, query_dim 64) aplican atencion softmax de profundidad por flujo sobre [anchor, s_hat_0, ..., s_hat_{p-1}] y un puente residual entre flujos con RMS emparejado antes de cada pasada p >= 1; los `DepthAttnResCrossPassMixer` en las cuatro salidas QSA (L15, 19, 23, 27) aplican atencion de profundidad sobre las tomas de pasadas anteriores con gating convexo acotado.

No se dispone de informacion sobre el dataset de entrenamiento del adaptador (numero de tokens, composicion, uso de RLHF/DPO). El autor indica que el sidecar se transfiere zero-shot sobre cuantizaciones BF16, FP8 y NVFP4 del modelo base sin reentrenar ni recuantizar, gracias a que los pesos base permanecen bit a bit intactos. El paquete conserva `"architectures": ["Qwen4MoeForConditionalGeneration"]` en `config.json` y anade un bloque `"loop4hc"` que apunta al sidecar. Se ofrecen dos modos de inferencia: `Uniform T=3` (recurrencia completa en prompt y generacion) y `Prompt-Split T=3` (T_prompt=1, T_gen=3, preservando las caches KV/GDN de prompt del modelo original).

## Capacidades

- Generacion de texto y razonamiento multi-paso con profundidad latente incrementada mediante recurrencia (T=3).
- Razonamiento matematico (AIME 2024, MATH-500) y logica formal (BBH State & Logic, ZebraLogic).
- Generacion de codigo (HumanEval+, LiveCodeBench Hard 33).
- Seguimiento de instrucciones (IFEval).
- Procesamiento multimodal imagen-texto a texto (pipeline `image-text-to-text`).
- Modo thinking con etiquetas think, con reduccion del numero de tokens de pensamiento en algunos ajustes (-6,6% y -14,3% en AIME 2024).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque el modo recurrente esta orientado a razonamiento multi-paso.
- Capacidades multilingues: no disponible.

## Casos de uso

- Razonamiento cientifico de nivel avanzado: el modo `Uniform T=3` mejora GPQA Diamond sin thinking de 43,9% a 51,0%, por lo que resulta adecuado para asistentes de investigacion que responden preguntas de fisica, quimica y biologia de posgrado sin activar cadenas de pensamiento largas.
- Resolucion de problemas matematicos competitivos: con AIME 2024 al 80,0% en modo greedy y MATH-500 con mejoras en el ajuste Prompt-Split a 512 y 1024 tokens, se puede desplegar en plataformas de evaluacion matematica o tutoria avanzada.
- Generacion de codigo en produccion: HumanEval+ se mantiene en 82,9% con Prompt-Split y LCB Hard 33 alcanza 42,42% en modo determinista, lo que permite integrarlo en pipelines de revision y generacion de codigo donde se prioriza no degradar el rendimiento base.
- Razonamiento logico y planificacion: BBH State & Logic sube de 63,5% a 68,5% y ZebraLogic de 54,0% a 58,0%, util para sistemas de planificacion, resolucion de restricciones y validacion de configuraciones.
- Asistentes con control de coste de tokens: el ajuste Prompt-Split T=3 + CD reduce los tokens de pensamiento hasta un 14,3% en AIME 2024 manteniendo el rendimiento, adecuado para entornos con presupuesto de generacion limitado.
- Despliegue en GPU Blackwell con memoria ajustada: los 22,81 GiB de pesos en NVFP4 sobre una RTX Pro 6000 permiten servir el modelo con 47,73 GiB libres para cache KV, habilitando conversaciones de contexto largo o lotes grandes en una sola GPU.
- Evaluacion comparativa de tecnicas de escalado en inferencia: investigadores pueden usar el sidecar para estudiar recurrencia en profundidad sin reentrenar, comparando T=1, T=2 y T=3 sobre el mismo modelo base.

## Benchmarks y rendimiento

Suite greedy BF16 multi-benchmark (temp=0.0, 1.192 problemas):

| Benchmark (N, ajuste) | Stock T=1 | Uniform T=3 | PS T=3 + CD 0.15 |
|---|---:|---:|---:|
| AIME 2024 (30, max=6144) | 76,7% | 80,0% (+3,3 pp) | 76,7% (+0,0 pp) |
| GPQA Diamond (198, No-Think) | 43,9% | 51,0% (+7,1 pp) | 47,5% (+3,5 pp) |
| MATH-500 No-Think (200, L3-5) | 46,5% | 47,0% (+0,5 pp) | 47,0% (+0,5 pp) |
| MATH-500 @ 512 Tok (100, L4-5) | 63,0% | 60,0% (-3,0 pp) | 65,0% (+2,0 pp) |
| MATH-500 @ 1024 Tok (100, L4-5) | 64,0% | 59,0% (-5,0 pp) | 66,0% (+2,0 pp) |
| BBH State & Logic (200, No-Think) | 63,5% | 68,5% (+5,0 pp) | 65,0% (+1,5 pp) |
| ZebraLogic @ 512 (100) | 54,0% | 58,0% (+4,0 pp) | 57,0% (+3,0 pp) |
| HumanEval+ (164, No-Think) | 83,5% | 80,5% (-3,1 pp) | 82,9% (-0,6 pp) |
| IFEval (200, No-Think) | 58,5% | 54,0% (-4,5 pp) | 58,0% (-0,5 pp) |
| Macro 8 benchmarks | 61,20% | 62,38% (+1,18 pp) | 62,39% (+1,19 pp) |

El autor menciona ademas una evaluacion de 8 suites (681 problemas) sobre `Qwen/Qwen4-35B-A3B-FP8` en 1x H200 con `vllm/vllm-openai:qwen4` y `--think-cap 32768`, pero la tabla de resultados de esa evaluacion no esta completa en la informacion proporcionada. El macro de 8 suites en vLLM se cita como 81,02% para Uniform T=3.

## Requisitos de hardware

- Memoria de pesos verificada en NVFP4: 22,81 GiB en GPU Blackwell RTX Pro 6000 (SM120), dejando 47,73 GiB libres para cache KV sobre 96 GB.
- GPU recomendadas: RTX Pro 6000 Blackwell (verificada), H200 (usada en la evaluacion vLLM con la version FP8), y en general GPUs con soporte NVFP4 y SM120 o superior.
- GPU de consumo: no se confirma compatibilidad con GPUs consumer; NVFP4 requiere hardware Blackwell, por lo que no cabe esperar soporte en RTX 4090 (Ada) sin conversion a otra cuantizacion.
- Motores de despliegue: `vllm-loop4hc` (con `LOOP4HC_NUM_PASSES`, `LOOP4HC_PROMPT_SPLIT`, CUDA Graphs `FULL_DECODE_ONLY` y TRT-LLM NVFP4 MoE), SGLang y ExLlamaV3.
- Configuracion de referencia: `vllm serve 0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-NVFP4 --trust-remote-code --hf-overrides '{"architectures": ["Loop4HCQwen4MoeForCausalLM"]}' --engram-config '{"cpu_offload": true}'`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cuantizacion | Notas |
|---|---|---|---|---|---|
| Loop4-HC v3.0 Qwen4-35B-A3B NVFP4 | 56,82 B totales (sidecar 17,41 M) | no disponible | Apache 2.0 | NVFP4 + FP8 + BF16 | Recurrencia en profundidad T=3, multimodal |
| Qwen4-35B-A3B (stock) | 35 B (A3B) | no disponible | no disponible | BF16/FP8/NVFP4 | Modelo base sin adaptador; referencia T=1 |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35 B (A3B) | no disponible | no disponible | NVFP4 | Pesos base cuantizados sin sidecar |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que la comparacion se limita a las variantes del propio Qwen4-35B-A3B.

## Limitaciones y advertencias

- El adaptador no ha sido entrenado con RLHF/DPO documentado; no hay informacion sobre alineacion ni sesgos.
- Riesgo de alucinacion inherente al modelo base; el adaptador no corrige este comportamiento y en algunos benchmarks lo agrava (IFEval baja 4,5 pp en Uniform T=3).
- El modo Uniform T=3 degrada HumanEval+ (-3,1 pp), IFEval (-4,5 pp) y MATH-500 con presupuesto corto (-3,0 y -5,0 pp); conviene usar Prompt-Split T=3 + CD cuando se prioriza no degradar tareas base.
- La recurrencia T=3 aumenta el coste computacional por token (tres pasadas por las 16 capas centrales) y reduce el throughput frente a T=1.
- Requiere motores de inferencia con soporte del sidecar (`vllm-loop4hc`, SGLang, ExLlamaV3); no funciona en vLLM estandar sin el plugin.
- NVFP4 exige hardware Blackwell (SM120); en GPUs anteriores sera necesaria otra cuantizacion del base.
- Longitud de contexto e idiomas soportados no documentados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion independiente de los resultados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener sus propias condiciones que deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-NVFP4
- Modelo base sin cuantizar del adaptador: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B
- Base NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog, repositorio de codigo y demos: no disponibles en la informacion proporcionada.
