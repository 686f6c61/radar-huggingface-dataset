# LeonidasTGBU/Temple-Small-K2-Horizon-7B-Complete

## Resumen

Temple-Small-K2-Horizon-7B-Complete es un ajuste fino (finetune) del modelo base IFM/K2-Horizon-7B, publicado por el usuario LeonidasTGBU bajo licencia Apache 2.0. Se distribuye como una variante "BF16 Complete" con un conjunto de tecnicas de optimizacion y cuantizacion propias (denominadas levers secuenciales aditivos v2) que incluyen KL-LoRA, un drafter DFlash-2 para decodificacion especulativa, KV-QAT y variantes cuantizadas NVFP4 y SuperTern-v3.5.

El modelo esta orientado a generacion de texto conversacional y razonamiento, con soporte declarado de tool calling y evaluaciones en benchmarks como ARC-Challenge, GPQA-Diamond, GSM8K, IFEval, HumanEval+, MBPP+ y BFCL. Su relevancia radica en que propone un pipeline reproducible de compresion y verificacion (ship gate con 0 fallos) documentado mediante recibos JSON con hashes SHA-256, lo que facilita auditar el proceso de cuantizacion y despliegue.

El repositorio pesa 18,3 GB y los metadatos del Hub indican 8.999.178.240 parametros totales. La model card no detalla la arquitectura interna ni la composicion del dataset de entrenamiento, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de arquitectura `k2_horizon`; transformer no confirmado en la informacion) |
| Parametros totales | 8.999.178.240 (~9B, segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se evalua en un split "16K Long-Horizon", pero no se confirma como contexto maximo) |
| Tipos de cuantizacion | BF16 (variante Complete), NVFP4 (variante v2 Super), SuperTern-v3.5 Neutrino (`vq4d_256`, 252 linears) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`, `custom_code`) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura del modelo base IFM/K2-Horizon-7B ni el volumen o composicion de los datos de entrenamiento. Lo que si documenta es el proceso de ajuste sobre el modelo base mediante cuatro "levers secuenciales aditivos" (v2 Complete): (1) un KL-LoRA Riemann-8K con fusion soup en FP32 (`alpha=0.55`, `delta_test_nll=-0.08495`, `true_test_kl=0.08259`); (2) una compuerta L2 Engram ("Fresh L2 Engram Gate") verificada con el orden `on < shuf < off`; (3) un drafter DFlash-2 junto con un sidecar KV-QAT calibrado y un engine bake WS-Loop con `k=3`; y (4) cuantizacion NVFP4A16 (`n_drift=0`) mas SuperTern-v3.5 Neutrino sobre 252 capas lineales con `mean_cos=0.94745`.

El autor reporta que el modelo pasa un "ship gate" (`verify_ship_gate.py --on --require-nvfp4 --require-ternary --require-5bench`) con 0 fallos, y adjunta los recibos JSON de benchmarks y verificacion bajo el directorio `receipts/` con sumas SHA-256 en `SHA256SUMS.txt`. No se menciona el uso de RLHF, DPO ni detalles sobre la decodificacion especulativa mas alla de la presencia del drafter DFlash-2.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y conocimiento general evaluado en ARC-Challenge y GPQA-Diamond.
- Matematicas y resolucion de problemas evaluada en GSM8K.
- Generacion de codigo evaluada en HumanEval+ y MBPP+.
- Seguimiento de instrucciones evaluado en IFEval.
- Tool calling / function calling evaluado en BFCL con 100% en el split reportado.
- Tareas de "long-horizon" evaluadas en un split de 16K con cuatro familias.
- Soporte de cuantizacion NVFP4 y ternaria (SuperTern-v3.5) para despliegue comprimido.
- Decodificacion especulativa mediante drafter DFlash-2 y motor WS-Loop.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Vision, audio u otras modalidades: no disponible (no se mencionan).

## Casos de uso

- Atencion al cliente automatizada: el modelo esta marcado como conversacional y obtiene 100% en BFCL tool-calling en el split reportado, lo que permite integrar llamadas a funciones para consultas de pedidos o gestion de tickets; la ventana de contexto maxima no esta confirmada, por lo que habria que validar el turno multi-turno en produccion.
- Agentes con uso de herramientas: la puntuacion perfecta en BFCL (40 casos) y el soporte de multi-step reasoning via WS-Loop lo hacen adecuado para orquestacion de agentes que invocan APIs, aunque conviene ampliar la evaluacion con un conjunto mayor.
- Asistencia en generacion de codigo: HumanEval+ pass@1 de 68,90% en BF16 y MBPP+ de 70,37% permiten usarlo como asistente en IDE o en pipelines de revision de codigo; la variante NVFP4 baja a 62,80% y 67,99%, por lo que para produccion conviene BF16 o validar la perdida.
- Resolucion de problemas matematicos: GSM8K strict-match de 86,35% en BF16 lo hace viable para tutoria o generacion de explicaciones paso a paso, con la cautela de que la variante NVFP4 cae a 82,26%.
- Razonamiento cientifico y QA de dominio: GPQA-Diamond 41,92% en BF16 permite usarlo como apoyo en preguntas de nivel universitario, aunque el resultado es modesto y requiere verificacion humana.
- Despliegue en entornos con memoria limitada: las variantes NVFP4 y SuperTern-v3.5 permiten servir el modelo en GPUs con menos VRAM, a costa de una caida notable en ARC-Challenge (23,04% en Neutrino) y en coherencia, por lo que solo son adecuadas para tareas tolerantes a errores.
- Seguimiento de instrucciones en flujos estructurados: IFEval prompt-strict de 72,64% y inst-strict de 80,82% en BF16 son suficientes para generacion de JSON o formatos controlados con validacion posterior.

## Benchmarks y rendimiento

Datos extraidos de la model card (suite "#21 Inkling v3" 10-Split Standard):

| Benchmark (split completo) | Base (`base_native`) | v2 Complete (BF16) | v2 Super (NVFP4) | v2 Neutrino (SuperTern-v3.5) |
|---|---:|---:|---:|---:|
| ARC-Challenge (1172, acc_norm) | 54,86% | 56,14% | 54,78% | 23,04% |
| GPQA-Diamond (198, acc) | 38,89% | 41,92% | 39,90% | 25,76% |
| GSM8K (1319, strict-match) | 86,88% | 86,35% | 82,26% | no disponible |
| IFEval (541, prompt-strict / inst-strict) | 76,34% / 83,57% | 72,64% / 80,82% | 65,25% / 74,94% | no disponible |
| HumanEval+ (164, pass@1) | 75,61% | 68,90% | 62,80% | no disponible |
| MBPP+ (378, pass@1) | 70,63% | 70,37% | 67,99% | no disponible |
| BFCL Tool-Calling (40) | 100,00% | 100,00% | 100,00% | no disponible |
| Coherency v2 (64 probes, leaks) | 89,06% (0 leaks) | 81,25% (0 leaks) | 76,56% (0 leaks) | smoke=False |
| 16K Long-Horizon (tiny, 4 familias) | 37,50% | 12,50% | 25,00% | no disponible |

Observacion: el finetune v2 mejora ligeramente ARC-Challenge y GPQA-Diamond respecto al base, pero empeora en IFEval, HumanEval+, Coherency v2 y, de forma marcada, en 16K Long-Horizon (12,50% frente a 37,50% del base). Las variantes cuantizadas NVFP4 y SuperTern-v3.5 degradan el rendimiento de forma apreciable.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con ~9B parametros, en BF16 los pesos ocupan aproximadamente 18 GB (coincide con el tamano del repo de 18,3 GB), por lo que se necesitan al menos ~20 GB de VRAM para inferencia con overhead. La variante NVFP4 reduce el peso a ~4,5-5 GB y la SuperTern-v3.5 (ternaria) a ~2-3 GB, aunque estos calculos son estimaciones a partir del numero de parametros, no datos publicados.
- GPU recomendadas: no disponible en la documentacion. Por tamano, encajaria en A100 40/80 GB, H100, L40S o RTX 6000 Ada para BF16; las variantes cuantizadas podrian caber en RTX 4090 (24 GB) y, la ternaria, en GPUs consumer de 8-12 GB.
- Cabe en consumer GPU: si, previsiblemente en RTX 3090/4090 (24 GB) para BF16 y en RTX 4070/4080 o inferiores para NVFP4/SuperTern, segun las estimaciones anteriores.
- Opciones de despliegue: `transformers` (libreria declarada) con `custom_code`; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI. Los tags `nvfp4`, `kv-qat`, `dflash-2` y `ws-loop` sugieren un runtime propio o adaptado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card no incluye comparativas frente a otros modelos de ~9B, solo frente a su propio modelo base IFM/K2-Horizon-7B y a sus propias variantes cuantizadas. Por tanto, la comparativa con alternativas externas se marca como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinacion: el modelo reporta 0 "leaks" en Coherency v2, pero esta metrica no mide alucinacion factual; con GPQA-Diamond en ~42% y GSM8K en ~86% se recomienda verificacion humana en tareas de dominio.
- Degradacion del finetune: respecto al base, v2 Complete empeora HumanEval+ (68,90% vs 75,61%), IFEval (72,64% vs 76,34%), Coherency v2 (81,25% vs 89,06%) y 16K Long-Horizon (12,50% vs 37,50%). Estas caidas son relevantes si la tarea principal es codigo o instrucciones largas.
- Cuantizacion: la variante NVFP4 pierde 5-7 puntos en GSM8K, HumanEval+ y MBPP+ respecto a BF16; la variante SuperTern-v3.5 cae a 23,04% en ARC-Challenge y 25,76% en GPQA-Diamond, lo que la hace poco fiable para razonamiento.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada y los idiomas soportados son no disponibles; el split 16K Long-Horizon sugiere evaluacion en 16K, pero no confirma que sea el maximo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base IFM/K2-Horizon-7B debe respetar su propia licencia, que no se detalla en la informacion proporcionada; conviene revisar la ficha del base antes de distribuir derivados.
- Reproducibilidad y procedencia: el modelo tiene 0 descargas y 0 likes al momento de la ficha, creado el 2026-12-29, lo que indica un publicacion reciente y sin validacion externa; las afirmaciones de ship gate PASS dependen de los recibos proporcionados por el propio autor.
- Runtime: el modelo requiere `custom_code` y los tags apuntan a un stack propio (SuperTern-v3.5, DFlash-2, WS-Loop, KV-QAT), lo que puede dificultar su despliegue en frameworks estandar.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Small-K2-Horizon-7B-Complete
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Recibos de verificacion y benchmarks (dentro del repo): `receipts/` y `SHA256SUMS.txt`
- Papers, blogs, repositorios o demos adicionales: no disponible
