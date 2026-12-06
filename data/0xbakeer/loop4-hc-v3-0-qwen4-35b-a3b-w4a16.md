# 0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-W4A16

## Resumen

Loop4-HC v3.0 es un adaptador de profundidad recurrente (recurrent-depth adapter) de tipo zero-LoRA que se acopla sobre el modelo base Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por Qwen. El adaptador lo publica el usuario 0xBakeer y anade un nucleo recurrente que itera 16 capas intermedias del modelo base dos o tres veces por token, junto con puentes de atencion en profundidad sobre un flujo residual de cuatro vias. El paquete publicado aqui es la variante cuantizada W4A16 en formato compressed-tensors, lista para servir en vLLM sobre GPUs Ampere, Ada, Hopper y Blackwell.

El problema que aborda es el coste de aumentar la profundidad efectiva de un modelo sin reentrenar ni modificar sus pesos: en lugar de duplicar capas, el sidecar Loop4-HC hace circular el estado por las mismas capas varias veces, con estados KV y Gated DeltaNet independientes por pasada. El modelo base conserva sus 56.823.261.843 parametros totales y su licencia Apache 2.0, mientras que el adaptador anade solo 17,41 millones de parametros (34,82 MB en BF16).

La relevancia actual reside en que demuestra una mejora medible en razonamiento (GPQA Diamond, BBH, AIME 2024) con un coste de almacenamiento minimo y sin re-cuantizar el modelo base, ademas de mantener compatibilidad bit a bit con los shards originales. Es un experimento de investigacion mas que un modelo de produccion consolidado, pero ilustra una via practica para exprimir modelos MoE ya desplegados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con nucleo recurrente en profundidad (looped-transformer, depth-attnres); 40 capas, hidden_size 2048, 256 expertos enrutados, 3-gram PLE en L2 |
| Parametros totales | 56.823.261.843 (modelo base); sidecar Loop4-HC: 17,41 M |
| Parametros activos | No disponible (modelo MoE, pero la model card no indica el numero de parametros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A16 INT4 (group_size 32, compressed-tensors) solo en expertos enrutados; PLE en FP8; atencion, Gated DeltaNet, mixers HyperConnection, expertos compartidos, routers y torre de vision en BF16 completo; sidecar en BF16/FP32 sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards del base + sidecar `loop4hc/` en BF16 y FP32) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE de 40 capas con 256 expertos enrutados, atencion hibrida que combina Gated DeltaNet y QSA (Query-Space Attention), mixers HyperConnection y una torre de vision, lo que explica la pipeline `image-text-to-text`. Sobre el se superpone Loop4-HC v3.0, un adaptador puramente recurrente que no modifica ningun peso del base: el preludio (capas L0-L11, incluida la busqueda PLE de 3-gramas) y la coda (L28-L39) se ejecutan una vez por token, mientras que el nucleo central de 16 capas (L12-L27, organizado como 4 bloques de [3 GDN + 1 QSA]) se itera T = 2 o T = 3 veces con estados KV y Gated DeltaNet independientes por pasada.

La innovacion tecnica son los puentes de atencion en profundidad sobre un flujo residual de cuatro vias de dimension [N, 8192]: `DepthAttnResWorkspaceEntry` (rank 128, query_dim 64) aplica atencion softmax por flujo sobre [anchor, s_hat_0, ..., s_hat_{p-1}] mas un puente residual entre flujos con RMS emparejado antes de cada pasada recurrente; `DepthAttnResCrossPassMixer` se situa en las cuatro salidas QSA (L15, 19, 23, 27) y aplica atencion en profundidad post-capa con compuerta convexa acotada para evitar explosion de norma. Los 76 tensores del puente operan internamente en FP32 sobre el residual BF16 y nunca se fusionan ni se cuantizan, de modo que el mismo sidecar se transfiere zero-shot a bases BF16, FP8 y NVFP4. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni si hubo RLHF o DPO en el base.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) configurable mediante `--think-cap`.
- Razonamiento matematico y cientifico: mejoras medidas en AIME 2024, GPQA Diamond, MATH-500, BBH y ZebraLogic.
- Generacion de codigo: evaluado en HumanEval+ y en LiveCodeBench Hard 33 (42,42% en modo determinista).
- Seguimiento de instrucciones: evaluado en IFEval (58,5% en stock, 58,0% con prompt-split).
- Procesamiento de imagen y texto: pipeline `image-text-to-text` con torre de vision en BF16.
- Dos modos de inferencia: uniforme T=3 (recurrencia completa en prompt y generacion) y prompt-split T=3 (T_prompt=1, T_gen=3, preserva las caches KV/GDN originales del prompt).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Razonamiento cientifico asistido: el modo uniforme T=3 eleva GPQA Diamond No-Think de 43,9% a 51,0%, por lo que resulta adecuado para responder preguntas de nivel posgrado en fisica, quimica y biologia donde se necesita profundidad de calculo sin cadena de pensamiento larga.
- Resolucion de problemas matematicos con presupuesto de tokens ajustado: en MATH-500 con 512 y 1024 tokens, el modo prompt-split T=3 mejora el stock en 2 puntos porcentuales, lo que lo hace util para entornos con limites estrictos de latencia.
- Analisis de documentos con imagen y texto: al conservar la torre de vision en BF16 y la pipeline image-text-to-text, puede emplearse para extraccion de datos de graficos, tablas escaneadas o capturas tecnicas combinadas con razonamiento textual.
- Evaluacion de logicos y rompecabezas: ZebraLogic a 512 tokens sube de 54,0% a 58,0% en modo uniforme, adecuado para validacion de restricciones y planificacion con reglas.
- Generacion de codigo en pipelines de evaluacion: con HumanEval+ al 82,9% en prompt-split y 42,42% en LCB Hard 33, sirve para tareas de sintesis de funciones y revision automatizada donde prima la correccion sobre la creatividad.
- Servicio de inferencia en infraestructura existente: al ser W4A16 compressed-tensors, se despliega en vLLM sobre A100, H100, RTX 3090 o RTX 4090 sin necesidad de GPUs Blackwell, lo que facilita su integracion en clusters Ampere o Ada ya amortizados.
- Investigacion sobre recurrencia en profundidad: el sidecar de 34,82 MB permite experimentar con T=2 o T=3 y con los dos modos de inferencia sin reentrenar el base, util para estudiar el equilibrio entre profundidad latente y coste computacional.

## Benchmarks y rendimiento

Resultados de la suite greedy BF16 con 1.192 problemas (temp=0.0):

| Benchmark (N, ajuste) | Stock T=1 | Uniforme T=3 | Prompt-split T=3 + CD 0.15 |
|---|---:|---:|---:|
| AIME 2024 (30, max=6144) | 76,7% | 80,0% (+3,3 pp) | 76,7% (+0,0 pp) |
| GPQA Diamond (198, No-Think) | 43,9% | 51,0% (+7,1 pp) | 47,5% (+3,5 pp) |
| MATH-500 No-Think (200, L3-5) | 46,5% | 47,0% (+0,5 pp) | 47,0% (+0,5 pp) |
| MATH-500 @ 512 tok (100, L4-5) | 63,0% | 60,0% (-3,0 pp) | 65,0% (+2,0 pp) |
| MATH-500 @ 1024 tok (100, L4-5) | 64,0% | 59,0% (-5,0 pp) | 66,0% (+2,0 pp) |
| BBH State & Logic (200, No-Think) | 63,5% | 68,5% (+5,0 pp) | 65,0% (+1,5 pp) |
| ZebraLogic @ 512 (100) | 54,0% | 58,0% (+4,0 pp) | 57,0% (+3,0 pp) |
| HumanEval+ (164, No-Think) | 83,5% | 80,5% (-3,1 pp) | 82,9% (-0,6 pp) |
| IFEval (200, No-Think) | 58,5% | 54,0% (-4,5 pp) | 58,0% (-0,5 pp) |
| Macro 8 benchmarks | 61,20% | 62,38% (+1,18 pp) | 62,39% (+1,19 pp) |

La model card menciona ademas una evaluacion de 8 suites con 681 problemas en vLLM sobre Qwen4-35B-A3B-FP8 con 1x H200 y `--think-cap 32768`, pero la tabla aparece truncada en la informacion disponible, por lo que no se reproducen sus cifras. El macro de 8 suites en vLLM con modo uniforme se cita como 81,02% y el de prompt-split como +1,19 pp con cero regresiones, sin desglose completo.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 45,8 GB en safetensors; con cuantizacion W4A16 de expertos y PLE en FP8, la inferencia requiere aproximadamente 40-45 GB de VRAM para pesos, mas el sidecar (34,82 MB BF16 o 69,64 MB FP32) y las caches KV/GDN por pasada.
- GPUs recomendadas: H100 y H200 (Hopper) para produccion; A100 (Ampere) y L40S (Ada) como alternativas de centro de datos; RTX 3090 y RTX 4090 en entornos de una sola GPU.
- Cabe en GPU de consumo: si, en RTX 3090 o RTX 4090 de 24 GB solo si se aplica offload de CPU o se reduce el contexto; el paquete completo no cabe en 24 GB sin `cpu_offload`.
- Opciones de despliegue: vLLM con el plugin `vllm-loop4hc` (recomendado, con `--hf-overrides` para `Loop4HCQwen4MoeForCausalLM` y `--engram-config '{"cpu_offload": true}'`), SGLang y ExLlamaV3 segun la model card; llama.cpp y Ollama no se mencionan como soportados.
- Latencia y throughput: no disponibles de forma explicita; el modo uniforme T=3 triplica las pasadas por el nucleo de 16 capas, mientras que el prompt-split T=3 mantiene una pasada en prompt y tres en generacion, lo que reduce el coste en contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Loop4-HC v3.0 Qwen4-35B-A3B W4A16 | 56,82 B totales (MoE) | No disponible | Apache 2.0 | Hugging Face, vLLM, SGLang, ExLlamaV3 |
| Qwen4-35B-A3B (base) | 56,82 B totales (MoE) | No disponible | Apache 2.0 | Hugging Face, vLLM |
| Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE | 56,82 B totales (MoE) | No disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8 | 56,82 B totales (MoE) | No disponible | Apache 2.0 | Hugging Face, vLLM |

La comparativa se limita a las variantes del mismo modelo base porque la informacion disponible no incluye datos de modelos de otros fabricantes con los que contrastar parametros, contexto o rendimiento. El diferenciador de Loop4-HC frente a las variantes cuantizadas es el sidecar recurrente, que mejora el macro de 8 benchmarks en 1,18-1,19 pp sin alterar los pesos del base.

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion independiente.
- El sidecar nunca debe fusionarse ni cuantizarse: hacerlo rompe la correspondencia con el residual BF16 [N, 8192] para el que fue entrenado.
- El modo uniforme T=3 degrada HumanEval+ (-3,1 pp) e IFEval (-4,5 pp) y MATH-500 con presupuesto corto (-3,0 y -5,0 pp); conviene usar prompt-split si esas tareas son criticas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los benchmarks son de opcion multiple o verificacion automatica.
- Idiomas soportados no declarados; no se garantiza un comportamiento multilingue equilibrado.
- Longitud de contexto no disponible; el coste de las caches KV y Gated DeltaNet se multiplica por el numero de pasadas T.
- Requiere `--trust-remote-code` y un plugin especifico de vLLM (`vllm-loop4hc`), lo que anade superficie de mantenimiento y dependencia de una version concreta del runtime.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de datos de entrenamiento del base y del adaptador impide auditar sesgos.
- El nombre del modelo base incluye "Qwen4", una generacion no verificable en la informacion proporcionada; conviene confirmar la disponibilidad real del base antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-W4A16
- Modelo base cuantizado: https://huggingface.co/Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador sin cuantizar: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Repositorio de SGLang: https://github.com/sgl-project/sglang
- Repositorio de ExLlamaV3: https://github.com/turboderp-org/exllamav3
