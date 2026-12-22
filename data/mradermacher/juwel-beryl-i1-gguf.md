# mradermacher/juwel-beryl-i1-GGUF

## Resumen

`mradermacher/juwel-beryl-i1-GGUF` es un repositorio de cuantizaciones GGUF (con ficheros imatrix) del modelo `VextLabsinc/juwel-beryl`, un modelo de vision-lenguaje de aproximadamente 40.563 millones de parametros (metadatos del Hub) derivado de la familia Qwen3-VL, segun las etiquetas de la model card. El autor de las cuantizaciones es mradermacher, que publica versiones i1 (imatrix) en un rango que va desde IQ1_S (9,1 GB) hasta Q6_K (33,4 GB), ademas de un fichero imatrix para generar cuantizaciones propias.

La relevancia de este repositorio es practica: permite ejecutar un modelo multimodal de ~40B en hardware de consumo y en servidores modestos mediante llama.cpp y derivados, eligiendo el equilibrio entre tamano y calidad. La model card indica que se trata de un modelo "abliterated" (sin rechazos aprendidos) y que los ficheros mmproj para la parte de vision se encuentran en el repositorio estatico `mradermacher/juwel-beryl-GGUF`.

La informacion disponible es escasa en cuanto a arquitectura interna, datos de entrenamiento y evaluaciones: la model card se limita a listar las cuantizaciones y enlaces auxiliares, sin resultados de benchmarks ni detalles del entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas: `qwen3-vl`, `transformers`) |
| Parametros totales | 40.563.696.640 (~40,6B, metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base se distribuye en formato transformers |
| Tamano del repo | 434,2 GB |
| Modelo base | VextLabsinc/juwel-beryl |
| Descargas / likes | 3.085 descargas / 0 likes |

## Arquitectura y entrenamiento

No hay informacion detallada sobre la arquitectura del modelo base en la documentacion proporcionada. Las etiquetas del repositorio (`qwen3-vl`, `juwel`, `vext`, `abliterated`) indican que se trata de un modelo multimodal de vision-lenguaje construido sobre la arquitectura Qwen3-VL, con una variante "abliterated" que elimina los mecanismos de rechazo del modelo original. El numero de parametros reportado por los metadatos del Hub es de 40.563.696.640.

Respecto al entrenamiento no se dispone de datos: no se indica el numero de tokens, la composicion del dataset ni si hubo fases de RLHF, DPO u otros ajustes. Tampoco se documentan innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, modo de razonamiento, etc.). La parte de vision se distribuye en ficheros mmproj separados, alojados en el repositorio de cuantizaciones estaticas del mismo autor.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta `conversational`).
- Procesamiento de imagenes y texto (modelo de vision-lenguaje; requiere ficheros mmproj del repositorio estatico).
- Capacidad de razonamiento y codigo: no documentada explicitamente en la informacion disponible, aunque es esperable en un modelo de ~40B basado en Qwen3-VL; no se confirma.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Modo "abliterated": el modelo base ha sido modificado para reducir los rechazos, lo que afecta al comportamiento en peticiones sensibles.

## Casos de uso

- Analisis de documentos con imagenes: el modelo puede recibir capturas, diagramas o paginas escaneadas junto con una pregunta en texto y devolver una descripcion o extraccion, usando los ficheros mmproj para la torre de vision.
- Asistente conversacional local en ingles: con cuantizaciones Q4_K_M (24,5 GB) o Q5_K_M (28,8 GB) puede desplegarse en una estacion de trabajo con GPU de 24-32 GB para conversaciones multi-turno sin salida a la nube.
- Clasificacion y etiquetado de imagenes en lotes: mediante llama.cpp y scripts de inferencia por lotes, el modelo puede generar descripciones estructuradas de imagenes para construir datasets o indexar contenido visual.
- Prototipado de aplicaciones multimodales: al estar en formato GGUF, se integra en prototipos con llama.cpp, Ollama o servidores compatibles con la API de OpenAI (etiqueta `endpoints_compatible`), lo que facilita pruebas rapidas.
- Evaluacion de cuantizaciones: el fichero imatrix y el rango completo de cuantizaciones permiten comparar calidad frente a tamano en un mismo modelo, util para decidir el despliegue en produccion.
- Investigacion sobre modelos sin rechazos: al ser una variante abliterated, puede usarse en estudios sobre seguridad, alineamiento y comportamiento de modelos abiertos, siempre con las cautelas eticas correspondientes.
- Despliegue en entornos con VRAM limitada: las cuantizaciones IQ2/IQ3 (11-21 GB) permiten ejecutar el modelo en GPUs de 16-24 GB o incluso en CPU con RAM suficiente, a costa de perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, y tampoco se dispone de comparativas con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni mmproj): aproximadamente 9-10 GB con IQ1_S/IQ1_M, 14-15 GB con IQ2_M/Q2_K, 18-22 GB con IQ3_M/IQ4_XS, 23-26 GB con Q4_K_S/Q4_K_M/Q4_1, 28-29 GB con Q5_K_S/Q5_K_M y 33-34 GB con Q6_K.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para cuantizaciones Q5/Q6 con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q4_K_M con contexto moderado; GPUs de 16 GB para IQ3/IQ2 con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M (24,5 GB, justo al limite) o IQ3_M/IQ4_XS (18-22 GB) con margen; en GPUs de 16 GB solo con cuantizaciones IQ2/IQ3 bajas.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, servidores compatibles con la API de OpenAI (etiqueta `endpoints_compatible`), y cualquier runtime que soporte GGUF con mmproj para vision.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| juwel-beryl-i1-GGUF (este) | ~40,6B | no disponible | GGUF i1 | apache-2.0 | Cuantizaciones imatrix de VextLabsinc/juwel-beryl, variante abliterated, solo ingles |
| juwel-beryl-GGUF (mradermacher) | ~40,6B | no disponible | GGUF estatico | apache-2.0 | Mismo modelo base, cuantizaciones estaticas y ficheros mmproj |
| VextLabsinc/juwel-beryl (base) | ~40,6B | no disponible | transformers | apache-2.0 | Modelo original sin cuantizar; referencia de calidad |
| Qwen3-VL (familia original) | no disponible | no disponible | transformers / GGUF | no disponible | Arquitectura de referencia segun etiquetas; no se dispone de datos concretos de esta variante |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser una variante abliterated, es previsible que el modelo genere contenido que el modelo original rechazaria, con implicaciones de seguridad y reputacion en produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como modelo de ~40B sin benchmarks publicados, debe validarse antes de usarlo en tareas criticas.
- Limitaciones de contexto o idioma: solo ingles segun la etiqueta `language: en`; la longitud de contexto no esta documentada.
- Restricciones de licencia: apache-2.0 en el repositorio de cuantizaciones; debe verificarse la licencia del modelo base `VextLabsinc/juwel-beryl` antes de uso comercial, ya que la model card no la detalla.
- Calidad de cuantizaciones extremas: las cuantizaciones IQ1/IQ2 y Q2_K estan marcadas por el autor como de baja calidad ("for the desperate", "very low quality"); no son recomendables para produccion.
- Vision: requiere descargar los ficheros mmproj del repositorio estatico `mradermacher/juwel-beryl-GGUF`; sin ellos solo funciona la parte de texto.
- Repositorio muy grande (434,2 GB): conviene descargar solo el fichero de cuantizacion necesario, no el repositorio completo.
- Fechas de creacion y actualizacion en el Hub (2026) y ausencia de likes: la trazabilidad y el soporte de la variante no estan garantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/juwel-beryl-i1-GGUF
- Modelo base: https://huggingface.co/VextLabsinc/juwel-beryl
- Cuantizaciones estaticas y mmproj: https://huggingface.co/mradermacher/juwel-beryl-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#juwel-beryl-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
