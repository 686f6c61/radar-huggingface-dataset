# BobClawblaw/Ling-3.3-flash-FITQ2-2.5bpw-dense4bpw

## Resumen

Ling-3.3-flash-FITQ2-2.5bpw-dense4bpw es un checkpoint cuantizado del modelo multimodal inclusionAI/Ling-3.3-flash (550 000 millones de parametros totales), publicado por el usuario BobClawblaw bajo licencia MIT. El modelo base es un transformer hibrido con atencion KDA, MLA y BailingCSAIndexer, combinado con una arquitectura MoE de 512 expertos y una torre de vision Qwen3-MoE-ViT, orientado a tareas de imagen-texto-a-texto con un contexto declarado de hasta 1 millon de tokens.

La cuantizacion emplea el formato FITQ 2.0: los 104 448 proyectores de expertos enrutados (capas 4 a 71) se comprimen a 2.5 bits por peso (fq2p5) y 579 proyecciones densas del backbone (FFN denso, expertos compartidos, KDA y MLA) a 4.0 bits por peso (fq4), con 42 proyecciones sensibles en 8 bits (plain8). Los tensores criticos (compuertas de enrutado, embeddings, lm_head, normalizaciones y la torre de vision) permanecen en BF16 sin perdida, en total 1 174 tensores exactos.

El resultado es un unico checkpoint de 171,82 GiB distribuido en 142 shards safetensors, disenado para ejecutarse tanto en una Apple M5 Ultra de 512 GB con Metal 4 como en dos NVIDIA DGX Spark de 128 GB con CUDA SM12.1 y TP=2 sobre RoCE. Es relevante porque reduce el peso del checkpoint en 6,19 GiB frente a la variante con backbone FP8 y permite inferencia de un modelo de 550B con contexto de 1M en hardware de escritorio o nodos compactos, apoyandose en decodificacion especulativa DSpark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con KDA, MLA, BailingCSAIndexer y torre de vision Qwen3-MoE-ViT (clase `bailing_moe_v3_vl`) |
| Parametros totales | 550 000 millones en el modelo base; 48 179 212 080 en los metadatos del Hub para este checkpoint |
| Parametros activos | No disponible (MoE de 512 expertos por capa; no se indica el numero de expertos activos) |
| Longitud de contexto | Hasta 1 048 576 tokens en 1x Apple M5 Ultra 512 GB; 256K en 2x DGX Spark 128 GB |
| Tipos de cuantizacion | FITQ 2.0: 2.5 bpw en expertos enrutados (fq2p5), 4.0 bpw en backbone denso (fq4), 8 bits en 42 proyecciones sensibles (plain8) y BF16 sin perdida en 1 174 tensores |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (142 shards, 160 archivos entre pesos, configuracion y manifiestos); requiere `custom_code` |

## Arquitectura y entrenamiento

El modelo base Ling-3.3-flash combina capas de atencion KDA con atencion MLA y BailingCSAIndexer, un bloque MoE de 512 expertos por capa en las capas 4 a 71 y capas FFN densas en las capas 0 a 3. La parte multimodal la aporta una torre de vision Qwen3-MoE-ViT que permanece en BF16 en este checkpoint. El autor no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esa informacion no esta disponible en la model card.

La innovacion de esta ficha es exclusivamente de compresion: la cuantizacion FITQ 2.0 se aplica de forma selectiva, con 2.5 bits por peso en los 104 448 proyectores de expertos enrutados y 4.0 bits por peso en las 579 proyecciones densas del backbone, estas ultimas con rotaciones `rot_in=128, rot_out=128` y las 42 proyecciones sensibles en `plain8` con `rot_in=128, rot_out=1`. El checkpoint incluye un manifiesto firmado `fitq_manifest.json` en formato v2 y se empareja con el drafter BF16 oficial DSpark (inclusionAI/Ling-3.3-flash-dspark, tambien MIT) para decodificacion especulativa. Los pesos se derivan de la revision FP8 sin perdida `dc830a57e4d0` y la revision fijada de los pesos es `de9b009509b873cd9b6adf829a2f2c4d599c4897`.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventana de contexto de hasta 1 048 576 tokens.
- Procesamiento de imagen y texto de entrada (pipeline `image-text-to-text`) mediante la torre de vision Qwen3-MoE-ViT.
- Razonamiento de multiples pasos y tareas de logica, evaluadas en el arnes del autor con una prueba de 10 preguntas.
- Decodificacion especulativa mediante el drafter DSpark, con verificacion de 6 filas en una sola pasada en la configuracion CUDA TP=2.
- Soporte de prefill con Tensor Core MMA en CUDA y con pipelines `fq4` especializados en Metal 4 NAX.
- Capacidades de tool calling y function calling: no disponibles de forma explicita en la informacion proporcionada.
- Idiomas soportados: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: con 1M de tokens de contexto en una M5 Ultra de 512 GB, el modelo puede mantener historiales de conversacion muy largos y consultar documentacion extensa sin truncar, algo inviable en modelos de 8B-70B con ventanas de 128K.
- Analisis de documentos largos con imagenes: al aceptar imagen-texto-a-texto, permite procesar informes con graficos, capturas o escaneos junto a texto extenso en una sola pasada de contexto.
- Asistente de codigo en local: el checkpoint de 171,82 GiB cabe en una estacion Apple Silicon de 512 GB o en dos DGX Spark de 128 GB, lo que permite ejecutar un modelo de 550B sin depender de la nube.
- Razonamiento de multiples pasos en entornos con restricciones de red: los dos nodos DGX Spark con RoCE de 200 GbE pueden operar en clústeres aislados con TP=2 y contexto de 256K.
- Prototipado de agentes multimodales: la combinacion de vision, contexto largo y decodificacion especulativa DSpark reduce la latencia por token, lo que favorece bucles de agente con muchas llamadas cortas.
- Investigacion de cuantizacion: el checkpoint sirve como referencia reproducible para estudiar el impacto de 2.5 bpw en expertos enrutados frente a 4.0 bpw en capas densas, con manifiestos firmados y recetas publicadas en GitHub.
- Evaluacion comparativa de hardware: las recetas del autor incluyen informes de ejecucion en M5 Ultra y en DGX Spark que permiten medir tiempos de carga en frio (124,0 s en M5 Ultra) y residencia por rango de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo incluye metricas de cualificacion operativa del arnes `recipe-harness` (tiempo de carga en frio de 124,0 s, 1,77 GiB para la torre de vision, contexto de 1 048 576 tokens en M5 Ultra y 256K en 2x DGX Spark, residencia de 97,87 GiB por rango frente a 101,36 GiB en la variante FP8), pero no resultados de MMLU, HumanEval, GSM8K ni pruebas equivalentes.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el checkpoint ocupa 171,82 GiB en disco; la configuracion verificada usa 1x Apple M5 Ultra con 512 GB de memoria unificada o 2x NVIDIA DGX Spark de 128 GB con residencia de 97,87 GiB por nodo y TP=2.
- GPU recomendadas: Apple M5 Ultra de 512 GB con Metal 4 NAX; 2x NVIDIA DGX Spark de 128 GB con CUDA SM12.1 y RoCE de 200 GbE. No se documentan ejecuciones en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en tarjetas consumer de 24-48 GB; el requisito minimo documentado es de dos nodos DGX Spark (agregado de 256 GB) o un unico nodo con 512 GB unificados.
- Opciones de despliegue: motor TensorFold en dos ramas especificas (`feat/ling33-dense4-metal` con commit `5a3a6d9488` y `feat/ling33-dense4-cuda` con commit `f829d19029`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como cifras de tokens por segundo; se conocen el tiempo de carga en frio (124,0 s en M5 Ultra) y la verificacion de 6 filas en una pasada con DSpark en CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.3-flash-FITQ2-2.5bpw-dense4bpw (esta ficha) | 550B (base) | 1M / 256K segun hardware | FITQ 2.0 2.5/4.0 bpw, 171,82 GiB | MIT | HF, 0 descargas, 0 likes |
| Ling-3.3-flash-FITQ2-2.5bpw | 550B (base) | no disponible | FITQ 2.0 2.5 bpw + backbone FP8, 178,01 GiB | MIT | HF, checkpoint hermano del mismo autor |
| Ling-3.3-flash-EXL3-2.5bpw-dense4bpw | 550B (base) | no disponible | EXL3 2.5 bpw + denso 4.0 bpw | MIT | HF, checkpoint hermano del mismo autor |
| Ling-3.3-flash con FP8 sin perdida + DSpark | 550B (base) | 1M | FP8 | MIT | HF, referencia oficial del modelo base |

Los tres checkpoints hermanos derivan del mismo modelo base y difieren en el esquema de compresion; no hay datos de rendimiento publicados para establecer una comparativa de calidad entre ellos.

## Limitaciones y advertencias

- No existen resultados de benchmarks publicados, por lo que no se puede cuantificar la perdida de calidad frente al modelo base en FP8 o BF16.
- La cuantizacion a 2.5 bits por peso en los expertos enrutados y a 4.0 bits en el backbone denso introduce una degradacion no medida; conviene validar las tareas concretas antes de llevarlo a produccion.
- El checkpoint requiere `custom_code` y ramas especificas del motor TensorFold, lo que limita la portabilidad a otros motores de inferencia convencionales.
- La ventana de 1M de tokens solo esta verificada en 1x Apple M5 Ultra de 512 GB; en 2x DGX Spark se reduce a 256K.
- Los idiomas soportados no estan documentados, por lo que no se puede confirmar un rendimiento multilingue adecuado en castellano.
- Los metadatos del Hub indican 0 descargas y 0 likes: no hay evidencia publica de uso en produccion.
- La licencia MIT se hereda del modelo base y figura tanto en la model card como en los metadatos; aun asi, conviene revisar los terminos del modelo base inclusionAI/Ling-3.3-flash antes de uso comercial.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Ling-3.3-flash-FITQ2-2.5bpw-dense4bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Drafter DSpark: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Checkpoint hermano EXL3: https://huggingface.co/BobClawblaw/Ling-3.3-flash-EXL3-2.5bpw-dense4bpw
- Checkpoint hermano FITQ 2.5 bpw: https://huggingface.co/BobClawblaw/Ling-3.3-flash-FITQ2-2.5bpw
- Informe M5 Ultra 512 GB: https://recipes.c21r.com/target/ling-33-flash-fitq2-2p5bpw-dense4bpw-dspark-m5-ultra-512/20261230-135047-logic/
- Prueba de logica M5 Ultra: https://recipes.c21r.com/logic/ling-33-flash-fitq2-2p5bpw-dense4bpw-dspark-m5-ultra-512/
- Receta GitHub M5 Ultra: https://github.com/cantkow/ling-33-flash-fitq2-2p5bpw-m5-ultra
- Rama del motor para Metal: https://github.com/cantkow/TensorFold/tree/feat/ling33-dense4-metal
- Informe 2x DGX Spark: https://recipes.c21r.com/target/ling-33-flash-fitq2-2p5bpw-dense4bpw-dspark-2x-dgx-spark-roce/20261230-152246-logic/
- Prueba de logica 2x DGX Spark: https://recipes.c21r.com/logic/ling-33-flash-fitq2-2p5bpw-dense4bpw-dspark-2x-dgx-spark-roce/
- Receta GitHub 2x DGX Spark: https://github.com/cantkow/ling-33-flash-fitq2-2p5bpw-2x-dgx-sparks
- Rama del motor para CUDA: https://github.com/cantkow/TensorFold/tree/feat/ling33-dense4-cuda
- Informe oficial FP8: https://recipes.c21r.com/target/ling-33-flash-fp8-2x-m5-ultra-rdma/
- Informe oficial FP8 + DSpark: https://recipes.c21r.com/target/ling-33-flash-fp8-dspark-2x-m5-ultra-rdma/
- Informe de referencia FP8 + DSpark: https://recipes.c21r.com/target/ling-33-flash-fp8-dspark-2x-m5-ultra-rdma/20261225-221526-logic/
- Hub de la familia: https://recipes.c21r.com/models/ling-3-3-flash/
- Demos WebGL2: https://recipes.c21r.com/modalities/demos/
- Voxels 3D: https://recipes.c21r.com/modalities/voxel/
- Juegos 3D Torchlight Depths: https://recipes.c21r.com/modalities/games/
- Pull request del motor TensorFold: https://github.com/ashhart/TensorFold/pull/11922
