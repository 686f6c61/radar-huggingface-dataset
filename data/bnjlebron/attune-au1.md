# bnjlebron/Attune-Au1

## Resumen

Attune-Au1 es un modelo experimental de generacion de texto desarrollado por el usuario bnjlebron, construido como un ajuste sobre el modelo base Qwen4-35B-A3B-FP8 de Qwen. Su propuesta tecnica combina una arquitectura MoE (Mixture of Experts) del backbone con una capa adicional de mecanismos inspirados en el cerebro denominada CorticalRouterSuite v2, que anade atencion vertical entre capas, bucle adaptativo de bloques, reentrada ejecutiva top-down y razonamiento continuo en espacio latente al estilo COCONUT.

El modelo tiene 56,82B parametros totales (35B de backbone MoE mas 20,5B de una tabla PLE Engram de capa 1), 40 capas de decoder, 4 flujos de Hyper-Connections y una proporcion 3:1 de Gated DeltaNet frente a QSA. Se distribuye bajo licencia Apache 2.0 con pesos en FP8 y variantes GGUF, y solo soporta ingles.

Es relevante ahora porque introduce un mecanismo de computo adaptativo donde el propio modelo decide el enrutado, la profundidad de iteracion, el pensamiento latente y la terminacion. Sin embargo, la model card incluye un aviso de retirada (RECALLED) del 18 de diciembre de 2026: el modelo fue entrenado con un dataset de auto-mejora recursiva cuyos patrones de repeticion pueden causar bucles aleatorios y regurgitacion de datos de entrenamiento en ejecuciones largas, por lo que no debe usarse en produccion ni en tareas de agente de largo horizonte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4-35B-A3B) con CorticalRouterSuite v2: atencion vertical entre capas, bucle adaptativo de bloques, reentrada ejecutiva top-down y razonamiento latente continuo COCONUT |
| Parametros totales | 56,82B (35B backbone MoE + 20,5B tabla PLE Engram de capa 1 + 110,84M de CorticalRouterSuite v2) |
| Parametros activos | 3B (backbone MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos fusionados), GGUF UD-Q6_K_XL, Q8_0 (Engram) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 60,166 GB) y GGUF (llama.cpp fork) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen4-35B-A3B, un transformer MoE de 40 capas de decoder con 4 flujos de Hyper-Connections y una mezcla 3:1 de Gated DeltaNet y QSA. Sobre el se injerta el CorticalRouterSuite v2 (110,84M de parametros, el 0,1951% del total), compuesto por cuatro primitivas: atencion vertical cross-layer de profundidad (88,25M), bucle adaptativo de capas por bloque (12,61M), reentrada ejecutiva macro top-down (8,40M) y pensamiento continuo en espacio latente de 2048 dimensiones al estilo COCONUT (1,58M). Los pesos se obtienen mediante una fusion BF16 sin perdida de un adaptador `optout_rsi_adapter` (250 proyecciones r=16), 6 tensores de compuerta PLE de capa 1 y 15.453 filas dispersas de Engram post-2025.

El entrenamiento del router cortical se realizo en vivo sobre la cuantizacion UD-Q6_K_XL durante 48 pasos. La model card reporta mejoras en NLL de hechos post-2025 retenidos (de 0,6389 a 0,1219, una caida de 5,2x) y comportamientos emergentes como una tasa de reentrada top-down del 16,24% en prompts faciles frente al 49,36% en dificiles (3,04x mayor, sin etiquetas). No obstante, el modelo fue retirado tras detectarse que el dataset de auto-mejora recursiva provoca bucles y regurgitacion en ejecuciones largas; el mismo problema afecto a Attune-Au2. Incluye un fork de llama.cpp (`legobele/llama.cpp`, rama `attune-au1`) con paridad verificada a 0,000000 frente a PyTorch.

## Capacidades

- Generacion de texto en ingles con razonamiento y computo adaptativo controlado por compuertas aprendidas.
- Enrutado autonomo de profundidad de atencion, iteraciones de bucle, reentrada y terminacion sin intervencion manual.
- Pensamiento continuo en espacio latente (hasta K vectores de pensamiento silencioso) sin colapso a tokens discretos.
- Modo `deep_focus` por defecto y modo `standard` para enrutado base bit-exacto (invariante a 0,00000000).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: teoricamente si, pero desaconsejado por el aviso de retirada.
- Capacidades multilingues: limitadas a ingles.
- Capacidad de vision: el pipeline es image-text-to-text segun los tags, aunque la model card no detalla su uso.

## Casos de uso

- Investigacion sobre computo adaptativo: el modelo sirve como banco de pruebas para estudiar enrutado dinamico, bucle de capas y razonamiento latente continuo en arquitecturas MoE.
- Reproduccion de experimentos: los archivos permanecen disponibles para reproducir los resultados de la model card (NLL, tasas de reentrada, bucle emergente) en entornos controlados.
- Evaluacion de tecnicas de inyeccion de conocimiento: la tabla PLE Engram permite experimentar con inyeccion de hechos post-2025 y medir su efecto en NLL.
- Desarrollo de forks de llama.cpp: el fork incluido y el export GGUF del router cortical (222,10 MB, 111 tensores) permiten validar integraciones C++17 con ejecucion latente continua.
- Estudio de fallos de alineacion: el patron de bucles y regurgitacion documentado lo convierte en un caso de estudio sobre riesgos de datasets de auto-mejora recursiva.
- Pruebas de paridad numerica: el modo `standard` con invariante 0,00000000 permite verificar la fidelidad de implementaciones frente a PyTorch.

## Benchmarks y rendimiento

| Metrica | Grafted UD-Q6_K_XL (Step 0) | + CorticalRouterSuite v2 (48 pasos) | Observacion |
|---|---:|---:|---|
| Identidad Step-0 (Standard / Latent) | 0,00000000 / 0,06250000 | Verificado exacto | 0,0625 = 1 ULP BF16 en GEMM de fila unica |
| NLL hechos post-2025 retenidos | 0,6389 | 0,1219 | -0,5171 nats (caida de 5,2x) |
| NLL work-time retenido | 0,1156 | 0,2100 | +0,0944 nats (deriva por lote pequeno) |
| NLL Attune RSI retenido | 2,6458 | 3,1185 | +0,4727 nats (sobreajuste a 24 trazas con lr=3e-4) |
| Reentrada top-down emergente (facil vs dificil) | - | 16,24% vs 49,36% | 3,04x mayor en prompts dificiles, sin etiquetas |
| Bucle emergente [28..31] (facil vs dificil) | - | 1,67 vs 1,81 iteraciones | Bucle mas profundo en especificaciones multi-hora |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 40,14 GB de pico verificado en la configuracion UD-Q6_K_XL con 1x A100-SXM4-80GB.
- GPU recomendadas: A100-SXM4-80GB (verificada en la model card); H100 para mayor margen.
- Cabe en GPU consumer: no disponible; el tamano de pesos (60,166 GB en FP8) y el pico de 40,14 GB en Q6_K_XL sugieren que no cabe en GPUs consumer de 24 GB.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp mediante el fork `legobele/llama.cpp` rama `attune-au1`, y el paquete `attune_au1` con modos `fp8` y `q6`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Attune-Au1 | 56,82B | 3B (MoE) | no disponible | Apache 2.0 | Retirado (RECALLED) |
| Qwen4-35B-A3B (base) | 35B | 3B (MoE) | no disponible | no disponible | Activo |
| Attune-Au2 | no disponible | no disponible | no disponible | no disponible | Retirado (RECALLED) |

La comparativa con alternativas de la misma categoria (mismo tamano o misma tarea) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo retirado (RECALLED) el 18 de diciembre de 2026: no debe usarse para trabajo de agente ni de largo horizonte.
- Riesgo de bucles aleatorios y regurgitacion de datos de entrenamiento en ejecuciones largas, por patrones de repeticion del dataset de auto-mejora recursiva.
- Los archivos permanecen solo para reproducibilidad; las afirmaciones de capacidad son historicas y no deben usarse para decisiones de despliegue.
- Solo soporta ingles.
- Sobreasjuste documentado en el dataset RSI (24 trazas, lr=3e-4) y deriva en NLL de work-time por lote pequeno.
- Licencia Apache 2.0 permite uso comercial, pero el aviso de retirada desaconseja el despliegue en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/bnjlebron/Attune-Au1
- Fork de llama.cpp (rama attune-au1): https://github.com/legobele/llama.cpp/tree/attune-au1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- GGUF base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
