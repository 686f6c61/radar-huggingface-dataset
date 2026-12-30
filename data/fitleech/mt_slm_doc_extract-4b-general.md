# fitleech/mt_slm_doc_extract-4b-general

## Resumen

`fitleech/mt_slm_doc_extract-4b-general` es un modelo de vision-lenguaje de 4,66 mil millones de parametros publicado por el usuario fitleech en Hugging Face el 28 de diciembre de 2026. Se trata de un ajuste fino (LoRA fusionado en pesos bf16) del modelo base Qwen/Qwen3.5-4B, orientado especificamente a la extraccion de datos estructurados a partir de imagenes de documentos: el modelo recibe una imagen de pagina y un esquema (schema) y devuelve valores en JSON junto con citas de pagina.

Su relevancia practica reside en que convierte un modelo generalista de vision-lenguaje en un extractor de documentos especializado sin cambiar la arquitectura ni la configuracion del modelo base, lo que permite reutilizar el soporte de `transformers`, `safetensors` y los endpoints compatibles de Hugging Face. El pipeline declarado es `image-text-to-text` y la licencia es Apache 2.0, lo que facilita su uso comercial.

El modelo esta pensado para flujos de extraccion documental (facturas, formularios, contratos, informes) con salida estructurada y trazabilidad mediante citas, un patron habitual en pipelines de digitalizacion y procesamiento de documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + torre de vision), familia Qwen3.5; torre de vision sin modificar respecto al modelo base |
| Parametros totales | 4.659.865.088 (4,66 mil millones) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en bf16; no se detallan cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | Qwen/Qwen3.5-4B (revision 851bf6e8) |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 18.7 GB |
| Fecha de creacion | 2026-12-28 |
| Ultima actualizacion | 2026-12-29 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un modelo multimodal de tipo imagen-texto-a-texto. El ajuste fino se realizo con LoRA sobre las capas de lenguaje unicamente, dejando la torre de vision sin cambios, y posteriormente los deltas se fusionaron en pesos bf16. La arquitectura y la configuracion del modelo resultante son identicas a las del base, por lo que no hay cambios estructurales: se hereda el codificador visual y el decoder de lenguaje del Qwen3.5-4B.

Segun la model card, los datos de entrenamiento provienen del split de entrenamiento publico `microtensor-io/doc-extract-4b-general` (revision e4ee532e). El proceso consistio en una media ponderada equitativa de los deltas LoRA obtenidos tras 750 + 450 pasos y 350 pasos adicionales. No se detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La tarea de entrenamiento es concreta: dado un esquema y la imagen de una pagina, producir un JSON con los valores extraidos y referencias de pagina.

## Capacidades

- Extraccion de valores en JSON a partir de una imagen de documento y un esquema definido por el usuario.
- Generacion de citas de pagina asociadas a los valores extraidos, que permiten verificar la procedencia de cada dato.
- Comprension de imagenes de documentos (OCR implicitamente, ya que el pipeline es `image-text-to-text`).
- Conversacion multi-turno: las etiquetas incluyen `conversational`.
- Salida estructurada: las etiquetas incluyen `structured-output` y `document-parsing`.
- Compatibilidad con endpoints de Hugging Face: las etiquetas incluyen `endpoints_compatible`.
- Capacidades multilingues: no disponible (los idiomas no aparecen en los metadatos).
- Tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking o vision/audio especial: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de campos de facturas: el modelo recibe la imagen de la factura y un esquema con campos como numero de factura, fecha, NIF y total; devuelve un JSON con esos valores y la pagina de cada dato, lo que reduce el trabajo de definicion de plantillas por tipo de documento.
- Procesamiento de formularios escaneados: se envia cada pagina junto con el esquema del formulario y el modelo rellena los campos en JSON, facilitando la integracion en flujos de digitalizacion masivos.
- Revision de contratos con trazabilidad: al generar citas de pagina, un equipo legal puede comprobar de forma automatica en que pagina aparece cada clausula o valor extraido.
- Enriquecimiento de pipelines de datos: uso como paso intermedio en un ETL donde las imagenes de documentos se convierten a JSON estructurado antes de cargarse en una base de datos o un indice de busqueda.
- Asistencia a la atencion al cliente con documentos: un agente puede adjuntar la imagen de un justificante o contrato y el modelo extrae los datos relevantes segun el esquema de la consulta.
- Automatizacion de la entrada de datos en back-office: extraccion de datos de albaranes, partes de trabajo o informes en PDF escaneados para evitar la transcripcion manual.
- Punto de partida para ajustes especificos: al ser un modelo de 4,66 mil millones de parametros con licencia Apache 2.0, puede servir como base para nuevos ajustes LoRA en dominios documentales concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 9,3 GB solo para pesos (4,66 mil millones de parametros a 2 bytes), mas el coste de activaciones y la cache KV, que dependen de la resolucion de imagen y de la longitud de contexto (no disponible).
- GPU recomendadas para bf16: A100 40 GB, H100, L40S o A10G 24 GB; una RTX 4090 de 24 GB es suficiente en la practica para inferencia en bf16 con imagenes de documento y prompts moderados.
- GPU de consumo: cabe en tarjetas con 12 GB o mas si se cuantiza a 8 bits (VRAM aproximada de 5-6 GB para pesos); con cuantizacion de 4 bits los pesos ocupan unos 2,5-3 GB, aunque no se han publicado ficheros cuantizados oficiales.
- Opciones de despliegue: `transformers` (libreria declarada), endpoints de Hugging Face (etiqueta `endpoints_compatible`); vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible, y la compatibilidad con ellas no esta verificada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fitleech/mt_slm_doc_extract-4b-general | 4,66 mil millones | no disponible | Extraccion documental con JSON y citas | Apache 2.0 | Hugging Face (2 descargas, 0 likes) |
| Qwen/Qwen3.5-4B (base) | 4,66 mil millones | no disponible | Imagen-texto-a-texto general | no disponible en la informacion | Hugging Face |
| Otros extractores documentales de tamano similar | no disponible | no disponible | Extraccion documental | no disponible | no disponible |

El unico comparable directo identificable en la informacion disponible es el modelo base Qwen/Qwen3.5-4B, del que este deriva y con el que comparte arquitectura y configuracion, diferenciandose por la especializacion en extraccion de esquemas documentales y en la generacion de citas de pagina. No se dispone de datos de rendimiento comparados para situar el modelo frente a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al heredar el modelo base, es razonable esperar sesgos linguisticos y culturales del Qwen3.5-4B, pero no hay informacion especifica.
- Riesgo de alucinacion: el modelo extrae valores de imagenes; no hay benchmarks ni evaluaciones publicadas que cuantifiquen la tasa de valores inventados o incorrectos, por lo que se recomienda validacion posterior en produccion.
- Citas de pagina: la model card menciona citas, pero no se detalla el formato exacto ni su fiabilidad.
- Idiomas: los idiomas soportados no estan disponibles en los metadatos; el rendimiento en castellano no esta documentado.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribucion del modelo base y del dataset de entrenamiento.
- Madurez: el modelo tiene 2 descargas y 0 likes y se publico un dia antes de la fecha de esta ficha; no hay evidencia de uso en produccion ni evaluaciones independientes.
- Un ai: no se documenta el esquema de licencia del dataset `microtensor-io/doc-extract-4b-general`; conviene verificar sus condiciones antes de un uso comercial.
- Longitud de contexto: no disponible, lo que impide garantizar el procesamiento de documentos muy largos o de multiples paginas en una sola llamada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fitleech/mt_slm_doc_extract-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: `microtensor-io/doc-extract-4b-general` (revision e4ee532e), sin URL directa en la informacion disponible.
