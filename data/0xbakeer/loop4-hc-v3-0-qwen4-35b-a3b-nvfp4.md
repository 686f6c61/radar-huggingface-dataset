# 0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-NVFP4

## Resumen

Loop4-HC v3.0 es un adaptador de profundidad recurrente (recurrent-depth adapter) de tipo "zero-LoRA" que se acopla al modelo base Qwen4-35B-A3B, un transformer MoE multimodal de la familia Qwen. Lo desarrolla el usuario independiente 0xBakeer y se distribuye como un paquete NVFP4 listo para usar que combina los pesos base sin modificar (cuantizados por RadixArk) con un sidecar en BF16/FP32 de tan solo 17,41 millones de parametros. La idea central es aumentar la profundidad efectiva del modelo iterando un bloque central de 16 capas varias veces por token, sin tocar ni reentrenar ningun peso del modelo base.

El modelo base Qwen4-35B-A3B es un MoE de 40 capas con 256 expertos enrutados, hidden size de 2048 y arquitectura qwen4_moe que incluye atencion, Gated DeltaNet y modulos HyperConnection. Sobre esa base, Loop4-HC v3.0 introduce dos modos de inferencia (T=3 uniforme y prompt-split T=3) que mejoran selectivamente tareas de razonamiento y lógica a costa de ligeras perdidas en generacion de codigo e instrucciones.

La relevancia actual del modelo reside en su enfoque de eficiencia: consigue ganancias medibles en benchmarks de razonamiento (hasta +7,1 pp en GPQA Diamond) con un sidecar de 34,82 MB, sin re-cuantizar el base y manteniendo compatibilidad con motores como vLLM, SGLang y ExLlamaV3. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con adaptador de profundidad recurrente (looped-transformer, depth-attnres) |
| Parametros totales | 56.823.261.843 (incluye base y sidecar) |
| Parametros activos | No disponible (MoE con 256 expertos enrutados; activos no especificados) |
| Longitud de contexto | 262.000 tokens (segun la model card) |
| Tipos de cuantizacion | NVFP4 (W4A4) en expertos; FP8 en PLE; BF16 en atencion, Gated DeltaNet, mixers, expertos compartidos y routers; sidecar en BF16/FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards base + sidecar BF16 y FP32) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con 256 expertos enrutados, hidden_size de 2048 y una combinacion de atencion, Gated DeltaNet (GDN) y modulos HyperConnection. Sobre el se superpone Loop4-HC v3.0, un adaptador de profundidad recurrente de 17,41 M de parametros (34,82 MB en BF16, 69,64 MB en FP32) que no modifica ningun peso del base ni introduce GEMMs LoRA. La estructura divide el modelo en un preludio (L0-L11, incluido el lookup PLE de 3-gramas), un nucleo recurrente (L12-L27: 4 x [3 GDN + 1 QSA]) que se itera T=2 o T=3 veces con estados KV y GDN independientes por pasada, y una coda (L28-L39) que se ejecuta una sola vez.

La innovacion tecnica son los puentes Depth-AttnRes de 4 flujos: un DepthAttnResWorkspaceEntry (rank 128, query_dim 64) que aplica atencion softmax por flujo sobre el ancla y las representaciones previas, mas un puente residual entre flujos con RMS equiparado; y un DepthAttnResCrossPassMixer en las 4 salidas QSA (L15, 19, 23, 27) que aplica atencion de profundidad sobre los taps de pasadas anteriores con gating convexo acotado. El sidecar opera en FP32 internamente sobre el flujo residual BF16 de 4 x 8192 dimensiones y nunca debe fusionarse ni cuantizarse. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni si se uso RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) en el modelo base.
- Razonamiento matematico: mejoras en AIME 2024 y MATH-500 en el modo uniforme T=3.
- Razonamiento logico y simbolico: BBH State & Logic y ZebraLogic con ganancias de +4 a +5 pp.
- Generacion de codigo: HumanEval+ y LiveCodeBench Hard (42,42% en LCB Hard 33 en modo prompt-split).
- Capacidades multimodales de entrada image-text-to-text heredadas del base Qwen4-35B-A3B.
- Seguimiento de instrucciones (IFEval) con rendimiento cercano al stock en modo prompt-split.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: parcialmente cubierto por el razonamiento recurrente, sin detalles adicionales.
- Multilingue: no disponible.

## Casos de uso

- Razonamiento cientifico asistido: el modo uniforme T=3 mejora GPQA Diamond de 43,9% a 51,0%, lo que lo hace util para responder preguntas de nivel posgrado en fisica, quimica y biologia en entornos de investigacion.
- Resolucion de problemas matematicos competitivos: con +3,3 pp en AIME 2024 y ganancias en MATH-500, es adecuado para tutoria automatica o generacion de soluciones paso a paso en plataformas educativas.
- Planificacion logica y resolucion de restricciones: las ganancias en BBH State & Logic (+5,0 pp) y ZebraLogic (+4,0 pp) lo hacen apropiado para sistemas de planificacion, scheduling y puzzles logicos automatizados.
- Generacion de codigo en produccion: el modo prompt-split T=3 preserva el rendimiento stock en HumanEval+ (82,9%) y alcanza 42,42% en LCB Hard 33, por lo que puede integrarse en pipelines de CI/CD con vLLM y CUDA Graphs completos.
- Despliegue en GPU Blackwell de 96 GB: con 22,81 GiB de pesos en GPU y 47,73 GiB libres para KV cache, permite servir contexto largo (262k tokens) en una sola RTX Pro 6000.
- Evaluacion comparativa de arquitecturas recurrentes: el sidecar transferible zero-shot entre BF16, FP8 y NVFP4 lo convierte en una herramienta para investigadores que estudian profundidad efectiva sin reentrenar.
- Asistentes multimodales de documento: la pipeline image-text-to-text del base permite procesar imagenes y texto con el plus de razonamiento recurrente en tareas de extraccion y sintesis.

## Benchmarks y rendimiento

Resultados del autor en suite codiciosa BF16 (temp=0.0, 1.192 problemas):

| Benchmark (N, ajuste) | Stock T=1 | Uniform T=3 | PS T=3 + CD 0.15 |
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

El autor reporta ademas 81,02% de macro en la suite de 8 benchmarks con vLLM en modo uniforme T=3, y 42,42% en LCB Hard 33 en modo prompt-split. No se incluyen comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM de pesos en GPU: 22,81 GiB verificados en RTX Pro 6000 (SM120, 96 GB) con vllm-loop4hc, LOOP4HC_NUM_PASSES=3 y CUDA Graphs FULL_DECODE_ONLY.
- KV cache disponible: 47,73 GiB libres en la misma configuracion de 96 GB, suficiente para contexto de 262k tokens.
- GPU recomendadas: RTX Pro 6000 (Blackwell, SM120) verificada; A100 y H100 no confirmadas en la informacion disponible.
- GPU de consumo: no se confirma que quepa en RTX 4090 (24 GB) dado que los pesos solos ocupan 22,81 GiB y no quedaria margen para KV cache; se requiere verificacion.
- Despliegue: vLLM con el plugin vllm-loop4hc (pip install --no-deps ./vllm-loop4hc), SGLang y ExLlamaV3 segun la model card; llama.cpp y Ollama no mencionados.
- Variables de entorno: LOOP4HC_NUM_PASSES=3, LOOP4HC_PROMPT_SPLIT=0 o 1, y --engram-config '{"cpu_offload": true}'.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Loop4-HC v3.0 Qwen4-35B-A3B NVFP4 | 56,8 B totales | 262k | Apache 2.0 | Adaptador recurrente sobre Qwen4-35B-A3B |
| Qwen4-35B-A3B (base) | 35 B (A3B) | 262k | Apache 2.0 (segun base) | Sin adaptador; referencia stock T=1 |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35 B (A3B) | 262k | Apache 2.0 (segun base) | Cuantizacion NVFP4 del base sin sidecar |
| HC-Cascade v4.0 Qwen4-35B-A3B | 35 B (A3B) | 262k | Apache 2.0 | Adaptador alternativo del mismo autor (36,69 MB BF16) |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparacion de rendimiento se limita a las cifras stock T=1 frente a T=3 de la tabla anterior.

## Limitaciones y advertencias

- El modo uniforme T=3 degrada HumanEval+ (-3,1 pp) e IFEval (-4,5 pp) respecto al stock; para tareas de codigo e instrucciones conviene el modo prompt-split.
- El sidecar nunca debe fusionarse ni cuantizarse: hacerlo rompe la transferibilidad zero-shot y el comportamiento documentado.
- Los benchmarks provienen del propio autor, con N pequenas (30 problemas en AIME 2024, 100 en varias pruebas), lo que limita la significancia estadistica.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente al modelo base; el adaptador no lo mitiga y puede amplificar respuestas erroneas en razonamiento profundo.
- Requiere motores especificos (vllm-loop4hc, SGLang con soporte de loop4hc) y overrides de arquitectura; no es plug-and-play en todos los runtimes.
- El contexto de 262k solo esta verificado en hardware Blackwell de 96 GB; en GPUs menores el KV cache puede ser insuficiente.
- Licencia Apache 2.0 permite uso comercial, pero la procedencia del base Qwen4-35B-A3B y de la cuantizacion RadixArk debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-NVFP4
- Modelo base cuantizado: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador previo del mismo autor: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B
- Adaptador alternativo HC-Cascade v4.0: https://huggingface.co/0xBakeer/HC-Cascade-v4.0-Qwen4-35B-A3B
