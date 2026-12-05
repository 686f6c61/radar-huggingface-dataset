# arvedo/Hy-Memory-30B-A3B-LibreChat-GGUF

## Resumen

Hy-Memory-30B-A3B-LibreChat es un ajuste fino (fine-tune) no oficial del modelo base `tencent/Hy-Memory-30B-A3B`, publicado por el usuario arvedo bajo licencia Apache-2.0. Se trata de un modelo de arquitectura MoE (mixture of experts) con 30.064 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, distribuidos en 48 capas con 128 expertos y enrutamiento top-8. Su contexto nativo es de 262.144 tokens.

El modelo esta especializado en tres tareas concretas: operaciones de memoria para LibreChat (las llamadas `set_memory` y `delete_memory`, con disciplina estricta de operacion cero), generacion de titulos de conversacion en 28 idiomas respetando el alfabeto nativo, y control del esfuerzo de razonamiento mediante niveles (`xlow`, `low`, `medium`, `high`, `xhigh` y `no_think`) usando etiquetas think. No es un modelo de proposito general: es un especialista de tareas auxiliares dentro de un stack de chat.

La ficha corresponde a la version cuantizada en GGUF del fine-tune (`v2-clean-b2`), calibrada con imatrix sobre 240 muestras de validacion no vistas. El repositorio ocupa 18,2 GB e incluye tres cuantizaciones: Q4_K_M, IQ4_XS y Q6_K. El autor declara explicitamente que se trata de un lanzamiento comunitario independiente, sin afiliacion con Tencent, Alibaba ni el equipo Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas, 128 expertos, top-8), soporte nativo `hy_v3` en llama.cpp |
| Parametros totales | 30.064.725.888 (30B) |
| Parametros activos | Aproximadamente 3B por token (denominacion A3B) |
| Longitud de contexto | 262.144 tokens nativos; despliegue recomendado a 131.072 o 32.768 segun hardware |
| Tipos de cuantizacion | Q4_K_M (4,85 BPW), IQ4_XS (4,29 BPW), Q6_K (6,57 BPW); existen tambien NVFP4, MLX-4bit y W4A16-Marlin en repos hermanos |
| Idiomas soportados | 28 idiomas (generacion de titulos en alfabeto nativo); lista completa no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (calibrado con imatrix) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo MoE con 48 capas, 128 expertos y activacion top-8, lo que da 30B parametros totales con unos 3B activos por token. Esta configuracion permite throughput cercano al de un modelo de 3B en inferencia, manteniendo la capacidad representacional de un 30B. El contexto nativo alcanza los 262.144 tokens, aunque el autor recomienda desplegar a 131.072 o 32.768 tokens segun la VRAM disponible.

El fine-tune se ha orientado a tres tareas de sistema: operaciones de memoria de LibreChat, titulacion multilingue de conversaciones y control explicito del esfuerzo de razonamiento. El autor no detalla en la model card el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible. La cuantizacion se ha calibrado con imatrix sobre 240 muestras de validacion no vistas (LibreMemo), y el autor reporta que Q4_K_M y Q6_K superan los seis gates de equivalencia definidos frente a la linea base NVFP4 ejecutada en vLLM.

## Capacidades

- Generacion de texto conversacional y razonamiento con niveles de esfuerzo controlables (`xlow`, `low`, `medium`, `high`, `xhigh`, `no_think`).
- Operaciones de memoria para LibreChat: `set_memory` y `delete_memory` con disciplina estricta de operacion cero (no invocar herramientas cuando no procede).
- Tool calling y function calling nativo mediante etiquetas `<tool_calls>` parseadas por llama.cpp con `--jinja`.
- Generacion de titulos de conversacion en 28 idiomas, respetando el alfabeto nativo y sin preambulos conversacionales.
- Capacidades multilingues: el benchmark interno reporta un 84,73% de acierto en muestras no inglesas con Q4_K_M.
- Soporte de contexto largo: hasta 262.144 tokens nativos, con pruebas de prompt largo a 131k.
- Razonamiento multi-paso dentro de la ventana de contexto, adecuado para agentes con memoria persistente.

## Casos de uso

- Gestion de memoria en asistentes LibreChat: el modelo decide cuando invocar `set_memory` o `delete_memory` y cuando no hacer nada, con una tasa de disciplina de operacion cero del 94,44% en Q4_K_M. Es su proposito principal y evita contaminar la memoria del usuario con entradas espurias.
- Titulacion automatica de conversaciones en productos multilingues: genera titulos en el alfabeto nativo del usuario (28 idiomas) sin preambulos, lo que simplifica la integracion en interfaces de chat sin postprocesado.
- Enrutamiento de esfuerzo de razonamiento en pipelines de agentes: el orquestador puede solicitar `no_think` para respuestas triviales y `high` o `xhigh` para tareas complejas, reduciendo coste y latencia en produccion.
- Backend de chat para despliegues en hardware de consumo: con Q4_K_M (18,24 GB) cabe en una RTX 4090 de 24 GB a 32k de contexto, o en una Jetson Orin de 64 GB a 131k, lo que permite servir un MoE de 30B en estaciones de trabajo.
- Servicio de resumen y memoria de sesion en aplicaciones con contexto largo: los 131k tokens utiles permiten mantener historicos extensos sin truncar, utiles en asistentes de soporte tecnico o documentacion.
- Evaluacion de modelos especializados en tareas de sistema: el conjunto de gates (zero-op, tool calls, effort, titulos, prompt largo, multilingue) sirve como banco de pruebas reproducible para comparar cuantizaciones.
- Prototipado en Colab gratuito (T4, 15 GB): con offload de expertos MoE a CPU (`-ngl 99 -ot "\.ffn_.*_exps\.=CPU"`) y contexto de 16k, permite experimentar con el modelo sin GPU dedicada.

## Benchmarks y rendimiento

Resultados del autor sobre 500 muestras estratificadas (`val_hy_v3_v2_clean.jsonl`), comparando la linea base NVFP4 en vLLM con las cuantizaciones GGUF:

| Gate | NVFP4 (vLLM) | GGUF Q4_K_M | GGUF Q6_K | GGUF IQ4_XS |
|---|---|---|---|---|
| 6a Disciplina operacion cero | 93,06% (134/144) | 94,44% (136/144) | 93,06% (134/144) | 94,44% (136/144) |
| 6b Tool calls | 63,12% (101/160) | 60,62% (97/160) | 60,62% (97/160) | 58,75% (94/160) |
| 6c Esfuerzo de razonamiento | 99,40% (497/500) | 100,00% (500/500) | 100,00% (500/500) | 100,00% (500/500) |
| 6d Titulos en 28 idiomas | 93,88% (184/196) | 97,96% (192/196) | 97,96% (192/196) | 97,96% (192/196) |
| 6e Prompt largo (Q4) | 69,05% (87/126) | 73,02% (92/126) | 66,67% (84/126) | 68,25% (86/126) |
| 6f Multilingue no ingles | 83,66% (389/465) | 84,73% (394/465) | 84,30% (392/465) | 84,30% (392/465) |

Q4_K_M y Q6_K superan los seis gates con un delta maximo del 2,5% en el gate 6b. IQ4_XS queda retenido por una caida del 4,37% en tool calls. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 18,24 GB, IQ4_XS 16,10 GB y Q6_K 24,71 GB en disco; la VRAM necesaria es similar mas el espacio para KV cache.
- GPU recomendadas segun el autor: RTX 5090, DGX Spark GB10 y B200 para la variante NVFP4; RTX 4090 (24 GB) y Colab L4 (22,5 GB) para Q4_K_M o IQ4_XS a 32k de contexto; Jetson Orin 64 GB y Mac Mini M4 256 GB para Q6_K o Q4_K_M a 131k.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M a 32k, y en Colab T4 (15 GB) con offload de expertos MoE a CPU y contexto de 16k.
- Opciones de despliegue: llama.cpp (`llama-server`) con `--jinja -fa on`; vLLM para la variante NVFP4; MLX para Mac; W4A16-Marlin como alternativa en repos hermanos.
- Parametros de inferencia recomendados: `-ngl 99`, `-ctk q8_0 -ctv q8_0`, `--kv-unified`; no fijar `max_tokens`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Hy-Memory-30B-A3B-LibreChat (este) | 30B | ~3B | 262.144 | Apache-2.0 | Fine-tune especializado en memoria, titulos y effort tiers |
| tencent/Hy-Memory-30B-A3B (base) | 30B | ~3B | 262.144 | Apache-2.0 | Modelo base sin especializacion en tareas de sistema |
| Qwen3-30B-A3B | 30B | ~3B | 262.144 (nativo en la familia Qwen3) | Apache-2.0 | MoE generalista de referencia en la misma clase de tamano |
| Mixtral 8x7B | 46,7B | ~12,9B | 32.768 | Apache-2.0 | MoE mas antiguo, mayor coste por token y contexto menor |

La comparativa con Qwen3-30B-A3B y Mixtral se ofrece como referencia de categoria; no se dispone de resultados de benchmarks comparativos directos publicados por el autor.

## Limitaciones y advertencias

- Modelo especializado: su rendimiento en tareas generales (codigo, matematicas, conocimiento enciclopedico) no esta documentado y probablemente sea inferior al de un generalista del mismo tamano.
- Lanzamiento no oficial: no esta respaldado por Tencent ni por el equipo del modelo base; el soporte y la garantia de calidad dependen del autor comunitario.
- Tool calls: el gate 6b se queda en 60,62% con Q4_K_M, un 2,5% por debajo de NVFP4; en produccion conviene validar el parseo de `<tool_calls>` y los fallos de invocacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; en tareas de memoria, una invocacion erronea de `set_memory` puede persistir datos incorrectos.
- Contexto: aunque el modelo soporta 262.144 tokens nativos, el despliegue practico se limita a 131k o 32k segun hardware; el rendimiento en prompts largos cae al 73,02% en Q4_K_M (gate 6e).
- Idiomas: se declaran 28 idiomas para titulacion, pero no se detalla la calidad por idioma ni la lista completa; el gate multilingue se queda en 84,73%.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias; conviene revisar los terminos del modelo base `tencent/Hy-Memory-30B-A3B`.
- Requiere `--jinja -fa on` en llama.cpp para el parseo nativo de tool calls; sin esa configuracion el modelo no funciona segun lo previsto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/arvedo/Hy-Memory-30B-A3B-LibreChat-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-Memory-30B-A3B
- Variante NVFP4: https://huggingface.co/arvedo/Hy-Memory-30B-A3B-LibreChat-NVFP4
- llama.cpp (soporte nativo `hy_v3`): https://github.com/ggml-org/llama.cpp
- LibreChat: https://github.com/danny-avila/LibreChat
