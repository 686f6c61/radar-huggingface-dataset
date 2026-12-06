# chatpig/granite-docling-v2-2b-gguf

## Resumen

Granite-docling-v2-2b-gguf es la version cuantizada en formato GGUF del modelo ibm-granite/granite-docling-v2-2b, publicada por el usuario chatpig. Se trata de un modelo especializado en el procesamiento de documentos (document AI) desarrollado originalmente por IBM sobre la familia Granite, con 2.007.762.944 parametros totales. Su proposito es convertir documentos visuales (paginas escaneadas, papers, formularios) en representaciones estructuradas de texto, tarea conocida como document conversion o document understanding.

La relevancia de esta publicacion radica en que empaqueta el modelo base en formato GGUF, lo que facilita su despliegue en entornos con recursos limitados mediante herramientas de inferencia locales. El repositorio ocupa 2,5 GB e incluye, segun la model card, artefactos adicionales como un adaptador MTP (multi-token prediction) y un componente de vision CLIP, orientados a acelerar la inferencia y a procesar imagenes de entrada.

La licencia Apache 2.0 permite uso comercial sin restricciones significativas. No obstante, la informacion disponible sobre arquitectura interna, datos de entrenamiento y rendimiento es muy limitada, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Granite, orientado a document AI) |
| Parametros totales | 2.007.762.944 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles); se menciona un fichero nvfp4 y un adaptador bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 2,5 GB); el modelo base original en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la documentacion proporcionada. El modelo base pertenece a la familia Granite de IBM y esta especializado en document conversion, lo que implica un componente de vision (se referencia un fichero CLIP de vision, pig_docling_vision_bf16.gguf) combinado con un decoder de lenguaje. El numero de parametros (aproximadamente 2.000 millones) sugiere un modelo compacto disenado para tareas de extraccion y estructuración de contenido documental.

Respecto al entrenamiento, no se han publicado en la informacion disponible el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona un adaptador MTP (multi-token prediction) que, segun el autor, permite duplicar la velocidad de inferencia; se trata de una innovacion orientada a la decodificacion especulativa o predictiva de multiples tokens. No hay mas detalles tecnicos sobre el proceso de entrenamiento.

## Capacidades

- Conversion de documentos: transforma imagenes de paginas (papers, formularios, documentos escaneados) en texto estructurado, segun el ejemplo de uso con `--ref-image paper.png`.
- Procesamiento de vision: incorpora un componente CLIP de vision para interpretar imagenes de entrada.
- Aceleracion mediante MTP: soporta un adaptador de multi-token prediction que, segun el autor, duplica la velocidad.
- Generacion de texto: capacidades de decoder de lenguaje propias de la familia Granite (detalle no disponible).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Digitalizacion de papers academicos: el modelo puede recibir la imagen de una pagina (`--ref-image paper.png`) y producir una salida de texto estructurada, adecuada para construir bases de conocimiento o pipelines de indexacion.
- Extraccion de contenido de formularios y facturas: al estar especializado en document conversion, permite convertir documentos administrativos escaneados en texto procesable para sistemas de gestion.
- Procesamiento por lotes en local: al distribuirse en GGUF y ocupar 2,5 GB, puede ejecutarse en estaciones de trabajo sin GPU de datacenter para convertir lotes de documentos.
- Archivado y busqueda documental: la conversion a texto estructurado facilita la indexacion y busqueda semantica sobre grandes volumenes de documentos historicos.
- Preprocesado para pipelines de RAG: la salida del modelo puede alimentar sistemas de recuperacion aumentada, convirtiendo PDFs e imagenes en fragmentos de texto listos para embeddings.
- Aceleracion en produccion con MTP: en escenarios de alto volumen, el adaptador MTP permite reducir el coste por documento al duplicar la velocidad de generacion, segun las indicaciones del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 2.000 millones de parametros, la inferencia en cuantizacion de 4 bits requiere aproximadamente 1,5-2 GB de VRAM para los pesos, mas el consumo adicional del componente de vision y del contexto.
- GPU recomendadas: tarjetas consumer como RTX 3060 (12 GB), RTX 4060 Ti o RTX 4090 son suficientes; en datacenter, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, practicamente cualquier GPU con 4 GB o mas de VRAM, e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) por el formato GGUF; el autor menciona una herramienta propia (`ggk`) para ejecutar el modelo con adaptador MTP y vision CLIP.
- Latencia y throughput: no disponibles; el autor afirma que el adaptador MTP duplica la velocidad, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| granite-docling-v2-2b-gguf (este) | ~2,0 B | no disponible | Apache 2.0 | GGUF | Especializado en document conversion, con vision y MTP |
| ibm-granite/granite-docling-v2-2b | ~2,0 B | no disponible | Apache 2.0 | safetensors | Modelo base original del que deriva esta cuantizacion |
| Alternativas de document AI de ~2 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Informacion tecnica escasa: la model card es minima y no detalla arquitectura, contexto, idiomas ni datos de entrenamiento, lo que dificulta evaluar su idoneidad en produccion.
- Riesgo de alucinacion: como todo modelo generativo, puede producir texto que no corresponde fielmente al contenido del documento original; conviene validar las salidas en flujos criticos.
- Sesgos: no se han documentado sesgos conocidos, pero al no publicarse la composicion del dataset no puede descartarse su presencia.
- Limitaciones de idioma: no se especifican los idiomas soportados, por lo que el rendimiento en castellano u otras lenguas no esta garantizado.
- Dependencia de artefactos adicionales: el uso completo requiere el adaptador MTP y el fichero de vision CLIP, y la herramienta `ggk` mencionada por el autor; la compatibilidad con otros runners GGUF puede variar.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base y de los artefactos adicionales antes de desplegar.
- Mantenimiento: se trata de una cuantizacion de terceros (chatpig), no oficial de IBM, por lo que su soporte y actualizaciones dependen del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chatpig/granite-docling-v2-2b-gguf
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
