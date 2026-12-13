# magiccodingman/mci-qwen3-embedding-4b-onnx-int8

## Resumen

mci-qwen3-embedding-4b-onnx-int8 es una derivacion tecnica del modelo de embeddings Qwen/Qwen3-Embedding-4B, publicada por el usuario magiccodingman. No se trata de un modelo nuevo entrenado desde cero, sino de una reempaquetado del export ONNX cuantizado en int8 (variante AVX2) del modelo original de Qwen, en el que los tensores inline se han externalizado a un fichero `model.onnx_data` para que el grafo cargue correctamente bajo ONNX Runtime en CPU x64.

El proposito declarado es servir como candidato para recuperacion de documentacion de ingenieria en Linux x64 sobre CPU, procesando una unica secuencia sin padding de hasta 512 tokens y devolviendo embeddings normalizados de 2.560 dimensiones almacenados en FP16 little-endian. La relevancia es acotada: resuelve un problema concreto de carga de un export ONNX concreto bajo una version concreta de ORT, y lo documenta con digests SHA-256 y un manifiesto de adquisicion.

El modelo base Qwen3-Embedding-4B pertenece a la familia Qwen3 de Alibaba/Qwen y esta pensado para tareas de sentence embeddings y feature extraction. Esta derivacion mantiene la licencia Apache-2.0 del upstream y no reentrena ni recuantiza los pesos: solo reescribe la disposicion de los tensores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder para embeddings (heredada de Qwen3-Embedding-4B); export ONNX con datos externos |
| Parametros totales | 4B (modelo base); el fichero ONNX cuantizado ocupa 4.031.013.220 bytes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (limite operativo declarado en esta derivacion, secuencia unica sin padding) |
| Tipos de cuantizacion | int8 (variante quint8 AVX2 del export ONNX original); vectores de salida almacenados en FP16 little-endian |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con datos externos (`model.onnx` + `model.onnx_data`), tokenizer sin modificar |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen3-Embedding-4B, un transformer encoder orientado a generar representaciones densas de frases y documentos. Esta publicacion no entrena ni ajusta el modelo: la transformacion consiste en convertir los tensores inline del export ONNX original en un fichero de datos externo (`model.onnx_data`), con los bloques de inicializadores alineados a 4.096 bytes y referenciados por offset y longitud desde el grafo. Los pesos conservan la codificacion int8 del export AVX2 de origen.

El autor documenta que el modelo inline del upstream fallaba al cargar en una prueba previa con ORT 1.32, mientras que el par externalizado carga y ejecuta correctamente bajo el perfil de CPU fijado. No hay datos sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO en la informacion disponible, ya que corresponden al modelo base y no se detallan aqui. La innovacion tecnica de esta ficha es exclusivamente de empaquetado: externalizacion de tensores y fijacion de un perfil de inferencia reproducible mediante manifiesto con digests SHA-256.

## Capacidades

- Generacion de embeddings de frases y documentos (feature-extraction), con salida normalizada de 2.560 dimensiones.
- Procesamiento de una unica secuencia sin padding de hasta 512 tokens por invocacion.
- Almacenamiento de vectores de salida en FP16 little-endian, apto para indexacion y busqueda vectorial.
- Ejecucion en CPU x64 Linux mediante ONNX Runtime con soporte AVX2.
- Verificacion de integridad mediante SHA-256 de modelo, datos externos y tokenizer contra un manifiesto de adquisicion.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es un modelo de embeddings puro.
- Capacidades multilingues: no disponibles en la informacion proporcionada (dependen del modelo base).

## Casos de uso

- Recuperacion de documentacion de ingenieria: indexar manuales, RFCs y notas tecnicas como vectores de 2.560 dimensiones y recuperar fragmentos relevantes por similitud coseno en un pipeline RAG sobre CPU.
- Busqueda semantica en bases de conocimiento internas: desplegar el modelo en servidores Linux x64 sin GPU para generar embeddings de consultas y documentos en un motor de busqueda vectorial.
- Deduplicacion y clustering de documentos: calcular embeddings de cada documento y agrupar por similitud para detectar contenido duplicado o near-duplicate en repositorios documentales.
- Clasificacion de tickets y correos: usar los embeddings como features de entrada para un clasificador ligero que enrute incidencias por categoria o equipo.
- Filtrado de candidatos en pipelines de retrieval: primera fase de recuperacion sobre corpus grandes con un modelo de 4B cuantizado en int8 que cabe en memoria de CPU.
- Evaluacion reproducible de infraestructura de inferencia: al fijar runtime, tokenizer, receta de tensores y encoding de vectores, sirve como referencia controlada para comparar versiones de ONNX Runtime o configuraciones de hardware.
- Prototipado sin GPU: validar un sistema de embeddings en estaciones de trabajo o CI antes de migrar a un despliegue con acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica para el perfil declarado; la inferencia es en CPU x64 Linux.
- Memoria RAM estimada: el fichero de pesos ronda los 4 GB, por lo que se recomienda al menos 8 GB de RAM libre para cargar el grafo y los datos externos con margen.
- CPU: se requiere soporte AVX2 (la variante del export es AVX2); sin AVX2 el modelo no es el adecuado.
- GPU recomendadas: no disponibles para este perfil; el artefacto esta pensado para CPU.
- Cabe en consumer GPU: no se documenta un perfil GPU para esta derivacion.
- Opciones de despliegue: ONNX Runtime en CPU (version fijada en el perfil de inferencia, con ORT 1.32 como referencia de prueba); no se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles. El modelo procesa una secuencia por invocacion y el autor advierte que los resultados difieren cuando distintas entradas comparten batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| mci-qwen3-embedding-4b-onnx-int8 | 4B | 512 tokens (limite operativo de esta derivacion) | ONNX int8 con datos externos | Apache-2.0 | Derivacion de empaquetado; CPU x64 AVX2; sin benchmarks publicados |
| Qwen/Qwen3-Embedding-4B | 4B | no disponible en esta ficha (consultar model card upstream) | safetensors y export ONNX | Apache-2.0 | Modelo base original; referencia para comparar calidad de embeddings |
| Export ONNX inline de Qwen3-Embedding-4B (quint8 AVX2) | 4B | no disponible | ONNX inline | Apache-2.0 | Segun el autor, fallo al cargar en ORT 1.32; esta derivacion lo sustituye |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo procesa una unica secuencia sin padding por invocacion; el autor documenta diferencias de resultados cuando distintas entradas comparten batch, lo que obliga a controlar el batching en produccion.
- El limite operativo es de 512 tokens; entradas mas largas requieren truncado o troceado previo.
- Es un modelo de embeddings, no generativo: no responde preguntas ni produce texto.
- La derivacion no ha sido reentrenada ni recuantizada; cualquier sesgo o limitacion del modelo base Qwen3-Embedding-4B se hereda sin cambios.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de recuperaciones irrelevantes si los embeddings se usan en dominios muy alejados de los datos del modelo base.
- Los idiomas soportados no estan documentados en esta ficha; verificar la model card del upstream antes de desplegar en entornos multilingues.
- El artefacto depende de la version de ONNX Runtime y del perfil de inferencia fijado; actualizar ORT sin revalidar puede romper la reproducibilidad.
- Modelo, datos externos y tokenizer deben usarse juntos y verificarse contra el manifiesto (tamanos y SHA-256) antes de abrir el grafo.
- Licencia Apache-2.0 permite uso comercial, pero requiere mantener la atribucion a Qwen y a esta derivacion segun los terminos de la licencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion por terceros.

## Enlaces

- Hugging Face (esta derivacion): https://huggingface.co/magiccodingman/mci-qwen3-embedding-4b-onnx-int8
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Revision upstream fijada: https://huggingface.co/Qwen/Qwen3-Embedding-4B/tree/1e989783831283ef06a82c1fe647cf42ce3284b7
- Manifiesto de adquisicion: https://huggingface.co/magiccodingman/mci-qwen3-embedding-4b-onnx-int8/blob/main/acquisition.json
- Licencia: https://huggingface.co/magiccodingman/mci-qwen3-embedding-4b-onnx-int8/blob/main/LICENSE
