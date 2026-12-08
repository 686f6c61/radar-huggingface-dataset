# nanxfu/aigc-studio-prompt-assets

## Resumen

`nanxfu/aigc-studio-prompt-assets` no es un modelo de lenguaje, sino un repositorio de artefactos precalculados (assets) para el proyecto AIGC Studio. Contiene un indice de vectores de embeddings en formato binario Int8 que permite realizar busqueda semantica sobre un lexico de etiquetas (tags) en la capa L2-A de dicha aplicacion. El autor es nanxfu y se publica bajo licencia Apache 2.0.

El contenido principal es `l2a/qwen3-embedding-0.6b/tag-vectors.v1.bin`, un fichero de 23,19 MB que almacena 30.199 vectores de 768 dimensiones cuantizados a Int8, generados a partir del modelo `onnx-community/Qwen3-Embedding-0.6B-ONNX` (variante cuantizada `onnx/model_quantized.onnx`). Se acompana de un fichero de metadatos `tag-vectors.meta.json` con informacion de versionado, incluido un `lexiconHash` (`b23e70f76124b6aa`) para validar la integridad del lexico asociado.

La relevancia de este repositorio es acotada: no sirve para inferencia general ni para generacion de texto, sino que actua como dependencia de datos para una funcionalidad concreta de busqueda semantica por etiquetas dentro de AIGC Studio. El tamano del repositorio es de 0,0 GB segun Hugging Face, coherente con los ~23 MB del fichero binario. No dispone de descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de artefactos, no modelo) |
| Parametros totales | no disponible (modelo base Qwen3-Embedding-0.6B referenciado, no incluido) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Int8 (vectores de embeddings); modelo base en ONNX cuantizado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | binario propietario (`.bin`) + JSON de metadatos; modelo base en ONNX |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino un indice de vectores derivado. Los embeddings se generaron con `onnx-community/Qwen3-Embedding-0.6B-ONNX`, un modelo de embedding de la familia Qwen3 con 0,6 mil millones de parametros, exportado a ONNX y cuantizado. A partir de ese modelo se calcularon 30.199 vectores de 768 dimensiones sobre un lexico de etiquetas y se almacenaron como enteros de 8 bits, lo que reduce el espacio respecto a float32 (un factor de 4) a costa de cierta perdida de precision en las distancias.

No se documentan detalles sobre el proceso de construccion del lexico, la normalizacion aplicada a los vectores, ni la metrica de similitud empleada (aunque el nombre "L2-A" sugiere distancia L2). El `lexiconHash` permite verificar que los vectores corresponden a una version concreta del lexico. No hay informacion sobre datos de entrenamiento adicionales, RLHF ni innovaciones tecnicas mas alla del pipeline de exportacion a ONNX e indexacion Int8.

## Capacidades

- Busqueda semantica por etiquetas: recupera etiquetas relevantes a partir de una consulta en lenguaje natural mediante similitud entre embeddings.
- Indexacion precalculada: elimina la necesidad de calcular embeddings en tiempo de ejecucion para las 30.199 etiquetas incluidas.
- Integracion con AIGC Studio: pensado para la capa L2-A de busqueda semantica de etiquetas del proyecto.
- Verificacion de integridad: el `lexiconHash` permite comprobar la coherencia entre el indice y el lexico.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues propias; hereda unicamente la capacidad de representacion semantica del modelo de embedding subyacente.

## Casos de uso

- Busqueda de etiquetas en AIGC Studio: el indice permite resolver consultas de usuario a etiquetas canonicas sin recalcular embeddings, reduciendo la latencia en la capa L2-A.
- Autocompletado de etiquetas en interfaces de creacion: dado un texto parcial, se puede proyectar a embedding y buscar los vectores Int8 mas cercanos para sugerir etiquetas.
- Clasificacion y normalizacion de metadatos: mapear etiquetas libres introducidas por usuarios a etiquetas del lexico oficial mediante similitud vectorial.
- Filtrado y recomendacion de contenido: usar las etiquetas recuperadas para filtrar o recomendar activos generados dentro de la plataforma.
- Despliegue ligero en entornos con recursos limitados: los 23 MB del indice Int8 caben en memoria de cualquier maquina y permiten busqueda por fuerza bruta con coste bajo.
- Reproducibilidad de pipelines: el `lexiconHash` y la version (`v1`) permiten fijar una version concreta del indice en entornos de produccion o CI.
- Evaluacion de la calidad del modelo de embedding subyacente: el indice sirve como referencia para comparar si actualizaciones del modelo Qwen3-Embedding mejoran la recuperacion de etiquetas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia del modelo de embedding: no disponible en la informacion proporcionada; para un modelo de 0,6 B en ONNX cuantizado se estima un consumo bajo, pero no se confirma.
- VRAM para usar el indice: no requiere GPU; los 23,19 MB del fichero `.bin` caben en RAM de cualquier equipo.
- GPU recomendadas: no aplica para el indice; para regenerar embeddings con el modelo base, cualquier GPU consumer reciente seria suficiente segun el tamano del modelo, aunque no se aportan datos concretos.
- Cabe en GPU consumer: el indice si (es un fichero de datos); el modelo base no se incluye en el repositorio.
- Opciones de despliegue: el indice se consume desde AIGC Studio; para el modelo base, ONNX Runtime. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo de lenguaje y no existen alternativas directamente comparables en la informacion proporcionada. Como referencia, el modelo de embedding subyacente (`Qwen3-Embedding-0.6B`) podria compararse con otros modelos de embedding de tamano similar, pero no se aportan datos de rendimiento para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- No es un modelo de inferencia: no se puede usar para generar texto ni para tareas distintas de la busqueda semantica de etiquetas.
- Dependencia de un lexico concreto: los vectores solo son validos para el lexico con `lexiconHash` `b23e70f76124b6aa`; cambios en el lexico invalidan el indice.
- Cuantizacion Int8: introduce perdida de precision en las distancias respecto a float32, lo que puede afectar al ranking en casos limite.
- Sin datos de evaluacion: no se publican metricas de recall, precision ni latencia, por lo que no se puede valorar la calidad de la recuperacion.
- Idiomas no declarados: no se especifica que idiomas cubre el lexico ni el modelo de embedding.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las licencias del modelo base `Qwen3-Embedding-0.6B` y de los datos del lexico, que no se detallan.
- Repositorio con 0 descargas y 0 likes: sin evidencia de uso en produccion por terceros.
- Fecha de creacion futura (2026-12-08): conviene verificar la autenticidad y vigencia del repositorio antes de integrarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nanxfu/aigc-studio-prompt-assets
- Proyecto AIGC Studio: https://github.com/nanxfu/aigc-studio
- Modelo base de embeddings: https://huggingface.co/onnx-community/Qwen3-Embedding-0.6B-ONNX
