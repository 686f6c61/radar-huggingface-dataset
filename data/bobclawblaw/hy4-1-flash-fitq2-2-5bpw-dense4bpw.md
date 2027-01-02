# BobClawblaw/Hy4.1-flash-FITQ2-2.5bpw-dense4bpw

## Resumen

Hy4.1-flash (FITQ 2.0 2.5 bpw `fq2p5`, Universal 4-Bit Backbone `dense4bpw`, `86.76 GiB`) es una cuantizacion del modelo `tencent/Hy4.1-flash` publicada por el usuario `BobClawblaw`. Se trata de un checkpoint derivado del modelo oficial (revision de pesos `e08355106a42`) que combina expertos MoE ruteados comprimidos a 2,5 bits por peso con un backbone denso de 4 bits y tablas Engram tambien de 4 bits.

El modelo base es un MoE de 220,26B de parametros totales con 42 capas que mezcla atencion MLA deslizante/dispersa (sliding/sparse), LatentMoE de 512 expertos con top-16, cuatro tablas Engram y un drafter DFly2.1 de 5 capas integrado, ademas de una torre de vision SigLIP2 ViT de 27 capas. La cuantizacion busca hacer viable la inferencia en un unico Apple M5 Ultra de 256 GB, en un unico NVIDIA DGX Spark de 128 GB o en dos DGX Spark con tensor parallel y RoCE.

Es relevante ahora porque demuestra que un modelo de la categoria de 220B con soporte de vision y decodificacion especulativa puede ejecutarse en hardware de escritorio de gama alta y en nodos DGX Spark con contexto de 128K, sin recurrir a BF16. El checkpoint se distribuye como un unico archivo de descarga de `86,76 GiB`, con metadatos firmados criptograficamente (`fitq_manifest.json`) para los tensores MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida: 42 capas de atencion MLA deslizante/dispersa + LatentMoE (512 expertos, top-16) + 4 tablas Engram + drafter DFly2.1 de 5 capas + torre de vision SigLIP2 ViT de 27 capas |
| Parametros totales | 220,26B (modelo base); el repo cuantizado no declara un recuento de parametros propio |
| Parametros activos | no disponible (la model card indica top-16 sobre 512 expertos, sin cifra de parametros activos) |
| Longitud de contexto | 131.072 tokens (128K), segun las recipes verificadas |
| Tipos de cuantizacion | FITQ 2.0 2,5 bpw (`fq2p5`, trellis) en los expertos MoE ruteados; MLX affine de 4 bits (`group_size=64`) en capa densa 0, atencion MLA/dispersa, expertos compartidos, `embed_tokens`, `lm_head` y drafter; MLX affine de 4 bits (`group_size=32`) en las 4 tablas Engram; torre de vision SigLIP2 ViT en BF16 sin perdida |
| Idiomas soportados | no disponible |
| Licencia | `tencent-hy-1.0` (etiquetada como `other` en el repo) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base `tencent/Hy4.1-flash` declara 220,26B de parametros totales en 42 capas, con una arquitectura MoE que combina atencion MLA deslizante y dispersa (sliding/sparse) con LatentMoE de 512 expertos por capa y top-16 por token. A esas capas se anaden cuatro tablas Engram, un drafter DFly2.1 integrado de 5 capas para decodificacion especulativa y una torre de vision SigLIP2 ViT de 27 capas, lo que habilita el pipeline image-text-to-text.

Esta ficha corresponde a la cuantizacion, no al entrenamiento: no se dispone de informacion sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica del checkpoint es la mezcla de precisiones: los 41 modulos MoE con expertos ruteados (512 expertos por capa) se comprimen con FITQ 2.0 a 2,5 bpw mediante cuantizacion trellis con manifiesto firmado criptograficamente, mientras que las capas sensibles (capa densa 0, atencion, expertos compartidos, embeddings, `lm_head` y drafter) se mantienen en 4 bits MLX affine con `group_size=64`. Las tablas Engram usan 4 bits con `group_size=32` y ocupan `36,88 GiB`. La torre SigLIP2 ViT queda en BF16 sin cuantizacion.

## Capacidades

- Generacion de texto conversacional con pipeline `image-text-to-text` y soporte multimodal imagen-texto mediante la torre SigLIP2 ViT.
- Razonamiento y respuesta a preguntas, evaluado en las recipes de referencia con una prueba de logica de 10 preguntas.
- Decodificacion especulativa nativa mediante el drafter DFly2.1 de 5 capas integrado en el checkpoint.
- Contexto extendido de 131.072 tokens, con espacio de prompt cache en configuraciones de memoria concreta.
- Cuantizacion con manifiesto firmado (`fitq_manifest.json`) para verificacion de integridad de los tensores MoE.
- Etiquetas think: la model card no detalla modo de razonamiento explicito, por lo que no se confirma su disponibilidad.
- Tool calling, function calling y uso en agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repo no declara lista de idiomas.

## Casos de uso

- Inferencia de un MoE de 220B en un unico equipo de escritorio: con `86,76 GiB` de descarga y `54,8 GiB` de memoria wired en un Apple M5 Ultra de 256 GB, el modelo permite servir generacion de texto multimodal en local sin GPU dedicada ni cluster.
- Servicio conversacional multimodal en un nodo DGX Spark de 128 GB: el reparto `59,52 GiB` de modelo mas `36,88 GiB` de Engram residente deja `15 GiB` disponibles sin swap, suficiente para atender peticiones image-text-to-text con 131K de contexto en un unico nodo.
- Despliegue escalado con tensor parallel y RoCE en 2x DGX Spark: la configuracion TP=2 reparte `33,13 GiB` de modelo y `18,44 GiB` de Engram por rank, lo que reduce la memoria por nodo y facilita servir cargas concurrentes largas.
- Analisis de documentos e imagenes largos: el contexto de 131.072 tokens permite cargar manuales, informes o paginas escaneadas como entrada de imagen-texto y mantener conversaciones multi-turno extensas sobre ese material.
- Evaluacion de cuantizaciones y comparativas de precisión: el repo aporta recipes reproducibles y dossiers en vivo para 1x M5 Ultra, 1x DGX Spark y 2x DGX Spark, utiles para investigadores que miden el impacto de `fq2p5` frente al baseline BF16 sin perdida.
- Generacion asistida con decodificacion especulativa en entornos de baja concurrencia: el drafter DFly2.1 integrado acelera la generacion en Metal y CUDA, y la recipe de referencia en BF16 reporta 24,1 tok/s con decodificacion especulativa y prefill de 2.007 en 4x DGX Spark.
- Despliegue en Apple Silicon con Metal 4 NAX: la receta para M5 Ultra 256 GB cubre carga, cache de prompt y ejecucion con 4-bit DFly2.1, un escenario orientado a estaciones de trabajo de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card si incluye metricas de ejecucion y memoria de las recipes verificadas:

| Metrica | 1x Apple M5 Ultra 256 GB (Metal 4 NAX + DFly2.1) | 1x DGX Spark 128 GB (CUDA SM12.1 TP=1 + DFly2.1) | 2x DGX Spark 128 GB (CUDA SM12.1 TP=2 RoCE + DFly2.1) |
|---|---|---|---|
| Memoria | `54,8 GiB` wired, `82,5 GiB` de cache de prompt | `59,52 GiB` modelo + `36,88 GiB` Engram residente (`15 GiB` disponibles, `0` swap) | `33,13 GiB` modelo + `18,44 GiB` Engram por rank |
| Contexto | 131.072 tokens | 131.072 tokens | 131.072 tokens |
| Carga | `27,9 s` | no disponible | no disponible |
| KV cache (131K) | no disponible | `1,78 GiB` | no disponible |

Como referencia del baseline BF16 sin perdida, la recipe de 4x DGX Spark TP=4 RoCE con DFly2.1 reporta 24,1 tok/s con decodificacion especulativa, 30,4/30,6 en la prueba de logica y prefill de 2.007.

## Requisitos de hardware

- VRAM/memoria necesaria: descarga unica de `86,76 GiB`. En Apple Silicon, `54,8 GiB` wired y `82,5 GiB` de espacio de cache de prompt en un M5 Ultra de 256 GB. En 1x DGX Spark de 128 GB, `59,52 GiB` de modelo mas `36,88 GiB` de Engram residente. En 2x DGX Spark TP=2, `33,13 GiB` de modelo y `18,44 GiB` de Engram por rank.
- GPU recomendadas: Apple M5 Ultra de 256 GB (Metal 4 NAX), NVIDIA DGX Spark de 128 GB (GB10, CUDA SM12.1), y configuraciones 2x DGX Spark con RoCE para tensor parallel. El baseline BF16 requiere 1x M5 Ultra de 512 GB o 4x DGX Spark TP=4.
- Cabe en GPU de consumo: no disponible. Las recipes verificadas solo cubren M5 Ultra y DGX Spark; no hay configuracion probada para RTX 4090 ni tarjetas consumer.
- Opciones de despliegue: motor TensorFold (commit `6da6599eee` en la rama `feat/hy41-quant-3bpw-dense6bpw`), con soporte Metal y CUDA; las recipes de GitHub (`cantkow/hy41-flash-fitq2-2p5bpw-m5-ultra` y `cantkow/hy41-flash-fitq2-2p5bpw-dgx-spark`) documentan la puesta en marcha. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el unico dato publicado para BF16 es de 24,1 tok/s con decodificacion especulativa y prefill de 2.007 en 4x DGX Spark; para el checkpoint cuantizado no se publican cifras de tok/s. En M5 Ultra se reporta `27,9 s` de carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash FITQ 2.0 2.5 bpw `dense4bpw` (esta ficha) | 220,26B totales (base) | 131.072 | FITQ 2,5 bpw en MoE + 4-bit affine en backbone y Engram + BF16 en ViT | `tencent-hy-1.0` | Hugging Face, `86,76 GiB` |
| Hy4.1-flash EXL3 2.5 bpw `dense4bpw` (`BobClawblaw`) | 220,26B totales (base) | no disponible | EXL3 2,5 bpw con backbone `dense4bpw` | `tencent-hy-1.0` | Hugging Face, formato hermano |
| `tencent/Hy4.1-flash` (oficial, lossless BF16) | 220,26B totales | 131.072 | BF16 sin perdida | `tencent-hy-1.0` | Hugging Face |
| Alternativas de terceros de 220B con vision y 128K | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica alternativa directamente comparable que aparece en la informacion disponible es el formato hermano EXL3 2,5 bpw `dense4bpw` del mismo autor, orientado a la misma huella de 2,5 bpw, y el modelo oficial BF16 como referencia de precision. No se compara con otros modelos de la misma categoria de terceros porque no hay datos en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: no hay datos publicados de evaluacion factual ni de tasas de alucinacion; el riesgo debe asumirse como el de un modelo generativo sin informacion de calibracion.
- Sesgos: no se documentan sesgos conocidos en la model card.
- Idiomas: la lista de idiomas soportados no esta disponible en el repo, por lo que no se puede garantizar cobertura multilingue.
- Restricciones de licencia: la licencia `tencent-hy-1.0` (etiquetada como `other`) condiciona el uso comercial; debe revisarse el archivo `LICENSE` adjunto antes de desplegar en produccion. El reparto por terceros de este checkpoint cuantizado puede tener condiciones adicionales.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- Alcance de hardware limitado: la cuantizacion no tiene pruebas publicadas en GPU consumer; las recipes verificadas son exclusivamente Apple M5 Ultra y DGX Spark.
- Integridad: los tensores MoE van acompanados de `fitq_manifest.json` firmado criptograficamente, pero la verificacion depende de la herramienta TensorFold y de la revision de pesos fijada (`76dcb64604b2f0fcf7919ae0c0bf37593dfb931d`).
- La cuantizacion a 2,5 bpw puede degradar el rendimiento en tareas de razonamiento y codigo respecto al BF16 sin perdida; no se publican metricas comparativas de calidad.
- El modelo requiere motor especifico (TensorFold y ramas concretas citadas en la model card); herramientas genericas de inferencia no estan validadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BobClawblaw/Hy4.1-flash-FITQ2-2.5bpw-dense4bpw
- Modelo base oficial: https://huggingface.co/tencent/Hy4.1-flash
- Formato hermano EXL3 2.5 bpw `dense4bpw`: https://huggingface.co/BobClawblaw/Hy4.1-flash-EXL3-2.5bpw-dense4bpw
- Dossier M5 Ultra 256 GB: https://recipes.c21r.com/target/hy41-flash-fitq2-2p5bpw-dense4bpw-m5-ultra-256/20261230-015315-logic/
- Dossier 1x DGX Spark: https://recipes.c21r.com/target/hy41-flash-fitq2-2p5bpw-dense4bpw-1x-dgx-spark/20261230-004150-logic/
- Dossier 2x DGX Spark RoCE: https://recipes.c21r.com/target/hy41-flash-fitq2-2p5bpw-dense4bpw-2x-dgx-spark-roce/20261230-012547-logic/
- Reporte BF16 M5 Ultra 512 GB: https://recipes.c21r.com/target/hy41-flash-bf16-m5-ultra-512/
- Reporte BF16 4x DGX Spark RoCE: https://recipes.c21r.com/target/hy41-flash-bf16-4x-dgx-spark-roce/20261230-095049-logic/
- Prueba de logica 10 preguntas (M5 Ultra): https://recipes.c21r.com/logic/hy41-flash-fitq2-2p5bpw-dense4bpw-m5-ultra-256/
- Prueba de logica 10 preguntas (1x DGX Spark): https://recipes.c21r.com/logic/hy41-flash-fitq2-2p5bpw-dense4bpw-1x-dgx-spark/
- Prueba de logica 10 preguntas (2x DGX Spark): https://recipes.c21r.com/logic/hy41-flash-fitq2-2p5bpw-dense4bpw-2x-dgx-spark-roce/
- Receta GitHub M5 Ultra: https://github.com/cantkow/hy41-flash-fitq2-2p5bpw-m5-ultra
- Receta GitHub DGX Spark: https://github.com/cantkow/hy41-flash-fitq2-2p5bpw-dgx-spark
- Motor TensorFold (rama de cuantizacion): https://github.com/cantkow/TensorFold/tree/feat/hy41-quant-3bpw-dense6bpw
- PR #12519 (Hy4 Tool Grammar): https://github.com/ashhart/TensorFold/pull/12519
- PR #12520 (Lossless BF16 Metal): https://github.com/ashhart/TensorFold/pull/12520
- PR #12521 (Lossless BF16 CUDA): https://github.com/ashhart/TensorFold/pull/12521
- PR #12645 (CUDA DFly2.1): https://github.com/ashhart/TensorFold/pull/12645
- PR #12646 (Metal Quant): https://github.com/ashhart/TensorFold/pull/12646
- PR #12647 (CUDA Quant): https://github.com/ashhart/TensorFold/pull/12647
