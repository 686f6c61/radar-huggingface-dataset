# Diva24/mirage

## Resumen

Mirage es un modelo de vision-lenguaje orientado a la comprension de imagenes y la extraccion estructurada de informacion, publicado por el usuario Diva24 en Hugging Face bajo el paraguas tecnico de Cactus Compute. El modelo se distribuye a traves de la libreria `cactus-compute` y esta disenado para tareas como descripcion de escenas, deteccion de objetos zero-shot, segmentacion, OCR, clasificacion de imagenes, respuesta a preguntas visuales y respuesta a preguntas sobre documentos.

El repositorio ocupa aproximadamente 0,2 GB e incluye los pesos en formato `safetensors` junto con un artefacto propietario `mirage.cact` y la configuracion del modelo. La model card prioriza el ejemplo de uso mediante la API de Python `cactus.Mirage().describe("photo.png")`, que descarga y cachea el motor y los pesos en el primer uso. La licencia es Apache 2.0 y la model card declara soporte para ingles, aleman, frances, espanol, italiano, neerlandes y polaco.

La relevancia de Mirage radica en su enfoque hacia la extraccion estructurada y la integracion en pipelines ligeros de vision, no solo hacia la generacion de descripciones libres. No obstante, la informacion publica disponible es muy limitada: no se detallan parametros, arquitectura interna, datos de entrenamiento ni resultados de benchmarks, por lo que esta ficha debe leerse como una evaluacion preliminar basada exclusivamente en los metadatos y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, de, fr, es, it, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y artefacto propietario `.cact` |
| Tamano del repositorio | 0,2 GB |
| Libreria de despliegue | cactus-compute |
| Pipeline declarado | image-text-to-text |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la documentacion disponible. La model card no especifica si se trata de un transformer multimodal, un modelo hibrido, una combinacion de encoder visual y decoder de lenguaje, ni el numero de parametros o la longitud de contexto. Tampoco se detallan los datos de entrenamiento, el numero de tokens utilizados, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

El unico detalle tecnico relevante es la distribucion a traves de `cactus-compute`, que proporciona un motor de inferencia propio y binarios de runtime para distintas plataformas. El repositorio incluye un archivo `mirage.cact` junto con `mirage.safetensors` y la configuracion, lo que sugiere un formato empaquetado especifico para el runtime de Cactus. No se dispone de informacion sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento explicito.

## Capacidades

- Descripcion de imagenes y generacion de texto a partir de contenido visual.
- Deteccion de objetos, incluida deteccion zero-shot.
- Segmentacion de imagenes.
- Clasificacion de imagenes y clasificacion zero-shot.
- Respuesta a preguntas visuales (visual question answering).
- Respuesta a preguntas sobre documentos (document question answering), lo que implica capacidades de OCR y extraccion de texto.
- Extraccion estructurada de informacion, segun la descripcion de la model card.
- Soporte multilingue declarado para siete idiomas: ingles, aleman, frances, espanol, italiano, neerlandes y polaco.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modos de pensamiento explicito.

## Casos de uso

- Descripcion automatica de imagenes en catalogos de producto: el modelo puede generar descripciones textuales de fotografias para fichas de e-commerce, aprovechando su capacidad de image-to-text y su soporte multilingue para mercados europeos.
- Deteccion de objetos en control de calidad industrial: la deteccion zero-shot permite identificar defectos o componentes sin reentrenar el modelo para cada nueva categoria de objeto.
- Extraccion de datos de documentos escaneados: la capacidad de document question answering y OCR permite recuperar campos concretos de facturas, formularios o albaranes y devolverlos de forma estructurada.
- Moderacion de contenido visual: la clasificacion de imagenes y la clasificacion zero-shot permiten etiquetar contenido en categorias definidas en tiempo de inferencia.
- Accesibilidad: generacion de descripciones de imagenes para lectores de pantalla y aplicaciones de asistencia visual, con salida en varios idiomas.
- Analisis de imagenes medicas o tecnicas con segmentacion: la segmentacion permite aislar regiones de interes para su posterior analisis o medicion.
- Busqueda visual y organizacion de archivos: combinando descripcion y clasificacion, el modelo puede indexar imagenes por contenido semantico en un repositorio documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (0,2 GB) sugiere un modelo compacto, pero no se confirma el numero de parametros ni la precision de los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada. El tamano reducido del repositorio hace plausible su ejecucion en GPU de consumo, pero no hay datos oficiales.
- Opciones de despliegue: la via documentada es la libreria `cactus-compute` mediante `pip install -U cactus-compute` y la API `cactus.Mirage()`. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion publica no permite identificar modelos comparables con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Ausencia total de datos sobre arquitectura, parametros y entrenamiento, lo que impide evaluar su calidad tecnica de forma rigurosa.
- No hay benchmarks publicados que permitan validar las capacidades declaradas.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que sugiere una adopcion muy limitada y ausencia de validacion por parte de la comunidad.
- Riesgo de alucinacion inherente a los modelos de vision-lenguaje: las descripciones y respuestas pueden contener detalles no presentes en la imagen.
- El soporte multilingue se declara en la model card, pero no se aportan evaluaciones por idioma; el rendimiento en espanol, polaco o neerlandes podria ser inferior al del ingles.
- Dependencia de un runtime propietario (`cactus-compute`) y de un formato de pesos especifico (`.cact`), lo que limita la portabilidad frente a formatos estandar como GGUF.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones del runtime y de los binarios distribuidos por Cactus Compute, que pueden tener terminos independientes.
- No se documentan limitaciones de contexto, sesgos conocidos ni restricciones de uso responsables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Diva24/mirage
- Repositorio original de referencia: https://huggingface.co/Cactus-Compute/mirage
- Blog y playground del modelo: https://cactuscompute.com/blog/mirage
- Documentacion de la API de Python: https://cactuscompute.com/blog/needle-python-docs
- Binarios de runtime y plataformas soportadas: https://huggingface.co/Cactus-Compute/cactus
- Codigo fuente: https://github.com/cactus-compute/cactus
