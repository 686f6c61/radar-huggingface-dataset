# mradermacher/Qwen4-35B-A3B-Unbound-Styletune-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-Styletune-GGUF es una coleccion de cuantizaciones GGUF del modelo base nsrag2030/Qwen4-35B-A3B-Unbound-StyleTune, publicada por mradermacher. Se trata de un merge de la familia Qwen4 en configuracion MoE (35B parametros totales con aproximadamente 3B activos, segun la nomenclatura A3B) orientado a roleplay, escritura creativa y generacion sin filtros ("uncensored"), afinado con un estilo propio ("styletune") y un proceso de "unbound" que elimina restricciones de contenido.

El modelo original procede de la familia Qwen4 y conserva su arquitectura Mixture-of-Experts, lo que permite inferencia con un coste computacional cercano al de un modelo de 3B activos pese a almacenar 56.376.690.560 parametros en pesos completos (metadatos del Hub). Esta ficha cubre exclusivamente la version GGUF distribuida por mradermacher, que incluye cuantizaciones estaticas desde Q2_K hasta Q8_0, ademas de ficheros mmproj para suplemento multimodal.

Su relevancia practica radica en que ofrece un modelo de roleplay y escritura creativa sin censura en formatos GGUF ligeros (25,7-60,4 GB), ejecutables en GPUs de consumo y en CPU con llama.cpp, con una licencia y unos datos de entrenamiento que no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (familia Qwen4, tag qwen4_moe); detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub); la nomenclatura indica 35B-A3B (35B totales, ~3B activos) |
| Parametros activos | ~3B (segun nomenclatura A3B); no disponible en detalle |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers |

## Arquitectura y entrenamiento

El modelo base nsrag2030/Qwen4-35B-A3B-Unbound-StyleTune es un merge de la familia Qwen4 con arquitectura Mixture-of-Experts, identificado por los tags `qwen4_moe`, `merge`, `styletune`, `unbound`, `roleplay`, `creative-writing` y `uncensored`. El sufijo A3B indica que, de los aproximadamente 35B parametros del modelo, solo unos 3B estarian activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas del merge. Los tags sugieren un afinado estilistico ("styletune") y un proceso de eliminacion de restricciones ("unbound"), pero no hay documentacion tecnica al respecto en la informacion proporcionada. La version GGUF de mradermacher es una conversion estatica del modelo base, con cuantizaciones generadas mediante `convert_type: hf` y `quantize_version: 2`.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a roleplay y escritura creativa.
- Generacion de texto sin censura ("uncensored"), segun los tags del modelo.
- Capacidad multimodal: el repo incluye ficheros `mmproj-Q8_0` y `mmproj-f16` como suplemento multimodal, lo que sugiere soporte de vision en el modelo base (no confirmado en la model card).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`.
- Modo de razonamiento ("thinking"): no disponible.

## Casos de uso

- Roleplay conversacional: el modelo esta afinado especificamente para roleplay (`roleplay` tag), por lo que puede mantener personajes y conversaciones multi-turno en ingles con un estilo consistente gracias al "styletune".
- Escritura creativa y narrativa: adecuado para generar ficcion, dialogos y relatos en ingles sin las restricciones de contenido habituales en modelos alineados, lo que resulta util en proyectos editoriales que requieren libertad estilistica.
- Generacion de contenido sin filtros para investigacion: util para estudiar el comportamiento de modelos "uncensored" y comparar respuestas frente a versiones alineadas en tareas de evaluacion de seguridad.
- Prototipado en local con llama.cpp: las cuantizaciones Q4_K_M (36,7 GB) y Q4_K_S (35,3 GB) permiten ejecutar el modelo en estaciones de trabajo con 48 GB de VRAM o en configuraciones CPU+GPU, facilitando experimentos sin infraestructura en la nube.
- Chatbots de personaje en aplicaciones de ocio: integrable mediante endpoints compatibles (`endpoints_compatible` tag) en servicios de chat donde se requiera un personaje con estilo propio y sin censura editorial.
- Experimentos multimodales: si se confirma el soporte de vision a traves de los ficheros mmproj, el modelo podria usarse para descripcion de imagenes o conversaciones con entrada visual en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~25,7 GB; Q3_K_S ~27,9 GB; Q3_K_M ~29,6 GB; Q3_K_L ~31,0 GB; IQ4_XS ~31,8 GB; Q4_K_S ~35,3 GB; Q4_K_M ~36,7 GB; Q5_K_S ~40,8 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB. A estas cifras hay que anadir el overhead de contexto KV cache.
- GPU recomendadas: para Q4_K_M (~36,7 GB) se necesita al menos una GPU de 48 GB (A6000, L40S) o dos GPUs de 24 GB (RTX 4090, RTX 3090) en configuracion tensor-parallel o split. Para Q8_0 (~60,4 GB) se recomienda A100 80 GB, H100 80 GB o dos RTX 4090.
- Cabe en consumer GPU: si, en configuraciones de 24 GB solo con cuantizaciones muy bajas (Q2_K ~25,7 GB queda al limite y requiere offload parcial a CPU); en RTX 4090 (24 GB) no cabe completo en Q4, pero si con offload parcial. En GPUs de 48 GB (RTX 6000 Ada, A6000) cabe Q4_K_M completo.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, y servidores compatibles con GGUF como llama-cpp-python o text-generation-webui. vLLM y TGI no son compatibles directamente con GGUF en todas sus versiones; para vLLM habria que usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con ~3B activos, el throughput esperado es superior al de un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Styletune-GGUF (este) | 56,4B totales (~3B activos) | no disponible | no disponible | GGUF en HF | Roleplay, uncensored, en |
| Qwen4-35B-A3B (base, si existe) | ~35B totales (~3B activos) | no disponible | no disponible | no disponible | Referencia de la familia Qwen4 |
| Modelos densos de ~30-35B en GGUF (p. ej. familia Qwen de 32B) | ~32B | no disponible | no disponible | GGUF en HF | Mayor coste de inferencia al no ser MoE |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la informacion proporcionada no incluye benchmarks ni especificaciones de modelos comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo "uncensored" es probable que reproduzca sesgos y contenido sensible sin filtros, pero no hay informacion oficial.
- Riesgo de alucinacion: no cuantificado; los modelos de roleplay y escritura creativa suelen priorizar coherencia estilistica sobre precision factual.
- Limitaciones de contexto o idioma: solo ingles (`language: en`); la longitud de contexto no esta documentada.
- Restricciones de licencia para uso comercial: la licencia no esta disponible, por lo que no se puede asumir uso comercial permitido; es necesario consultar el modelo base nsrag2030/Qwen4-35B-A3B-Unbound-StyleTune antes de cualquier despliegue productivo.
- Caveats para produccion: el modelo es un merge de terceros con tags "uncensored" y "roleplay", sin documentacion de entrenamiento ni evaluaciones de seguridad; no se recomienda en aplicaciones orientadas al usuario final sin moderacion adicional. La cuantizacion Q3_K_M esta marcada como "lower quality" por el autor. Los ficheros mmproj son suplementos multimodales y su uso requiere confirmar compatibilidad con el runtime.
- El repositorio ocupa 413 GB en total, aunque cada cuantizacion individual es mucho menor; hay que descargar solo el fichero necesario.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Unbound-Styletune-GGUF
- Modelo base: https://huggingface.co/nsrag2030/Qwen4-35B-A3B-Unbound-StyleTune
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Unbound-Styletune-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Unbound-Styletune-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
