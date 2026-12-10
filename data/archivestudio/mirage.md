# ArchiveStudio/mirage

## Resumen

Mirage es un modelo de vision-lenguaje desarrollado por ArchiveStudio (con pesos y runtime asociados al ecosistema Cactus Compute) orientado a la comprension de imagenes y a la extraccion estructurada de informacion a partir de ellas. Se distribuye bajo la libreria `cactus-compute` y el pipeline `image-text-to-text`, y cubre tareas como descripcion de escenas, deteccion de objetos zero-shot, segmentacion, clasificacion de imagenes, respuesta a preguntas visuales (VQA) y pregunta-respuesta sobre documentos (document QA), incluyendo OCR y relaciones espaciales.

El modelo se publica con licencia Apache 2.0 y soporte declarado para siete idiomas (ingles, aleman, frances, espanol, italiano, neerlandes y polaco), lo que lo situa como una opcion multilingue para tareas de vision. El repositorio ocupa aproximadamente 0,2 GB e incluye los artefactos `mirage.cact`, `mirage.safetensors` y la configuracion del modelo, pensados para ejecutarse mediante el runtime propio de Cactus Compute.

La relevancia actual de Mirage radica en su enfoque hacia la extraccion estructurada y el uso en entornos con runtime ligero (Cactus), lo que facilita su despliegue en plataformas diversas. No obstante, la informacion publica disponible es escasa: no se detallan el numero de parametros, la longitud de contexto ni los datos de entrenamiento, por lo que varios apartados de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo vision-lenguaje, pipeline image-text-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, de, fr, es, it, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`mirage.safetensors`) y formato propio `mirage.cact` |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo (tipo de transformer, componente de vision, mecanismo de atencion o si emplea alguna variante hibrida). La model card unicamente indica que se trata de un modelo de vision para comprension de imagenes y extraccion estructurada, con tareas declaradas de deteccion de objetos, segmentacion, clasificacion, VQA y document QA.

Tampoco se detallan los datos de entrenamiento: no hay cifras sobre numero de tokens, composicion del dataset, resolucion de imagen de entrada ni si se aplicaron tecnicas de ajuste como RLHF o DPO. El unico dato tecnico verificable es el empaquetado: los pesos se distribuyen en `mirage.safetensors` junto con un artefacto `mirage.cact` y la configuracion, disenados para el runtime de Cactus Compute, que descarga y cachea el motor y los pesos en el primer uso.

## Capacidades

- Descripcion de imagenes y escenas a partir de una fotografia de entrada.
- Deteccion de objetos, incluida deteccion zero-shot (clases no vistas durante el entrenamiento declarado).
- Segmentacion de imagenes.
- Clasificacion de imagenes y clasificacion zero-shot de imagenes.
- Respuesta a preguntas visuales (visual question answering).
- Pregunta-respuesta sobre documentos (document question answering), con soporte declarado de OCR.
- Extraccion estructurada de informacion (relaciones espaciales y decisiones segun la vista previa de la model card).
- Capacidades multilingues en siete idiomas: ingles, aleman, frances, espanol, italiano, neerlandes y polaco.
- Soporte de tool calling, agentes o modo de razonamiento explicito: no disponible en la informacion publicada.

## Casos de uso

- Descripcion automatica de imagenes en catalogos: el modelo puede generar descripciones de escenas para poblar metadatos de productos o archivos fotograficos, usando la API `describe` del paquete `cactus-compute`.
- Digitalizacion de documentos con OCR y document QA: extraccion de texto y respuesta a preguntas sobre facturas, formularios o contratos escaneados, aprovechando la tarea de document question answering declarada.
- Deteccion de objetos en flujos de inspeccion visual: uso de deteccion zero-shot para localizar categorias no contempladas en un entrenamiento previo, sin reentrenar el modelo.
- Moderacion y clasificacion de contenido visual: clasificacion de imagenes y clasificacion zero-shot para etiquetar contenido en pipelines de revision.
- Segmentacion para edicion o analisis: generacion de mascaras de segmentacion en herramientas de edicion de imagen o analisis de escenas.
- Asistentes de accesibilidad: descripcion de imagenes y respuesta a preguntas visuales para usuarios con discapacidad visual, con soporte multilingue en siete idiomas.
- Analisis de imagenes en movilidad o entornos con recursos limitados: el runtime de Cactus Compute y el tamano reducido del repositorio (0,2 GB) apuntan a despliegues ligeros, aunque no se dispone de cifras de latencia ni de plataformas soportadas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parametros ni cuantizaciones).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el runtime de Cactus Compute declara binarios y plataformas soportadas en su repositorio, pero no se detallan en la informacion proporcionada.
- Opciones de despliegue: paquete Python `cactus-compute` (API `cactus.Mirage()`), con runtime propio de Cactus; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mirage (ArchiveStudio) | no disponible | no disponible | Apache 2.0 | Vision-lenguaje multilingue (7 idiomas), runtime Cactus, repo de 0,2 GB |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | No se dispone de datos verificables de modelos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa fiable con modelos de la misma categoria (vision-lenguaje orientados a deteccion, segmentacion y document QA), ya que faltan parametros, contexto y resultados de benchmarks del propio modelo.

## Limitaciones y advertencias

- Ausencia de datos tecnicos: no se publican parametros, contexto, composicion del entrenamiento ni cuantizaciones, lo que dificulta evaluar su idoneidad para produccion.
- Riesgo de alucinacion: como modelo generativo de vision-lenguaje, puede producir descripciones o respuestas no respaldadas por la imagen; no hay datos publicados sobre tasas de error.
- Sesgos: no se documentan sesgos conocidos ni la composicion del dataset, por lo que no es posible evaluar su comportamiento en dominios sensibles.
- Limitaciones de idioma: el soporte se declara para siete idiomas, pero no se especifica el nivel de calidad por idioma ni si el OCR cubre todos ellos.
- Dependencia del runtime: el uso esta ligado al paquete `cactus-compute` y al formato `mirage.cact`; no se confirma compatibilidad con ecosistemas de inferencia estandar.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar los terminos del runtime de Cactus Compute, que puede tener condiciones propias.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin historial de actualizaciones, lo que sugiere un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArchiveStudio/mirage
- Repositorio de referencia del autor en Hugging Face: https://huggingface.co/Cactus-Compute/mirage
- Blog y playground del modelo: https://cactuscompute.com/blog/mirage
- Documentacion de la API Python: https://cactuscompute.com/blog/needle-python-docs
- Binarios del runtime y plataformas soportadas: https://huggingface.co/Cactus-Compute/cactus
- Codigo fuente: https://github.com/cactus-compute/cactus
