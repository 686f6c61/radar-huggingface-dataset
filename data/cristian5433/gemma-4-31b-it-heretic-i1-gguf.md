# cristian5433/gemma-4-31B-it-heretic-i1-GGUF

## Resumen

`cristian5433/gemma-4-31B-it-heretic-i1-GGUF` es un conjunto de cuantizaciones GGUF en formato imatrix del modelo `coder3101/gemma-4-31B-it-heretic`, una variante "abliterated" o "decensored" de Gemma 4 de 31B en su version instruct. El modelo base deriva de la familia Gemma 4 de Google, pero ha sido modificado para eliminar los mecanismos de rechazo (refusal) tipicos de los modelos alineados, de ahi las etiquetas `heretic`, `uncensored` y `abliterated`.

El repositorio lo publica el usuario `cristian5433` y contiene cuantizaciones generadas con la herramienta de cuantizacion de `mradermacher` a partir del modelo base en precision completa. Los pesos suman aproximadamente 30.700 millones de parametros, lo que lo situa en la categoria de modelos densos de ~31B. El repositorio ocupa 334,8 GB e incluye mas de veinte variantes de cuantizacion, desde IQ1_S (7,3 GB) hasta Q6_K (25,3 GB).

Es relevante para desarrolladores que necesitan desplegar localmente un modelo de 31B con capacidades conversacionales y sin filtros de contenido, especialmente en entornos de investigacion, generacion creativa sin restricciones o evaluacion de comportamientos de modelos sin alineacion. El modelo base es multimodal (se menciona como "vision model" y se remite a ficheros mmproj en el repositorio estatico).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4, no disponible el detalle exacto) |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas en formato i1/imatrix) |
| Idiomas soportados | en (segun metadatos del Hub) |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix) |

## Arquitectura y entrenamiento

El modelo es una variante modificada de Gemma 4 de 31B en version instruct. La arquitectura subyacente es la de la familia Gemma 4 de Google, un transformer denso de aproximadamente 30,7B de parametros. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones de atencion, mecanismos de atencion (lineal o completa) ni sobre la ventana de contexto nativa.

El proceso de "abliteration" (etiquetado como `heretic` y `ara`) consiste en identificar y modificar las direcciones de activacion asociadas al rechazo de peticiones, de modo que el modelo deje de negarse a responder a ciertos prompts. No se documenta en la model card el dataset utilizado para el proceso de abliteracion, el numero de tokens de entrenamiento original de Gemma 4, ni si hubo fases de RLHF o DPO posteriores. Las cuantizaciones i1/imatrix se generan con la herramienta de cuantizacion de `mradermacher` usando un fichero imatrix (0,1 GB) para calibrar la importancia de cada tensor.

## Capacidades

- Generacion de texto conversacional en ingles, con comportamiento instruct.
- Capacidades multimodales (vision): la model card indica que es un "vision model" y que los ficheros mmproj estan en el repositorio estatico de `mradermacher`.
- Ausencia de mecanismos de rechazo (abliterated/decensored): responde a prompts que los modelos alineados rechazarian.
- Razonamiento multi-turno y conversacional (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Generacion creativa sin restricciones: el modelo permite explorar narrativa, guiones o contenido que los modelos alineados rechazarian por politicas de contenido. Util en investigacion sobre alineacion y evaluacion de sesgos.
- Investigacion en seguridad de IA: permite estudiar el comportamiento de un modelo sin refusal para comparar con su version alineada y medir el impacto de la abliteration en capacidades y sesgos.
- Despliegue local en estacion de trabajo: las cuantizaciones Q4_K_M (18,8 GB) o Q5_K_M (21,9 GB) permiten ejecutar un modelo de 31B en GPUs consumer de 24 GB (RTX 4090) o en configuraciones con offload a CPU via llama.cpp.
- Evaluacion de cuantizaciones: el repositorio incluye mas de veinte variantes, lo que permite comparar calidad y velocidad entre IQ1 y Q6_K en un mismo modelo base.
- Procesamiento de imagenes con el fichero mmproj: al ser un modelo de vision, puede usarse para descripcion de imagenes o tareas multimodales, siempre que se descargue el mmproj del repositorio estatico.
- Servidor de inferencia compatible con OpenAI: la etiqueta `endpoints_compatible` sugiere que puede servirse con herramientas tipo llama.cpp server o vLLM (para GGUF) y exponerse como endpoint compatible con la API de OpenAI.
- Fine-tuning o adaptacion: al estar bajo licencia apache-2.0 (con enlace a la licencia de Gemma 4), puede usarse como base para adaptaciones, aunque conviene revisar los terminos de Gemma 4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos, sin overhead de contexto):
  - IQ1_S: ~7,3 GB
  - IQ2_M: ~11,0 GB
  - IQ3_S: ~13,9 GB
  - IQ4_XS: ~16,8 GB
  - Q4_K_M: ~18,8 GB
  - Q5_K_M: ~21,9 GB
  - Q6_K: ~25,3 GB
- GPU recomendadas: A100 40/80 GB, H100 80 GB para precision alta o contexto largo; RTX 4090 (24 GB) para Q4_K_M o Q5_K_M con contexto moderado; RTX 3090 (24 GB) equivalente.
- Cabe en GPU consumer: si, en GPUs de 24 GB con cuantizaciones Q4_K_M o inferiores; las cuantizaciones Q5_K_M y Q6_K pueden requerir offload parcial a CPU o GPUs de 32 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, y servidores compatibles con GGUF (llama.cpp server). Para vLLM o TGI seria necesario usar el modelo base en safetensors, no las cuantizaciones GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| cristian5433/gemma-4-31B-it-heretic-i1-GGUF | ~30,7B | no disponible | apache-2.0 (enlace Gemma 4) | GGUF i1/imatrix | Variante abliterated, multimodal |
| coder3101/gemma-4-31B-it-heretic | ~30,7B | no disponible | no disponible | safetensors (base) | Modelo base sin cuantizar |
| mradermacher/gemma-4-31B-it-heretic-GGUF | ~30,7B | no disponible | no disponible | GGUF estatico | Cuantizaciones estaticas del mismo modelo |
| Gemma 4 31B instruct (original) | ~30,7B | no disponible | Gemma 4 license | safetensors | Version alineada con refusal |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo abliterated, puede generar contenido que los modelos alineados rechazarian; no es apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Idiomas soportados: solo ingles segun los metadatos del Hub; el rendimiento en castellano no esta documentado.
- Longitud de contexto no disponible; no se puede garantizar el comportamiento en contextos largos.
- La licencia apache-2.0 incluye un enlace a la licencia de Gemma 4, por lo que conviene revisar los terminos de uso de Gemma 4 antes de uso comercial.
- Las cuantizaciones de baja precision (IQ1, IQ2) degradan notablemente la calidad; la propia model card advierte "very low quality" en Q2_K_S y "for the desperate" en IQ1_S.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria del modelo.
- El proceso de abliteration puede degradar capacidades de razonamiento y aumentar sesgos; no hay evaluaciones publicadas que lo confirmen.
- El modelo base es multimodal, pero los ficheros mmproj no estan en este repositorio sino en el estatico de `mradermacher`; sin ellos no hay soporte de vision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cristian5433/gemma-4-31B-it-heretic-i1-GGUF
- Modelo base: https://huggingface.co/coder3101/gemma-4-31B-it-heretic
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/gemma-4-31B-it-heretic-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#gemma-4-31B-it-heretic-i1-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- FAQ de peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
