# momokokong/Qwen4-35B-A3B-Dflash2-TC-v1

## Resumen

Qwen4-35B-A3B-Dflash2-TC-v1 es un modelo borrador (draft model) de decodificacion especulativa del tipo DFlash2, publicado por el usuario momokokong. No es un modelo generativo autonomo: se acopla a un modelo objetivo Qwen4-35B-A3B para acelerar la inferencia mediante verificacion sin perdida, de modo que la calidad de salida la determina siempre el modelo objetivo y el borrador solo aporta velocidad. Su proposito concreto es mejorar la tasa de aceptacion en conversacion en chino tradicional (Taiwan), en llamadas a herramientas estructuradas y en flujos de agentes personales, manteniendo intacto el rendimiento original en ingles y generacion de codigo.

El modelo parte de RadixArk/Qwen4-35B-A3B-Dflash2 (395M en BF16) como warm-start y se afina con SpecForge mediante aprendizaje on-policy sobre una unica NVIDIA DGX Spark (GB10, sm_121). La arquitectura es un DFlash2DraftModel de 5 capas causales con GQA y convolucion grouped_causal, con 395.158.784 parametros en 81 tensores BF16 (754 MiB). El repositorio solo contiene los pesos del borrador y su config.json; el despliegue real exige el modelo objetivo para embeddings, LM head, tokenizer y chat template.

Su relevancia actual radica en que el autor reporta mejoras medibles frente al borrador original en tres motores de inferencia (SGLang, vLLM y Basalt), con hasta 104,48 tok/s en decodificacion de una sola via en Basalt sin vision y 131-132 tok/s en tool calling en chino tradicional, manteniendo paridad greedy 50/50 en Basalt. La licencia es Apache 2.0 y los idiomas declarados son chino y ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel: 5 capas causales GQA + convolucion grouped_causal (kernel_size=2, group_size=16) |
| Parametros totales | 395.158.784 (81 tensores BF16, 754 MiB / 790.326.352 bytes) |
| Parametros activos | no disponible (no es un modelo MoE; es un borrador de decodificacion especulativa) |
| Longitud de contexto | ventana deslizante de 2048 en el borrador; contexto de despliegue 262144 en las pruebas con el objetivo |
| Tipos de cuantizacion | pesos publicados en BF16; el autor cita despliegue con FP8 KV en SGLang y Marlin en vLLM; no se listan GGUF ni otras cuantizaciones del borrador |
| Idiomas soportados | zh (chino, con enfasis en chino tradicional de Taiwan), en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors) + config.json |

## Arquitectura y entrenamiento

El borrador emplea una arquitectura DFlash2DraftModel de 5 capas con atencion causal de tipo GQA (16 cabezas de query, 2 de KV, head_dim=128), hidden_size=2048 e intermediate_size=6144, complementada con una convolucion grouped_causal de kernel_size=2 y group_size=16. La ventana deslizante es de 2048. La configuracion de decodificacion especulativa incluye block_size=8 como anchura validada en entrenamiento (compatible con block_size=4 y con k=3 en vLLM), mask token ID 248077, capas ocultas auxiliares del objetivo [19, 23, 27, 31, 35] y un candidate selector con rank=256 y top_k=16. El borrador no incluye embed_tokens ni lm_head (has_embed_tokens: false): ambos se comparten con el modelo objetivo en inferencia.

El entrenamiento parte de RadixArk/Qwen4-35B-A3B-Dflash2 como warm-start y aplica un ajuste on-policy con SpecForge sobre una unica DGX Spark GB10 (sm_121). La curva de validacion sobre 400 muestras converge hasta el paso 900 (pesos publicados), con eval/avg_loss de 3,2842, eval/avg_acc de 0,4771 y eval/simulated_acc_len de 2,7832. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Aceleracion de decodificacion especulativa sin perdida sobre Qwen4-35B-A3B: la verificacion del objetivo garantiza que la salida sea identica a la del modelo objetivo.
- Mejora de la tasa de aceptacion en conversacion en chino tradicional, con paridad greedy 50/50 reportada en Basalt.
- Soporte de tool calling estructurado, con incrementos de throughput de hasta el 39,5 % en la categoria tc_tool frente al borrador original.
- Flujos de agentes y razonamiento multi-paso, medidos en la categoria agent del conjunto de evaluacion.
- Conservacion del rendimiento en ingles y generacion de codigo (categorias en_chat_tool y code del benchmark).
- Compatibilidad con decodificacion multimodales a traves de Basalt v0.7.1 con --vision dynamic, con mejora del 17,2 % en descripcion de imagenes en chino tradicional.
- Compatibilidad con block_size=8 (SGLang, Basalt) y k=3 (vLLM).
- No es un modelo de chat autonomo: no genera texto por si mismo sin el modelo objetivo.

## Casos de uso

- Servicio de chat en chino tradicional de baja latencia: acoplado a Qwen4-35B-A3B en Basalt, el borrador eleva la decodificacion de una via a 104,48 tok/s (sin vision) y reduce el TPOT mediano a 8,36 ms, adecuado para atencion al cliente en Taiwan con conversaciones multi-turno.
- Asistentes con tool calling en produccion: en la categoria tc_tool el modelo alcanza 131,33-132,62 tok/s, un 17,8-19,0 % mas que el borrador original, lo que resulta util para agentes que encadenan llamadas a APIs con validacion estructurada.
- Despliegue en hardware de borde o un solo nodo: el borrador ocupa 754 MiB y cabe junto al objetivo en los 128 GB de memoria unificada de una DGX Spark GB10, permitiendo servir el conjunto en una unica maquina.
- Pipelines de agentes personales multi-paso: la mejora en la categoria agent y la paridad greedy en Basalt permiten ejecutar bucles de razonamiento y accion sin alterar las respuestas del objetivo.
- Generacion de codigo asistida: el modelo conserva la tasa de aceptacion original en la categoria code, por lo que puede integrarse en entornos de autocompletado o CI/CD donde ya se use Qwen4-35B-A3B.
- Descripcion de imagenes en chino tradicional: con Basalt --vision dynamic el borrador logra 76,89 tok/s en descripcion de imagenes naturales (frente a 65,59 del original), util para catalogacion o accesibilidad.
- Servicio OpenAI-compatible con vLLM arm64-cu132: el autor reporta 147,72 tok/s agregados en concurrencia 4 con Marlin, adecuado para despliegues en ARM64 con GPU.

## Benchmarks y rendimiento

Resultados de la comparativa A/B del autor frente al borrador original RadixArk/Qwen4-35B-A3B-Dflash2, con objetivo dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4, contexto 262144, temperature 0,0, max_tokens 384 y 50 preguntas estratificadas:

| Motor / configuracion | Borrador | BS / K | Decode 1 via (tok/s) | E2E 1 via (tok/s) | Accept Len | TTFT mediano | TPOT mediano | Conc-4 (tok/s) | tc_tool (tok/s) | Paridad greedy |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Basalt v0.7.1 (--no-vision) | original | 8 | 98,08 | 89,81 | 67,3 % | 248,2 ms | 10,18 ms | 115,25 | 111,44 | baseline |
| Basalt v0.7.1 (--no-vision) | dflash2-tc-v1 | 8 | 104,48 (+6,53 %) | 95,12 | 71,4 % | 248,3 ms | 8,36 ms | 122,40 (+6,21 %) | 132,62 (+19,0 %) | 50/50 |
| Basalt v0.7.1 (--vision dynamic) | original | 8 | 98,05 | 89,79 | 2,989 | 246,9 ms | 10,20 ms | 115,60 | 111,52 | baseline |
| Basalt v0.7.1 (--vision dynamic) | dflash2-tc-v1 | 8 | 103,36 (+5,42 %) | 94,24 | 3,085 | 246,5 ms | 8,45 ms | 119,68 (+3,53 %) | 131,33 (+17,8 %) | 50/50 |
| vLLM arm64-cu132 (Marlin) | original | 4 (k=3) | 94,14 | 90,16 | 2,208 | 109,9 ms | 10,46 ms | 144,54 | 97,67 | baseline |
| vLLM arm64-cu132 (Marlin) | dflash2-tc-v1 | 4 (k=3) | 97,71 (+3,79 %) | 93,42 | 2,293 | 113,8 ms | 10,00 ms | 147,72 (+2,19 %) | 117,82 (+20,6 %) | 3/50 |
| SGLang Tier-1 (FP8 KV+Draft) | original | 8 | 65,23 | 62,34 | 2,784 | 172,2 ms | 15,31 ms | 93,39 | 78,95 | baseline |
| SGLang Tier-1 (FP8 KV+Draft) | dflash2-tc-v1 | 8 | 71,50 (+9,61 %) | 68,51 | 3,041 | 152,8 ms | 10,86 ms | 104,25 (+11,63 %) | 106,77 (+35,2 %) | 2/50 |
| SGLang Phase 5 Ref (BS=4) | original | 4 | 63,95 | 61,26 | 2,452 | 166,2 ms | 15,70 ms | 110,49 | 73,07 | baseline |
| SGLang Phase 5 Ref (BS=8) | dflash2-tc-v1 | 8 | 71,42 (+8,94 % vs BS8) | 68,49 | 3,059 | 153,5 ms | 10,35 ms | 106,74 (+12,93 %) | 103,24 (+39,5 %) | 3/50 |

Resultados multimodales con Basalt --vision dynamic: 76,89 tok/s en descripcion de imagenes en chino tradicional (original 65,59, +17,2 %) y 96,17 tok/s en imagenes sinteticas RGB/texto (original 91,73). La activacion de vision reduce el throughput de texto puro un 1,07 % (104,48 a 103,36 tok/s).

## Requisitos de hardware

- VRAM del borrador: 754 MiB en BF16; se suma a la memoria del modelo objetivo Qwen4-35B-A3B.
- Entorno validado: una unica NVIDIA DGX Spark GB10 (sm_121, 128 GB de memoria unificada), suficiente para alojar objetivo y borrador.
- GPU de datacenter: no se han publicado pruebas especificas en A100, H100 u otras; los datos disponibles son de GB10.
- GPU de consumo: no se han publicado pruebas en RTX 4090 u otras consumer; el borrador es pequeno, pero el requisito real lo marca el modelo objetivo.
- Motores de despliegue: SGLang (Tier-1 con FP8 KV+Draft), vLLM arm64-cu132 con Marlin, y Basalt v0.7.1 con o sin --vision dynamic. El autor tambien cita el flujo de conversion con tools/convert/convert.py de Basalt.
- Throughput de referencia: 104,48 tok/s (Basalt sin vision), 103,36 tok/s (Basalt con vision), 97,71 tok/s (vLLM), 71,50 tok/s (SGLang Tier-1) en decodificacion de una via.
- Latencia de referencia: TTFT mediano de 246,5-248,3 ms en Basalt, 113,8 ms en vLLM y 152,8 ms en SGLang; TPOT mediano de 8,36-8,45 ms en Basalt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Throughput 1 via | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Dflash2-TC-v1 | 395.158.784 (borrador) | ventana 2048 en borrador | 104,48 tok/s (Basalt) | apache-2.0 | Hugging Face, 102 descargas |
| RadixArk/Qwen4-35B-A3B-Dflash2 (original) | 395M BF16 | ventana 2048 en borrador | 98,08 tok/s (Basalt) | no disponible en la informacion | Hugging Face |
| Qwen/Qwen4-35B-A3B (objetivo) | no disponible | 262144 en pruebas | no disponible | no disponible en la informacion | Hugging Face |

La comparativa se limita al borrador original del que parte y al modelo objetivo; no se dispone de datos de otros borradores de decodificacion especulativa comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Qwen4-35B-A3B (o un objetivo compatible) para embeddings, LM head, tokenizer y chat template; sin el no produce salida.
- La paridad greedy solo se alcanza en Basalt (50/50); en vLLM es de 3/50 y en SGLang de 2-3/50, por lo que la salida puede diferir del objetivo en esos motores.
- El enfasis esta en chino tradicional de Taiwan; el rendimiento en otras variantes de chino o en idiomas no declarados no esta documentado.
- Los benchmarks proceden del propio autor, con un unico hardware (DGX Spark GB10) y un objetivo no oficial (version UNCENSORED NVFP4); no hay validacion independiente.
- El modelo objetivo usado en las pruebas es una variante sin censura, lo que puede influir en el comportamiento observado y no representa el uso con el Qwen4-35B-A3B oficial.
- Riesgo de alucinacion: no aplica al borrador en si (la verificacion es sin perdida), pero la salida hereda los sesgos y alucinaciones del modelo objetivo.
- La licencia Apache 2.0 cubre los pesos del borrador; el uso comercial del conjunto depende tambien de la licencia del modelo objetivo.
- El repositorio solo contiene pesos BF16 y config.json; no se ofrecen GGUF ni cuantizaciones alternativas del borrador.
- El numero de descargas (102) y de likes (0) indica una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/momokokong/Qwen4-35B-A3B-Dflash2-TC-v1
- Repositorio GitHub con receta de entrenamiento: https://github.com/momokokong/Qwen4-35B-A3B-Dflash2-TC-v1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador de partida: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- SpecForge (entrenamiento): https://github.com/sgl-project/SpecForge
