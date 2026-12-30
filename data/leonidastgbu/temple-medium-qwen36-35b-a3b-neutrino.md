# LeonidasTGBU/Temple-Medium-Qwen36-35B-A3B-Neutrino

## Resumen

Temple-Medium-Qwen36-35B-A3B-Neutrino es un ajuste fino del modelo MoE Qwen/Qwen3.6-35B-A3B publicado por el usuario LeonidasTGBU en el Hub. El autor lo describe como una construccion secuencial de cinco palancas aditivas ("Temple sequential additive Levers 1–5") aplicadas sobre el modelo base: una LoRA anclada por divergencia KL, un modulo Engram v2, un drafter especulativo DFlash-2 con sidecar KV-QAT, un bucle WS-Loop con k=3 y una fase final de cuantizacion (NVFP4 y SuperTern-v3.5). El modelo base es un MoE de 35B parametros totales con 3B activos en arquitectura `qwen3_5_moe`.

La relevancia de esta publicacion es limitada: se trata de un experimento de ajuste fino con 0 descargas y 0 likes en el momento de la consulta, con una model card centrada en metricas internas de su propio proceso de "ship gate" y no en documentacion de uso estandar. Aun asi, incluye una bateria verificada de 10 benchmarks (ARC-Challenge, GPQA-Diamond, GSM8K, MATH-500, IFEval, HumanEval+, MBPP+, BFCL, Coherency-64 y Long-Horizon 16K) tanto para la version fusionada en BF16 como para la cuantizacion NVFP4.

El repositorio ocupa 16,1 GB y los metadatos del Hub indican 12.044.372.064 parametros en los pesos, por debajo de los 35B nominales del nombre, lo que sugiere que la version publicada corresponde a la variante cuantizada (SuperTern-v3.5 de 16,036 GB o NVFP4 de 25,738 GB; el tamano del repo encaja con la ternaria).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), tag de arquitectura `qwen3_5_moe`; derivada de Qwen3.6-35B-A3B |
| Parametros totales | 35B nominales (base); metadatos del Hub: 12.044.372.064 parametros en los pesos del repo |
| Parametros activos | 3B (segun el nombre del modelo y la descripcion del autor) |
| Longitud de contexto | No disponible como cifra oficial; la model card reporta una evaluacion "16K Long-Horizon" |
| Tipos de cuantizacion | NVFP4 (`nvfp4_e2m1_blk16`, 25,738 GB), SuperTern-v3.5 ternaria (16,036 GB, solo expertos 3D enrutados), merged BF16 ("Complete"), tag `8-bit` en el Hub |
| Idiomas soportados | No disponibles (el Hub indica "no disponibles") |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer MoE con 35B parametros totales y 3B activos por token. Sobre esa base, el autor aplica cinco "levers" secuenciales: (1) una LoRA Riemann-LoRA anclada por KL con r=16 y alpha=32, fusionada con alpha=0.40 sobre 130 objetivos LM en FP32, que segun la model card reduce la entropia cruzada de 2,71094 a 0,76396 con KL 1,10872; (2) un modulo "L2 Engram v2" con `nll_on=0.021`, `nll_off=0.76782` y `nll_shuffled=1.10889`; (3) un drafter especulativo DFlash-2 con sidecar KV-QAT de 40 capas, que reduce el MSE del drafter de 0,13257 a 0,0185; (4) un bucle WS-Loop con k=3 y `kl_k1_k3=0.00205`; y (5) la cuantizacion final a NVFP4 o SuperTern-v3.5.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon metodos de alineacion como RLHF o DPO. La model card menciona una puerta de verificacion interna (`verify_ship_gate.py --on --require-nvfp4 --require-ternary --require-5bench`) que el autor declara superada sin fallos, pero no se aportan detalles reproducibles del procedimiento. La decodificacion especulativa (DFlash-2) y el sidecar KV-QAT son las innovaciones tecnicas mas destacadas.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base Qwen3.6-35B-A3B.
- Razonamiento matematico: GSM8K con 96,21% (1269/1319) en ambas variantes; MATH-500 con 28,6% en BF16 y 24,4% en NVFP4.
- Generacion de codigo: HumanEval+ 87,8% (144/164) y MBPP+ 79,37% / 79,63%.
- Tool calling / function calling: BFCL con 90,0% (BF16) y 97,5% (NVFP4).
- Seguimiento de instrucciones: IFEval (prompt-strict) 84,1% / 84,29%.
- Razonamiento de largo horizonte: 100% (20/20) en la prueba "16K Long-Horizon".
- Coherencia: Coherency-64 con 95,31% / 96,88% y "0 leaks".
- Decodificacion especulativa mediante el drafter DFlash-2 incluido en el diseno (no se documenta su exposicion en runtime).
- Capacidades multilingues: no disponibles.
- Capacidades de vision, audio o modo "thinking": no disponibles.

## Casos de uso

- Generacion de codigo asistida en entornos de desarrollo: con HumanEval+ de 87,8% y MBPP+ cercano al 80%, el modelo es adecuado para autocompletado y generacion de funciones en Python, integrado via API compatible con OpenAI (vLLM o TGI).
- Agentes con tool calling: el BFCL de 97,5% en NVFP4 lo hace viable para pipelines de agentes que encadenan llamadas a funciones y APIs en varios pasos.
- Automatizacion de tareas con instrucciones estrictas: el 84,1% en IFEval (prompt-strict) permite usarlo en extraccion estructurada y generacion con formatos obligatorios, siempre con validacion posterior.
- Razonamiento matematico de nivel escolar: el 96,21% en GSM8K lo hace apto para tutoria o resolucion de problemas aritmeticos de varios pasos, aunque no para matematicas avanzadas (MATH-500 por debajo del 30%).
- Procesamiento de contexto largo: la ventana de 16K verificada en la prueba Long-Horizon (20/20) permite resumir documentos y mantener conversaciones multi-turno de cierta extension.
- Despliegue en hardware con memoria limitada: la variante SuperTern-v3.5 de 16,036 GB permite servir un MoE de 35B en una unica GPU de 24 GB con margen para la cache KV.
- Experimentacion e investigacion sobre cuantizacion ternaria y NVFP4: el repositorio documenta comparativas BF16 frente a NVFP4 con `mean_cos` de 0,99567 y 0,94677, util como referencia para estudiar el impacto de la cuantizacion.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Benchmark | Merged BF16 (Complete) | NVFP4 (`nvfp4_e2m1_blk16`) |
|---|---:|---:|
| ARC-Challenge (1172) | 62,63% (734/1172) | 57,25% (671/1172) |
| GPQA-Diamond (198) | 8,08% (16/198) | 11,62% (23/198) |
| GSM8K (1319) | 96,21% (1269/1319) | 96,21% (1269/1319) |
| MATH-500 (500) | 28,6% (143/500) | 24,4% (122/500) |
| IFEval (541, prompt-strict) | 84,1% (455/541) | 84,29% (456/541) |
| HumanEval+ (164) | 87,8% (144/164) | 87,8% (144/164) |
| MBPP+ (378) | 79,37% (300/378) | 79,63% (301/378) |
| BFCL (40) | 90,0% (36/40) | 97,5% (39/40) |
| Coherency-64 (0 leaks) | 95,31% (61/64) | 96,88% (62/64) |
| 16K Long-Horizon (20) | 100,0% (20/20) | 100,0% (20/20) |
| **Macro 10 benchmarks** | **73,21%** | **73,56%** |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible. Tampoco se aportan datos de la variante SuperTern-v3.5 mas alla de una "Tier-1 canary macro" de 87,83% y un `mean_cos` de 0,94677.

## Requisitos de hardware

- VRAM estimada para inferencia: 16,036 GB para SuperTern-v3.5 (solo expertos cuantizados) y 25,738 GB para NVFP4; la version merged BF16 requeriria del orden de 70 GB, aunque su tamano exacto no esta documentado.
- GPU recomendadas: A100 80GB, H100 80GB o L40S 48GB para BF16 y NVFP4 sin restricciones; para la variante ternaria, una RTX 4090, RTX 3090 o L4 de 24 GB es suficiente para los pesos, con margen adicional para cache KV.
- Cabe en GPU de consumo: si, mediante SuperTern-v3.5 en GPUs de 24 GB. La NVFP4 de 25,7 GB exige como minimo 40 GB para evitar offloading.
- Opciones de despliegue: no documentadas por el autor. Por arquitectura `qwen3_5_moe` y formato safetensors, deberian ser aplicables vLLM, TGI y SGLang; llama.cpp y Ollama solo si existe soporte para la arquitectura Qwen3.5 MoE y para la cuantizacion ternaria, cosa no confirmada. La decodificacion especulativa con DFlash-2 requeriria soporte especifico no documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento relevante | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Medium-Qwen36-35B-A3B-Neutrino | 35B MoE / 3B activos (12.044.372.064 en pesos publicados) | 16K verificado en prueba propia | Apache-2.0 | Macro 73,21% BF16 / 73,56% NVFP4; HumanEval+ 87,8%; GSM8K 96,21% | Publico en Hugging Face, 0 descargas |
| Qwen/Qwen3.6-35B-A3B (modelo base) | 35B MoE / 3B activos | no disponible | Apache-2.0 | No disponible en la informacion proporcionada | Publico en Hugging Face |
| SuperTern-v3.5 (variante cuantizada del propio repositorio) | 35B nominales, expertos 3D enrutados en ternario | no disponible | Apache-2.0 | Canary Tier-1 87,83%; `mean_cos` 0,94677 | Dentro del mismo repositorio |
| Modelos Qwen3 MoE de 30B a 35B de la generacion anterior | 30B-35B MoE | no disponible | Apache-2.0 | No disponible | Publicos |

No se dispone de datos de benchmarks del modelo base ni de terceros que permitan establecer si el ajuste mejora o degrada respecto al original.

## Limitaciones y advertencias

- Riesgo de alucinacion: el GPQA-Diamond es muy bajo (8,08% en BF16 y 11,62% en NVFP4), lo que indica poca fiabilidad en preguntas cientificas complejas; conviene tratarlo solo para tareas de conocimiento general.
- Rendimiento matematico avanzado bajo: MATH-500 por debajo del 30%, muy lejos de GSM8K (96,21%), lo que sugiere debilidad en razonamiento formal y probabilidades de errores en problemas de varios pasos de nivel competitivo.
- Sesgos conocidos: no disponibles. Al ser un fine-tune de Qwen3.6, hereda los sesgos del modelo base, no documentados aqui.
- Idiomas: no se especifican idiomas soportados; la evaluacion publicada se centra en benchmarks en ingles.
- Longitud de contexto: la cifra no esta confirmada oficialmente; la prueba "16K Long-Horizon" solo verifica 20 ejemplos, lo que no valida un rendimiento consistente a esa ventana.
- Licencia Apache-2.0: permisiva para uso comercial, siempre que se mantengan las atribuciones y avisos de licencia.
- Madurez del proyecto: 0 descargas, 0 likes y creacion el 29 de diciembre de 2026; sin comunidad que valide los resultados. Las metricas de "ship gate" son internas del autor y no auditables por terceros.
- Cuantizacion ternaria: la SuperTern-v3.5 baja el `mean_cos` a 0,94677 y el autor solo reporta el rendimiento de un canary Tier-1, no la bateria completa de 10 benchmarks; degradacion adicional esperable en produccion.
- Incertidumbre sobre los parametros: los metadatos del Hub muestran 12.044.372.064 parametros, muy por debajo de los 35B del nombre; conviene verificar qué variante contiene realmente el repo antes de desplegarlo.
- Caracter experimental: el diseno incorpora drafter especulativo, sidecar KV-QAT y WS-Loop cuyas condiciones de ejecucion no estan documentadas, lo que complica la reproduccion en entornos productivos.
- No se indica pipeline ni capacidades adicionales (vision, audio, modo thinking) en el Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-Qwen36-35B-A3B-Neutrino
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio del autor: no disponible
- Paper: no disponible
- Blog o demo: no disponible
- Script de verificacion (`verify_ship_gate.py`): referenciado en la model card, sin enlace disponible
