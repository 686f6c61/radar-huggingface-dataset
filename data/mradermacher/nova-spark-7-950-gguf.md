# mradermacher/NOVA-Spark-7-950-GGUF

## Resumen

NOVA-Spark-7-950 es un modelo de lenguaje de 7.518 millones de parametros desarrollado por cortex-ai-nova, publicado como checkpoint fusionado y afinado a partir de una base etiquetada como gemma4/gemma-4. Esta ficha corresponde a la cuantizacion en formato GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados. El modelo esta orientado a tareas de codigo, depuracion, razonamiento matematico, ciencia, escritura creativa, roleplay y uso agente con function calling y terminal.

La relevancia de esta variante GGUF radica en que ofrece un abanico amplio de cuantizaciones estaticas (desde Q2_K de 4,5 GB hasta Q8_0) y suplementos multimodales mmproj, lo que facilita el despliegue local en equipos con VRAM limitada. El entrenamiento se apoya en una mezcla muy extensa de datasets sinteticos y destilados de modelos como Claude Opus 4.6, GPT-5.5, GLM-5.2 y MiniMax-M3, ademas de corpus especificos de matematicas, agentes, SQL, frontend y kazajo/ruso.

El modelo se distribuye bajo licencia Apache 2.0, aunque la model card lo etiqueta como experimental y el campo de idiomas del Hub solo declara ingles, pese a que las etiquetas y datasets incluyen kazajo y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como gemma4/gemma-4, transformer) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj Q8_0 y f16 |
| Idiomas soportados | en (declarado en el Hub); etiquetas y datasets incluyen kazakh y russian |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (original en transformers/safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas gemma4 y gemma-4, que apuntan a una familia transformer de tipo Gemma 4. El modelo base cortex-ai-nova/NOVA-Spark-7-950 se presenta como un checkpoint fusionado y sometido a entrenamiento continuado y ajuste supervisado (SFT). No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset.

El ajuste se realizo sobre una mezcla muy amplia de datasets, entre los que destacan destilados de razonamiento de Claude Opus 4.6 y 4.7, GPT-5.5, GLM-5.1/5.2, MiniMax-M3 y gpt-oss-120b; corpus de codigo y depuracion (SWE-smith trajectories, mini-coder-trajs-400k, Fable-5 coding traces); matematicas (OpenR1-Math-220k, NuminaMath-CoT, OpenMathReasoning, GSM8K); function calling y agentes (xLAM, Glaive, Hermes, Nemotron-SFT-Agentic-v2, Nemotron-Terminal-Corpus, AgentTrove); SQL y tablas (synthetic_text_to_sql, sql-create-context, TableInstruct); frontend (Next.js, shadcn); ciencia (MegaScience, camel-ai physics/chemistry/biology); escritura creativa y roleplay (OpusStories, gpt_roleplay_realm, WritingPrompts); y corpus en kazajo y ruso. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con trazas de tipo cadena de pensamiento destiladas de modelos de razonamiento.
- Programacion y depuracion en multiples lenguajes, con trazas de resolucion de incidencias y trayectorias de tipo SWE-bench.
- Matematicas y logica: problemas de competicion, CoT matematico y rompecabezas logicos.
- Conocimiento cientifico en fisica, quimica y biologia, con corpus academicos y de libros de texto.
- Function calling y tool use, incluyendo llamadas a APIs y agentes multi-paso.
- Uso de terminal y agentes de linea de comandos, con corpus especifico de terminal.
- Desarrollo web y frontend (Next.js, shadcn) y generacion de SQL y analisis de tablas.
- Escritura creativa y roleplay multirronda.
- Capacidades multimodales: el repo incluye suplementos mmproj (Q8_0 y f16), lo que sugiere soporte de vision en el modelo base, aunque no se detalla en la informacion disponible.
- Multilingue declarado en etiquetas (kazajo, ruso, ingles), aunque el campo de idiomas del Hub solo indica ingles.
- Modo de razonamiento con etiquetas think (mencionado en las etiquetas de datos de razonamiento).

## Casos de uso

- Asistente de programacion en local: el modelo puede integrarse en editores o CLI para autocompletar, explicar y depurar codigo, aprovechando las trazas de depuracion y las cuantizaciones Q4_K_M (5,4 GB) que caben en GPUs de consumo.
- Agente de terminal y automatizacion de tareas: con soporte de tool calling y corpus de terminal, puede ejecutar comandos, interpretar salidas y encadenar pasos en pipelines de automatizacion.
- Generacion y revision de SQL: a partir de los datasets de text-to-SQL y table understanding, puede traducir preguntas en lenguaje natural a consultas SQL y analizar esquemas de tablas.
- Tutoria educativa en matematicas y ciencias: con datos de OpenR1-Math, NuminaMath y MegaScience, es adecuado para resolver problemas paso a paso y explicar conceptos de fisica, quimica y biologia.
- Desarrollo frontend asistido: los corpus de Next.js y shadcn permiten generar componentes y corregir errores en proyectos web.
- Escritura creativa y roleplay: los datasets de OpusStories y gpt_roleplay_realm lo orientan a narrativa multirronda y personajes consistentes.
- Atencion al cliente multilingue: aunque el soporte de kazajo y ruso no esta confirmado en el campo de idiomas, las etiquetas y datasets sugieren capacidad para conversaciones en esos idiomas.
- Analisis de documentos con vision: si se usa el suplemento mmproj, podria procesar imagenes y tablas en tareas de extraccion de datos, aunque la informacion disponible no detalla el alcance multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~4,5 GB, Q3_K_M ~5,0 GB, IQ4_XS ~5,2 GB, Q4_K_M ~5,4 GB, Q5_K_M (tamano no listado en el extracto, tipicamente ~5,7-6 GB), Q8_0 (tamano no listado, tipicamente ~8 GB), f16 ~15 GB.
- Suplementos multimodales: mmproj-Q8_0 0,7 GB y mmproj-f16 1,1 GB adicionales si se usa vision.
- GPU recomendadas: para Q4_K_M, una RTX 3060 12 GB, RTX 4070 12 GB o RTX 4090 24 GB funcionan con holgura; para f16 se recomienda A100 40 GB, H100 o RTX 4090 24 GB.
- Cabe en GPU de consumo: si, en GPUs con 8 GB o mas para cuantizaciones Q4 y superiores; Q2_K y Q3 caben en 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; el modelo base en transformers puede servirse con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NOVA-Spark-7-950 (GGUF) | 7.518 M | no disponible | Apache 2.0 | GGUF | Destilados de razonamiento y agentes, multilingue kazajo/ruso |
| Gemma 3 9B (referencia de familia) | ~9.000 M | no disponible en esta ficha | Gemma Terms | safetensors/GGUF | Base de la familia etiquetada como gemma4 |
| Qwen2.5-Coder 7B | ~7.600 M | no disponible en esta ficha | Apache 2.0 | safetensors/GGUF | Enfocado a codigo, sin mezcla tan amplia de agentes |
| Mistral 7B Instruct | ~7.300 M | no disponible en esta ficha | Apache 2.0 | safetensors/GGUF | Referencia generalista de 7B |

La comparativa se basa en categorias y tamanos; no hay datos de rendimiento del modelo en la informacion disponible para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Modelo etiquetado como experimental: no hay garantias de estabilidad en produccion.
- Riesgo de alucinacion propio de modelos de 7B entrenados con destilados sinteticos; conviene validar salidas en tareas criticas.
- El campo de idiomas del Hub solo declara ingles, aunque las etiquetas y datasets incluyen kazajo y ruso; el soporte real de esos idiomas no esta verificado.
- Longitud de contexto no documentada; no se debe asumir ventanas largas sin comprobacion empirica.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets de origen pueden tener condiciones adicionales no reflejadas en esta ficha.
- El repo GGUF ocupa 76,7 GB por incluir todas las cuantizaciones; descargar solo la variante necesaria.
- Las cuantizaciones Q2_K y Q3_K_M pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior.
- El soporte multimodal depende de los suplementos mmproj y no esta documentado en detalle.
- No se han publicado benchmarks, por lo que el rendimiento relativo frente a otros modelos es desconocido.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/NOVA-Spark-7-950-GGUF
- Modelo base: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-950
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/NOVA-Spark-7-950-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#NOVA-Spark-7-950-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
