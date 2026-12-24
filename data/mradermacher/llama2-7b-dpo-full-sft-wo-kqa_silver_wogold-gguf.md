# mradermacher/llama2-7b-dpo-full-sft-wo-kqa_silver_wogold-GGUF

## Resumen

`mradermacher/llama2-7b-dpo-full-sft-wo-kqa_silver_wogold-GGUF` es una coleccion de cuantizaciones estaticas en formato GGUF del modelo `Minbyul/llama2-7b-dpo-full-sft-wo-kqa_silver_wogold`, un ajuste de Llama 2 de 7B parametros entrenado con DPO (Direct Preference Optimization) sobre el dataset `HuggingFaceH4/ultrafeedback_binarized`. Lo publica el usuario mradermacher, conocido por convertir a GGUF modelos del Hub para su uso con llama.cpp y Ollama.

El modelo base parte de la arquitectura Llama 2 (transformer decoder-only denso) con 6.738.415.616 parametros, un vocabulario de 32.000 tokens y una ventana de contexto nominal de 4096 tokens. El ajuste de alineacion se realiza en dos fases: SFT (supervised fine-tuning) completa seguida de DPO, como indican las etiquetas `alignment-handbook`, `trl` y `dpo` de la model card.

La relevancia de esta ficha es practica: ofrece una via sencilla de ejecutar un Llama 2 de 7B alineado por preferencias en hardware consumer (desde 4 GB de VRAM con cuantizacion Q4_K_S), aunque con un alcance muy limitado (solo ingles, sin benchmarks publicados y con licencia no declarada en el Hub). El repositorio GGUF ocupa 59,6 GB por incluir todas las variantes de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (Llama 2 base: 4096 tokens) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas) y safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un Llama 2 de 7B parametros con arquitectura transformer decoder-only densa. Sobre ese checkpoint se aplica un pipeline de alineacion en dos etapas: primero un SFT completo (la etiqueta `full-sft` del nombre) y despues DPO, entrenado con la libreria TRL y el flujo de `alignment-handbook`. El dataset de preferencias usado es `HuggingFaceH4/ultrafeedback_binarized`, que contiene pares de respuestas elegidas y rechazadas derivadas de UltraFeedback.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset de SFT, hiperparametros, ni detalles sobre el significado de los sufijos `wo-kqa_silver_wogold` mas alla de lo que sugiere el nombre (posiblemente ablaciones sobre categorias KQA y variantes de dataset silver/gold). El autor de las cuantizaciones senala que no hay cuantizaciones con imatrix o ponderadas disponibles por su parte en el momento de la publicacion.

## Capacidades

- Generacion de texto en ingles con ajuste por preferencias (DPO) que favorece respuestas mas alineadas con las preferencias humanas anotadas en UltraFeedback.
- Razonamiento basico y respuesta a instrucciones tras la fase de SFT y DPO.
- Generacion de codigo y matematicas a nivel de un modelo de 7B de la familia Llama 2; no hay evaluaciones cuantitativas publicadas.
- Capacidades multilingues limitadas: la model card declara unicamente ingles.
- Soporte de tool calling y function calling: no disponible de forma nativa en Llama 2 sin plantillas externas.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales en ingles: el modelo puede gestionar dialogos de varios turnos dentro de su ventana de contexto, con cuantizaciones Q4_K_S (4,0 GB) que caben en una GPU consumer de gama media.
- Experimentacion con pipelines de DPO: util como referencia para reproducir el flujo SFT + DPO de `alignment-handbook` y comparar ablaciones (el nombre del modelo sugiere estudios sobre categorias del dataset).
- Investigacion academica sobre alineacion: sirve para evaluar el efecto del DPO sobre un Llama 2 de 7B con un dataset publico estandarizado (`ultrafeedback_binarized`).
- Despliegue local en CPU o portatil: las cuantizaciones Q2_K (2,6 GB) y Q3_K_S (3,0 GB) permiten inferencia en equipos sin GPU dedicada mediante llama.cpp.
- Generacion de texto offline en entornos aislados: al ser un GGUF autocontenido, se puede ejecutar sin conexion con llama.cpp u Ollama en estaciones de trabajo.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de la misma escala (Q2_K a f16), por lo que es util para medir el trade-off calidad/tamano/perplejidad en un modelo alineado por DPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB para Q4_K_S, 4,5 GB para Q5_K_M y 6,5-7,5 GB para Q8_0, anadiendo ~0,5-1,5 GB de overhead para el contexto KV cache segun longitud de secuencia.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060 8GB, RTX 4060 Ti 16GB, RTX 4070, RTX 4090); para mayor throughput, A100 o H100 con vLLM si se convierte a safetensors.
- Cabe en GPU consumer: si, ampliamente. Q4_K_S funciona en GPUs con 4-6 GB (GTX 1650 Super 6GB, RTX 3050 6GB, portatiles con 6GB).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui (todos via GGUF); vLLM y TGI requieren convertir a safetensors o cargar el modelo base.
- Latencia y throughput estimados: no disponible. Cualitativamente, un 7B en Q4_K_S de los comentarios del autor como "fast, recommended" suele dar 30-60 tokens/s en RTX 4060 Ti y 5-10 tokens/s en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| llama2-7b-dpo-full-sft-wo-kqa_silver_wogold (este) | 6,74B | 4096 (Llama 2) | No disponible | GGUF en HF | Ajuste DPO sobre Ultrafeedback; solo ingles |
| Llama 2 7B Chat | 6,74B | 4096 | Llama 2 Community | Amplia | Baseline oficial de Meta, RLHF |
| Mistral 7B Instruct v0.2 | 7,24B | 32K | Apache 2.0 | Amplia | Contexto 8x mayor, licencia permisiva |
| Zephyr 7B Beta | 7,24B | 32768 | MIT | Amplia | DPO sobre Mistral, referencia en alineacion por DPO |

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de Llama 2 y los del dataset UltraFeedback (anotaciones en ingles, sesgo hacia estilos de respuesta favorables en ese dataset).
- Riesgo de alucinacion: similar a cualquier 7B sin grounding; el ajuste por DPO no elimina el riesgo y puede, en algunos casos, reforzar respuestas seguras pero incorrectas.
- Limitaciones de contexto o idioma: model card declara solo ingles; el contexto efectivo heredado de Llama 2 es 4096 tokens, insuficiente para documentos largos sin estrategias RAG.
- Restricciones de licencia para uso comercial: la licencia no esta declarada en el Hub para este GGUF, y el modelo base tampoco la especifica en la informacion proporcionada. Sin una licencia explicita, no se recomienda uso comercial en produccion.
- El nombre del modelo (`wo-kqa_silver_wogold`) sugiere ablaciones que no estan documentadas; sin informacion tecnica detallada del autor original no se pueden evaluar sus diferencias respecto a otros Llama 2 DPO.
- No hay datos de rendimiento ni benchmarks publicados; cualquier eleccion basada en este modelo deberia ir precedida de una evaluacion propia.
- El repositorio GGUF ocupa 59,6 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/llama2-7b-dpo-full-sft-wo-kqa_silver_wogold-GGUF
- Modelo base: https://huggingface.co/Minbyul/llama2-7b-dpo-full-sft-wo-kqa_silver_wogold
- Pagina de vision general del autor: https://hf.tst.eu/model#llama2-7b-dpo-full-sft-wo-kqa_silver_wogold-GGUF
- Guia de uso de GGUF (ejemplo de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes y FAQ del cuantizador: https://huggingface.co/mradermacher/model_requests
- Grafica de perplejidad entre cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Proyecto alignment-handbook: https://github.com/huggingface/alignment-handbook
- Libreria TRL: https://github.com/huggingface/trl
- Dataset UltraFeedback binario: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- nethype GmbH (patrocinador del cuantizador): https://www.nethype.de/
