# jaisawhney/SonicEmbed-ONNX

## Resumen

SonicEmbed-ONNX es la version exportada a formato ONNX del modelo SonicEmbed, un modelo de embeddings disenado para recuperacion de informacion musical (music information retrieval) y recuperacion texto-audio. Lo desarrolla el usuario jaisawhney y se publica bajo licencia Apache-2.0. El modelo parte de EmbeddingGemma-2 de Google (segun los grafos ONNX declarados en la model card, procedentes de onnx-community/embeddinggemma-2-ONNX) y anade una torre de audio que proyecta representaciones acusticas al mismo espacio de embeddings que el texto, permitiendo buscar canciones mediante descripciones en lenguaje natural.

El problema que resuelve es la busqueda semantica entre texto y audio musical: dado un prompt como "calm piano", el modelo devuelve un vector comparable con el de un fragmento de audio mediante similitud coseno. La version ONNX esta pensada para ejecutarse en ONNX Runtime y Transformers.js, lo que habilita despliegues en navegador y en entornos JavaScript sin dependencia de PyTorch.

El repositorio ocupa 8,7 GB e incluye varias cuantizaciones (fp32, fp16, q8 y q8/q4 mixta) con tamanos que van de 2.257 MB a 514 MB. Solo soporta ingles como idioma declarado y el audio debe estar a 16 kHz mono, con truncado a los primeros 30 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de texto basada en EmbeddingGemma-2 + torre de audio), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio truncado a 30 s) |
| Tipos de cuantizacion | fp32, fp16, q8, q8 audio + q4 texto |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (con variantes fp32, fp16, q8, q4 para texto) |
| Dimension del embedding | 512 (segun el codigo de ejemplo) |
| Frecuencia de muestreo de audio | 16 kHz mono (obligatorio) |
| Tamano del repositorio | 8,7 GB |

## Arquitectura y entrenamiento

La model card de esta version ONNX no detalla la arquitectura interna ni el proceso de entrenamiento, y remite a la model card del modelo base jaisawhney/SonicEmbed para los resultados completos y el entrenamiento. Por lo que se deduce de los grafos y del codigo de uso, el sistema consta de dos componentes: un codificador de audio que transforma la onda en caracteristicas acusticas, y un modelo de texto (derivado de EmbeddingGemma-2) que recibe tanto tokens de texto como caracteristicas de audio inyectadas mediante tokens especiales de audio (audio de inicio, token de audio y audio de fin). La salida es un unico vector `sentence_embedding` de 512 dimensiones, normalizado, que comparte espacio entre modalidades.

No se proporcionan en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales mas alla de la propia exportacion ONNX. La model card indica que los grafos ONNX provienen de onnx-community/embeddinggemma-2-ONNX y que las metricas de calidad general de texto (MTEB) y los backends GPU no se han medido en estas builds.

## Capacidades

- Generacion de embeddings de texto para busqueda semantica.
- Generacion de embeddings de audio musical a partir de ondas de 16 kHz mono.
- Recuperacion texto-audio (text-to-audio retrieval) mediante similitud coseno en un espacio compartido.
- Recuperacion de informacion musical (music information retrieval): busqueda de canciones por descripcion.
- Uso de prompts con formato especifico: `task: search result | query:` para consultas y `title: none | text:` para textos indexados.
- Ejecucion en ONNX Runtime (Python) y en Transformers.js (JavaScript/navegador).
- Soporte de cuantizacion para reducir huella de memoria (hasta 514 MB en la build mixta q8/q4).
- No soporta tool calling, agentes, vision, audio generativo ni modo de razonamiento; es exclusivamente un modelo de extraccion de caracteristicas.

## Casos de uso

- Busqueda de musica por descripcion en lenguaje natural: el usuario escribe "calm piano" y el sistema compara el embedding de la consulta con los embeddings de las pistas indexadas para devolver las mas similares. Adecuado por su espacio compartido texto-audio.
- Indexacion de catalogos musicales: generar embeddings de cada pista una vez y almacenarlos en una base vectorial para busquedas posteriores de baja latencia.
- Recomendacion musical semantica: agrupar pistas por similitud de embeddings para construir listas o clusters tematicos.
- Etiquetado y organizacion automatica de bibliotecas de audio: clasificar fragmentos por similitud con descripciones canonicas.
- Aplicaciones web en el navegador: gracias a Transformers.js y a las builds cuantizadas (654 MB en q8, 514 MB en q8/q4), puede ejecutarse en cliente sin backend Python.
- Prototipado rapido en Python con ONNX Runtime: el codigo de ejemplo permite montar un buscador texto-audio con pocas lineas y sin PyTorch.
- Filtrado de contenido en pipelines de audio: comparar fragmentos contra descripciones de referencia para descartar o priorizar material.

## Benchmarks y rendimiento

Resultados de busqueda texto-a-musica en Song Describer (R@10 y R@1 con tres clips o un clip, y rango mediano con tres clips), segun la model card:

| Build | Archivos | Tamano | R@10, tres clips | R@10, un clip | R@1, tres clips | Rango mediano, tres clips |
|---|---|---|---|---|---|---|
| fp32 | sin sufijo | 2.257 MB | 43,0 | 37,7 | 10,9 | 15 |
| fp16 | `_fp16` | 1.128 MB | 43,0 | 37,7 | 10,8 | 15 |
| q8 | `_quantized` | 654 MB | 42,9 | 37,8 | 10,8 | 15 |
| q8 audio, q4 texto | `_quantized`, `_q4` | 514 MB | 41,8 | 38,3 | 9,8 | 16 |
| PyTorch (SonicEmbed) | referencia | 2.307 MB | 43,0 | 37,7 | 11,0 | 15 |

La model card advierte que diferencias de unas decimas son ruido y no diferencias reales frente a PyTorch. No se han medido MTEB ni backends GPU en estas builds.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,3 GB en fp32, 1,1 GB en fp16, 654 MB en q8 y 514 MB en la build mixta q8/q4 (tamanos de archivo; la VRAM real depende del runtime y del lote).
- Cabe en GPU consumer de gama media y baja (por ejemplo, RTX 3060, RTX 4060) e incluso en CPU para inferencia por lotes pequenos.
- GPU recomendadas: no se especifican; la model card indica que los backends GPU no se probaron en estas builds.
- Opciones de despliegue: ONNX Runtime (Python) y Transformers.js (JavaScript/navegador); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SonicEmbed-ONNX | no disponible | audio truncado a 30 s | R@10 tres clips 43,0 (fp32) | apache-2.0 | Hugging Face (ONNX) |
| SonicEmbed (PyTorch) | no disponible | audio truncado a 30 s | R@10 tres clips 43,0 | apache-2.0 | Hugging Face |
| EmbeddingGemma-2 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (onnx-community) |

No se dispone de datos de benchmarks de alternativas comparables en la informacion proporcionada; la comparativa se limita a las variantes del propio modelo y a su base declarada.

## Limitaciones y advertencias

- El audio debe estar previamente remuestreado a 16 kHz mono; no se realiza conversion interna.
- Solo se utilizan los primeros 30 segundos de audio; para pistas completas hay que promediar fragmentos.
- No existe encoder de audio en q4: la cuantizacion de 4 bits degrada el codificador de audio mas alla de lo utilizable.
- Solo idioma ingles declarado; el rendimiento en otros idiomas no esta garantizado.
- No se ha medido la calidad general de texto (MTEB) ni los backends GPU en estas builds.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible, pero al ser un modelo de recuperacion basado en descripciones, los resultados dependen de la calidad y cobertura de las descripciones de referencia.
- Requiere respetar el formato de prompts (`task: search result | query:` y `title: none | text:`) para obtener resultados correctos.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base EmbeddingGemma-2 y de los grafos de onnx-community.
- El repositorio es grande (8,7 GB) por incluir todas las builds; conviene descargar solo los patrones necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaisawhney/SonicEmbed-ONNX
- Modelo base SonicEmbed: https://huggingface.co/jaisawhney/SonicEmbed
- Grafos ONNX de origen: https://huggingface.co/onnx-community/embeddinggemma-2-ONNX
