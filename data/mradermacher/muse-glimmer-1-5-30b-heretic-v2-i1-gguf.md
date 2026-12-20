# mradermacher/Muse-Glimmer-1.5-30B-heretic-v2-i1-GGUF

## Resumen

Muse-Glimmer-1.5-30B-heretic-v2-i1-GGUF es una cuantizacion GGUF de tipo imatrix (i1) del modelo Muse-Glimmer-1.5-30B en su variante "heretic-v2", una version derivada mediante tecnicas de abliteration (eliminacion de las direcciones de rechazo en los pesos) que produce un modelo "decensored" o sin censura. El modelo base original es Muse-Glimmer-1.5-30B, de la familia Muse-Glimmer desarrollada por meta-models, y la variante heretic-v2 fue creada por el usuario meepen; mradermacher es el autor de esta cuantizacion GGUF.

El modelo cuenta con 27.854.794.240 parametros segun los metadatos del Hub (etiquetado comercialmente como 30B) y esta orientado a tareas conversacionales y de vision, segun indica la propia model card al referirse a ficheros mmproj. Soporta seis idiomas (ingles, frances, italiano, japones, coreano y ruso) y se distribuye bajo licencia Apache 2.0.

Su relevancia practica radica en que permite ejecutar en local un modelo de ~28B parametros sin censura, con cuantizaciones que van desde 6,6 GB (IQ1_S) hasta 19,9 GB (Q5_K_M), lo que lo hace desplegable en GPUs de consumo y en entornos donde se requiere un modelo sin filtros de contenido. El repositorio ocupa 303,4 GB en total por incluir todas las variantes de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Muse-Glimmer); detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Ingles, frances, italiano, japones, coreano, ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion imatrix i1); el modelo base en safetensors |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna mas alla de la etiqueta `transformers` y la referencia a un modelo de vision (menciona ficheros mmproj en el repositorio estatico). No se especifica si emplea atencion estandar o alguna variante como atencion lineal, ni el numero de capas, dimensiones o cabezas de atencion.

Respecto al entrenamiento, no hay informacion sobre el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO. Lo que si se documenta es el proceso de derivacion: el modelo original Muse-Glimmer-1.5-30B fue finetuneado por meepen para producir la variante heretic-v2 mediante abliteration, una tecnica que identifica y elimina las direcciones de activacion asociadas al rechazo de peticiones, dando lugar a un modelo "abliterated", "decensored" y "uncensored". Esta cuantizacion i1 se genero con un fichero imatrix (0,1 GB) para mejorar la calidad de las cuantizaciones de baja precision, y se ofrecen tambien cuantizaciones estaticas en un repositorio separado.

## Capacidades

- Generacion de texto conversacional multi-turno (etiqueta `conversational`).
- Capacidades de vision: la model card indica explicitamente que es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico.
- Multilingue: ingles, frances, italiano, japones, coreano y ruso.
- Modelo sin censura (abliterated): responde sin las restricciones de rechazo tipicas del modelo original.
- Compatible con endpoints y con vLLM segun las etiquetas del Hub.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del modelo original Muse-Glimmer-1.5-30B, lo que resulta util para analizar como se distribuyen las direcciones de rechazo en los pesos.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa con tematicas adultas o sensibles donde los modelos censurados rechazan peticiones, ejecutandose en local con cuantizaciones Q4_K_M (17,0 GB) o Q5_K_M (19,9 GB).
- Asistente conversacional multilingue en local: al soportar seis idiomas, puede desplegarse con llama.cpp u Ollama para atencion en ingles, frances, italiano, japones, coreano y ruso sin depender de APIs externas.
- Analisis de imagenes en entornos privados: si se dispone de los ficheros mmproj del repositorio estatico, el modelo puede procesar imagenes junto con texto, adecuado para tareas de descripcion o extraccion de informacion en entornos con requisitos de privacidad.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 23 variantes GGUF desde 6,6 GB hasta 19,9 GB, lo que permite medir en un mismo modelo la degradacion de calidad frente al ahorro de VRAM, util para calibrar despliegues en hardware limitado.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones IQ3_M (12,9 GB) o IQ4_XS (15,3 GB) caben en GPUs de 16 GB como la RTX 4080 o 4090, permitiendo inferencia local de un modelo de ~28B para prototipado y desarrollo.
- Generacion de datos sinteticos sin restricciones tematicas: util para crear datasets de entrenamiento o evaluacion que cubran dominios donde los modelos alineados se niegan a responder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano del fichero GGUF, mas overhead de contexto y KV cache):
  - IQ1_S (6,6 GB): ~8 GB de VRAM.
  - IQ2_M (9,9 GB): ~11-12 GB de VRAM.
  - IQ3_M (12,9 GB): ~14-15 GB de VRAM.
  - IQ4_XS (15,3 GB): ~17 GB de VRAM.
  - Q4_K_M (17,0 GB): ~19 GB de VRAM.
  - Q5_K_M (19,9 GB): ~22 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para cuantizaciones Q4_K_M y superiores; RTX 4080 (16 GB) para IQ3_M o IQ4_XS; GPUs de 8-12 GB solo con cuantizaciones IQ1/IQ2, con calidad muy degradada.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q5_K_M o Q6_K; en RTX 4080 (16 GB) con IQ3_M; en GPUs de 8-12 GB solo con cuantizaciones de 1-2 bits.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM (segun etiquetas del Hub); transformers para el modelo base en safetensors; los ficheros mmproj del repositorio estatico permiten inferencia multimodal con llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-heretic-v2-i1-GGUF (este) | ~27,85B | No disponible | Apache 2.0 | GGUF (i1) | Abliterated, 6 idiomas, vision |
| Muse-Glimmer-1.5-30B-heretic-v2 (meepen) | ~27,85B | No disponible | Apache 2.0 | Safetensors | Modelo base de esta cuantizacion |
| Muse-Glimmer-1.5-30B (meta-models) | ~27,85B | No disponible | No disponible | Safetensors | Modelo original con alineacion estandar |
| Muse-Glimmer-1.5-30B-heretic-v2-GGUF (estatico) | ~27,85B | No disponible | Apache 2.0 | GGUF (estatico) | Mismas cuantizaciones sin imatrix; incluye mmproj |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo abliterated, la eliminacion de las direcciones de rechazo puede degradar capacidades generales (razonamiento, coherencia, instrucciones complejas) respecto al modelo original; no hay benchmarks publicados que cuantifiquen esta perdida.
- Riesgo de alucinacion: no hay datos de evaluacion; todo modelo de ~28B sin benchmarks verificados debe tratarse con cautela en produccion.
- Ausencia de filtros de seguridad: el modelo puede generar contenido danino, ilegal o sensible; no es adecuado para aplicaciones orientadas al publico sin capas de moderacion adicionales.
- Las cuantizaciones de 1 y 2 bits (IQ1_S, IQ1_M, IQ2_XXS, etc.) tienen calidad muy baja segun la propia model card ("for the desperate", "very low quality"); no se recomiendan para uso real.
- Longitud de contexto no documentada: no es posible planificar aplicaciones que dependan de ventanas largas sin verificarla experimentalmente.
- Soporte multilingue limitado a seis idiomas; el espanol no figura entre ellos, por lo que el rendimiento en castellano no esta garantizado.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo hereda las obligaciones del modelo base; conviene verificar la licencia de Muse-Glimmer-1.5-30B original, que no se indica en la informacion disponible.
- El repositorio ocupa 303,4 GB; descargar el conjunto completo es inviable en la mayoria de entornos, por lo que debe seleccionarse una unica cuantizacion.
- Los ficheros mmproj (necesarios para vision) no estan en este repositorio sino en el estatico; sin ellos, el modelo funciona solo como modelo de texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-heretic-v2-i1-GGUF
- Modelo base (heretic-v2 de meepen): https://huggingface.co/meepen/Muse-Glimmer-1.5-30B-heretic-v2
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-heretic-v2-GGUF
- Vista general y lista de descargas: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-heretic-v2-i1-GGUF
- Modelo original (referencia en etiquetas): meta-models/Muse-Glimmer-1.5-30B (sin URL directa en la informacion proporcionada)
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
