# mradermacher/Super-Vision-Qwen3.5-9B-GGUF

## Resumen

Super-Vision-Qwen3.5-9B es un modelo multimodal de tipo vision-lenguaje construido sobre una base Qwen3.5 de 9B y afinado por rohanarun para tareas de segmentacion, grounding visual y razonamiento sobre imagenes. La version aqui descrita es la cuantizacion GGUF publicada por mradermacher, que convierte los pesos originales en formatos optimizados para inferencia local con llama.cpp y derivados, manteniendo los ficheros mmproj necesarios para el procesamiento de imagen.

El modelo resuelve el problema de ejecutar tareas de vision y grounding en hardware de consumo, algo habitualmente reservado a modelos mucho mas grandes o a APIs en la nube. Al partir de una base de 9B parametros (8.953.803.264 exactos) y ofrecer cuantizaciones desde Q2_K hasta f16, permite desplegar un pipeline multimodal completo en una sola GPU consumer o incluso en CPU con cuantizaciones agresivas.

Su relevancia actual radica en la combinacion de tres factores: licencia Apache 2.0 (uso comercial sin restricciones adicionales), disponibilidad de cuantizaciones listas para usar y una orientacion especifica a segmentacion y grounding, capacidades menos cubiertas por los modelos genericos de vision-lenguaje. La model card original no documenta la longitud de contexto ni la composicion del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) sobre base Qwen3.5; detalles no disponibles |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con ficheros mmproj separados para el encoder visual) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo multimodal con capacidad de vision, segmentacion, grounding y razonamiento, construido sobre una base Qwen3.5 de 9B. La presencia de ficheros mmproj separados (en Q8_0 y f16) confirma una arquitectura de dos componentes: un encoder visual proyectado al espacio del modelo de lenguaje, formato habitual en la familia Qwen-VL y compatible con llama.cpp.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). Las etiquetas de la model card mencionan "halo" y "whitecircle", terminos propios del autor que no vienen acompanados de explicacion tecnica.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes.
- Segmentacion de imagenes (segmentation), segun las etiquetas del modelo.
- Grounding visual: localizacion de objetos o regiones descritas en lenguaje natural.
- Razonamiento visual multi-paso (etiqueta "reasoning").
- Procesamiento de imagen mediante encoder visual separado (mmproj).
- Conversacion multi-turno (etiqueta "conversational").
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponibles en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles.
- Modo thinking explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Anotacion automatica de datasets de vision: el modelo puede generar mascaras o bounding boxes a partir de descripciones textuales, acelerando el etiquetado de imagenes para entrenar otros modelos de deteccion o segmentacion.
- Grounding en sistemas de busqueda visual: dado un catalogo de imagenes y una consulta en lenguaje natural, localizar el objeto descrito y devolver su region, util en comercio electronico o gestion de activos digitales.
- Preprocesado en pipelines de robotica o inspeccion industrial: identificar y delimitar regiones de interes en imagenes de camara antes de un analisis posterior, ejecutandose en local gracias a las cuantizaciones Q4/Q5.
- Asistentes de accesibilidad: describir y localizar elementos en imagenes para usuarios con discapacidad visual, con despliegue en hardware consumer y sin dependencia de APIs externas.
- Moderacion de contenido visual: clasificar y localizar regiones problematicas en imagenes subidas por usuarios, aprovechando la licencia Apache 2.0 para integrarlo en productos comerciales.
- Prototipado rapido de aplicaciones multimodal: con cuantizaciones Q4_K_M de 5,8 GB, un desarrollador puede validar un flujo de vision-lenguaje en una unica GPU consumer antes de escalar a un modelo mayor.
- Analisis de documentos e imagenes tecnicas: extraer y razonar sobre regiones concretas de capturas, planos o diagramas en flujos de automatizacion internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto y encoder visual):
  - Q2_K: unos 4,0 GB de pesos; ~5-6 GB totales.
  - Q4_K_M: 5,8 GB de pesos; ~7-8 GB totales con mmproj Q8_0 (0,7 GB) y contexto moderado.
  - Q6_K: 7,5 GB de pesos; ~9-10 GB totales.
  - Q8_0: 9,6 GB de pesos; ~11-12 GB totales.
  - f16: 18,0 GB de pesos; ~20 GB totales.
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K/Q8_0 con contexto amplio; RTX 3090 o 4080 (16-24 GB) para Q5/Q6; RTX 4060 Ti 16 GB o 4070 (12 GB) para Q4_K_M.
- Cabe en GPU consumer: si, desde Q4_K_M en 8 GB (con contexto limitado) hasta Q8_0 en 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF y mmproj; los pesos originales en transformers requieren el repositorio base rohanarun/Super-Vision-Qwen3.5-9B.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Super-Vision-Qwen3.5-9B (esta ficha) | 8,95B | no disponible | Apache 2.0 | GGUF, safetensors | Enfoque en segmentacion y grounding |
| Qwen2.5-VL-7B | 7B aprox. | 32k (segun version) | Apache 2.0 | safetensors, GGUF | Vision-lenguaje generalista |
| Llama 3.2 Vision 11B | 11B aprox. | 128k | Llama Community License | safetensors, GGUF | Vision generalista, licencia con restricciones |
| MiniCPM-V 2.6 | 8B aprox. | 32k aprox. | Apache 2.0 (segun version) | safetensors, GGUF | Vision-lenguaje compacto |

Los datos de los modelos alternativos corresponden a conocimiento general de la familia y no se han verificado contra la informacion proporcionada en esta busqueda; las cifras exactas de contexto y rendimiento deben confirmarse en sus respectivas model cards.

## Limitaciones y advertencias

- La model card solo declara soporte de ingles; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- No se documentan datos de entrenamiento, por lo que no es posible evaluar sesgos conocidos ni la calidad del dataset.
- Riesgo de alucinacion: como todo modelo generativo multimodal, puede describir o localizar objetos inexistentes en la imagen; requiere validacion en produccion.
- La longitud de contexto no esta publicada; conviene probar empiricamente el limite antes de disenar flujos con imagenes grandes o multiples imagenes.
- Las cuantizaciones Q2_K y Q3_K_M degradan la calidad de forma notable segun las propias notas del cuantizador; para tareas de grounding fino se recomienda Q5_K_M o superior.
- El modelo base es un afinamiento de terceros (rohanarun) sobre Qwen3.5; no hay garantias de soporte ni mantenimiento por parte del autor original de Qwen.
- El repositorio GGUF ocupa 83,5 GB en total; descargar solo los ficheros necesarios (un quant y un mmproj) para evitar consumo excesivo de disco.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base Qwen3.5 subyacente mantiene la misma licencia en su version original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Super-Vision-Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/rohanarun/Super-Vision-Qwen3.5-9B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Super-Vision-Qwen3.5-9B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos al cuantizador: https://huggingface.co/mradermacher/model_requests
