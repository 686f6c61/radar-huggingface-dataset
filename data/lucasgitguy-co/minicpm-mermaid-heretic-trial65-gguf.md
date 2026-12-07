# Lucasgitguy-co/minicpm-mermaid-heretic-trial65-gguf

## Resumen

MiniCPM-V 4.7 1B Mermaid Heretic — Trial 65 GGUF es una cuantizacion en formato GGUF de un modelo vision-lenguaje derivado de MiniCPM-V, publicado por el usuario Lucasgitguy-co. El modelo esta especializado en la conversion de imagenes de diagramas a codigo Mermaid, una tarea concreta dentro del ambito de image-to-text. El checkpoint base (Lucasgitguy-co/minicpm-mermaid-heretic-trial65) ha sido modificado con la herramienta Heretic, un procedimiento de "abliteration" que elimina direcciones de rechazo en el espacio de activaciones, y posteriormente cuantizado a GGUF para inferencia local.

El artefacto contiene 1.780.767.040 parametros (aproximadamente 1,78 mil millones) y se distribuye en tres ficheros: un modelo de lenguaje en Q4_K_M (0,672 GB), un proyector de vision en F16 (1,109 GB) y una alternativa F16 del modelo de lenguaje (2,024 GB). Ademas se ofrece un bundle de un solo fichero que empaqueta el Q4_K_M y el mmproj byte a byte. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

La relevancia de esta ficha es acotada: se trata de un experimento comunitario (1 like, 762 descargas) sin resultados de benchmarks publicados ni documentacion del proceso de entrenamiento. Su interes practico reside en la posibilidad de ejecutar un modelo vision-lenguaje de ~1,8B parametros en hardware de consumo para generar diagramas Mermaid a partir de imagenes, con cuantizaciones dinamicas que reducen la divergencia KL respecto a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en MiniCPM-V (transformer con proyector de vision); detalles no disponibles |
| Parametros totales | 1.780.767.040 (~1,78B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, F16, y variantes dinamicas dyn-Q3_K_M, dyn-Q4_K_M, dyn-Q5_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el checkpoint base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de MiniCPM-V, un modelo vision-lenguaje que combina un codificador visual con un modelo de lenguaje y un proyector multimodal (mmproj). En esta release el modelo de lenguaje se distribuye en Q4_K_M y el proyector en F16, y ambos deben cargarse conjuntamente para procesar imagenes. El nombre "Heretic" indica que el checkpoint base paso por un proceso de abliteration destinado a eliminar comportamientos de rechazo, aunque la model card no documenta ni el procedimiento exacto ni sus efectos medidos.

No hay informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card indica explicitamente que "detailed training data, training procedure, and benchmark results are not documented in the inspected artifacts". Si se documenta el metodo de cuantizacion dinamica: se usa una importance matrix (imatrix.gguf) generada a partir del propio conjunto de calibracion del modelo, asignando mas bits a embeddings, output, atencion V, FFN down y bloques de borde. La calibracion y el calculo de divergencia KL se hicieron solo con texto, por lo que la calidad image-to-text no fue medida.

## Capacidades

- Generacion de texto e inferencia multimodal image-text-to-text (pipeline declarado: image-text-to-text).
- Conversion de imagenes de diagramas a codigo Mermaid, proposito principal del modelo.
- Comprension de imagenes mediante el proyector de vision F16 cargado junto al modelo de lenguaje.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, audio, etc.): no documentadas.

## Casos de uso

- Conversion de diagramas a Mermaid en documentacion tecnica: se carga el Q4_K_M junto al mmproj F16 en llama.cpp y se le pasa una captura del diagrama con un prompt de conversion, obteniendo codigo Mermaid editable para incluir en repositorios o wikis.
- Digitalizacion de diagramas de pizarra o papel: fotografiar un esquema dibujado a mano y generar su representacion Mermaid para versionarlo en Git, aprovechando que el modelo cabe en GPU de consumo.
- Migracion de diagramas legacy: tomar imagenes exportadas de herramientas antiguas y regenerarlas como Mermaid para mantener la documentacion como codigo.
- Prototipado rapido en local: al ocupar el Q4_K_M solo 0,672 GB mas 1,109 GB de proyector, es viable en portatiles con GPU modesta para experimentar con vision-lenguaje sin depender de APIs.
- Pipeline de extraccion de diagramas en CI: integrar llama-mtmd-cli en un job que procese imagenes de un directorio y produzca ficheros .mmd, con la salvedad de que la calidad no esta medida.
- Evaluacion de cuantizaciones dinamicas: usar las variantes dyn-Q3_K_M, dyn-Q4_K_M y dyn-Q5_K_M, con KLD documentada frente a BF16 (0,168 / 0,034 / 0,008), para estudiar el compromiso tamano-calidad en modelos multimodales pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa documentada es la divergencia KL de las cuantizaciones dinamicas respecto a BF16 sobre texto retenido:

| Fichero | MiB | KLD | Plain MiB | Plain KLD |
|---|---:|---:|---:|---:|
| dyn-Q3_K_M | 626,4 | 0,168324 | 553,8 | 0,294758 |
| dyn-Q4_K_M | 773,8 | 0,033897 | 646,0 | 0,071397 |
| dyn-Q5_K_M | 892,0 | 0,008389 | 720,3 | 0,017875 |

No hay datos de MMLU, HumanEval, GSM8K ni de calidad image-to-text.

## Requisitos de hardware

- VRAM estimada para inferencia: el Q4_K_M (0,672 GB) mas el mmproj F16 (1,109 GB) suman aproximadamente 1,8 GB de pesos; con overhead de contexto y runtime, un presupuesto de 3-4 GB de VRAM es razonable.
- Alternativa F16: model-f16.gguf ocupa 2,024 GB, que con el proyector eleva los pesos a unos 3,1 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM deberia poder cargar la configuracion Q4_K_M + mmproj; no hay datos de latencia ni throughput medidos.
- Cabe en GPU de consumo: si, previsiblemente en GTX 1650, RTX 3050, RTX 4060 y superiores; no verificado en la documentacion.
- Opciones de despliegue: llama.cpp mediante llama-mtmd-cli (requiere una build con soporte de MiniCPM-V 4.7 y su proyector). Ollama y LM Studio se mencionan como consumidores de los ficheros separados, pero no se confirma soporte del modelo. El bundle de un solo fichero no puede ejecutarse directamente en llama.cpp; debe desempaquetarse con gguf_bundle.py.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MiniCPM-V 4.7 1B Mermaid Heretic Trial 65 GGUF | ~1,78B | no disponible | Apache 2.0 | Especializado en diagramas a Mermaid; sin benchmarks publicados |
| MiniCPM-V (upstream) | no disponible en esta informacion | no disponible | no disponible | Modelo base de la familia; esta release deriva de el |
| Alternativas de ~1-2B vision-lenguaje | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad en la tarea de conversion a Mermaid ni en tareas generales.
- Proceso de entrenamiento no documentado: se desconoce el dataset, el numero de tokens y si hubo alineamiento.
- El proceso Heretic (abliteration) puede degradar la robustez y los comportamientos de seguridad del modelo; no se han medido sus efectos.
- Solo ingles declarado; el rendimiento en castellano no esta evaluado.
- La cuantizacion dinamica se calibro y evaluo solo con texto: la calidad image-to-text de las variantes dyn no esta medida.
- El bundle de un solo fichero no es ejecutable directamente por llama.cpp y requiere desempaquetado previo.
- El ejemplo de uso de la model card no fue probado como parte de la actualizacion de la documentacion, segun el propio autor.
- Proyecto comunitario con 1 like y 762 descargas: sin garantias de mantenimiento ni soporte.
- Aunque la licencia es Apache 2.0, deben conservarse las atribuciones upstream y los avisos de terceros; la licencia de la herramienta Heretic es independiente de la del modelo.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-trial65-gguf
- Checkpoint base: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-trial65
- Calibracion del checkpoint base: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-trial65/tree/main/calibration
- Coleccion Mermaid models: https://huggingface.co/collections/Lucasgitguy-co/mermaid-models-6aec32e19fcffdc51361686e
- Dataset text and image: https://huggingface.co/datasets/Lucasgitguy-co/mermaid-diagram-text-images
- Dataset texto EN/NL: https://huggingface.co/datasets/Lucasgitguy-co/mermaid-text-en-nl
- Herramienta lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
