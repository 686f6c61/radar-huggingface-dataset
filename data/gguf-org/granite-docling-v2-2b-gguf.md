# gguf-org/granite-docling-v2-2b-gguf

## Resumen

Granite-docling-v2-2b-gguf es la distribucion en formato GGUF del modelo ibm-granite/granite-docling-v2-2b, desarrollado originalmente por IBM dentro de la familia Granite. Se trata de un modelo especializado en el procesamiento y la comprension de documentos, disenado para tareas de extraccion de contenido, transcripcion estructurada y comprension de maquetacion a partir de imagenes de paginas. Con 2.007.762.944 parametros totales (aproximadamente 2 mil millones), esta pensado para ejecutarse en hardware modesto, incluyendo GPUs de consumo, lo que lo hace atractivo para pipelines de digitalizacion de documentos a escala.

La relevancia de esta ficha radica en su empaquetado GGUF, que facilita el despliegue mediante herramientas como llama.cpp u Ollama, y en la mencion de un adaptador MTP (multi-token prediction) opcional que, segun la model card, duplica la velocidad de inferencia. El modelo base esta publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La informacion disponible sobre esta distribucion concreta es limitada: la model card del repositorio GGUF es muy escueta y no detalla arquitectura interna, idiomas soportados ni datos de entrenamiento. Esta ficha se construye con los datos verificables del repositorio y del modelo base, indicando explicitamente cuando un dato no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia IBM Granite; presumiblemente transformer, sin confirmar en la informacion proporcionada) |
| Parametros totales | 2.007.762.944 (~2B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (se menciona una variante nvfp4 en el ejemplo de la model card; no se detalla el conjunto completo de cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 2,5 GB); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. El modelo base pertenece a la familia IBM Granite, orientada a tareas empresariales, y esta especializado en documentos ("docling"). El tamano de 2B parametros sugiere un transformer compacto optimizado para inferencia eficiente, pero no se confirma en la informacion disponible.

Respecto al entrenamiento, no se detallan el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del repositorio GGUF unicamente menciona un adaptador MTP (multi-token prediction) opcional, denominado mtp_docling_bf16.gguf, que actua como acelerador para duplicar la velocidad de inferencia, y un componente de vision (pig_docling_vision_bf16.gguf) que sugiere capacidades multimodales para el procesamiento de imagenes de documentos. Estos datos provienen de los comandos de ejemplo de la model card y no de una descripcion tecnica formal.

## Capacidades

- Procesamiento de documentos: el nombre "docling" y la presencia de un componente de vision apuntan a transcripcion y comprension de imagenes de paginas (document parsing).
- Extraccion de contenido estructurado: el ejemplo de la model card muestra salida a fichero de texto (`-o out.txt`), lo que sugiere generacion de texto estructurado a partir de documentos.
- Vision: la referencia a `--clip_vision` y `--ref-image` indica entrada de imagenes y un modulo de vision tipo CLIP.
- Aceleracion con MTP: soporte de un adaptador de multi-token prediction que, segun la model card, duplica la velocidad.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion masiva de documentos: el modelo puede procesar imagenes de paginas y generar texto estructurado, adecuado para pipelines de conversion de archivos fisicos o PDF escaneados a texto editable.
- Extraccion de datos de facturas y formularios: con su componente de vision y su salida a texto, encaja en flujos de captura de datos estructurados de documentos administrativos.
- Indexacion para busqueda documental: al convertir imagenes de paginas en texto, alimenta sistemas de recuperacion (RAG) sobre corpus documentales.
- Procesamiento en hardware de consumo: con ~2B parametros y formato GGUF, puede ejecutarse en estaciones de trabajo sin GPU dedicada de datacenter, abaratando el coste por documento.
- Automatizacion de archivos y bibliotecas: transcripcion de fondos documentales escaneados con licencia Apache 2.0, sin restricciones de uso comercial.
- Prototipado rapido de pipelines OCR/document AI: el formato GGUF y el ejemplo de linea de comandos permiten integrar el modelo en scripts y herramientas locales con llama.cpp u Ollama.
- Aceleracion en produccion: el adaptador MTP permite duplicar el throughput en entornos donde la latencia de transcripcion es critica, segun la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con ~2B parametros, una cuantizacion de 4 bits requiere aproximadamente 1,5-2 GB de VRAM; en 8 bits, en torno a 2,5-3 GB; en bf16, cerca de 4-5 GB. Estas cifras son estimaciones por tamano y no estan confirmadas en la informacion proporcionada.
- GPU recomendadas: cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090; tambien en A100/H100 para despliegues de alto throughput.
- Cabe en GPU de consumo: si, previsiblemente en la mayoria de GPUs con 4 GB o mas de VRAM en cuantizacion baja.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y potencialmente otros runners compatibles con GGUF. La model card menciona una herramienta `ggk` con flags `--adapter`, `--clip_vision` y `--ref-image`.
- Latencia y throughput: no disponibles; la model card afirma que el adaptador MTP duplica la velocidad, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| granite-docling-v2-2b-gguf | ~2B | no disponible | Apache 2.0 | GGUF | Especializado en documentos, con vision y MTP |
| Modelo base ibm-granite/granite-docling-v2-2b | ~2B | no disponible | Apache 2.0 | safetensors | Version original sin cuantizar |
| Alternativas de document AI de ~2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- La model card del repositorio GGUF es extremadamente escueta; no documenta arquitectura, datos de entrenamiento ni evaluacion, lo que dificulta validar su calidad.
- No se especifican los idiomas soportados, por lo que no puede garantizarse un rendimiento multilingue.
- No se detalla la longitud de contexto, lo que limita la planificacion de cargas con documentos largos.
- Riesgo de alucinacion: como todo modelo generativo, puede producir texto no presente en el documento original; en tareas de extraccion conviene validar la salida.
- Sesgos: no documentados en la informacion disponible.
- El uso del adaptador MTP y del componente de vision requiere flags y ficheros adicionales; una integracion incorrecta puede degradar resultados.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los componentes auxiliares (adaptador MTP, modulo de vision).
- La fecha de creacion del repositorio (2026) y la escasez de metadatos aconsejan verificar la procedencia y la integridad de los ficheros antes de usarlos en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/gguf-org/granite-docling-v2-2b-gguf
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
