# Cwkisgo/nukcad-small-help

## Resumen

`nukcad-small-help` es un modelo de ranking de paginas de ayuda (help-page ranking) desarrollado por NukCAD y publicado en Hugging Face bajo el identificador `Cwkisgo/nukcad-small-help`. Se trata de un fine-tuning del modelo de embeddings `ibm-granite/granite-embedding-107m-multilingual` de IBM, orientado a mapear una consulta de usuario a la pagina de documentacion o ayuda mas relevante dentro del asistente integrado de NukCAD. El modelo no genera texto: produce representaciones vectoriales que se comparan por similitud para recuperar el documento adecuado.

La relevancia de esta ficha es limitada pero clara: es un ejemplo de modelo de recuperacion (retrieval) pequeno, cuantizado a int8 weight-only y distribuido en formato ONNX, pensado para ejecutarse en local dentro de una aplicacion de escritorio o asistente embebido. El repositorio ocupa aproximadamente 0,1 GB, lo que confirma su orientacion a despliegue ligero. El modelo base tiene 107 millones de parametros y soporte multilingue, aunque la model card solo declara coreano (ko) e ingles (en) como idiomas del fine-tuning.

No hay informacion publica sobre el pipeline exacto, el dataset de entrenamiento ni metricas de evaluacion; la model card indica explicitamente que no se incluyen datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de granite-embedding-107m-multilingual) |
| Parametros totales | 107 millones (heredados del modelo base; no se detalla el recuento tras el fine-tuning) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 weight-only |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`nukcad-small-help-2-enc.onnx`), tabla de embeddings (`nukcad-small-help-2-emb.bin`) y datos de tokenizer (`nukcad-small-help-2-tok.bin`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo embedding, obtenido mediante fine-tuning de `ibm-granite/granite-embedding-107m-multilingual`. El autor indica que el ajuste se realizo especificamente para la tarea de ranking de paginas de ayuda, es decir, una tarea de recuperacion de informacion (information retrieval) donde la consulta del usuario y las paginas candidatas se proyectan al mismo espacio vectorial y se ordenan por similitud.

Los pesos se han cuantizado a int8 weight-only y se distribuyen en formato ONNX junto con una tabla de embeddings separada y los datos del tokenizer. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas como RLHF/DPO (poco habituales en modelos de embedding) ni innovaciones tecnicas adicionales. La model card confirma que no se incluyen datos de entrenamiento en el repositorio.

## Capacidades

- Generacion de embeddings de texto para consultas y documentos, orientada a recuperacion y ranking.
- Ranking de paginas de ayuda: dado un texto de consulta, devuelve la pagina mas relevante del conjunto indexado.
- Busqueda semantica sobre documentacion tecnica en coreano e ingles.
- Integracion en pipelines de recuperacion (retrieval) previos a un modulo generativo o a un asistente.
- Ejecucion en local mediante ONNX Runtime, sin dependencia de servidores externos.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni capacidades de vision o audio.

## Casos de uso

- Asistente integrado de NukCAD: el modelo mapea la pregunta del usuario a la pagina de ayuda mas relevante y la muestra como respuesta o como contexto para un modulo generativo posterior. Es el caso de uso declarado por el autor.
- Busqueda semantica en documentacion de producto: indexar las paginas de ayuda en un almacen vectorial y recuperar las mas similares a la consulta del usuario, con soporte para coreano e ingles.
- Enrutado de tickets de soporte: clasificar consultas entrantes hacia la seccion de ayuda correspondiente antes de escalar a un agente humano.
- Autocompletado de ayuda en aplicaciones de escritorio: al ser un modelo de 107M parametros en int8 y formato ONNX, puede ejecutarse en local sin conexion y con latencia baja en CPU.
- Sistemas de FAQ embebidos: recuperar la entrada de FAQ mas cercana a la pregunta del usuario en aplicaciones con recursos limitados.
- Filtrado previo en pipelines RAG: usar el ranking de este modelo para reducir el numero de documentos candidatos antes de pasarlos a un modelo generativo de mayor tamano.
- Recomendacion de articulos relacionados: dado un texto de documentacion, recuperar paginas relacionadas por similitud vectorial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en int8 weight-only, dado que el modelo base tiene 107 millones de parametros (aproximadamente 107 MB en int8 para los pesos del encoder, mas la tabla de embeddings y el overhead de ONNX Runtime).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no se requiere una GPU de datacenter (A100, H100) ni una RTX 4090.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna; tambien es viable en CPU.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio). No se distribuyen pesos en GGUF, safetensors ni formatos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. Al tratarse de un encoder de 107M parametros cuantizado a int8, se espera latencia de milisegundos en CPU y GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| `Cwkisgo/nukcad-small-help` | 107M (base) | No disponible | ko, en | Apache-2.0 | ONNX (int8) | Hugging Face |
| `ibm-granite/granite-embedding-107m-multilingual` | 107M | No disponible | Multilingue | Apache-2.0 | safetensors / ONNX | Hugging Face |
| `intfloat/multilingual-e5-small` | 118M | 512 tokens (segun documentacion publica del modelo) | Multilingue | MIT | safetensors / ONNX | Hugging Face |

El modelo de NukCAD es un fine-tuning especifico del primero de la tabla para una tarea concreta (ranking de paginas de ayuda), por lo que su ventaja frente al base es la especializacion, no una mejora general de capacidades. Frente a alternativas multilingues como `multilingual-e5-small`, el modelo de NukCAD esta restringido a coreano e ingles y no publica metricas comparativas.

## Limitaciones y advertencias

- Modelo especializado en ranking de paginas de ayuda: no es un modelo generativo y no debe usarse para tareas de generacion, razonamiento o codigo.
- Solo se declaran coreano e ingles como idiomas; el rendimiento en otros idiomas no esta documentado.
- No se publican benchmarks, dataset de entrenamiento ni metricas de evaluacion, por lo que no es posible verificar su calidad frente al modelo base.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de recuperar paginas irrelevantes si la consulta queda fuera de la distribucion de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero el modelo esta modificado respecto al base; se recomienda conservar los avisos de licencia y la atribucion correspondiente.
- El formato ONNX con tabla de embeddings y tokenizer separados exige un pipeline de carga especifico; no es compatible directamente con herramientas que esperan safetensors o GGUF.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de uso ni validacion por parte de la comunidad.
- La longitud de contexto no esta documentada, lo que limita el diseno de pipelines que dependan de un maximo de tokens conocido.

## Enlaces

- Hugging Face: https://huggingface.co/Cwkisgo/nukcad-small-help
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
