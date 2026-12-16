# glusman-team/MedCPT-Article-Encoder-GGUF

## Resumen

MedCPT-Article-Encoder-GGUF es la conversion a formato GGUF del codificador de articulos MedCPT, desarrollado originalmente por el National Center for Biotechnology Information (NCBI/NLM) y empaquetado por el usuario glusman-team para su uso con llama.cpp. Se trata de un modelo BERT de tipo encoder con 108.891.648 parametros (aproximadamente 109 millones) disenado para generar embeddings de documentos biomedicos, concretamente titulos y resumenes de articulos de PubMed. Su proposito es servir como pieza de recuperacion de informacion en arquitecturas de busqueda semantica query-to-article.

El modelo produce vectores de 768 dimensiones con una ventana de contexto de 512 tokens y se distribuye como un unico fichero GGUF en precision F32 de 436.198.336 bytes (aproximadamente 0,4 GB). La relevancia de esta publicacion radica en que permite ejecutar el codificador de articulos de MedCPT fuera de entornos Python/PyTorch, integrarlo en servidores llama.cpp con soporte de embeddings y combinarlo con el MedCPT Query Encoder para construir pipelines de recuperacion biomedica completos sin dependencias de framework.

Al estar basado en un trabajo del Gobierno de Estados Unidos (NCBI/NLM), el modelo original es de dominio publico, si bien la model card incluye una advertencia explicita de que su salida no esta destinada a uso diagnostico directo ni a toma de decisiones medicas sin supervision clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) |
| Parametros totales | 108.891.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | F32 (unica publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | other / public-domain (obra del Gobierno de EE. UU., NCBI/NLM) |
| Formato de pesos | GGUF (fichero `MedCPT-Article-Encoder-F32.gguf`, 436.198.336 bytes) |
| Dimension de embedding | 768 |
| Pooling | CLS sin normalizacion (`--pooling cls --embd-normalize -1`) |
| Modelo base | ncbi/MedCPT-Article-Encoder (revision `d05a736da4bb84ee4057b7f7999485be6ed85465`) |
| Conversor | llama.cpp `convert_hf_to_gguf.py` (commit `1579b02545274244eb159d204218d8dfab37baf0`), `--outtype f32` |
| SHA-256 del fichero | `d0f6326e229dfd2b931050f75e86c7858440394ee9b3ec3d59a8ddb31dff8820` |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de familia BERT con 108,9 millones de parametros, derivado de ncbi/MedCPT-Article-Encoder. MedCPT (Medical Contrastive Pre-trained Transformers) fue entrenado por el Computational Biology Branch del NCBI/NLM mediante preentrenamiento contrastivo a gran escala utilizando registros de busqueda de PubMed, segun la publicacion de Jin et al. en Bioinformatics (2023). El articulo original describe un esquema de aprendizaje contrastivo que alinea representaciones de consultas y de articulos en un espacio comun, lo que permite recuperacion zero-shot de informacion biomedica.

La conversion a GGUF se realizo con el script oficial `convert_hf_to_gguf.py` de llama.cpp en modo F32, sin cuantizacion posterior ni modificaciones de arquitectura. El resultado es un fichero de 436.198.336 bytes que conserva los pesos en precision completa. Para reproducir el comportamiento del modelo de referencia es imprescindible configurar el pooling en CLS y desactivar la normalizacion del embedding, tal como indica la model card. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO, dado que el modelo es un encoder de embeddings y no un modelo generativo.

## Capacidades

- Generacion de embeddings de documentos biomedicos: produce vectores de 768 dimensiones a partir de titulos y resumenes de articulos de PubMed.
- Recuperacion semantica query-to-article: pensado para emparejarse con el MedCPT Query Encoder y construir sistemas de busqueda biomedica.
- Extraccion de caracteristicas (`feature-extraction`): tarea principal declarada en el pipeline del Hub.
- Procesamiento de texto en contexto de hasta 512 tokens.
- Ejecucion via llama.cpp con soporte de embeddings (`llama-server --embeddings`).
- No soporta tool calling ni function calling (es un encoder, no un modelo generativo).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Busqueda semantica sobre literatura biomedica: indexar titulos y resumenes de PubMed como embeddings de 768 dimensiones y recuperar articulos relevantes ante consultas clinicas o de investigacion, emparejando el Article Encoder con el MedCPT Query Encoder.
- Sistemas de revision sistematica: generar embeddings de miles de abstracts para agrupar y priorizar articulos candidatos antes de la lectura manual, reduciendo el tiempo de cribado.
- Asistentes de evidencia clinica: alimentar un motor de recuperacion que devuelva articulos relevantes a una pregunta de un profesional sanitario, con la advertencia de que la salida no es diagnostica.
- Construccion de bases vectoriales especializadas: poblar indices en motores como FAISS, Qdrant o Milvus con representaciones de documentos biomedicos para busqueda por similitud coseno.
- Clasificacion y clustering documental: usar los embeddings como caracteristicas de entrada para tareas downstream como agrupacion tematica de corpus o deteccion de duplicados.
- Despliegue ligero en entornos sin PyTorch: servir el modelo con llama-server en infraestructura con CPU o GPU modesta, evitando dependencias de framework y aprovechando el formato GGUF.
- Integracion en pipelines RAG biomedicos: actuar como recuperador de documentos en un sistema de generacion aumentada por recuperacion orientado a dominio medico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,44 GB en F32 para los pesos; con overhead de contexto y buffers de llama.cpp, el consumo real sera ligeramente superior (del orden de 0,5-1 GB).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo es de tamano muy reducido. Funciona en A100, H100, RTX 4090, RTX 3090, RTX 3060 y GPUs de gama de entrada.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU.
- Opciones de despliegue: llama.cpp (`llama-server -hf glusman-team/MedCPT-Article-Encoder-GGUF:F32 --embeddings --pooling cls --embd-normalize -1`), y en general cualquier runtime compatible con GGUF que soporte embeddings. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Formato |
|---|---|---|---|---|---|
| MedCPT-Article-Encoder-GGUF (este) | 108,9 M | 512 tokens | 768 | public-domain (other) | GGUF |
| ncbi/MedCPT-Article-Encoder | 108,9 M | 512 tokens | 768 | public-domain | safetensors (PyTorch) |
| ncbi/MedCPT-Query-Encoder | no disponible | no disponible | no disponible | public-domain | no disponible |

La unica alternativa directamente comparable en la informacion disponible es el modelo base original ncbi/MedCPT-Article-Encoder, del que esta publicacion es una conversion a GGUF. El MedCPT Query Encoder es un modelo complementario (no sustituto) que se usa junto al Article Encoder en tareas de recuperacion. No se dispone de datos sobre otros encoders biomedicos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse con registros de busqueda de PubMed, puede heredar sesgos de la literatura indexada.
- Riesgo de alucinacion: no aplica directamente al ser un encoder de embeddings, pero la model card advierte de que la salida no debe usarse para diagnostico directo ni decisiones medicas sin supervision clinica.
- Limitacion de contexto: ventana maxima de 512 tokens, insuficiente para articulos completos; solo apto para titulos y resumenes.
- Limitaciones de idioma: no disponibles en la informacion proporcionada; el entrenamiento original se asocia a literatura biomedica en ingles.
- Restricciones de licencia: el modelo original es obra del Gobierno de EE. UU. (NCBI/NLM) y de dominio publico; la etiqueta del Hub es `other` con `license_name: public-domain`. Se recomienda revisar el fichero LICENSE del repo.
- Caveat de produccion: es obligatorio usar pooling CLS sin normalizacion para reproducir el comportamiento de referencia; una configuracion incorrecta de pooling o normalizacion degradara la calidad de los embeddings.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion indicada es 2026-12-15; se recomienda verificar la integridad del fichero mediante el SHA-256 publicado.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/glusman-team/MedCPT-Article-Encoder-GGUF
- Modelo base: https://huggingface.co/ncbi/MedCPT-Article-Encoder
- MedCPT Query Encoder: https://huggingface.co/ncbi/MedCPT-Query-Encoder
- Publicacion: Jin et al., "MedCPT: Contrastive Pre-trained Transformers with large-scale PubMed search logs for zero-shot biomedical information retrieval", Bioinformatics 2023.
- Resultado de busqueda web no relevante para el modelo (articulo sobre Raphaël Glucksmann): https://www.trtfrancais.com/article/16716479
