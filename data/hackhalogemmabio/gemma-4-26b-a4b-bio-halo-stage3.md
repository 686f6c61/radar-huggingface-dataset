# hackhalogemmabio/gemma-4-26b-a4b-bio-halo-stage3

## Resumen

Bio-Halo 26B-A4B es un ajuste fino de `google/gemma-4-26B-A4B-it` desarrollado por el equipo hackhalogemmabio para la competicion White Circle Halo (pista `ft-gemma`). Se trata de un modelo Mixture-of-Experts (MoE) de 26.000 millones de parametros totales con aproximadamente 4.000 millones activos por token, post-entrenado a parametros completos en `bf16` sobre entornos de biologia computacional, diseno de secuencias, retrosintesis y QA cientifico.

El modelo parte del Gemma 4 26B-A4B instruct y aplica un pipeline de SFT a parametros completos seguido de 150 pasos acumulados de GRPO online sobre entornos multi-turno con uso de herramientas (tool use). Su relevancia radica en que mejora de forma sustancial al modelo base en tareas cientificas especializadas: en el conjunto combinado de evaluacion held-out (162 tareas) pasa del 64,81% del base al 74,69%, y en RetroBench-150 casi triplica el resultado del base (30,00% frente a 10,67%).

La ficha se centra en un checkpoint concreto (`stage7-step55`, rama `main`), con pesos en `bf16` repartidos en 12 shards de safetensors. El repositorio incluye ademas ramas con checkpoints intermedios y una ablacion separada de GRPO offline con LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer, heredada de `google/gemma-4-26B-A4B-it` |
| Parametros totales | 25.805.936.206 (~25,8B) |
| Parametros activos | ~4B (segun nomenclatura A4B y metadatos del modelo base) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue con vLLM usa `--max-model-len 65536` |
| Tipos de cuantizacion | No disponible (el checkpoint publicado esta en `bf16`; no se documentan versiones cuantizadas) |
| Idiomas soportados | No disponibles (heredados del modelo base Gemma 4, no documentados en la ficha) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (12 shards, ~51,64 GB en `bf16` para la rama `main`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `google/gemma-4-26B-A4B-it`: un modelo MoE de 26B parametros totales con ~4B activos por token. Sobre esa base, el equipo realizo un post-entrenamiento a parametros completos en `bf16` con el framework Halo 1.3.0 (`hopper-1.3.0`), organizado en fases secuenciales documentadas en ramas del repositorio:

- Fase 1 (`stage1-sft`): SFT a parametros completos con `EP=8` durante 2 epocas, con `eval_acc` del 93,62%. Es el padre de la fase 3.
- Fase 3 (`stage3-step55`, tag `step-55`): GRPO online con `EP=4` durante 55 pasos.
- Fase 6 (`stage6-step40`): GRPO online con `EP=4` durante 40 pasos adicionales (95 acumulados).
- Fase 7 (`stage7-step55`, rama `main`): GRPO online multi-effort con `DP=5 FSDP2, EP=1` durante 55 pasos, hasta alcanzar 150 pasos acumulados de RL online. Es el checkpoint final publicado.
- Existe ademas una rama separada `stage2b-offline-grpo-kl-lora` con una ablacion de GRPO offline con LoRA (`kl_beta=0.05`) que no forma parte del linaje final.

El entrenamiento se realizo sobre entornos multi-turno de biologia, diseno de secuencias, retrosintesis y QA cientifico, con recompensas de entorno y uso de herramientas. El pipeline incluye decodificacion con parser de razonamiento y de llamadas a herramientas especifico de Gemma 4 (`gemma4`), segun la configuracion de vLLM documentada.

## Capacidades

- Generacion de texto y razonamiento cientifico en dominios de biologia, quimica y retrosintesis.
- Soporte de tool calling y function calling (el ejemplo de despliegue activa `--enable-auto-tool-choice` con `--tool-call-parser gemma4`).
- Razonamiento multi-paso en entornos interactivos multi-turno (hasta 20-30 turnos en las evaluaciones documentadas).
- Modo de razonamiento configurable por esfuerzo (`low` effort en los benchmarks; plantilla `gemma4-reasoning-effort.jinja`).
- Capacidades multilingues heredadas del modelo base Gemma 4 (no documentadas de forma especifica en la ficha).
- Capacidades de agente en entornos de laboratorio simulado (BioLab, MolBio, RetroGen, RetroEnv, LAB-Bench).

## Casos de uso

- Planificacion de rutas de retrosintesis: el modelo puede generar y validar rutas sinteticas multi-paso en entornos tipo RetroEnv, donde obtiene un 10,00% oficial frente al 0,67% del base y un 30,00% en RetroBench-150 frente al 10,67% del base.
- Diseno y evaluacion de secuencias biologicas: en MolBio alcanza el 57,41% frente al 51,85% del base, lo que lo hace util para tareas de diseno de secuencias asistidas por herramientas.
- QA cientifico de laboratorio: en LAB-Bench 1.460 (sin CoT) obtiene 41,85% overall y 42,39% macro, frente a 37,95% y 36,11% del base, adecuado para responder preguntas tecnicas de biologia y quimica.
- Agentes de laboratorio simulado: en BioLab logra 81,48% frente al 74,07% del base, lo que permite usarlo como controlador de agentes que ejecutan acciones en entornos de laboratorio.
- Asistente de investigacion con tool use: al soportar function calling y razonamiento multi-turno, puede integrarse en pipelines que consultan bases de datos quimicas o biologicas y encadenan llamadas a herramientas.
- Evaluacion comparativa de modelos cientificos: al estar disenado para la competicion White Circle Halo, sirve como referencia reproducible para medir mejoras de post-entrenamiento con GRPO en dominios cientificos.
- Prototipado de flujos de razonamiento con esfuerzo variable: la plantilla de reasoning effort permite ajustar el coste computacional entre modos `low` y superiores segun la tarea.

## Benchmarks y rendimiento

### Suites held-out (20 turnos, `max_tokens=8192`, 3 semillas, `low` effort)

| Modelo | Parametros (activos) | BioLab (54) | MolBio (54) | RetroGen (54) | Combined (162) |
|---|---:|---:|---:|---:|---:|
| Bio-Halo 26B-A4B | 26B (4B) | 81,48% | 57,41% | 85,19% | 74,69% |
| Base Gemma-4-26B-A4B-it | 26B (4B) | 74,07% | 51,85% | 68,52% | 64,81% |
| GPT-6-Luna | Cerrado | 75,93% | 59,26% | 88,89% | 74,69% |
| DeepSeek-V4.1-Flash | 552B (16B) | 38,89% | 90,74% | 90,74% | 73,46% |
| GLM-5.3-Flash | 320B (18B) | 24,07% | 62,96% | 81,48% | 56,17% |
| Mistral Small 4 | 119B (6B) | 42,59% | 18,52% | 5,56% | 22,22% |
| Qwen4-35B-A3B | 35B (3B) | 70,37% | 85,19% | 96,30% | 83,95% |
| GPT-5.6-Terra | Cerrado | 96,30% | 79,63% | 96,30% | 90,74% |
| GPT-6.1-Terra | Cerrado | 79,63% | 94,44% | 100,00% | 91,36% |

### Benchmarks externos

| Modelo | Parametros (activos) | RetroBench-150 (25t, low) | RetroEnv-150 oficial (30t, low) | LAB-Bench 1.460 (no-CoT, overall / macro) |
|---|---:|---:|---:|---:|
| Bio-Halo 26B-A4B | 26B (4B) | 30,00% | 10,00% (11,33% med) | 41,85% / 42,39% |
| Base Gemma-4-26B-A4B-it | 26B (4B) | 10,67% | 0,67% | 37,95% / 36,11% |
| GPT-6-Luna | Cerrado | 22,67% | 12,00% | 36,71% / 35,56% |
| DeepSeek-V4.1-Flash | 552B (16B) | 51,33% | 25,33% | 49,11% / 49,88% |
| GLM-5.3-Flash | 320B (18B) | 28,67% | 0,67% | 47,12% / 44,24% |
| Mistral Small 4 | 119B (6B) | No disponible | No disponible | 41,85% / 39,44% |
| Qwen4-35B-A3B | 35B (3B) | 42,67% | 32,00% (40/125) | 44,04% / 42,93% |
| GPT-5.6-Terra | Cerrado | 39,33% | 36,67% | 52,88% / 53,33% |
| GPT-6.1-Terra | Cerrado | 54,00% | 62,00% | 54,86% / 59,26% |

Notas de la model card: Mistral Small 4 se evaluo con razonamiento desactivado; DeepSeek-V4.1-Flash y GLM-5.3-Flash usaron 16 turnos en RetroEnv; GLM-5.3-Flash uso `low` effort en LAB-Bench; Qwen4-35B-A3B completo 40/125 objetivos antes del limite de 45 minutos.

## Requisitos de hardware

- VRAM estimada para inferencia en `bf16`: los pesos ocupan ~51,64 GB, por lo que se necesitan al menos 2 GPU de 40 GB o 1 GPU de 80 GB para cargar el modelo completo con margen para KV cache.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para una sola tarjeta; el ejemplo oficial de vLLM usa `--tensor-parallel-size 2`, lo que apunta a configuraciones con 2 GPU de 40-80 GB.
- Cabe en GPU consumer: no de forma directa en `bf16`; se requeriria cuantizacion (no publicada en el repositorio) y aun asi un modelo MoE de 26B totales excede 24 GB en la mayoria de cuantizaciones razonables.
- Opciones de despliegue: vLLM segun la configuracion documentada (`--dtype bfloat16 --tensor-parallel-size 2 --max-model-len 65536 --enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4`). No se documentan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros (activos) | Contexto | Combined (162) | RetroBench-150 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Bio-Halo 26B-A4B | 26B (4B) | No documentado (hasta 65.536 en vLLM) | 74,69% | 30,00% | Gemma Terms of Use | Pesos abiertos en HF |
| Base Gemma-4-26B-A4B-it | 26B (4B) | No documentado | 64,81% | 10,67% | Gemma Terms of Use | Pesos abiertos en HF |
| Qwen4-35B-A3B | 35B (3B) | No disponible | 83,95% | 42,67% | No disponible | Pesos abiertos |
| DeepSeek-V4.1-Flash | 552B (16B) | No disponible | 73,46% | 51,33% | No disponible | Pesos abiertos |

Frente al modelo base, Bio-Halo mejora +9,88 puntos en el conjunto combinado y +19,33 puntos en RetroBench-150. Frente a alternativas mas grandes como Qwen4-35B-A3B o DeepSeek-V4.1-Flash, Bio-Halo es competitivo en BioLab (81,48% frente a 70,37% y 38,89%) pero queda por detras en MolBio, RetroGen y RetroBench-150.

## Limitaciones y advertencias

- Modelo orientado a investigacion computacional y evaluacion; los resultados deben verificarse antes de cualquier uso en laboratorio humedo.
- Sujeto a los Gemma Terms of Use; es necesario revisar las restricciones de uso comercial de dicha licencia.
- El checkpoint publicado esta en `bf16` (~51,64 GB), lo que limita su despliegue a hardware de gama alta; no se publican versiones cuantizadas.
- Los benchmarks se han medido en configuracion `low` effort y con plantillas especificas; el rendimiento puede variar fuera de esos entornos.
- Riesgo de alucinacion inherente a modelos de lenguaje, especialmente en dominios cientificos donde las respuestas pueden parecer plausibles sin ser correctas.
- No se documentan sesgos conocidos ni cobertura linguistica especifica en la model card.
- El modelo esta especializado en biologia, quimica y retrosintesis; su rendimiento en tareas generales fuera de ese dominio no esta documentado y podria degradarse respecto al base.
- El repositorio incluye multiples ramas y checkpoints intermedios; es importante usar la rama `main` (`stage7-step55`) para reproducir los resultados publicados.

## Enlaces

- Hugging Face: https://huggingface.co/hackhalogemmabio/gemma-4-26b-a4b-bio-halo-stage3
- Writeup (Space): https://huggingface.co/spaces/hackhalogemmabio/bio-halo
- Codigo de entrenamiento y evaluacion: https://github.com/codcordance/halo
- Datasets y curricula de RL: https://huggingface.co/datasets/hackhalogemmabio/halo-ft-gemma-bio-datasets
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
