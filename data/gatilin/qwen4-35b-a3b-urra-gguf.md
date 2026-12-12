# gatilin/Qwen4-35B-A3B-URRA-GGUF

## Resumen

Qwen4-35B-A3B-URRA-GGUF es la distribucion cuantizada en formato GGUF del modelo Qwen4-35B-A3B-URRA, publicada por el usuario gatilin. El modelo base combina una arquitectura mixta de 57 000 millones de parametros totales: un nucleo MoE (mixture of experts) de 35 000 millones, una tabla PLE (n-gram) de 20 000 millones y un modulo MTP (multi-token prediction) de 2000 millones. Esta version GGUF aplica una tecnica propia de cuantizacion mixta guiada por curvatura denominada ConeFisher, combinada con calibracion mediante matrices de importancia (imatrix) de llama.cpp.

El objetivo de esta publicacion es comprimir un modelo de gran tamano (el BF16 original ocupa 107,6 GiB) hasta unos 28,39 GiB, con 4,3252 bits por peso, de forma que quepa en equipos con 32 GB de RAM sin degradar de forma significativa la calidad respecto a cuantizaciones uniformes de bitrate equivalente. El autor presenta una comparacion A/B estricta contra una cuantizacion uniforme Q3_K_L del mismo modelo, en la que la version ConeFisher obtiene una perplejidad mucho menor y una puntuacion superior en MATH-500.

La relevancia de esta ficha esta en que demuestra una estrategia de cuantizacion selectiva: proteger los tensores sensibles del backbone en Q8_0 y comprimir agresivamente la tabla PLE y los expertos enrutados, manteniendo la calidad en tareas de razonamiento matematico y cientifico. La licencia es Apache 2.0 y el formato es GGUF, orientado a llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con capas recurrentes GatedDeltaNet, atencion QSA (ConeFisher anchors), Hyper-Connections de 4 flujos, tabla PLE n-gram y modulo MTP |
| Parametros totales | 56 376 690 560 (segun safetensors del modelo base); el autor describe 57B (35B MoE + 20B PLE + 2B MTP) |
| Parametros activos | 35B (nucleo MoE); expertos enrutados activos por defecto top_k=8 |
| Longitud de contexto | 32 768 tokens (flag `-c 32768` en el ejemplo de uso); validado en RULER a 16k y 32k |
| Tipos de cuantizacion | GGUF: ConeFisher-v2-imatrix (4,3252 BPW), ConeFisher-Q4_K_M (5,1300 BPW); internamente Q8_0 en backbone, Q4_K/Q3_K en expertos, Q4_0 en tabla PLE |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida poco convencional. Combina un nucleo MoE de 35 000 millones de parametros con 256 expertos enrutados, 30 capas recurrentes GatedDeltaNet (con tensores `ssm_out`, `ssm_beta_alpha` y `attn_qkv_gate`), 40 bloques de Hyper-Connections de 4 flujos (`hc_*`), expertos compartidos (`shexp`) y cinco anclas QSA en las capas L3, L11, L23, L31 y L39, una de ellas con indexador. Ademas incorpora una tabla PLE (n-gram) de 20 000 millones de parametros y un modulo de prediccion multi-token (MTP) de 2000 millones. La model card no detalla el volumen de tokens de entrenamiento ni la composicion del dataset, ni si hubo RLHF o DPO.

La innovacion de esta publicacion no esta en el entrenamiento sino en la cuantizacion. El autor aplica ConeFisher, una estrategia de precision mixta guiada por la curvatura de Fisher, junto con matrices de importancia de 40 fragmentos generadas con `llama-imatrix`. Los tensores sensibles del backbone no MoE se mantienen en Q8_0 (unos 2,9 GB en total), los expertos enrutados de las capas L0-L3, L11, L23, L31 y L39 se cuantizan en Q4_K y el resto en Q3_K, mientras que la tabla PLE se comprime a Q4_0. El resultado es una compresion de 3,79x respecto al BF16 original.

## Capacidades

- Generacion de texto conversacional con plantilla de chat nativa (soporte `--jinja` en llama.cpp).
- Razonamiento matematico de varios niveles, con modo de pensamiento (etiquetas think) y muestreo oficial con top_k=8.
- Razonamiento cientifico de nivel doctorado, medido en GPQA-Diamond.
- Generacion de codigo, medida en HumanEval pass@1.
- Seguimiento estricto de instrucciones (IFEval).
- Recuperacion en contexto largo: validado en RULER con tareas de 5 saltos a 16k y 32k, y en NIAH a 4k y 8k.
- Modo eco con reduccion de expertos activos (top_k=6) para menor coste computacional.
- Prediccion multi-token (MTP) integrada en la arquitectura base.
- Capacidades multilingues: no disponible.

## Casos de uso

- Razonamiento matematico en produccion: con un 78 % en MATH-500 (n=50) en su cuantizacion insignia, el modelo sirve para resolver problemas de nivel L1-L5 en asistentes educativos o pipelines de verificacion, siempre con validacion posterior.
- Razonamiento cientifico asistido: el 82 % en GPQA-Diamond lo hace util para borradores de hipotesis o explicaciones tecnicas en dominios de ciencia de posgrado, con revision humana obligatoria.
- Generacion de codigo en pipelines de CI/CD: el 92,5 % en HumanEval pass@1 permite integrarlo como generador de parches o tests, ejecutando llama-server con plantilla jinja y contexto de 32k.
- Analisis de documentos largos: la ventana de 32 768 tokens y el 100 % en RULER 5-Hop a 32k lo habilitan para resumir contratos, informes o expedientes extensos en una sola pasada.
- Despliegue en estaciones de trabajo con 32 GB de RAM: la version insignia de 28,39 GiB cabe en un Apple M3 Max o en un PC con 32 GB, lo que permite prototipado local sin GPU de datacenter.
- Atencion al cliente con contexto largo: conversaciones multi-turno de hasta 32k tokens con seguimiento de instrucciones estricto (76,05 % en IFEval instrucciones) para flujos con reglas de negocio.
- Modo eco para entornos con recursos limitados: con top_k=6 se reduce el coste de inferencia manteniendo un rendimiento razonable (62 % en MATH-500 con la variante Q4_K_M), adecuado para servicios de baja latencia.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en Apple M3 Max con Metal y llama.cpp b12977. Los tamanos de muestra son pequenos (n=50 en MATH-500 y GPQA-Diamond, n=30 en AIME 2025), por lo que deben interpretarse con cautela.

| Benchmark | ConeFisher-v2-imatrix (28,39 GiB, top_k=8) | ConeFisher-Q4_K_M v1 (33,66 GiB, top_k=8) | Uniforme Q3_K_L (28,26 GiB, top_k=8) |
|---|---|---|---|
| WikiText-2 PPL (8192 tok) | 8,2365 ± 0,35 | 8,1921 ± 0,35 | 25,0637 ± 1,55 (colapso) |
| MATH-500 (n=50, L1-L5) | 78,0 % (39/50) | 74,0 % (37/50) | 68,0 % (34/50) |
| GPQA-Diamond (n=50) | 82,0 % (41/50) | 82,0 % (41/50) | no disponible |
| AIME 2025 (30/30) | 60,0 % (18/30); 94,7 % sin truncar | 63,3 % (19/30) | no disponible |
| MMLU-Pro (n=140, no thinking) | no disponible | 72,86 % (102/140) | no disponible |
| IFEval (n=150) | no disponible | 68,0 % prompt / 76,05 % instrucciones | no disponible |
| RULER 5-Hop VT (16k y 32k) | 100,0 % | no disponible | no disponible |

Benchmarks estandar adicionales (plantilla de chat nativa, sin modo pensamiento): ARC-Easy 93,0 %, ARC-Challenge 90,0 %, BoolQ 91,0 %, WinoGrande 75,0 %, GSM8K CoT 98,0 % (49/50), HumanEval pass@1 92,5 % (37/40), NIAH 4k/8k 100,0 % (8/8). En la comparacion A/B, la version ConeFisher produce 759 tokens de media frente a 1149 de la uniforme (-34 %) y cero truncamientos frente a cuatro.

## Requisitos de hardware

- VRAM/RAM para inferencia: 28,39 GiB para la version insignia (cabe en 32 GB de RAM unificada o de sistema); 33,66 GiB para la variante Q4_K_M.
- GPU recomendadas: el autor valida en Apple M3 Max con Metal. Para GPU dedicada se requiere al menos 32 GB de VRAM (A100 40 GB, H100, RTX 5090 de 32 GB); no hay datos publicados de rendimiento en estas GPU.
- GPU de consumo: una RTX 4090 de 24 GB no puede alojar la version insignia completa; requeriria offload parcial a RAM o una cuantizacion adicional mas agresiva no publicada.
- Opciones de despliegue: llama.cpp (`llama-server`) con `-ngl 99 -fa on -c 32768 --jinja`. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles de forma numerica; el autor reporta que el modo eco con top_k=6 reduce el numero de expertos activos en un 25 %.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-URRA-GGUF (esta ficha) | 56,4B (35B MoE + 20B PLE + 2B MTP) | 32k | Apache 2.0 | GGUF | Cuantizacion ConeFisher selectiva; 78 % MATH-500 |
| Qwen4-35B-A3B-URRA (base, BF16) | 56,4B | no disponible | Apache 2.0 | safetensors | Modelo de referencia sin cuantizar, 107,6 GiB |
| Uniforme Q3_K_L del mismo modelo | 56,4B | 32k | Apache 2.0 | GGUF | 68 % MATH-500, PPL 25,06 (colapso) |
| Uniforme Q4_K_M del mismo modelo (v1) | 56,4B | 32k | Apache 2.0 | GGUF | 74 % MATH-500, 33,66 GiB |

No se dispone de datos de modelos de otros autores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks se han medido con muestras pequenas (n=50 en MATH-500 y GPQA-Diamond, n=30 en AIME 2025); los intervalos de confianza son amplios y no deben extrapolarse a produccion sin validacion propia.
- El autor reporta que la cuantizacion uniforme Q3_K_L colapsa (PPL 25,06), lo que evidencia que este modelo es especialmente sensible a la cuantizacion; usar cuantizaciones no validadas por el autor es arriesgado.
- Riesgo de alucinacion no cuantificado en la model card; el modo de pensamiento puede generar cadenas largas (759 tokens de media en MATH-500) y truncamientos en AIME 2025 (18 de 30 completados sin truncar).
- Idiomas soportados no disponibles; no hay evidencia publicada de calidad multilingue.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la tecnica ConeFisher deben verificarse de forma independiente antes de desplegar en produccion.
- La cuantizacion insignia requiere 32 GB de RAM/VRAM; no cabe en GPU de consumo de 24 GB sin offload.
- El repositorio tiene 0 likes y fue creado en diciembre de 2026; la validacion por parte de la comunidad es practicamente inexistente.
- El nombre del modelo (Qwen4) sugiere una familia Qwen, pero la model card no confirma el linaje ni los datos de entrenamiento originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatilin/Qwen4-35B-A3B-URRA-GGUF
- Modelo base: https://huggingface.co/gatilin/Qwen4-35B-A3B-URRA
- llama.cpp (repositorio del runtime): https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
