# LeonidasTGBU/Temple-Medium-Qwen36-35B-A3B-Complete

## Resumen
Temple-Medium-Qwen36-35B-A3B-Complete es un ajuste fino (finetune) del modelo MoE Qwen/Qwen3.6-35B-A3B publicado por el usuario LeonidasTGBU en Hugging Face. El modelo conserva la arquitectura `qwen3_5_moe` del modelo base, con 35.951.822.704 parametros totales y aproximadamente 3B de parametros activos por token segun la nomenclatura A3B, y se distribuye en pesos safetensors en BF16 completo (el repositorio ocupa 71.9 GB).

El ajuste se presenta como una construccion secuencial en cinco palancas (Levers 1-5): un modulo LoRA anclado por KL (Riemann-LoRA, r=16, alpha=32), un modulo adicional denominado Engram v2, un drafter de decodificacion especulativa (DFlash-2) con sidecar KV-QAT de 40 capas, un bucle WS-Loop k=3 y una fase de cuantizacion con variantes NVFP4 y SuperTern-v3.5. La model card reporta ademas una suite interna de 10 benchmarks con una macro media del 73.21% en BF16 fusionado.

Su relevancia es limitada y circunscrita: se trata de un experimento de ajuste fine-tuning con 0 descargas y 0 likes en el momento de la ficha, sin pipeline declarado ni idiomas confirmados, por lo que debe tratarse como material de investigacion reproducible mas que como modelo listo para produccion. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo `qwen3_5_moe`, derivada de Qwen/Qwen3.6-35B-A3B |
| Parametros totales | 35.951.822.704 (35,95B) |
| Parametros activos | ~3B (indicado por la nomenclatura A3B del modelo base; no se detalla el conteo exacto) |
| Longitud de contexto | No disponible de forma explicita; la model card reporta una prueba de "Long-Horizon" de 16K tokens |
| Tipos de cuantizacion | BF16 (pesos publicados); NVFP4 (`nvfp4_e2m1_blk16`, 25,738 GB) y SuperTern-v3.5 (16,036 GB) reportadas en la model card |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 71.9 GB) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer con mezcla de expertos de aproximadamente 36B parametros totales y ~3B activos. Sobre esa base se aplica una construccion secuencial de cinco palancas descrita por el autor:

- Palanca 1: LoRA anclado por KL ("Riemann-LoRA") con r=16 y alpha=32, fusionado a alpha=0,40. La model card reporta reduccion de cross-entropy de 2,71094 a 0,76396 y un KL de 1,10872, con los 130 objetivos LM en FP32.
- Palanca 2: modulo Engram v2 con ganancia de NLL de 0,74683 (`nll_on=0,021` frente a `nll_off=0,76782` y `nll_shuffled=1,10889`).
- Palanca 3: drafter DFlash-2 para decodificacion especulativa (MSE de 0,13257 a 0,0185) mas un sidecar KV-QAT de 40 capas.
- Palanca 4: WS-Loop con k=3, con `kl_k1_k3=0,00205`.
- Palanca 5: cuantizacion NVFP4 (25,738 GB, coseno medio 0,99567, `n_drift=0`) y SuperTern-v3.5 (16,036 GB, coseno medio 0,94677, aplicada solo a expertos enrutados 3D).

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. La model card indica que una puerta de verificacion (`verify_ship_gate.py`) paso sin fallos, pero se trata de un control interno del autor, no de una validacion independiente.

## Capacidades
- Generacion de texto y razonamiento en lengua natural (evaluado con ARC-Challenge, GPQA-Diamond, IFEval y coherencia).
- Resolucion de problemas matematicos (GSM8K al 96,21% y MATH-500 al 28,6% en BF16).
- Generacion de codigo (HumanEval+ al 87,8% y MBPP+ al 79,37% en BF16).
- Llamada a herramientas / function calling (BFCL al 90,0% en BF16 y 97,5% en NVFP4).
- Decodificacion especulativa mediante drafter DFlash-2, orientada a reducir latencia en inferencia autoregresiva.
- Manejo de contextos largos: prueba interna "16K Long-Horizon" con 20/20.
- Capacidad multilingue: no disponible (no se declaran idiomas).
- Modo de razonamiento tipo "think": no disponible en la informacion proporcionada.
- Vision o audio: no disponible.

## Casos de uso
- Asistente de codigo con function calling: usar la puntuacion BFCL (90,0% BF16, 97,5% NVFP4) para integrar el modelo como planificador de llamadas a API en un agente de desarrollo.
- Generacion de parches y tests unitarios: apoyarse en HumanEval+ (87,8%) y MBPP+ (79,37%) para tareas de autocompletado y generacion de pruebas en CI/CD.
- Resolucion de problemas aritmeticos y de word problems: GSM8K al 96,21% permite usarlo como modulo de calculo verificable en pipelines de evaluacion o tutoria.
- Procesamiento de documentos extensos: la prueba de 16K tokens al 100% sugiere viabilidad en resumen o extraccion sobre entradas largas, siempre que el contexto real del modelo base lo permita.
- Evaluacion comparativa de tecnicas de cuantizacion: el par BF16 frente a NVFP4 de la model card sirve como caso de estudio para medir perdida de precision en despliegues de MoE.
- Inferencia con decodificacion especulativa: el drafter DFlash-2 permite experimentar con latencia reducida en servidores vLLM o llama.cpp que soporten speculative decoding.
- Investigacion sobre ajuste anclado por KL: la documentacion de Riemann-LoRA con valores de KL y CE constituye material reproducible para estudiar tecnicas de fine-tuning con regularizacion.

## Benchmarks y rendimiento

| Benchmark | BF16 fusionado (Complete) | NVFP4 |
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
| Macro de 10 benchmarks | 73,21% | 73,56% |

No hay datos comparativos frente a modelos externos en la informacion disponible. La model card cita un "Tier-1 canary macro" de 87,83% para SuperTern-v3.5, sin detallar la composicion de esa suite.

## Requisitos de hardware
- VRAM estimada para BF16: alrededor de 72 GB solo de pesos (35,95B parametros a 2 bytes), por lo que requiere al menos dos GPU de 80 GB (A100 o H100) o una configuración multi-GPU equivalente.
- VRAM estimada con NVFP4: 25,74 GB segun el autor, compatible con una RTX 4090 o A100 de 40 GB si se anade margen para KV cache.
- VRAM estimada con SuperTern-v3.5: 16,04 GB, lo que lo situa al nivel de una RTX 4090 de 24 GB con margen para contexto corto.
- Cabe en GPU consumer solo en las variantes cuantizadas (NVFP4 y SuperTern). En BF16 no cabe en tarjetas de 24 GB.
- Opciones de despliegue: no se detallan en la informacion disponible; al ser un modelo MoE con pesos safetensors, las vias habituales serian vLLM, SGLang o TGI para BF16/NVFP4, y llama.cpp/Ollama para variantes GGUF, aunque el autor no publica pesos GGUF.
- Latencia y throughput: no disponibles. El drafter DFlash-2 sugiere una orientacion a reducir latencia mediante decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Medium-Qwen36-35B-A3B-Complete | 35,95B | ~3B | no disponible (prueba interna 16K) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.6-35B-A3B (modelo base) | no disponible en la ficha | ~3B | no disponible | no disponible en la ficha | Hugging Face, modelo de referencia |
| Otras variantes cuantizadas del propio autor (NVFP4, SuperTern-v3.5) | 35,95B | ~3B | no disponible | Apache 2.0 | referenciadas en la model card |

No se dispone en la informacion proporcionada de datos de terceros con los que comparar rendimiento, contexto o parametros; la unica referencia es el modelo base Qwen/Qwen3.6-35B-A3B.

## Limitaciones y advertencias
- Rendimiento muy bajo en GPQA-Diamond (8,08% en BF16 y 11,62% en NVFP4), lo que limita su uso en tareas de conocimiento especializado tipo graduate-level.
- MATH-500 al 28,6% en BF16 indica debilidad en matematicas avanzadas, pese al buen resultado en GSM8K.
- Todos los benchmarks son internos y reportados por el propio autor; no existe verificacion independiente.
- El modelo tiene 0 descargas y 0 likes: no hay evidencia de uso real ni de mantenimiento.
- Los idiomas soportados no se declaran; se desconoce la cobertura multilingue mas alla de lo que herede del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.6-35B-A3B, que no figura en la informacion disponible.
- La model card emplea terminologia propia (Levers, Engram, WS-Loop, SuperTern) sin documentacion publica detallada, lo que dificulta reproducir el entrenamiento.
- El repositorio de 71.9 GB es pesado; las variantes cuantizadas (NVFP4 y SuperTern) aparecen descritas pero no se confirma que esten publicadas como ficheros independientes.
- Riesgo de alucinacion propio de un MoE de este tamano; no se reportan tasas de alucinacion en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-Qwen36-35B-A3B-Complete
- Modelo base: Qwen/Qwen3.6-35B-A3B (referenciado en los metadatos del Hub)
