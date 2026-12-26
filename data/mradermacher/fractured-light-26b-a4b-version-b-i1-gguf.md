# mradermacher/Fractured-Light-26B-A4B-Version-B-i1-GGUF

## Resumen

Fractured-Light-26B-A4B-Version-B-i1-GGUF es una cuantizacion en formato GGUF del modelo Fractured-Light-26B-A4B-Version-B, un modelo de lenguaje de 25.971.339.550 parametros (aproximadamente 26B) creado mediante tecnicas de fusion de modelos (mergekit) por el usuario Sorihon. Esta version concreta ha sido generada por mradermacher utilizando cuantizacion con matriz de importancia (imatrix), lo que permite obtener pesos de menor precision con una perdida de calidad reducida.

El modelo sigue una arquitectura de tipo Mixture of Experts (MoE), indicada por la nomenclatura A4B (aproximadamente 4B parametros activos), lo que lo hace especialmente interesante para despliegue en entornos con recursos limitados: aunque el modelo completo ocupa alrededor de 26B parametros, solo una fraccion se activa por token, reduciendo el coste computacional durante la inferencia.

La relevancia de esta ficha radica en que ofrece un rango muy amplio de cuantizaciones (desde IQ1_S de 8,6 GB hasta Q6_K de 23,3 GB), lo que permite ejecutar el modelo en GPUs de consumo como la RTX 4090 o incluso en configuraciones con menos VRAM usando cuantizaciones agresivas. Ademas, el modelo base es un modelo de vision, lo que amplia sus capacidades mas alla del texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE), segun nomenclatura A4B; detalles exactos no disponibles |
| Parametros totales | 25.971.339.550 (aproximadamente 26B) |
| Parametros activos | Aproximadamente 4B (segun nomenclatura A4B; no confirmado en documentacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en formato transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base Fractured-Light-26B-A4B-Version-B ha sido creado mediante mergekit, una herramienta de fusion de modelos que combina pesos de varios modelos para obtener un modelo resultante con caracteristicas hibridas. La nomenclatura A4B sugiere una arquitectura Mixture of Experts con aproximadamente 4B parametros activos sobre un total de 26B, lo que implica que durante la inferencia solo se activa una fraccion de los parametros, reduciendo el coste computacional.

No se dispone de informacion detallada sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) o innovaciones tecnicas especificas. La model card indica que es un modelo de vision, lo que sugiere que el modelo base incorpora capacidades multimodales (procesamiento de imagenes), aunque no se especifican los detalles de la arquitectura de vision. La cuantizacion i1 con imatrix realizada por mradermacher utiliza una matriz de importancia calculada sobre un conjunto de calibracion para preservar mejor los pesos mas relevantes durante la cuantizacion.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado en los metadatos).
- Capacidades de vision: la model card indica explicitamente "This is a vision model", por lo que el modelo base soporta entrada de imagenes. Los archivos mmproj necesarios para la parte de vision se encuentran en el repositorio estatico (Fractured-Light-26B-A4B-Version-B-GGUF).
- Razonamiento y generacion de codigo: capacidades esperables en un modelo de 26B, aunque no confirmadas en la documentacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo de pensamiento (thinking mode): no disponible.

## Casos de uso

- Despliegue en GPU de consumo para generacion de texto: con cuantizaciones Q4_K_M (17,3 GB) o Q4_K_S (16,0 GB), el modelo puede ejecutarse en una RTX 4090 (24 GB VRAM) o en GPUs con 16-24 GB, ofreciendo un equilibrio razonable entre calidad y velocidad gracias a la arquitectura MoE con aproximadamente 4B parametros activos.
- Procesamiento de imagenes en local: al ser un modelo de vision, puede utilizarse para tareas de descripcion de imagenes, respuesta a preguntas visuales (VQA) o extraccion de informacion de documentos escaneados, siempre que se descarguen los archivos mmproj del repositorio estatico.
- Experimentacion con modelos fusionados: para investigadores interesados en evaluar el efecto de mergekit sobre el rendimiento, este modelo ofrece un punto de comparacion frente a los modelos originales fusionados.
- Inferencia en entornos con VRAM limitada: las cuantizaciones IQ2_M (10,8 GB) o IQ3_S (12,6 GB) permiten ejecutar el modelo en GPUs de 12 GB como la RTX 3060 o RTX 4070, a costa de una perdida de calidad perceptible.
- Servidores de bajo coste con llama.cpp: el formato GGUF es compatible con llama.cpp, Ollama y otros motores de inferencia optimizados para CPU/GPU hibrido, lo que permite desplegar el modelo en servidores sin GPU dedicada usando cuantizaciones bajas (IQ2/IQ3).
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 23 variantes de cuantizacion, lo que permite a desarrolladores medir el impacto de la precision en tareas concretas antes de elegir una para produccion.
- Prototipado de aplicaciones multimodales: combinando la parte de texto y vision, puede usarse para prototipos de asistentes que analicen capturas de pantalla o imagenes junto con texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion):
  - IQ1_S (8,6 GB): aproximadamente 9-10 GB de VRAM.
  - IQ2_M (10,8 GB): aproximadamente 11-12 GB de VRAM.
  - IQ3_S (12,6 GB): aproximadamente 13-14 GB de VRAM.
  - Q4_K_M (17,3 GB): aproximadamente 18-19 GB de VRAM.
  - Q5_K_M (19,7 GB): aproximadamente 20-21 GB de VRAM.
  - Q6_K (23,3 GB): aproximadamente 24 GB de VRAM.
- GPU recomendadas:
  - RTX 4090 (24 GB): puede ejecutar Q5_K_M o Q6_K con comodidad.
  - RTX 3090 (24 GB): igual que la 4090 en cuanto a VRAM.
  - RTX 4080 / 4070 Ti (16 GB): Q4_K_S o Q4_K_M.
  - RTX 4070 / 3060 (12 GB): IQ2_M o IQ3_S.
  - A100 / H100: sin problema para cualquier cuantizacion; utiles para despliegue en produccion con vLLM o TGI (aunque estos motores suelen preferir el modelo base en safetensors).
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080, 4070 y 3060 con las cuantizaciones adecuadas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui (oobabooga), y cualquier motor compatible con GGUF. Para la parte de vision, es necesario usar llama.cpp con soporte multimodal y los archivos mmproj.
- Latencia y throughput estimados: no disponibles. Al ser un modelo MoE con aproximadamente 4B parametros activos, el throughput deberia ser superior al de un modelo denso de 26B, pero no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos de la misma categoria. El modelo es una fusion personalizada (mergekit) sin benchmarks publicados, por lo que no es posible comparar rendimiento con alternativas como Mixtral 8x7B, Qwen2-57B-A14B u otros modelos MoE. A continuacion se indican los datos disponibles frente a referencias genericas:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fractured-Light-26B-A4B-Version-B (este modelo) | ~26B | ~4B (segun nomenclatura) | No disponible | No disponible | GGUF (i1 y estatico) |
| Alternativas MoE comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al ser una fusion de modelos, los sesgos dependeran de los modelos originales combinados, que no se detallan.
- Riesgo de alucinacion: no evaluado; los modelos fusionados sin benchmarks publicados presentan un riesgo desconocido.
- Limitaciones de contexto o idioma: el modelo solo declara soporte para ingles. No se especifica la longitud de contexto, lo que impide planificar aplicaciones que requieran ventanas largas.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, lo que impide confirmar si el uso comercial esta permitido. Es imprescindible consultar la licencia del modelo base (Sorihon/Fractured-Light-26B-A4B-Version-B) antes de usarlo en produccion.
- Caveats para produccion:
  - Las cuantizaciones de baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; la model card advierte explicitamente de que IQ1_S es "for the desperate" y Q2_K_S es "very low quality".
  - El modelo es una fusion experimental sin documentacion de entrenamiento ni evaluacion; no se recomienda su uso en produccion sin validacion previa.
  - La parte de vision requiere archivos mmproj adicionales del repositorio estatico, y no todos los motores de inferencia GGUF soportan vision de forma estable.
  - El repositorio ocupa 309 GB en total por incluir todas las cuantizaciones; la descarga debe hacerse seleccionando solo el archivo necesario.
  - La fecha de creacion (2026-12-23) es posterior a la fecha actual, lo que sugiere un posible error en los metadatos o una fecha futura; debe verificarse la integridad del repositorio.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/Fractured-Light-26B-A4B-Version-B-i1-GGUF
- Repositorio de cuantizaciones estaticas (incluye mmproj para vision): https://huggingface.co/mradermacher/Fractured-Light-26B-A4B-Version-B-GGUF
- Modelo base: https://huggingface.co/Sorihon/Fractured-Light-26B-A4B-Version-B
- Pagina de resumen del modelo en hf.tst.eu: https://hf.tst.eu/model#Fractured-Light-26B-A4B-Version-B-i1-GGUF
- README de referencia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
