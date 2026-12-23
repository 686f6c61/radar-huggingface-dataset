# mradermacher/Experiment28T3q_Ognoexperiment27M7-GGUF

## Resumen

`mradermacher/Experiment28T3q_Ognoexperiment27M7-GGUF` es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base `MaziyarPanahi/Experiment28T3q_Ognoexperiment27M7`, un merge de aproximadamente 7.240 millones de parametros publicado por MaziyarPanahi. El repositorio no introduce un modelo nuevo: su valor es ofrecer versiones cuantizadas en formato GGUF listas para inferencia local con llama.cpp, Ollama o servidores compatibles, cubriendo desde Q2_K (2,8 GB) hasta f16 (14,6 GB).

El modelo base es un merge de tipo text-generation con licencia Apache 2.0 y soporte declarado unicamente para ingles. Al estar empaquetado en GGUF, puede ejecutarse en hardware de consumo (GPU de 8-24 GB o incluso CPU con cuantizaciones bajas), lo que lo hace relevante para desarrolladores que necesitan desplegar un modelo de ~7B en entornos sin infraestructura de datacenter. La informacion publicada no detalla arquitectura interna, datos de entrenamiento ni resultados de benchmarks del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, detalles no publicados) |
| Parametros totales | 7.241.732.096 (~7,24B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base usa Safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base `MaziyarPanahi/Experiment28T3q_Ognoexperiment27M7` mas alla de que es un merge de modelos y que se distribuye con la libreria `transformers`. El tag `merge` indica que fue creado combinando pesos de otros modelos, pero no se especifica que modelos fuente, que metodo de merge (SLERP, TIES, DARE, etc.) ni que hiperparametros se emplearon.

Tampoco hay datos sobre el entrenamiento: numero de tokens, composicion del dataset, uso de RLHF/DPO o innovaciones tecnicas. Las cuantizaciones de mradermacher son estaticas (no hay imatrix/weighted quants disponibles segun la model card) y se generaron con `quantize_version: 2` y `output_tensor_quantised: 1`, lo que indica un proceso de cuantizacion estandar de llama.cpp sin calibracion con datos.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado).
- Modelo de tipo text-generation, apto para completar y continuar prompts.
- Compatible con text-generation-inference (tag `text-generation-inference`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- No se documenta soporte multilingue mas alla del ingles.
- No se documentan capacidades especiales (codigo, matematicas, etc.) en la informacion disponible.

## Casos de uso

- Inferencia local en portatil o estacion de trabajo: usar la cuantizacion Q4_K_M (4,5 GB) con llama.cpp u Ollama para generar texto en ingles sin conexion a internet, aprovechando que cabe en GPU de 8 GB.
- Prototipado rapido de aplicaciones de generacion de texto: cargar el GGUF con llama-cpp-python o Ollama para validar prompts y flujos antes de pasar a un modelo mayor o a un despliegue en produccion.
- Despliegue en servidores sin GPU: emplear Q2_K (2,8 GB) o Q3_K_S (3,3 GB) en CPU con llama.cpp para tareas de generacion de baja latencia y bajo coste, aceptando la perdida de calidad asociada.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes del mismo modelo, lo que permite medir el impacto de la cuantizacion en perplejidad y calidad de salida sobre una misma tarea.
- Integracion en pipelines de text-generation-inference: el tag `text-generation-inference` y `endpoints_compatible` indican que el modelo puede servirse con TGI o endpoints compatibles para generar texto en ingles dentro de un microservicio.
- Base para experimentos de merge: al estar disponible el modelo base en Safetensors, se puede usar como punto de partida para reproducir o comparar merges adicionales con otras combinaciones de pesos.
- Generacion de texto en entornos con restricciones de licencia: al ser Apache 2.0, puede integrarse en productos comerciales sin obligaciones de copyleft, siempre que se respeten las condiciones de atribucion de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano del GGUF y overhead de contexto):
  - Q2_K (2,8 GB): ~3,5-4 GB de VRAM.
  - Q3_K_S (3,3 GB): ~4-4,5 GB.
  - Q4_K_M (4,5 GB): ~5,5-6 GB.
  - Q5_K_M (5,2 GB): ~6-6,5 GB.
  - Q6_K (6,0 GB): ~7-7,5 GB.
  - Q8_0 (7,8 GB): ~8,5-9 GB.
  - f16 (14,6 GB): ~15-16 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q8; A100/H100 solo si se necesita f16 o alto throughput.
- Cabe en GPU de consumo: si, desde una RTX 3060 12 GB (Q8_0) o una RTX 4060 8 GB (Q4_K_M). En GPUs de 6 GB solo caben Q2_K/Q3_K con contexto corto.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (los tags indican compatibilidad), servidores GGUF compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base que permitan una comparativa rigurosa con alternativas de la misma categoria. A modo orientativo, se compara con otros modelos de ~7B en formato GGUF:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Experiment28T3q_Ognoexperiment27M7 (este) | ~7,24B | no disponible | Apache 2.0 | GGUF, Safetensors | Merge sin documentacion tecnica |
| Mistral 7B Instruct | ~7,24B | 32K (segun version) | Apache 2.0 | GGUF, Safetensors | Modelo ampliamente documentado |
| Llama 3.1 8B Instruct | ~8B | 128K | Llama 3.1 Community | GGUF, Safetensors | Requiere aceptar licencia |
| Qwen2.5 7B Instruct | ~7,6B | 128K | Apache 2.0 | GGUF, Safetensors | Multilingue |

La comparativa de rendimiento no esta disponible porque el modelo base no publica resultados de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un merge sin documentacion, no hay analisis de sesgos publicado.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks ni evaluaciones, no se puede estimar su fiabilidad.
- Limitaciones de idioma: solo se declara ingles; el rendimiento en castellano no esta verificado y probablemente sea deficiente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los modelos fuente del merge, ya que la model card no los detalla.
- Cuantizaciones bajas (Q2_K, Q3_K_S) degradan notablemente la calidad; la propia model card marca Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M como "fast, recommended".
- No hay cuantizaciones con imatrix/weighted disponibles, lo que limita la calidad maxima alcanzable en tamanos pequenos.
- El modelo base no documenta contexto, arquitectura ni datos de entrenamiento, lo que dificulta su uso en produccion con garantias.
- El repositorio tiene 137 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion por parte de la comunidad.
- No se documenta soporte de tool calling ni agentes; no debe asumirse en integraciones que lo requieran.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Experiment28T3q_Ognoexperiment27M7-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/Experiment28T3q_Ognoexperiment27M7
- Pagina de descargas del autor: https://hf.tst.eu/model#Experiment28T3q_Ognoexperiment27M7-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
