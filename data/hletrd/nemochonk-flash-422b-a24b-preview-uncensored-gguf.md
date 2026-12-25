# hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF es una coleccion de cuantizaciones GGUF calibradas del modelo Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored, una variante "abliterated" derivada a su vez de mistralai/NemoChonk-Flash-422B-A24B-Preview. El modelo mantiene la arquitectura de mezcla de expertos (MoE) del original: 422,1 mil millones de parametros totales con 24,1 mil millones activos por token, y una ventana de contexto de 1 millon de tokens.

La variante sin censura se consigue ortogonalizando 106 escritores del flujo residual en BF16 de los bloques 8 a 49 contra el subespacio de rechazo, dejando intactos los expertos enrutados MXFP4. Sobre esa base, el repositorio publica cuantizaciones desde 91,70 GB (IQ1_S) hasta 233,34 GB (MXFP4_MOE), pensadas para ejecucion en llama.cpp con pesos MXFP4 nativos en los expertos.

Su relevancia reside en que combina un modelo frontal de codigo y agentes con un contexto de 1M tokens y permite desplegarlo en hardware mas modesto que los 8xH100 que exige la version original en precision nativa, a cambio de perdidas de calidad medibles en perplejidad y divergencia KL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE); pesos de expertos enrutados en MXFP4 nativo |
| Parametros totales | 422,23 mil millones (422.234.747.987) |
| Parametros activos | 24,1 mil millones |
| Longitud de contexto | 1.000.000 tokens (ventana nativa); el ejemplo de llama-server usa 32.768 tokens |
| Tipos de cuantizacion | MXFP4_MOE (4,42 bpw), Q3_K_XL (3,73 bpw), IQ3_XXS (3,32 bpw), IQ2_XS (2,62 bpw), IQ2_XXS (2,28 bpw), IQ1_M (1,98 bpw), IQ1_S (1,74 bpw) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia de pesos abiertos de Mistral, con LICENSE.md y NOTICE) |
| Formato de pesos | GGUF (multiples shards por cuantizacion); plantilla de chat en chat_template.jinja aparte |

Otros datos: tokenizador n4-v6 con vocabulario de aproximadamente 262.000 entradas; modalidades de entrada texto e imagen, salida texto; esfuerzo de razonamiento configurable en low, high (por defecto) y max; tamano del repositorio de 1.061,4 GB.

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 422,1B parametros con 24,1B activos, desarrollado por Mistral en el marco de la familia NemoChonk y preentrenado conjuntamente con NVIDIA dentro de la Nemotron Coalition. No se han publicado en la informacion disponible el numero de tokens de preentrenamiento, la composicion del dataset ni si se emplearon fases de RLHF o DPO.

La modificacion de Xylolabs (variante Uncensored) interviene sobre 106 matrices de escritura del flujo residual en BF16 situadas en los bloques 8 a 49: se ortogonalizan frente al subespacio de rechazo, mientras los expertos enrutados en MXFP4 permanecen sin cambios. El repositorio de hletrd es una cuantizacion GGUF de ese modelo base, calibrada con imatrix y validada contra una referencia nativa MXFP4 + BF16 mediante llama-perplexity. Para la cuantizacion MXFP4_MOE se conservan los expertos en formato MXFP4 (4,25 bits) y las proyecciones no enrutadas se cuantizan a Q8_0. Los archivos GGUF no incluyen plantilla de chat, por lo que es obligatorio aportar chat_template.jinja; sin ella las respuestas no terminan.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (low, high, max) por peticion.
- Programacion y tareas de codigo con enfasis declarado en cargas agenticas y copilotos.
- Uso de herramientas y function calling en tareas multi-paso y de horizonte largo.
- Sesiones agenticas extensas gracias a la ventana de 1M tokens.
- Entrada multimodal de texto e imagen con salida de texto (heredada del modelo base).
- Etiquetas think para el modo de razonamiento; la plantilla de chat controla el cierre de las respuestas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Copiloto de programacion integrado en el IDE: el modelo permite alternar reasoning_effort entre low y high para equilibrar latencia y precision segun el tipo de tarea, con la ventaja de una ventana de 1M tokens para mantener el contexto del repositorio.
- Agentes de largo horizonte: tareas de varios pasos con tool calling encadenado, donde los 24,1B parametros activos reducen el coste por token frente a modelos densos comparables.
- Analisis de documentacion extensa: contratos, expedientes o codigos completos que superan las ventanas habituales de 128k tokens; el ejemplo de llama-server emplea 32.768 tokens como punto de partida.
- Automatizacion de CI/CD: generacion de parches, revisiones de codigo y pruebas unitarias invocadas desde pipelines mediante llama-server con plantilla jinja.
- Despliegue en equipos de investigacion con presupuesto de VRAM limitado: las variantes IQ1_S (91,70 GB) e IQ2_XXS (120,30 GB) permiten servir el modelo con degradacion controlada de calidad frente a MXFP4_MOE.
- Flujos de generacion con requisitos minimos de filtrado: la variante abliterated esta orientada a escenarios donde el filtrado de rechazo por defecto resulta restrictivo, con la advertencia de que los sesgos y riesgos del original persisten.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se publican metricas propias de cuantizacion frente a la referencia nativa MXFP4 + BF16 (llama-perplexity, 160x512 tokens sobre WikiText-2, Mistral v15 chat y texto reservado):

| Cuantizacion | Tamano | bpw | KL media | Top-1 | Answer check | Shards |
|---|---:|---:|---:|---:|---:|---|
| MXFP4_MOE | 233,34 GB | 4,42 | 0,00263 | 98,14% | 7/7 | 6 |
| Q3_K_XL | 196,70 GB | 3,73 | 0,07213 | 91,33% | 7/7 | 5 |
| IQ3_XXS | 175,21 GB | 3,32 | 0,12733 | 87,91% | 7/7 | 4 |
| IQ2_XS | 138,22 GB | 2,62 | 0,48408 | 75,47% | 7/7 | 4 |
| IQ2_XXS | 120,30 GB | 2,28 | 0,69838 | 70,07% | 7/7 | 3 |
| IQ1_M | 104,62 GB | 1,98 | 0,85075 | 67,60% | 7/7 | 3 |
| IQ1_S | 91,70 GB | 1,74 | 1,15191 | 61,78% | 7/7 | 3 |

## Requisitos de hardware

- Hardware de referencia del modelo base sin cuantizar: 8xH100, 4xH200, 2xB200 o 2xB300.
- VRAM estimada para inferencia con GGUF: desde aproximadamente 92 GB de pesos en IQ1_S hasta 234 GB en MXFP4_MOE, mas memoria para KV cache y buffers; con contexto de 32.768 tokens la sobrecarga es apreciable y crece linealmente con la ventana.
- No cabe en GPU de consumo individual: incluso la cuantizacion mas agresiva (91,70 GB) excede las 24 GB de una RTX 4090 o las 32 GB de una RTX 5090; seria necesario repartirla entre varias GPU o usar CPU y memoria del sistema (descarga y offload).
- Opciones de despliegue: llama.cpp b13439 o superior con llama-server, banderas --jinja, --chat-template-file chat_template.jinja, -ngl 99, -fa on, -fit off y -c 32768 segun el ejemplo del autor. No se documentan recetas para vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. Con 24,1B parametros activos y cuantizaciones de 2 a 4,4 bpw, el rendimiento dependera del ancho de banda de memoria efectivo y del grado de offload a CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF (este) | 422,1B | 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight | GGUF en HF (7 cuantizaciones, 38.672 descargas) |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored | 422,1B | 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight | Pesos nativos en HF |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,1B | 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight | Pesos nativos en HF |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

Las tres variantes comparten arquitectura, contexto y licencia; difieren en el formato de pesos y en la intervencion sobre el subespacio de rechazo. La informacion disponible no incluye datos de rendimiento en tareas que permitan comparar la calidad con otros modelos de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion degrada la calidad de forma medible: IQ1_S reduce la coincidencia Top-1 al 61,78% y multiplica por mas de 400 la KL media frente a MXFP4_MOE; IQ2_XXS e IQ1_M quedan en 70,07% y 67,60%. Para produccion solo MXFP4_MOE, Q3_K_XL o IQ3_XXS mantienen una fidelidad razonable.
- La variante abliterated elimina parte de los mecanismos de rechazo; es esperable mayor riesgo de contenido sensible y de respuestas no filtradas. La responsabilidad de moderacion recae en quien despliega.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el preentrenamiento y los datos del modelo original no se detallan.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni tasas de alucinacion.
- La ventana declarada es de 1M tokens, pero el ejemplo de despliegue recomendado usa 32.768 tokens; no hay datos sobre el rendimiento real en el extremo de la ventana.
- Los archivos GGUF no contienen plantilla de chat; sin chat_template.jinja las respuestas no terminan. Es un paso obligatorio en cualquier despliegue.
- El campo languages del Hub aparece vacio: el soporte multilingue no esta verificado en la informacion disponible.
- Uso previsto: no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto impacto sin revision humana.
- Licencia Mistral 5 Ecosystem Open-Weight: deben revisarse LICENSE.md y NOTICE antes de uso comercial; no es una licencia permisiva tipo Apache.
- El tamano del repositorio (1.061,4 GB) exige planificar el almacenamiento y descargar una unica cuantizacion por carpeta; los checksums estan en MANIFEST.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF
- Modelo base (Xylolabs): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo base original (Mistral): https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
- Datos de cuantizacion: BENCHMARKS.md y accuracy-by-size.csv en el repositorio
- Licencia: LICENSE.md y NOTICE en el repositorio
