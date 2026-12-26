# DevQuasar/zai-org.GLM-5.4-NVFP4

## Resumen

DevQuasar/zai-org.GLM-5.4-NVFP4 es una cuantizacion en formato NVFP4 (ModelOpt) del modelo GLM-5.4 de zai-org, publicada por el usuario DevQuasar el 25 de diciembre de 2026. El checkpoint empaqueta los pesos cuantizados en 60 shards que suman 428,4 GB, con un formato W4A16_NVFP4 (pesos a 4 bits, activaciones en BF16, cuantizacion por grupos de 16 con redondeo RTN sin calibracion) orientado a inferencia en GPU Blackwell (SM12x) con vLLM. La arquitectura interna del repositorio es `glm_loop` y mantiene en BF16 las capas mas sensibles (embeddings, lm_head, router, normas, indexador DSA, puertas de loop y torre de vision), mientras que los expertos enrutados (capas 3-78) y las lineales densas (proyecciones de atencion MLA, expertos compartidos y MLPs de las capas 0-2) se cuantizan.

El modelo base GLM-5.4 es un modelo de lenguaje con atencion MLA y mecanismo DSA (DeepSeek-style sparse attention), capas recurrentes "loop" y una capa MTP (multi-token prediction) usada para decodificacion especulativa. El checkpoint no funciona con vLLM main: requiere el PR abierto #77220 (rama `glm54`) y, en DGX Spark, un mod especifico (`glm54-sm12x`) que corrige la cuantizacion por capa de las capas con loop y la capa MTP.

La relevancia practica es que el repositorio demuestra un despliegue funcional de GLM-5.4 en 4x DGX Spark (GB10, 128 GB por nodo) con tensor parallelism 4 sobre un anillo RDMA de 200G sin switch, alcanzando 262.144 tokens de contexto, hasta 32 peticiones en paralelo y velocidades de decodificacion de ~21,5 tok/s con un solo usuario (12,3 tok/s sin MTP). Es una prueba de concepto de ingenieria mas que una evaluacion de calidad: no se ha ejecutado ningun benchmark de calidad del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm_loop (transformer con capas loop, atencion MLA, DSA sparse attention y capa MTP para decodificacion especulativa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (ModelOpt W4A16_NVFP4, group-16, RTN, sin calibracion, activaciones BF16); capas criticas en BF16; KV cache 4-bit (`nvfp4_ds_mla`) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (60 shards, 428,4 GB) con `config.json` y `hf_quant_config.json` conteniendo el mapa de precision mixta de ModelOpt |

## Arquitectura y entrenamiento

GLM-5.4 utiliza atencion MLA y DSA (un mecanismo de atencion dispersa con indexador) junto con capas recurrentes "loop" que reutilizan bloques del modelo, y una capa MTP (capa 78) empleada para decodificacion especulativa. El checkpoint cuantiza con ModelOpt en formato NVFP4 W4A16: los expertos enrutados (capas 3-78) y las proyecciones densas (MLA, expertos compartidos y MLP de las capas 0-2) se almacenan a 4 bits con grupos de 16 pesos y redondeo RTN sin calibracion, mientras que embeddings, lm_head, router, normas, indexador DSA, puertas de loop y torre de vision se conservan en BF16. La capa MTP esta cuantizada del mismo modo y se incluye en los ficheros principales de pesos.

No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se documenta el numero de parametros del modelo base, su configuracion de expertos ni la dimension exacta de la torre de vision. Se sabe que el checkpoint mantiene una torre de vision en BF16, aunque la receta de despliegue descrita es solo de texto.

## Capacidades

- Generacion de texto conversacional y completado (pipeline `text-generation`, tags `conversational`).
- Razonamiento de multiples pasos soportado estructuralmente por la arquitectura de capas loop y la decodificacion especulativa MTP.
- Generacion de codigo: medido en el despliegue de referencia con ~20,7 tok/s en texto de codigo, superior a prosa (~17,8 tok/s).
- Matematicas: ~22,4 tok/s en tareas de matematicas; el autor indica que se respondieron correctamente prompts cortos de matematicas, codigo y llamadas a herramientas.
- Recuperacion de informacion en contexto largo: 3 hechos ocultos en un prompt de 257K tokens fueron encontrados correctamente; un hecho oculto en un prompt de 4K tambien.
- Soporte de tool calling / function calling: no documentado explicitamente, aunque las pruebas de "tool-call prompts" mencionadas indican funcionamiento basico.
- Capacidades multilingues: no disponible.
- Capacidad especial: modo de razonamiento "thinking" no documentado; decodificacion especulativa MTP integrada (2-7 tokens MTP configurables, 3 por defecto).

## Casos de uso

- **Atencion de contexto masivo (RAG y analisis documental):** con 262.144 tokens de contexto y un KV cache de 264.371 tokens en 4 bits, permite cargar contratos, expedientes o bases de codigo extensas sin troceado agresivo.
- **Agentes conversacionales de largo alcance:** el despliegue de referencia sostiene hasta 32 peticiones concurrentes compartiendo un unico KV cache, adecuado para entornos de demo o equipos internos con carga moderada.
- **Generacion de codigo asistida:** el checkpoint produce ~20,7 tok/s en codigo a un usuario; con 13,9-25,8 tok/s segun concurrencia (1-4 usuarios) es viable para autocompletado y explicacion de codigo en entornos de desarrollo internos.
- **Razonamiento matematico de apoyo:** ~22,4 tok/s en tareas matematicas permiten usar el modelo en herramientas de resolucion guiada de problemas y explicacion paso a paso.
- **Generacion estructurada (JSON):** el mejor rendimiento medido se da en JSON (25,2 tok/s con 1 usuario), lo que lo hace adecuado para extraccion de campos, generacion de salidas validables y pipelines de datos estructurados.
- **Laboratorio de inferencia en GPU Blackwell:** el checkpoint sirve como referencia para experimentar con ModelOpt NVFP4, TP=4 sobre RDMA y kernels de atencion dispersa en SM12x, antes de que vLLM main integre GLM-5.4.
- **Investigacion de decodificacion especulativa:** la capa MTP cuantizada permita estudiar el impacto del numero de tokens MTP en throughput (de 12,3 tok/s sin MTP a ~21,5 tok/s con 3 tokens MTP).

## Benchmarks y rendimiento

El autor no ha publicado benchmarks de calidad (MMLU, HumanEval, GSM8K u otros). Los unicos datos medidos son de rendimiento de inferencia en 4x DGX Spark, contexto de 262.144 tokens, con 3 tokens MTP por defecto salvo indicacion:

| Usuarios | Por usuario | Total | Primer token |
|---:|---:|---:|---:|
| 1 | 13,9 tok/s | 12,8 tok/s | 1,6 s |
| 2 | 10,8 tok/s | 19,2 tok/s | 2,4 s |
| 4 | 7,4 tok/s | 25,8 tok/s | 3,9 s |
| 8 | 5,5 tok/s | 36,6 tok/s | 7,2 s |
| 16 | 3,7 tok/s | 47,1 tok/s | 12,8 s |
| 32 | 2,6 tok/s | 62,2 tok/s | 24,4 s |

| Uso | Velocidad media |
|---|---:|
| 1 usuario, general | ~21,5 tok/s |
| 1 usuario, prosa | 17,8 tok/s |
| 1 usuario, codigo | 20,7 tok/s |
| 1 usuario, matematicas | 22,4 tok/s |
| 1 usuario, JSON | 25,2 tok/s |
| 1 usuario, sin MTP | 12,3 tok/s |
| Tiempo al primer token (prompt corto) | ~0,5-1,5 s |
| Tiempo al primer token (4K tokens) | ~12 s |
| Tiempo al primer token (257K tokens) | ~13 min |

## Requisitos de hardware

- **VRAM / memoria:** pesos cuantizados ~102 GiB por nodo en el despliegue de 4x DGX Spark (4 nodos GB10 de 128 GB), con 4,0 GiB libres en el peor momento con 32 usuarios en el nodo principal y 5,4 GiB o mas en los demas. El repositorio pesa 871 GB en total (60 shards de safetensors que suman 428,4 GB de pesos cuantizados).
- **GPU recomendadas:** solo Blackwell (SM12x). Se documenta especificamente 4x DGX Spark (GB10) con tensor parallelism 4 y anillo RDMA de 200G sin switch.
- **Cabe en consumer GPU:** no, con los datos disponibles; 428,4 GB de pesos en NVFP4 exigen cluster multi-GPU.
- **Opciones de despliegue:** vLLM con el PR #77220 (rama `glm54`, commit `f7cfc345`, imagen `devquasarai/vllm-glm54-dgx-spark:pr77220-f7cfc345-sm121`) y el mod `glm54-sm12x`, que es obligatorio porque los kernels de atencion dispersa del PR no soportan Spark y necesita correcciones para la cuantizacion por capa de las capas con loop y la capa MTP. Receta: `glm-5.4-nvfp4-tp4-ring.yaml` en `spark-vllm-recipes` con `spark-vllm-docker`. No se documenta soporte en llama.cpp, Ollama ni TGI.
- **Latencia y throughput:** ~21,5 tok/s a un usuario (12,3 sin MTP); hasta 62,2 tok/s agregados con 32 usuarios; tiempo al primer token de 0,5-1,5 s en prompts cortos, ~12 s a 4K tokens y ~13 min a 257K. Arranque ~6 minutos.
- **Memoria de KV:** 264.371 tokens de KV cache en 4 bits (`nvfp4_ds_mla`) repartidos entre los 4 nodos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DevQuasar/zai-org.GLM-5.4-NVFP4 | no disponible | 262.144 | ~21,5 tok/s (4x Spark, 1 usuario) | no disponible | Hugging Face (4 descargas, 0 likes) + imagen Docker y receta |
| zai-org/GLM-5.4-BF16 (base) | no disponible | no disponible en esta ficha | sin cuantizar; requiere hardware mayor | no disponible | Hugging Face como modelo base |
| zai-org/GLM-5.4 | no disponible | no disponible en esta ficha | no disponible | no disponible | Hugging Face como modelo base |
| tonyd2wild/glm-5.4-int4-int8mix-4x-dgx-spark (kernels) | no disponible | no disponible | no disponible | Apache-2.0 | GitHub (solo kernels de atencion para Spark) |

El repositorio compara implicitamente contra el BF16 (sin cuantizar) y contra el checkpoint INT4/INT8 mixto de Spark del que toma los kernels de atencion, pero no se publican comparativas de rendimiento o calidad entre ellos. Para modelos similares de otros proveedores no hay datos en la informacion disponible.

## Limitaciones y advertencias

- **Soporte experimental:** no funciona con vLLM main; requiere el PR abierto #77220 y, en DGX Spark, el mod `glm54-sm12x`. El riesgo de rotura con cambios upstream es alto.
- **Solo texto en la receta de despliegue:** aunque la torre de vision se conserva en BF16, la receta descrita es solo de texto.
- **Sin evaluacion de calidad:** el autor declara explicitamente que no se ha ejecutado ningun benchmark de calidad; las pruebas realizadas son cualitativas (prompts cortos de matematicas, codigo, llamadas a herramientas y busqueda de hechos ocultos).
- **Licencia no disponible:** no se especifica la licencia del checkpoint ni la del modelo base, por lo que el uso comercial queda sin garantia legal.
- **Idiomas no disponibles:** no se documenta que idiomas soporta el modelo.
- **Rendimiento muy dependiente del contexto:** el tiempo al primer token crece de forma severa con el prompt (de 0,5-1,5 s a ~13 min entre prompts cortos y 257K tokens).
- **Latencia en concurrencia:** a 32 usuarios el rendimiento por usuario baja a 2,6 tok/s, insuficiente para interaccion fluida.
- **Memoria muy ajustada:** con 32 usuarios solo quedan 4,0 GiB libres en el nodo principal; margen reducido para picos de KV cache.
- **Riesgo de alucinacion:** no cuantificado; dado que no hay benchmarks de calidad no hay base para estimarlo.
- **Sesgos:** no disponibles.
- **Sensibilidad a la cuantizacion:** la cuantizacion RTN sin calibracion en expertos enrutados y MLPs densos puede degradar la calidad respecto al BF16, algo no medido en este repo.
- **Trazabilidad del repositorio:** renombrado desde `zai-org.GLM-5.4-BF16-NVFP4` el 25 de diciembre de 2026; enlaces antiguos redirigen. El recuento de descargas (4) y likes (0) indican un uso temprano muy bajo.

## Enlaces

- Hugging Face: https://huggingface.co/DevQuasar/zai-org.GLM-5.4-NVFP4
- Modelo base BF16: https://huggingface.co/zai-org/GLM-5.4-BF16
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- PR de vLLM: https://github.com/vllm-project/vllm/pull/77220
- Receta de despliegue: https://github.com/devquasar-ai/spark-vllm-recipes/blob/main/recipes/4x-spark-cluster/glm-5.4-nvfp4-tp4-ring.yaml
- Repositorio de recetas: https://github.com/devquasar-ai/spark-vllm-recipes
- spark-vllm-docker: https://github.com/eugr/spark-vllm-docker
- Imagen Docker: https://hub.docker.com/r/devquasarai/vllm-glm54-dgx-spark
- Kernels de atencion para Spark: https://github.com/tonyd2wild/glm-5.4-int4-int8mix-4x-dgx-spark
- Web del autor: https://devquasar.com
