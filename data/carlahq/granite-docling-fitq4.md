# carlahq/granite-docling-fitq4

## Resumen

`carlahq/granite-docling-fitq4` es una distribucion en un unico fichero del modelo `ibm-granite/granite-docling-v2-500m` de IBM, empaquetada en el formato propietario FITQ v1 y preparada para inferencia en navegador mediante WebGPU a traves del runtime `@carlahq/jax-runtime` (basado en `@jax-js/jax`). El modelo resuelve el problema de ejecutar un parser de documentos multimodal (imagen-texto a texto) completamente en el cliente, sin necesidad de servidor ni de descargar pesos en `safetensors` por separado.

La particularidad tecnica es la mezcla de precisiones dentro de un mismo contenedor `model.fitq` de 650,6 MiB: el decodificador de texto usa cuantizacion de 4 bits con rotacion (FITQ4) y embeddings atados en `int8row`, mientras que la torre de vision y el conector se almacenan como registros `F16` exactos (223 tensores). El resultado son 590 registros en un unico fichero de 682.250.816 bytes, con tokenizer y ficheros de configuracion heredados del modelo base.

Es relevante porque demuestra una via practica de llevar OCR y parsing de documentos estructurados (Docling) a entornos WebGPU con un modelo de 500 millones de parametros, reduciendo el peso descargable a menos de 1 GB y eliminando la dependencia de infraestructura de servidor. La licencia Apache 2.0 del modelo base facilita su reutilizacion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal imagen-texto a texto (torre de vision + conector + decodificador de texto), segun el modelo base `ibm-granite/granite-docling-v2-500m` |
| Parametros totales | 500 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ4 (4 bits con rotacion) para el decodificador de texto; F16 exacto para vision y conector; embeddings atados en `int8row` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ v1 (`model.fitq`, 650,6 MiB, 590 registros); tokenizer en `tokenizer.json`; configuracion en JSON y `chat_template.jinja` |

## Arquitectura y entrenamiento

El modelo deriva de `ibm-granite/granite-docling-v2-500m`, un modelo multimodal de tipo imagen-texto a texto orientado al parsing de documentos (Docling). La distribucion de `carlahq` no reentrena el modelo: reempaqueta los pesos del modelo base en el contenedor FITQ v1. Dentro de ese contenedor, el decodificador de texto (`model.text_model.*`) se cuantiza a 4 bits con rotacion (FITQ4) y embeddings atados en `int8row`, mientras que la torre de vision (`model.vision_model.*`, 223 tensores) y el conector se conservan en F16 exacto para no degradar la extraccion visual.

El pipeline declarado es `image-text-to-text`, con etiquetas de `document-parsing` y `ocr`, lo que confirma que el modelo recibe imagenes de paginas o documentos y genera texto estructurado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La innovacion destacable de esta distribucion es el formato FITQ v1 de fichero unico, disenado para carga en WebGPU mediante `@carlahq/jax-runtime` y `@jax-js/jax`, con checksums SHA-256 incluidos en `SHA256SUMS`.

## Capacidades

- Parsing de documentos e imagenes a texto estructurado (pipeline `image-text-to-text`).
- OCR sobre imagenes de paginas, segun las etiquetas `ocr` y `document-parsing`.
- Generacion de texto conversacional (etiqueta `conversational` y `chat_template.jinja` incluido).
- Inferencia en navegador via WebGPU con el runtime `@carlahq/jax-runtime` (`createOfflineFitqSession`).
- Carga offline desde un unico fichero `model.fitq` con verificacion de longitud exacta en bytes.
- Soporte de hasta 2048 tokens nuevos por generacion segun el ejemplo de uso (`maxNewTokens: 2048`).
- Capacidades multilingues: no disponible.
- Tool calling, function calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de texto en el navegador: el modelo puede procesar imagenes de documentos directamente en el cliente WebGPU sin enviar datos a un servidor, lo que es adecuado para documentos sensibles o con requisitos de privacidad.
- Digitalizacion de facturas y formularios: al ser un modelo de parsing de documentos con OCR, puede convertir imagenes de formularios en texto estructurado para su posterior validacion en una aplicacion web.
- Procesamiento offline en aplicaciones de escritorio o PWA: el fichero unico `model.fitq` de 650,6 MiB permite empaquetar el modelo y ejecutarlo sin conexion mediante `createOfflineFitqSession`.
- Asistentes de lectura de documentos en portales web: el modelo puede integrarse en una interfaz web para que el usuario suba una imagen de pagina y reciba el texto extraido, con el coste de inferencia en el dispositivo del usuario.
- Pipelines de accesibilidad: conversion de imagenes de documentos a texto para lectores de pantalla, aprovechando la inferencia local sin latencia de red.
- Prototipado de OCR en entornos sin GPU dedicada: al ejecutarse sobre WebGPU, permite probar el modelo en portatiles con GPU integrada compatible, sin aprovisionar servidores.
- Archivado y busqueda documental: extraccion de texto de imagenes escaneadas para indexarlas en un buscador local en el navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero `model.fitq` ocupa 650,6 MiB (682.250.816 bytes); se requiere al menos ese espacio en memoria de GPU o memoria unificada, mas la sobrecarga del runtime y del contexto de generacion (no cuantificada en la informacion disponible).
- GPU recomendadas: no disponible; el runtime apunta a WebGPU, por lo que se orienta a GPUs con soporte WebGPU en navegador.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 500M en 4 bits con vision en F16; no se especifican modelos concretos de GPU.
- Opciones de despliegue: `@carlahq/jax-runtime` con `@jax-js/jax` sobre WebGPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `carlahq/granite-docling-fitq4` | 500M | no disponible | FITQ v1 (WebGPU) | Apache 2.0 | Hugging Face, 28 descargas |
| `ibm-granite/granite-docling-v2-500m` | 500M | no disponible | safetensors (modelo base) | Apache 2.0 (segun el modelo derivado) | Hugging Face |
| Alternativas de OCR/parsing de documentos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que la informacion proporcionada no incluye otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- El modelo es una redistribucion cuantizada del modelo base; la cuantizacion FITQ4 en el decodificador de texto puede introducir perdida de precision frente al modelo original en `safetensors`.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de alucinacion.
- La longitud de contexto no esta documentada, lo que dificulta planificar documentos largos.
- El formato FITQ v1 y el runtime `@carlahq/jax-runtime` son especificos de este ecosistema; no hay constancia de compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- La inferencia depende de WebGPU en el navegador; navegadores o dispositivos sin soporte WebGPU no podran ejecutarlo.
- El repo tiene 28 descargas y 0 likes, lo que indica un uso muy limitado y poca validacion comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `ibm-granite/granite-docling-v2-500m`.
- El ejemplo de uso fija `maxNewTokens: 2048`; generaciones mas largas no estan documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/carlahq/granite-docling-fitq4
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Fichero de pesos: https://huggingface.co/carlahq/granite-docling-fitq4/resolve/main/model.fitq
- Tokenizer: https://huggingface.co/carlahq/granite-docling-fitq4/resolve/main/tokenizer.json
