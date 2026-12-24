# balllvin/LFM3-Omni-2B-abliterated-ONNX-WebGPU

## Resumen

LFM3-Omni-2B-abliterated-ONNX-WebGPU es una exportación a ONNX del modelo multimodal LFM3-Omni-2B-abliterated, publicada por el usuario balllvin en Hugging Face el 15 de noviembre de 2026. El modelo original pertenece a la familia LFM3-Omni (Liquid Foundation Model 3 Omni) de 2.000 millones de parámetros, orientada a tareas de imagen-texto-a-texto (image-text-to-text) con capacidad conversacional. Esta versión concreta ha sido cuantizada en formato q4f16 y empaquetada para ejecutarse en el navegador mediante onnxruntime-web y WebGPU, lo que permite inferencia local sin servidor.

La variante "abliterated" indica que el modelo base ha sido modificado mediante una técnica de ablación de direcciones de rechazo, orientada a reducir las negativas del modelo ante ciertas solicitudes. Se trata de un derivado no oficial, no auditado por el desarrollador original, con implicaciones de seguridad que conviene tener presentes.

Su relevancia radica en el despliegue en cliente: gracias al formato ONNX q4f16 y al backend WebGPU, el modelo puede cargarse y ejecutarse directamente en navegadores compatibles, lo que reduce la dependencia de infraestructura GPU en servidor. El repositorio ocupa 1,6 GB y el acceso está restringido (gated), requiriendo la aceptación de condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-Omni (transformer multimodal, segun nomenclatura de la familia); detalles internos no disponibles |
| Parametros totales | 2B (2.000 millones, segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16 (ONNX) |
| Idiomas soportados | no disponible (la model card no publica lista de idiomas) |
| Licencia | lfm1.0 (licencia propia de Liquid AI) |
| Formato de pesos | ONNX (repo de 1,6 GB), orientado a onnxruntime-web y WebGPU |

Otros datos relevantes del repositorio:

| Campo | Valor |
|---|---|
| ID | balllvin/LFM3-Omni-2B-abliterated-ONNX-WebGPU |
| Autor | balllvin |
| Libreria | onnxruntime |
| Pipeline | image-text-to-text |
| Modelo base | balllvin/LFM3-Omni-2B-abliterated |
| Tarea / tags | onnxruntime, onnx, webgpu, onnxruntime-web, q4f16, multimodal, abliterated, conversational, custom_code |
| Acceso | Restringido (gated) |
| Descargas | 5 |
| Likes | 0 |
| Tamano del repo | 1,6 GB |
| Fecha de creacion | 2026-11-15 |
| Ultima actualizacion | 2026-12-19 |

## Arquitectura y entrenamiento

No se dispone de documentacion detallada de la arquitectura en la informacion proporcionada. Por la nomenclatura de la familia LFM3-Omni y el pipeline declarado (image-text-to-text), se trata de un modelo multimodal que acepta imagenes y texto y genera texto, con soporte conversacional. El tamaño declarado es de 2.000 millones de parametros. No consta que sea un modelo de mezcla de expertos (MoE), por lo que no se reportan parametros activos.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones concretas de inferencia como decodificacion especulativa o atencion lineal. Si se indica que el modelo incluye codigo personalizado (tag custom_code), habitual en modelos con arquitectura propia registrada en Transformers.

La variante "abliterated" proviene de un proceso de ablacion aplicado sobre el modelo base por el autor del repo; no se han publicado detalles tecnicos del procedimiento ni de su impacto evaluado en el rendimiento. La cuantizacion q4f16 reduce el peso de los parametros a 4 bits con activaciones o acumulacion en 16 bits, lo que permite el despliegue en navegador a costa de una perdida de precision no cuantificada.

## Capacidades

- Generacion de texto conversacional en modo multiturno.
- Comprension de imagenes combinada con texto (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas sobre contenido visual y conversacion con imagenes.
- Capacidades reducidas de rechazo por la modificacion abliterated, orientada a disminuir negativas del modelo.
- Inferencia en navegador mediante onnxruntime-web y WebGPU.
- Ejecucion local sin servidor de inferencia dedicado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (sin lista de idiomas publicada).
- Capacidades de audio: no disponible (el modelo se declara omni, pero el pipeline indicado solo cubre imagen-texto-a-texto).

## Casos de uso

- Asistentes web sin backend de IA: el modelo se integra en una aplicacion cliente con WebGPU y onnxruntime-web, de modo que el usuario ejecuta la inferencia en su propio navegador y evita enviar datos a un servidor.
- Demostraciones y prototipos interactivos en paginas estaticas: permite publicar una demo de vision-lenguaje en un sitio estatico sin aprovisionar GPUs en la nube, gracias al paquete ONNX de 1,6 GB y a la cuantizacion q4f16.
- Descripcion automatica de imagenes en herramientas de accesibilidad: el flujo imagen-texto permite generar texto alternativo o descripciones en el propio dispositivo del usuario, sin subir las imagenes a terceros.
- Clasificacion y extraccion de informacion a partir de capturas o fotografias: el modelo puede responder preguntas sobre contenido visual en un flujo conversacional de una o varias vueltas, siempre que el contexto lo permita (longitud no disponible).
- Evaluacion de la tecnica abliterated en entornos de investigacion: sirve para estudiar el efecto de la ablacion de rechazo sobre un modelo multimodal de 2B y medir el equilibrio entre utilidad y seguridad, siempre con fines experimentales.
- Integracion en aplicaciones de escritorio basadas en Electron o envoltorios de navegador con WebGPU: permite reutilizar el mismo artefacto ONNX para inferencia local en clientes de escritorio sin empaquetar un runtime CUDA completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con el artefacto q4f16 de 1,6 GB, el peso de pesos en memoria se situa del orden de 1,6 GB, a lo que hay que sumar activaciones y estado del runtime; la cifra exacta de pico de memoria no esta publicada.
- Ejecucion en GPU: el despliegue objetivo es WebGPU en navegador, por lo que requiere un navegador con WebGPU habilitado (Chromium moderno o equivalente) y una GPU compatible con dicho backend.
- GPU de servidor (A100, H100): no documentado; el formato esta orientado a cliente, no a servidor.
- GPU de consumo (RTX 4090 y similares): no documentado. Un modelo cuantizado a 4 bits de 2B es candidato a ejecutarse en GPU de consumo con suficiente memoria, pero no hay cifras oficiales para esta exportacion.
- Opciones de despliegue: onnxruntime-web con backend WebGPU es la via principal segun los tags del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de comparativas oficiales en la informacion proporcionada. Se comparan a continuacion solo aspectes estructurales conocidos:

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| balllvin/LFM3-Omni-2B-abliterated-ONNX-WebGPU | 2B | no disponible | ONNX q4f16 | lfm1.0 | Derivado abliterated, acceso gated, orientado a WebGPU |
| balllvin/LFM3-Omni-2B-abliterated | 2B | no disponible | no disponible | heredada de LFM3-Omni | Modelo base de esta exportacion |
| LFM3-Omni-2B original | 2B | no disponible | no disponible | lfm1.0 | No incluido en la informacion proporcionada como entrada separada |

No hay datos de benchmarks publicados para esta exportacion, por lo que no es posible comparar rendimiento cuantitativo con alternativas.

## Limitaciones y advertencias

- Modelo abliterated: la ablacion de direcciones de rechazo reduce las negativas del modelo y puede aumentar la generacion de contenido inapropiado o inseguro. No es adecuado para produccion sin filtros adicionales.
- Derivado no oficial: publicado por un tercero (balllvin), no por Liquid AI; no consta auditoria ni validacion del autor original.
- Licencia lfm1.0: la licencia de la familia original puede imponer condiciones de uso comercial, atribucion o restricciones por volumen; debe revisarse antes de utilizar el modelo en produccion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que afecta a la distribucion automatizada y a la integracion en pipelines.
- Cuantizacion q4f16: introduce perdida de precision no cuantificada frente al modelo base, con posible degradacion en tareas sensibles, en especial en comprension de imagenes.
- Longitud de contexto no disponible: se desconoce la ventana maxima, por lo que no se puede garantizar el funcionamiento en conversaciones largas o documentos extensos.
- Idiomas no disponibles: no hay lista oficial de idiomas soportados para esta exportacion.
- Compatibilidad de navegador: dependiente de WebGPU; navegadores o equipos sin soporte no podran ejecutar el modelo.
- Riesgo de alucinacion: habitual en modelos de 2B en comprension de imagenes y texto; no se han publicado evaluaciones de fiabilidad.
- Tamano del repo de 1,6 GB: puede implicar tiempos de carga altos en cliente, especialmente en conexiones lentas.
- Descargas y likes muy bajos (5 descargas, 0 likes): escasa validacion por parte de la comunidad.
- Documentacion minima de la model card: sin ficha tecnica detallada de entrenamiento, datos o evaluaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/balllvin/LFM3-Omni-2B-abliterated-ONNX-WebGPU
- Modelo base: https://huggingface.co/balllvin/LFM3-Omni-2B-abliterated
- Documentacion de onnxruntime-web (referencia del runtime indicado en los tags): no se ha incluido en la informacion proporcionada
- Paper, blog o demo oficial: no disponibles en la informacion proporcionada
