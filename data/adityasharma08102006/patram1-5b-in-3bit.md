# adityasharma08102006/Patram1.5B-in-3Bit

## Resumen

Patram 1.5B-in-3Bit es una version cuantizada a 3 bits del modelo multimodal Patram 1.5 7B de BharatGen, publicada por el usuario adityasharma08102006 en Hugging Face. El modelo original es un sistema de vision-lenguaje orientado a comprension de documentos visuales: lee imagenes de documentos, responde preguntas sobre formularios y tablas y extrae texto o campos estructurados. La version cuantizada aplica HQQ (Half-Quadratic Quantization) a 135 matrices del transformer, manteniendo en punto flotante la torre de vision, los embeddings y la cabeza de salida.

El problema que resuelve es la extraccion y comprension de informacion en documentos (OCR, extraccion clave-valor, comprension de tablas y graficos) con foco en documentos indios, segun las etiquetas del repositorio. Su relevancia actual reside en que reduce el peso de descarga del modelo original de aproximadamente 7,8 millones de parametros... aproximadamente 7.800 millones de parametros a 7,44 GB repartidos en siete ficheros SafeTensors, lo que facilita su despliegue en GPUs de gama media como una NVIDIA L4 de 24 GB mediante un endpoint con handler personalizado.

La numeracion "1.5B" del identificador puede inducir a confusion: no hace referencia a un modelo de 1.500 millones de parametros, sino a la version 1.5 del modelo, cuyo tamano original es de aproximadamente 7.800 millones de parametros. Ademas, el checkpoint se publica con una licencia Apache 2.0 y un conjunto de modulos Python personalizados (handler y requirements) para servir peticiones de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (tipo imagen-texto a texto) con capas cuantizadas HQQ; arquitectura base no detallada en la informacion disponible |
| Parametros totales | Aproximadamente 7.800 millones en el modelo original 7B; el recuento del checkpoint cuantizado no esta verificado |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; el handler limita el prompt a 4.096 caracteres y la generacion a entre 1 y 1.024 tokens nuevos (128 por defecto) |
| Tipos de cuantizacion | HQQ a 3 bits con tamano de grupo 64 en 135 matrices; el resto de tensores (torre de vision, embeddings y cabeza de salida) permanecen en punto flotante |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (siete ficheros, 7,44 GB en total) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion postentrenamiento del modelo bharatgenai/Patram1.5-7B, desarrollado por BharatGen Technology Foundation. La arquitectura subyacente es un modelo multimodal imagen-texto a texto con torre de vision, proyeccion hacia el espacio del modelo de lenguaje y un transformer decodificador de aproximadamente 7.800 millones de parametros. La cuantizacion HQQ se aplica a 135 matrices lineales con precision de 3 bits y grupo de 64, mientras que la torre de vision, los embeddings y la cabeza de salida se conservan en punto flotante, lo que explica que el tamano descargable (7,44 GB) no equivalga directamente a la memoria en tiempo de ejecucion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo original recibio ajuste por refuerzo (RLHF o DPO). Tampoco se detallan innovaciones tecnicas del entrenamiento en la model card proporcionada. El handler de referencia utiliza la plantilla de chat del checkpoint, decodificacion greedy y computo en FP32 para garantizar compatibilidad con las capas HQQ, seleccionando automaticamente la primera GPU CUDA disponible. No se ha realizado una evaluacion independiente del checkpoint cuantizado.

## Capacidades

- Comprension de imagenes de documentos: lectura de formularios, facturas y documentos visuales.
- Respuesta a preguntas visuales (visual question answering) sobre el contenido de la imagen.
- Extraccion de texto (OCR) desde la imagen del documento.
- Extraccion de campos clave-valor estructurados.
- Comprension de tablas y graficos.
- Generacion de texto conversacional en formato chat mediante la plantilla del modelo.
- Enfoque especifico en documentos indios, segun las etiquetas del repositorio.
- Soporte de un unico idioma: ingles.

## Casos de uso

- Extraccion de totales y campos de facturas: el modelo recibe la imagen de una factura y responde a preguntas como el importe total (ejemplo de la model card: "invoices total" devuelve una cifra en rupias), adecuado para automatizar la contabilidad de entradas documentales.
- Extraccion clave-valor de formularios: procesa formularios escaneados y devuelve pares de campo y valor, util en digitalizacion de archivos administrativos en ingles.
- OCR sobre documentos indios: la especializacion en documentos indios y la etiqueta OCR permiten extraer texto de documentos oficiales o administrativos escaneados.
- Comprension de tablas: responde preguntas sobre celdas y agrupaciones de tablas presentes en imagenes, util para convertir tablas en datos consultables.
- Comprension de graficos: interpreta graficos de documentos para responder preguntas sobre tendencias o valores.
- Despliegue de API privada de bajo coste: la model card propone crear un endpoint de inferencia dedicado con una sola GPU NVIDIA L4 de 24 GB, una replica y escalado a cero, adecuado para cargas esporadicas.
- Consulta local desde equipos sin GPU: el handler puede ejecutarse con una compilacion de PyTorch solo para CPU, con tiempos de varios minutos por respuesta corta, idoneo para pruebas o procesamiento no urgente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el checkpoint cuantizado no ha sido evaluado de forma independiente y remite a la model card del modelo original para sus capacidades y benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repo descargable ocupa 7,44 GB, pero la model card advierte que el tamano de descarga no determina la memoria en tiempo de ejecucion; la torre de vision, embeddings y cabeza de salida permanecen en punto flotante, y el handler usa computo en FP32.
- GPU recomendada: una NVIDIA L4 de 24 GB como punto de partida sugerido por la model card.
- Cabe en GPU de consumo: no disponible como afirmacion verificada; la model card no confirma compatibilidad con GPUs de consumo.
- Opciones de despliegue: Inference Endpoints de Hugging Face con Inference Toolkit y tarea Custom usando handler.py y requirements.txt; ejecucion local con Python 3.12 y el handler incluido; el handler usa la plantilla de chat y decodificacion greedy. No se mencionan vLLM, llama.cpp, Ollama, TGI ni otros motores.
- Latencia y throughput estimados: no disponibles; la model card indica que la inferencia en CPU puede tardar varios minutos para una respuesta corta y que la primera peticion tras inactividad puede requerir reintento.
- Limites del handler: una imagen de hasta 9 MiB antes de base64 y 16 megapixeles, prompt de hasta 4.096 caracteres y entre 1 y 1.024 tokens nuevos (por defecto 128).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Patram 1.5B-in-3Bit (este checkpoint) | Original ~7.800 millones; cuantizado HQQ 3 bits | No disponible (handler: prompt 4.096 caracteres, hasta 1.024 tokens nuevos) | Apache 2.0 | Hugging Face, 7,44 GB en 7 SafeTensors | Version cuantizada sin evaluacion independiente |
| bharatgenai/Patram1.5-7B | ~7.800 millones | No disponible | Apache 2.0 (segun la model card del checkpoint derivado) | Hugging Face | Modelo original; referencia para benchmarks segun la model card |
| Alternativas multimodales similares | No disponible | No disponible | No disponible | No disponible | No se han incluido modelos comparables en la informacion disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: la model card recomienda verificar los valores extraidos contra el documento real, implicito riesgo de errores en la extraccion.
- Limitaciones de contexto e idioma: solo ingles; sin datos de ventana de contexto del modelo base; el handler impone limites de 4.096 caracteres de prompt y 1.024 tokens nuevos, y acepta una sola imagen de hasta 9 MiB y 16 megapixeles.
- Restricciones de licencia: Apache 2.0, que permite uso comercial; la model card remite al fichero NOTICE original para la atribucion a BharatGen Technology Foundation.
- Caveats de produccion: el checkpoint no ha sido evaluado de forma independiente; el handler ejecuta modulos Python personalizados, por lo que conviene revisar la revision concreta antes de desplegarlo; el uso de FP32 para compatibilidad con HQQ puede incrementar la memoria y el coste de computo; en CPU la latencia es de varios minutos; tras inactividad puede ser necesario reintentar la primera peticion; el nombre "1.5B" no indica el tamano real del modelo (version 1.5, aproximadamente 7.800 millones de parametros).

## Enlaces

- Repositorio del checkpoint: https://huggingface.co/adityasharma08102006/Patram1.5B-in-3Bit
- Modelo base: https://huggingface.co/bharatgenai/Patram1.5-7B
- Blog de presentacion de Patram 1.5: https://bharatgen.com/blogs/introducing-patram-1-5
- Inference Endpoints: https://endpoints.huggingface.co/
- Documentacion de Inference Toolkit: https://huggingface.co/docs/inference-endpoints/engines/toolkit
- Precios de Inference Endpoints: https://huggingface.co/docs/inference-endpoints/pricing
- Guia de autoscaling: https://huggingface.co/docs/inference-endpoints/guides/autoscaling
- Gestion de tokens de Hugging Face: https://huggingface.co/settings/tokens
