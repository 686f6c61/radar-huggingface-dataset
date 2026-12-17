# hackhalogemmabio/bio-halo-gemma-4-26b-a4b

## Resumen

Bio-Halo 26B-A4B es un modelo afinado a partir de google/gemma-4-26B-A4B-it, un transformer de mezcla de expertos (MoE) con 26.000 millones de parametros totales y 4.000 millones activos. Lo desarrolla el equipo hackhalogemmabio (liderado por @codcordance) para la competicion White Circle Halo, en la pista ft-gemma, y su entrenamiento posterior se ha realizado con el framework Halo 1.3.0.

El modelo esta especializado en dominios cientificos: biologia, quimica, diseno de secuencias, retrosintesis y preguntas y respuestas cientificas. Se ha post-entrenado con ajuste supervisado de parametros completos en bf16 seguido de 150 pasos acumulados de GRPO online sobre entornos multi-turno, con soporte explicito de uso de herramientas (tool calling).

Su relevancia radica en que mejora de forma sustancial al modelo base en tareas de biologia computacional y quimica: en la suite combinada de 162 tareas pasa del 64,81% al 74,69%, y en RetroBench-150 sube del 10,67% al 30,00%, con un coste computacional moderado gracias a sus 4.000 millones de parametros activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), familia Gemma 4 |
| Parametros totales | 25.805.936.206 (~26B) |
| Parametros activos | ~4B |
| Longitud de contexto | 65.536 tokens (configurado en el ejemplo de vLLM) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (bf16, 12 shards) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer MoE con 26B de parametros totales y 4B activos por token. El post-entrenamiento se ha hecho en parametros completos en bf16 con el framework Halo 1.3.0 (variante hopper-1.3.0), distribuido con FSDP2 y paralelismo de expertos (EP) variable segun la fase.

El proceso consta de varias fases encadenadas: una fase 1 de SFT de parametros completos (EP=8, 2 epocas, con eval_acc del 93,62%), seguida de fases de GRPO online (fase 3 con EP=4 y 55 pasos, fase 6 con EP=4 y 40 pasos, y fase 7 con DP=5/FSDP2 y EP=1 y 55 pasos), sumando 150 pasos acumulados de RL online sobre entornos de biologia, diseno de secuencias, retrosintesis y QA cientifico. Existe ademas una ablacion separada de GRPO offline con LoRA (kl_beta=0,05) que no forma parte del linaje final. Los pesos publicados en la rama main corresponden al checkpoint stage7-step55.

## Capacidades

- Generacion de texto y razonamiento cientifico en dominios de biologia y quimica.
- Retrosintesis quimica: planificacion de rutas sinteticas inversas.
- Diseno de secuencias biologicas y tareas de biologia molecular.
- Preguntas y respuestas cientificas (evaluado en LAB-Bench).
- Soporte de tool calling / function calling (parser gemma4 en vLLM, con --enable-auto-tool-choice).
- Razonamiento multi-turno y multi-paso en entornos interactivos (hasta 20-30 turnos en las evaluaciones).
- Modo de razonamiento con niveles de esfuerzo (low effort en los benchmarks; chat template especifico gemma4-reasoning-effort.jinja).
- Capacidades multilingues: no disponible.

## Casos de uso

- Planificacion de rutas de retrosintesis: el modelo puede proponer y encadenar rutas sinteticas inversas para moleculas objetivo, aprovechando su entrenamiento en entornos RetroGen y RetroEnv y su capacidad de razonamiento multi-turno con tool calling para consultar herramientas quimicas.
- Diseno de secuencias biologicas: generacion y evaluacion de secuencias candidatas en tareas de biologia molecular (suite MolBio), integrable en pipelines de diseno computacional donde se requiera razonamiento sobre restricciones biologicas.
- Asistente de investigacion en laboratorio seco: respuesta a preguntas tecnicas de biologia y quimica (LAB-Bench) con modo de razonamiento configurable, adecuado para exploracion bibliografica y generacion de hipotesis.
- Agente cientifico multi-paso: al soportar tool calling y razonamiento multi-turno de hasta 20-30 pasos, puede orquestar llamadas a bases de datos quimicas, calculadoras o simuladores dentro de un bucle agentico.
- Evaluacion y benchmarking de modelos cientificos: sirve como referencia abierta (26B MoE, 4B activos) para comparar frente a modelos cerrados en tareas de biologia y quimica.
- Generacion asistida en pipelines de CI de quimica computacional: el modelo puede validar o proponer transformaciones sinteticas en flujos automatizados, con verificacion humana obligatoria antes de cualquier uso experimental.
- Fine-tuning posterior en nichos biologicos: al estar publicado en safetensors bf16 y con codigo de entrenamiento abierto (repositorio halo), puede reutilizarse como base para nuevos dominios cientificos.

## Benchmarks y rendimiento

Suites held-out (20 turnos, max_tokens=8192, 3 semillas, low effort):

| Modelo | Parametros (activos) | BioLab (54) | MolBio (54) | RetroGen (54) | Combinado (162) |
|---|---:|---:|---:|---:|---:|
| Bio-Halo 26B-A4B | 26B (4B) | 81,48% | 57,41% | 85,19% | 74,69% |
| Gemma-4-26B-A4B-it base | 26B (4B) | 74,07% | 51,85% | 68,52% | 64,81% |
| GPT-6-Luna | cerrado | 75,93% | 59,26% | 88,89% | 74,69% |
| DeepSeek-V4.1-Flash | 552B (16B) | 38,89% | 90,74% | 90,74% | 73,46% |
| GLM-5.3-Flash | 320B (18B) | 24,07% | 62,96% | 81,48% | 56,17% |
| Mistral Small 4 | 119B (6B) | 42,59% | 18,52% | 5,56% | 22,22% |
| Qwen4-35B-A3B | 35B (3B) | 70,37% | 85,19% | 96,30% | 83,95% |
| GPT-5.6-Terra | cerrado | 96,30% | 79,63% | 96,30% | 90,74% |
| GPT-6.1-Terra | cerrado | 79,63% | 94,44% | 100,00% | 91,36% |

Benchmarks externos:

| Modelo | Parametros (activos) | RetroBench-150 (25t, low) | RetroEnv-150 oficial (30t, low) | LAB-Bench 1.460 (no-CoT, global / macro) |
|---|---:|---:|---:|---:|
| Bio-Halo 26B-A4B | 26B (4B) | 30,00% | 10,00% (11,33% mediana) | 41,85% / 42,39% |
| Gemma-4-26B-A4B-it base | 26B (4B) | 10,67% | 0,67% | 37,95% / 36,11% |
| GPT-6-Luna | cerrado | 22,67% | 12,00% | 36,71% / 35,56% |
| DeepSeek-V4.1-Flash | 552B (16B) | 51,33% | 25,33% | 49,11% / 49,88% |
| GLM-5.3-Flash | 320B (18B) | 28,67% | 0,67% | 47,12% / 44,24% |
| Mistral Small 4 | 119B (6B) | — | — | 41,85% / 39,44% |
| Qwen4-35B-A3B | 35B (3B) | 42,67% | 32,00% (40/125) | 44,04% / 42,93% |
| GPT-5.6-Terra | cerrado | 39,33% | 36,67% | 52,88% / 53,33% |
| GPT-6.1-Terra | cerrado | 54,00% | 62,00% | 54,86% / 59,26% |

Notas de la model card: Mistral Small 4 se evaluo con razonamiento desactivado; DeepSeek-V4.1-Flash y GLM-5.3-Flash usaron 16 turnos en RetroEnv; GLM-5.3-Flash uso low effort en LAB-Bench; Qwen4-35B-A3B completo 40/125 objetivos antes del limite de 45 minutos.

## Requisitos de hardware

- VRAM para inferencia en bf16: el checkpoint main ocupa 51,64 GB en 12 shards; se necesita aproximadamente esa cifra mas overhead de KV cache, por lo que no cabe en una GPU consumer de 24 GB en bf16.
- GPU recomendadas: el ejemplo oficial usa tensor-parallel-size 2 con vLLM, lo que sugiere 2 GPU de 40-80 GB (A100 80GB, H100 80GB o similares).
- GPU consumer: no cabe en RTX 4090 (24 GB) en bf16; requeriria cuantizacion a 4 bits o inferior (no se publican pesos cuantizados oficiales).
- Opciones de despliegue: vLLM, con soporte de tool calling (--enable-auto-tool-choice, --tool-call-parser gemma4) y parser de razonamiento (--reasoning-parser gemma4), max-model-len 65.536 y chat template jinja-templates/gemma4/gemma4-reasoning-effort.jinja.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros (activos) | Contexto | Combinado (162) | RetroBench-150 | LAB-Bench (global) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| Bio-Halo 26B-A4B | 26B (4B) | 65.536 | 74,69% | 30,00% | 41,85% | Gemma | Pesos abiertos en HF |
| Gemma-4-26B-A4B-it | 26B (4B) | no disponible | 64,81% | 10,67% | 37,95% | Gemma | Pesos abiertos |
| Qwen4-35B-A3B | 35B (3B) | no disponible | 83,95% | 42,67% | 44,04% | no disponible | no disponible |
| DeepSeek-V4.1-Flash | 552B (16B) | no disponible | 73,46% | 51,33% | 49,11% | cerrado | API |
| GPT-6.1-Terra | cerrado | no disponible | 91,36% | 54,00% | 54,86% | cerrado | API |

## Limitaciones y advertencias

- Construido para investigacion computacional y evaluacion; las salidas deben verificarse antes de cualquier uso en laboratorio humedo.
- Riesgo de alucinacion en rutas de sintesis, secuencias o datos quimicos sin validacion experimental.
- Sujeto a los Gemma Terms of Use, con las restricciones de uso comercial que estos imponen.
- El checkpoint publicado en la rama main es stage7-step55; las ramas intermedias y la ablacion offline de GRPO no forman parte del linaje final.
- No se declaran idiomas soportados ni tipos de cuantizacion en la informacion disponible.
- El rendimiento en RetroEnv oficial es bajo en terminos absolutos (10,00%), muy por debajo de modelos cerrados como GPT-6.1-Terra (62,00%).
- El tamano del repositorio (546,7 GB) incluye todas las ramas y checkpoints intermedios, lo que complica su descarga y almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hackhalogemmabio/bio-halo-gemma-4-26b-a4b
- Writeup y metricas: https://huggingface.co/spaces/hackhalogemmabio/bio-halo
- Codigo de entrenamiento y entornos: https://github.com/codcordance/halo
- Datasets y curricula de RL: https://huggingface.co/datasets/hackhalogemmabio/halo-ft-gemma-bio-datasets
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
