# deeplunar/NemoChonk-Nano-95B-288e-top6-ASYM-UD-IQ3_XXS

## Resumen

NemoChonk-Nano-95B-288e-top6-ASYM-UD-IQ3_XXS es una cuantizacion GGUF podada mediante REAP del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario deeplunar en Hugging Face. Se trata de un modelo de arquitectura Mixture of Experts (MoE) que, tras el proceso de poda, retiene 288 expertos (frente a los 512 originales) y activa 6 expertos por token (top-6) en lugar de la configuracion original. El artefacto ocupa 25,0 GB en el repositorio, con 55.713.153.551 parametros de pesos completos segun los metadatos del Hub, y se distribuye en formato GGUF con cuantizacion IQ3_XXS.

El modelo resuelve el problema de desplegar un MoE de gran tamano en hardware de consumo: la poda reduce el peso de 38,56 GiB a 23,31 GiB y, con el parcheo a top-6, permite ejecutar inferencia en un equipo con 32 GB de DDR4 y dos GTX 1060 de 6 GB. Es relevante ahora porque demuestra una receta reproducible de poda asimetrica orientada a preservar el rendimiento en ruso y en codigo/ingles, con una masa de expertos retenida del 92,83% en RU y del 93,62% en EN/code.

La ficha se basa exclusivamente en la model card y los metadatos del Hub; no hay informacion publica sobre benchmarks, idiomas declarados oficialmente ni pipeline de la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en transformer, podada con REAP |
| Parametros totales | 55.713.153.551 (metadatos del Hub); el nombre comercial indica 95B |
| Parametros activos | 7B nominales (A7B) segun el modelo base; tras la poda, top-6 expertos por token |
| Longitud de contexto | 131.072 tokens (segun los flags recomendados de llama-server, con `-c 131072`) |
| Tipos de cuantizacion | GGUF IQ3_XXS (con imatrix); calibracion sobre UD-IQ3_XXS |
| Idiomas soportados | No disponibles oficialmente; la calibracion cubre ingles, codigo y ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un MoE de tipo transformer derivado de mistralai/NemoChonk-Nano-95B-A7B-Preview. Sobre ese modelo base se aplico una poda estructurada mediante REAP (Router-aware Expert Pruning) que reduce el numero de expertos de 512 a 288, manteniendo una masa de expertos retenida del 92,83% en ruso y del 93,62% en ingles y codigo. Ademas, se parcheo en sitio el parametro `expert_used_count` a 6, de modo que cada token activa 6 expertos en lugar de la configuracion original.

El procedimiento de poda emplea dos pasadas de calibracion separadas sobre el GGUF UD-IQ3_XXS del modelo base: una pasada EN/code con 8.427 tokens en 10 lotes (Python, function calling, Web API/`localStorage`, ruso) y una pasada RU con 839 tokens en ruso puro. La fusion de puntuaciones es asimetrica y estratificada, con la formula `score = max(0.70 * norm(score_ru), norm(score_en_code))`. No hay informacion sobre el entrenamiento original del modelo base, el numero de tokens de preentrenamiento ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, ruso y codigo, segun la calibracion empleada.
- Soporte de function calling y Web API, segun los datos de calibracion citados.
- Modo de razonamiento con etiquetas think y presupuesto de razonamiento configurable (`--reasoning-budget 768`).
- Compatible con llama.cpp y llama-server para despliegue local.
- Capacidad de ejecucion en CPU y GPU mixta mediante offload de expertos a CPU (`-ot "\.ffn_.*_exps\.=CPU"`).
- No se han documentado capacidades de vision, audio, agentes multi-paso ni otros idiomas fuera de los usados en la calibracion.

## Casos de uso

- Inferencia local en hardware de consumo: el modelo cabe en un equipo con 32 GB de DDR4 y dos GTX 1060 de 6 GB, con offload de expertos a CPU, lo que permite ejecutar un MoE de 23,31 GiB en un puesto de trabajo domestico.
- Asistencia conversacional en ruso: la calibracion RU dedicada y la retencion del 92,83% de masa de expertos lo hacen adecuado para chatbots y asistentes en ruso con contexto largo de hasta 131.072 tokens.
- Generacion de codigo en Python: la calibracion EN/code con ejemplos de Python, function calling y Web API respalda tareas de generacion y completado de codigo en entornos locales.
- Integracion con function calling y APIs web: el modelo fue calibrado con ejemplos de function calling y `localStorage`, por lo que puede usarse en herramientas que invocan funciones y manipulan APIs web.
- Prototipado de agentes con razonamiento acotado: el soporte de las etiquetas think con presupuesto de razonamiento permite limitar el coste de razonamiento en tareas de varios pasos.
- Despliegue en entornos sin GPU de gran capacidad: al ser un GGUF compatible con llama.cpp, puede servirse en servidores con CPU y memoria RAM suficiente para los 25 GB del repositorio.
- Experimentacion en investigacion sobre poda de MoE: sirve como artefacto reproducible para estudiar el impacto de REAP y del cambio a top-6 en modelos NemoChonk.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de retencion de masa de expertos (92,83% RU y 93,62% EN/code) y velocidad de inferencia de aproximadamente 12,8-14,1 tok/s en un i9-11900 con 32 GB DDR4-3200 y dos GTX 1060 6GB usando top-6.

## Requisitos de hardware

- VRAM estimada: el modelo pesa 23,31 GiB en IQ3_XXS; con offload de expertos a CPU, la VRAM necesaria se reduce considerablemente, pero no se especifica un minimo concreto.
- GPU recomendadas: la model card indica un escenario probado con 2x GTX 1060 6GB y offload de expertos a CPU (`-ngl 99 -ts 0.6,0.4`). No se han publicado recomendaciones para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en el escenario documentado de dos GTX 1060 6GB con 32 GB de RAM DDR4.
- Opciones de despliegue: llama.cpp / llama-server, con flags recomendados como `--moe-cache-mib 4096`, `-c 131072`, `-ctk q4_0 -ctv q4_0`, `--reasoning-budget 768` y `-np 1`. No se documenta soporte para vLLM, Ollama ni TGI.
- Latencia y throughput: aproximadamente 12,8-14,1 tok/s en el hardware de referencia indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-288e-top6-ASYM-UD-IQ3_XXS | 55,7B (288 expertos, top-6) | 131.072 tokens | 12,8-14,1 tok/s en 2x GTX 1060 6GB; sin benchmarks publicados | Apache 2.0 | GGUF en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B nominales (512 expertos) | No disponible | No disponible | No disponible | Modelo base en Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview-UD-IQ3_XXS | 95B nominales (512 expertos), 38,56 GiB | No disponible | No disponible | No disponible | GGUF previo usado para calibracion |

No se dispone de datos de benchmarks ni de otros modelos comparables fuera de los derivados del mismo modelo base.

## Limitaciones y advertencias

- Riesgo de alucinacion no evaluado: no hay benchmarks publicados que cuantifiquen la fidelidad factual.
- La poda reduce la masa de expertos: se retiene el 92,83% en ruso y el 93,62% en EN/code, por lo que el rendimiento en dominios no representados en la calibracion puede degradarse.
- El cambio a top-6 respecto a la configuracion original puede alterar el comportamiento del router y la calidad frente al modelo base.
- Idiomas soportados no declarados oficialmente; fuera de ingles, russo y codigo no hay garantias.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base debe verificarse por separado.
- La model card advierte de que las prohibiciones negativas largas en el prompt de sistema aumentan el sobre-razonamiento con las etiquetas think.
- El modelo tiene un pipeline no disponible en el Hub y un historial minimo (0 descargas, 0 likes), lo que limita la validacion comunitaria.
- No se documenta soporte para vLLM, TGI u otros servidores fuera de llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/deeplunar/NemoChonk-Nano-95B-288e-top6-ASYM-UD-IQ3_XXS
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- No se encontraron otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
