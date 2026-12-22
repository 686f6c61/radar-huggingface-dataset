# mradermacher/Muse-Glimmer-1.5-30B-Heretic-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Heretic-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Muse-Glimmer-1.5-30B-Heretic, publicado por el usuario mradermacher a partir del modelo base synthetic0x/Muse-Glimmer-1.5-30B-Heretic. Se trata de un modelo de lenguaje de aproximadamente 27.850 millones de parametros, etiquetado como multimodal, orientado al razonamiento y con una variante "abliterated" (eliminacion o supresion de comportamientos de rechazo) y "heretic", segun las etiquetas de la model card.

El repositorio ofrece cuantizaciones estaticas en multiples niveles (desde Q2_K hasta Q8_0, mas IQ4_XS) y dos ficheros mmproj para el componente multimodal (Q8_0 y f16). La licencia declarada es Apache 2.0 y el unico idioma soportado indicado es el ingles. El modelo esta pensado para ejecucion local en entornos con llama.cpp y derivados (Ollama, LM Studio, etc.), reduciendo los requisitos de memoria frente a los pesos completos.

Su relevancia actual radica en que permite desplegar un modelo de ~28B con capacidades multimodales y de razonamiento en hardware de consumo o en servidores modestos, aunque con las salvedades propias de un modelo derivado, abliterated y con informacion tecnica limitada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no detalla la arquitectura; etiqueta post-norm-dmetric) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base (tipo de transformer, atencion, normalizacion, etc.). Las etiquetas incluyen "post-norm-dmetric", "reasoning" y "multimodal", lo que sugiere un transformer con normalizacion posterior y un componente de vision o multimodal, pero no se especifica la configuracion exacta ni el numero de capas o dimensiones.

Tampoco se documentan los datos de entrenamiento: no hay informacion sobre numero de tokens, composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. La etiqueta "abliterated" indica que el modelo base ha sido modificado para suprimir o reducir los mecanismos de rechazo, y "heretic" apunta a una variante de ese proceso, pero no se detalla la metodologia. El autor de las cuantizaciones (mradermacher) no aporta informacion adicional sobre el entrenamiento; solo indica que son cuantizaciones estaticas del modelo synthetic0x/Muse-Glimmer-1.5-30B-Heretic.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta "conversational").
- Razonamiento, segun la etiqueta "reasoning"; la model card no especifica si existe un modo de pensamiento explicito ni etiquetas think.
- Capacidades multimodales: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica soporte de entrada multimodal (probablemente vision) en el modelo base.
- Modelo "abliterated"/"heretic": comportamiento de rechazo reducido o suprimido, segun las etiquetas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Otras capacidades especiales (audio, vision detallada, etc.): no disponible.

## Casos de uso

- Ejecucion local de un modelo de ~28B en hardware de consumo: gracias a las cuantizaciones Q4_K_S/Q4_K_M (16-17 GB), el modelo puede ejecutarse en GPUs con 24 GB de VRAM o en configuraciones CPU+GPU mediante llama.cpp, algo inviable con los pesos completos en fp16.
- Asistente conversacional en ingles para entornos sin conexion: el modelo esta etiquetado como conversacional y en ingles, por lo que encaja en chatbots locales o asistentes de escritorio que no requieren acceso a la nube.
- Procesamiento multimodal local: los ficheros mmproj permiten integrar entrada de imagen junto con texto en pipelines de llama.cpp, util para descripcion de imagenes o analisis de documentos escaneados en local.
- Investigacion sobre modelos abliterated: util para estudiar el efecto de la supresion de rechazos en el comportamiento, la seguridad y la calidad de las respuestas, comparando con el modelo base.
- Prototipado de razonamiento en ingles: la etiqueta "reasoning" sugiere uso en tareas de razonamiento; puede emplearse para pruebas de generacion de cadenas de razonamiento, aunque sin benchmarks publicados que lo respalden.
- Despliegue en servidores modestos con cuantizaciones Q5/Q6: para entornos con 24-32 GB de VRAM donde se busca mayor calidad que Q4 a costa de mas memoria.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 niveles de cuantizacion, lo que permite medir el impacto de la cuantizacion en calidad y velocidad en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni overhead):
  - Q2_K: ~10,8 GB
  - Q3_K_S: ~12,6 GB
  - Q3_K_M: ~13,8 GB
  - Q3_K_L: ~14,8 GB
  - IQ4_XS: ~15,4 GB
  - Q4_K_S: ~16,2 GB
  - Q4_K_M: ~17,0 GB
  - Q5_K_S: ~19,4 GB
  - Q5_K_M: ~19,9 GB
  - Q6_K: ~23,0 GB
  - Q8_0: ~29,7 GB
  - Componente multimodal mmproj: ~2,2 GB (Q8_0) o ~3,9 GB (f16), adicional.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, Q4_K_M (~17 GB) cabe en GPUs de 24 GB (por ejemplo, RTX 3090/4090) con margen limitado para contexto; Q8_0 (~29,7 GB) requiere GPUs de 32 GB o superiores (A100 40GB, H100, etc.).
- Cabe en consumer GPU: si, en GPUs de 24 GB con cuantizaciones Q4 o inferiores; en GPUs de 16 GB solo con Q2_K/Q3 y contexto reducido.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, entre otros); el formato GGUF es compatible con estas herramientas. No se indica soporte de vLLM o TGI para estos ficheros.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, este modelo (~27,85B, licencia Apache 2.0, solo ingles, multimodal) podria compararse con otros modelos de ~27-32B en GGUF, pero no hay datos suficientes para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Heretic-GGUF | ~27,85B | no disponible | apache-2.0 | GGUF (este repo) | Multimodal, abliterated, solo ingles |
| Alternativas de ~27-32B | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo "abliterated"/"heretic": la supresion de rechazos puede aumentar la probabilidad de respuestas inapropiadas o inseguras; no se recomienda su uso en produccion sin filtros adicionales.
- Solo ingles declarado: el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Riesgo de alucinacion: no hay benchmarks ni evaluaciones publicadas que cuantifiquen la fiabilidad.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo.
- Arquitectura y entrenamiento no documentados: dificulta la reproducibilidad y la evaluacion tecnica.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base es un derivado modificado (abliterated) y no se detallan posibles restricciones adicionales del autor original.
- Cuantizaciones de baja precision (Q2_K, Q3) pueden degradar notablemente la calidad; el propio autor marca Q3_K_M como "lower quality".
- El componente multimodal requiere ficheros mmproj adicionales y soporte especifico en la herramienta de inferencia.
- Repositorio de 197,5 GB: requiere espacio en disco considerable si se descargan todas las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Heretic-GGUF
- Modelo base: https://huggingface.co/synthetic0x/Muse-Glimmer-1.5-30B-Heretic
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Heretic-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-Heretic-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
