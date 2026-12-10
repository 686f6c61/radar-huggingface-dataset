# MBZUAI/Omni-Embed-Mini-0.9B-onnx

## Resumen

Omni-Embed Mini 0.9B es un modelo de embeddings multimodales desarrollado por MBZUAI (Universidad Mohammed bin Zayed de Inteligencia Artificial) que proyecta texto, imagenes, video, voz, audio general y paginas de documentos en un unico espacio vectorial de 1024 dimensiones. Resuelve el problema de la recuperacion cross-modal con un solo codificador, evitando tener que mantener modelos separados por modalidad y espacios de embedding incompatibles entre si.

Esta ficha concreta corresponde a la exportacion ONNX del modelo, disenada explicitamente para ejecutarse en navegador sobre WebGPU mediante JavaScript y no a traves de la arquitectura estandar de transformers.js. Se distribuye en dos precisiones empaquetadas como bundles de seis grafos: `fp16/` (1,89 GB) y `q8/` (1,39 GB, aproximadamente la mitad de memoria en uso). El repositorio completo ocupa 2,8 GB.

El modelo es relevante por tres motivos: unifica seis modalidades en un espacio comun, ofrece una ruta de despliegue en cliente (sin servidor) mediante WebGPU, y publica un paper con la metodologia de destilacion densa empleada para evitar el olvido de modalidades durante el entrenamiento. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con backbone, torre de vision, codificadores de audio (Whisper y Dasheng) y proyectores por modalidad; exportada como bundle de seis grafos ONNX |
| Parametros totales | 0,9B (segun denominacion del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (1,89 GB) y q8 (1,39 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos separados: `backbone/model.onnx`, `backbone/embed_tokens.onnx`, `vision_encoder/model.onnx`, `whisper_encoder/`, `dasheng_encoder/`, `projectors/*.onnx`) |
| Dimension del embedding | 1024 |
| Modalidades | texto, imagen, video, voz, audio general y paginas de documento |
| Tamano del repositorio | 2,8 GB |

## Arquitectura y entrenamiento

La arquitectura se organiza en torno a un backbone transformer que recibe `inputs_embeds` (no tokens crudos) y una tabla de embeddings separada (`embed_tokens.onnx`), lo que permite al cliente componer las entradas de cada modalidad antes de invocar el backbone. La vision se procesa con una torre dedicada que acepta una imagen por llamada y expone tres entradas, de las cuales dos las calcula el llamador en JavaScript. El audio se cubre con dos codificadores independientes: uno derivado de Whisper para voz y otro denominado Dasheng para audio general. Los proyectores por modalidad alinean cada representacion en el espacio comun de 1024 dimensiones.

El entrenamiento, descrito en el paper "Binding Modalities Without Forgetting via Dense Distillation" (arXiv 2610.02148), emplea destilacion densa para incorporar modalidades nuevas sin degradar las ya aprendidas, un problema habitual en modelos multimodales incrementales. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset. Cada componente fue verificado contra su referencia en PyTorch antes de la exportacion, con resultados en `conversion_metadata.json` y `parity_report.json`.

Un detalle tecnico critico es que el preprocesado forma parte del modelo: una imagen fija se escala a 224 con PIL bilinear y luego a 256 con bicubic compatible con Pillow. Sustituir ese paso por un redimensionado de canvas del navegador desplaza el embedding final a coseno 0,734, de modo que los vectores generados con otra cadena de preprocesado no deben mezclarse en un mismo indice.

## Capacidades

- Generacion de embeddings de texto en 1024 dimensiones para busqueda semantica y recuperacion.
- Embeddings de imagen alineados con los de texto en el mismo espacio vectorial.
- Embeddings de video (procesado por fotogramas o clips, segun el flujo del cliente).
- Embeddings de voz mediante el codificador derivado de Whisper.
- Embeddings de audio general mediante el codificador Dasheng.
- Embeddings de paginas de documento, habilitando recuperacion sobre documentos escaneados.
- Recuperacion cross-modal: consulta en texto contra indice de imagenes, audio o video, y viceversa.
- Ejecucion en navegador sobre WebGPU con JavaScript, sin backend de inferencia.
- Bundle q8 con degradacion medida: sobre un indice de 6.000 elementos devuelve el mismo mejor resultado en 12 de 14 consultas y coincide en 9,8 de los 10 primeros resultados.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido; el modelo es exclusivamente de representacion (feature-extraction).

## Casos de uso

- Busqueda semantica en aplicaciones web sin backend: al ejecutarse en el navegador con WebGPU, el modelo permite indexar y consultar documentos del usuario en local, sin enviar contenido a un servidor, lo que simplifica el cumplimiento de privacidad.
- Recuperacion de imagenes por descripcion textual: un catalogo de productos o un archivo fotografico se indexa con embeddings de imagen y se consulta con lenguaje natural en el mismo espacio de 1024 dimensiones.
- Busqueda en archivos de audio y transcripciones: el codificador Whisper permite indexar reuniones o notas de voz y recuperarlas por consulta textual, util en herramientas de productividad.
- Procesamiento de documentos escaneados: la modalidad de paginas de documento permite construir indices de recuperacion sobre PDFs y digitalizaciones sin pipeline OCR separado.
- Moderacion y deduplicacion de contenido multimedia: comparar embeddings de video, audio e imagen permite detectar contenido duplicado o similar entre modalidades.
- Recomendacion cross-modal: emparejar preferencias textuales de un usuario con elementos visuales o audiovisuales de un catalogo, aprovechando que todas las modalidades comparten espacio.
- Asistentes en el cliente con memoria semantica: almacenar interacciones pasadas como vectores en el navegador y recuperar contexto relevante en cada turno, sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento documentada es la comparacion entre precisiones sobre un indice de 6.000 elementos: el bundle q8 devuelve el mismo mejor resultado que fp16 en 12 de 14 consultas y coincide en 9,8 de los 10 primeros resultados.

## Requisitos de hardware

- VRAM o memoria estimada: el bundle fp16 ocupa 1,89 GB en disco; el q8 ocupa 1,39 GB y consume aproximadamente la mitad de memoria en uso, segun el autor.
- Al ser una exportacion ONNX para WebGPU, el requisito principal es memoria de GPU compartida con el navegador; no se especifican requisitos minimos de VRAM.
- GPUs de escritorio: cualquier GPU con soporte WebGPU (familia RTX de NVIDIA, Radeon RX de AMD, Arc de Intel) deberia poder cargar el bundle fp16; el q8 esta pensado para dispositivos que no retienen fp16.
- GPUs de centro de datos (A100, H100): no se documenta un flujo de despliegue especifico, aunque los grafos ONNX son ejecutables con runtimes ONNX estandar.
- Cabe en GPU de consumo: si, con el bundle q8 como opcion para equipos con memoria limitada.
- Opciones de despliegue: navegador con WebGPU y JavaScript (flujo principal documentado); ONNX Runtime para otros entornos. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de embeddings.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de embeddings multimodales con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El preprocesado de imagen es parte del modelo: usar otra cadena de redimensionado (por ejemplo, canvas del navegador) altera los embeddings (coseno 0,734) e invalida la mezcla de vectores en un mismo indice.
- El bundle q8 no es identico al fp16: en la medicion del autor falla el mejor resultado en 2 de 14 consultas y difiere en 0,2 de los 10 primeros resultados de media. No deben mezclarse vectores de ambas precisiones en un mismo indice.
- El modelo no es una arquitectura estandar de transformers.js: requiere orquestacion manual en JavaScript del splice, el pooling y dos de las tres entradas de la torre de vision. Un cliente que ignore `manifest.json` producira resultados incorrectos.
- La torre de vision procesa una imagen por llamada, lo que limita el throughput en indexacion masiva de video.
- No se documentan los idiomas soportados; el rendimiento multilingue es desconocido y debe validarse antes de desplegar en produccion con idiomas distintos del ingles.
- No se especifica la longitud de contexto del backbone, dato necesario para indexar documentos largos.
- Riesgo de alucinacion: no aplica directamente, al ser un modelo de embeddings y no generativo, pero la recuperacion puede devolver resultados poco relevantes en dominios alejados de los datos de entrenamiento.
- Sesgos: no documentados en la informacion disponible; cabe esperar sesgos heredados de los datos de entrenamiento, no publicados.
- Licencia Apache 2.0: permite uso comercial y modificacion, con obligacion de conservar avisos de licencia y atribucion.
- La fecha de publicacion del paper (2026) y el bajo numero de descargas (38) indican un modelo reciente con poca validacion externa; conviene realizar evaluacion propia antes de adoptarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/MBZUAI/Omni-Embed-Mini-0.9B-onnx
- Pagina del proyecto: https://omniembed.cvmbzuai.com/
- Demo en vivo: https://demo-omniembed.cvmbzuai.com/
- Paper (arXiv 2610.02148): https://arxiv.org/abs/2610.02148
- Paper en Hugging Face: https://huggingface.co/papers/2610.02148
- Repositorio GitHub: https://github.com/k-m-irfan/Omni-Embed-Mini
