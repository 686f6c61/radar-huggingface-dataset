# AjayakumarV/Qwen3Studio-30B-A3B-4GB-VRAM

## Resumen

Qwen3Studio-30B-A3B-4GB-VRAM es una configuracion de inferencia y un preset de llama.cpp publicados por el desarrollador independiente AjayakumarV, no un modelo nuevo entrenado desde cero. Se construye sobre Qwen3-30B-A3B, el modelo de mezcla de expertos (MoE) de Alibaba Qwen, y sobre dos ficheros GGUF cuantizados por Unsloth: el modelo principal en IQ3_XXS (12,0 GB) y un borrador Qwen3-0.6B en Q4_K_XL (386,6 MB). El objetivo del autor es demostrar que un MoE de 30B totales puede ejecutarse a velocidades interactivas en una GPU de 4 GB de VRAM (NVIDIA T1000) apoyandose en 32 GB de RAM del sistema.

La publicacion combina tres piezas: un preset de flags de llama.cpp con reparto hibrido de capas y expertos entre GPU y CPU, decodificacion especulativa con el modelo de 0,6B como draft, y una puerta de verificacion neuro-simbolica de menos de 1 ms que detecta numeros fabricados y codigo Python sintacticamente invalido. El autor reporta 39,2 tok/s de decodificacion y 290,9 ms de TTFT en la configuracion optimizada, frente a 6,89 tok/s del baseline en frio, lo que supone una mejora de 5,69x.

Es relevante ahora porque propone una via practica para desplegar modelos MoE grandes en hardware de gama baja o equipos de borde, un escenario habitual en laboratorios con presupuesto limitado. La licencia Apache 2.0 del modelo base permite uso comercial, aunque la configuracion concreta y el pipeline de verificacion deben evaluarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), base Qwen3-30B-A3B |
| Parametros totales | 30B (modelo base); 3,05B activos por token en modo completo K=8 |
| Parametros activos | 1,50B con K=4 (configuracion optima); 1,15B con K=3; 2,25B con K=6 |
| Longitud de contexto | 8192 tokens en el preset publicado (`-c 8192`) |
| Tipos de cuantizacion | IQ3_XXS para el modelo principal (12,0 GB); Q4_K_XL para el draft de 0,6B (386,6 MB); cache KV en q8_0 |
| Idiomas soportados | Ingles (segun la model card); el modelo base Qwen3 soporta multilingue, pero la ficha declara solo `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-30B-A3B, un transformer con capas de mezcla de expertos desarrollado por Alibaba Qwen. Cada token activa un subconjunto de expertos por capa; el preset de Qwen3Studio permite forzar el numero de expertos activos mediante `--override-kv qwen3moe.expert_used_count`, con valores evaluados de K=3 a K=8. El checkpoint publicado no aporta datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde a la model card original de Qwen3-30B-A3B y no se incluye aqui.

La innovacion de esta publicacion no esta en el entrenamiento sino en la co-diseno hardware-software. El autor reparte capas y expertos entre GPU y CPU con `--load-mode none -ncmoe 41 -Cr 0-15`, mantiene una unica ranura con reutilizacion de cache de prefijo (`-np 1 --keep -1 --cache-reuse 256`) y anade decodificacion especulativa con Qwen3-0.6B como draft (`--spec-type draft-simple --spec-draft-n-max 3 --spec-draft-p-min 0.80`). La segunda pieza es una puerta simbolica determinista de 0,403 ms de media que extrae todos los numeros significativos de la respuesta, los contrasta con el prompt y los fragmentos RAG recuperados y valida el codigo Python con `ast.parse()`. Solo cuando la puntuacion de anclaje baja del 100% se activa un critico LLM de segunda pasada con temperatura 0,10.

## Capacidades

- Generacion de texto en ingles con razonamiento multi-paso, heredadas del modelo base Qwen3-30B-A3B.
- Generacion de codigo Python, con validacion estatica de sintaxis integrada en el pipeline de verificacion.
- Razonamiento matematico y aritmetico, con deteccion de numeros fabricados mediante la puerta simbolica.
- Decodificacion especulativa con modelo draft de 0,6B, con tasas de aceptacion reportadas del 88,8% (K=4) al 94,8% (K=8).
- Mitigacion de alucinaciones numericas mediante verificacion contra prompt y contexto RAG.
- Integracion con RAG: la puerta de verificacion contrasta las cifras generadas con los fragmentos recuperados.
- Despliegue en borde y hardware de gama baja gracias al reparto GPU-CPU de expertos.
- No se documentan capacidades de vision, audio ni tool calling nativo en la informacion disponible.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de 4 GB: el preset permite ejecutar un MoE de 30B en una NVIDIA T1000 con 32 GB de RAM, util para laboratorios o entornos docentes sin acceso a A100 o H100.
- Asistentes RAG con control de cifras: la puerta simbolica verifica que cada numero de la respuesta aparezca en el contexto recuperado, adecuado para consultas sobre documentacion tecnica o financiera donde las cifras inventadas son criticas.
- Generacion de codigo con validacion estatica: el pipeline ejecuta `ast.parse()` sobre el Python generado y activa el critico de segunda pasada si la sintaxis falla, lo que reduce errores antes de llegar a CI/CD.
- Inferencia en equipos de borde o sin GPU dedicada: el reparto hibrido con `--cpu-moe` y `-ncmoe 41` permite ajustar el uso de VRAM segun el hardware disponible.
- Prototipado de agentes con presupuesto de latencia ajustado: los 290,9 ms de TTFT y 39,2 tok/s permiten conversaciones interactivas en hardware modesto.
- Evaluacion comparativa de estrategias de decodificacion especulativa: el repositorio documenta barridos de K=3 a K=8 con tasas de aceptacion y velocidad, util para investigacion sobre trade-offs entre calidad y throughput.
- Servicio local de texto en ingles con llama-server: el comando publicado arranca un servidor compatible con la API de llama.cpp en una sola maquina.

## Benchmarks y rendimiento

Los datos disponibles son medidas de rendimiento de inferencia del autor, no benchmarks estandar de calidad (MMLU, HumanEval, GSM8K).

| Configuracion | VRAM (MiB) | TTFT (ms) | Prompt (tok/s) | Decode (tok/s) | Mejora |
|---|---|---|---|---|---|
| Baseline en frio | 2322 | 42811,7 | 0,77 | 6,89 | 1,00x |
| Baseline en caliente | 2322 | 1093,1 | 21,95 | 18,68 | 2,71x |
| KV de prefijo, una ranura | 2441 | 309,4 | 38,79 | 19,54 | 2,84x |
| LRU PCIe dinamico | 3158 | 357,3 | 2,80 | 8,57 | 1,24x |
| Hibrido estatico K=4 | 3762 | 290,9 | 82,49 | 39,18 | 5,69x |
| Especulativo 0,6B (K=4) | 3890 | 312,0 | 79,80 | 39,35 | 5,71x |

| Expertos activos (K) | Parametros activos | Decode directo (tok/s) | Con draft 0,6B (tok/s) | Aceptacion del draft | Veredicto en tareas |
|---|---|---|---|---|---|
| K=3 | 1,15B | 44,16 | no disponible | no disponible | Fallo (AST Python incompleto) |
| K=4 | 1,50B | 39,18 | 39,07-39,35 | 88,8% (87/98) | 5/5 tareas de ingenieria |
| K=5 | 1,88B | 35,11 | no disponible | no disponible | 5/5 |
| K=6 | 2,25B | 31,04 | 33,80 | 91,2% | 5/5 |
| K=8 | 3,05B | 18,68 | 27,11 | 94,8% (91/96) | 5/5 (baseline completo) |

Hardware de referencia: NVIDIA T1000 (4 GB VRAM) e Intel Core i7-12700K con 32 GB de RAM. No se han publicado resultados de benchmarks estandar de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM: entre 2,3 GB (baseline) y 3,9 GB (configuracion especulativa completa) segun el preset; el preset optimo K=4 usa 3,76 GB.
- RAM del sistema: 32 GB recomendados para alojar los expertos en CPU.
- GPU de referencia: NVIDIA T1000 de 4 GB. Cualquier GPU con 4 GB o mas deberia poder aplicar el preset, aunque no se han publicado medidas en otras tarjetas.
- GPU de gama alta (A100, H100, RTX 4090): no se han publicado medidas; el preset esta disenado para hardware limitado y en GPUs grandes convendria cargar mas capas en VRAM.
- Cabe en GPU de consumo con 4 GB o mas; el autor lo demuestra en una T1000, no en tarjetas de la gama RTX.
- Despliegue: llama.cpp mediante `llama-server`; el comando exacto esta publicado en la model card. No se documentan integraciones con vLLM, TGI u Ollama.
- Latencia y throughput: 290,9 ms de TTFT y 39,18 tok/s en K=4; 312,0 ms y 39,35 tok/s con draft especulativo; 27,11 tok/s en modo completo K=8 con draft.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3Studio-30B-A3B-4GB-VRAM | 30B totales, 1,50B activos (K=4) | 8192 en el preset | Apache 2.0 | Preset de inferencia y verificacion para hardware de 4 GB | GGUF en Hugging Face |
| Qwen3-30B-A3B (original) | 30B totales, MoE | no disponible en esta ficha | Apache 2.0 | Modelo base sin optimizaciones de despliegue | Pesos originales en Hugging Face |
| Qwen3-0.6B | 0,6B | no disponible en esta ficha | Apache 2.0 | Modelo pequeno, usado aqui como draft especulativo | GGUF en Hugging Face |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento de Qwen3Studio frente a alternativas como Mixtral o DeepSeek-MoE; la comparativa se limita a parametros y enfoque de despliegue.

## Limitaciones y advertencias

- No es un modelo entrenado: es una configuracion de inferencia y un pipeline de verificacion sobre Qwen3-30B-A3B; la calidad del texto depende del modelo base.
- Idioma: la model card declara solo ingles; el multilingue de Qwen3 no esta verificado en esta configuracion.
- Contexto limitado a 8192 tokens en el preset publicado, inferior a la ventana nativa del modelo base.
- El modo K=3 falla en tareas de codigo (AST Python incompleto); el autor recomienda K=4 como minimo.
- El modo K=8 completo baja a 18,68 tok/s sin draft y 27,11 tok/s con draft, muy por debajo de K=4.
- La puerta simbolica solo detecta numeros y errores de sintaxis Python; no cubre alucinaciones cualitativas ni errores logicos.
- El pipeline de verificacion se ejecuta fuera del modelo, en el repositorio del autor; su integracion en produccion requiere trabajo adicional.
- Riesgo de alucinacion presente en el modelo base; la mitigacion es parcial y depende de que el contexto RAG contenga las cifras correctas.
- Uso comercial permitido por la licencia Apache 2.0 del modelo base; conviene revisar por separado la licencia del repositorio y del paper.
- Cero descargas y cero likes en Hugging Face en el momento de la consulta: no hay validacion independiente de las cifras reportadas.
- Las medidas de rendimiento provienen de un unico equipo (T1000 + i7-12700K); no se han replicado en otro hardware.

## Enlaces

- Hugging Face: https://huggingface.co/AjayakumarV/Qwen3Studio-30B-A3B-4GB-VRAM
- Repositorio GitHub: https://github.com/AjayakumarV/Qwen3Studio-LocalAI
- Paper en Zenodo: https://doi.org/10.5281/zenodo.24169118
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- GGUF del modelo principal: https://huggingface.co/unsloth/Qwen3-30B-A3B-GGUF
- GGUF del draft: https://huggingface.co/unsloth/Qwen3-0.6B-GGUF
