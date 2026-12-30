# douglas-mc/mt_slm_doc_extract-4b-general

## Resumen

`mt_slm_doc_extract-4b-general` es un ajuste fino supervisado (SFT) del modelo multimodal `Qwen/Qwen3.5-4B`, publicado por el usuario `douglas-mc` dentro de la arena competitiva `doc_extract-4b-general` de la plataforma Microtensor. El modelo resuelve una tarea muy concreta de extraccion documental estructurada: recibe como entrada una pagina de documento (imagen) junto con un JSON Schema y devuelve como salida un objeto JSON con los valores extraidos y la caja delimitadora (bounding box) asociada a cada valor.

Con 4.659.865.088 parametros en pesos (4,66 mil millones) y un tamano de repositorio de 9,3 GB en formato safetensors bfloat16, el modelo conserva la misma topologia de tensores y formas que su base, lo que permite cargarlo en vLLM y Transformers con el mismo procedimiento que el modelo original. Su relevancia practica reside en que convierte una tarea de extraccion de campos (document understanding) en un problema de generacion condicionada por schema, util para pipelines de digitalizacion de facturas, formularios o expedientes sin necesidad de entrenar un modelo propio.

El modelo se distribuye bajo una licencia personalizada denominada `microtensor-submission`, vinculada a los terminos de la plataforma, y no consta que se hayan publicado datos de idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivado de Qwen/Qwen3.5-4B; topologia y formas de tensor identicas a la base |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible de forma explicita; los pesos se publican en bfloat16 (repo de 9,3 GB) |
| Idiomas soportados | no disponible |
| Licencia | other / `microtensor-submission` (terminos en microtensor.cloud/terms) |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B` en la revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` (licencia Apache 2.0) y aplica un ajuste fino supervisado (SFT) sobre ese checkpoint. La model card indica que el resultado mantiene exactamente los mismos tensores y formas que la base, es decir, no se han anadido cabeceras ni ramas nuevas: el comportamiento de extraccion se aprende como generacion de texto condicionada por la imagen y el schema. El pipeline declarado en el Hub es `image-text-to-text`, coherente con un modelo que consume la imagen de una pagina y texto (el JSON Schema) en la misma interaccion.

No se han publicado detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion adicionales (RLHF, DPO) ni innovaciones tecnicas especificas. El repositorio incluye una carpeta `training/` con el registro de la ejecucion, que no se detalla en la informacion disponible. Los archivos de la raiz se cargan con vLLM y Transformers igual que el modelo base, y el tag `endpoints_compatible` sugiere compatibilidad con los endpoints gestionados del Hub.

## Capacidades

- Extraccion documental estructurada: dada una pagina de documento y un JSON Schema, devuelve un objeto JSON con los valores de cada campo.
- Localizacion espacial: genera ademas una bounding box (coordenadas) por cada valor extraido, lo que habilita tareas de grounding visual.
- Condicionamiento por schema: el esquema de salida se define en la entrada, por lo que el modelo es reutilizable para conjuntos de campos distintos sin reentrenar.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`).
- Modo conversacional segun los tags del Hub (`conversational`).
- Compatibilidad con vLLM, Transformers y endpoints gestionados del Hub.
- No consta soporte explicito de tool calling, agentes, razonamiento multi-paso, audio ni capacidades multilingues declaradas; no disponible.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo recibe la imagen de la factura y un schema con campos como numero, fecha, importe total o CIF, y devuelve JSON con valores y coordenadas para resaltar cada dato en la interfaz de revision.
- Extraccion de formularios administrativos: en expedientes escaneados, se pasa el schema correspondiente y se obtiene un JSON listo para poblar una base de datos, con boxes que permiten mostrar al operador la zona exacta del documento de la que procede cada campo.
- Revision asistida con resaltado: las bounding boxes devueltas por el modelo permiten construir visores que superponen recuadros sobre la pagina, acelerando la validacion humana en flujos de back office.
- Indexacion de contratos y polizas: con un schema que defina partes, fechas, clausulas y cuantias, el modelo extrae valores estructurados que alimentan un indice de busqueda o un motor de reglas.
- Pipelines RAG sobre documentacion escaneada: la salida JSON validable frente al schema puede almacenarse como metadatos estructurados y usarse para filtrar y enriquecer la recuperacion.
- Clasificacion y extraccion en un solo paso: si el schema incluye un campo de tipo documental con enum, el modelo puede devolver a la vez la categoria de la pagina y los campos extraidos, reduciendo el numero de modelos en produccion.
- Integracion en servicios de extraccion gestionados: al ser compatible con vLLM y con endpoints del Hub, puede desplegarse como servicio HTTP detras de una cola de trabajos de digitalizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16 (4,66 mil millones de parametros) se puede estimar en torno a 9,3 GB solo de pesos, mas memoria para activaciones y el procesador de vision, por lo que se situa aproximadamente entre 12 y 16 GB segun la longitud de contexto. Es una estimacion, no un dato publicado.
- Cuantizacion: no se publican versiones cuantizadas; al ser compatible con el procedimiento de carga del modelo base, podria cuantizarse a 8 bits o 4 bits con herramientas estandar de vLLM o llama.cpp, con calidad no verificada.
- GPUs recomendadas: A100 (40/80 GB) o H100 (80 GB) para servir con margen y lotes concurrentes; L40S (48 GB) o A10G (24 GB) como opciones intermedias para produccion moderada.
- GPU de consumo: en el limite de una RTX 4090 (24 GB) caben los pesos en bfloat16 con margen reducido para el procesador de vision y el contexto; en GPUs de 8-12 GB seria necesario cuantizar.
- Opciones de despliegue: vLLM y Transformers (soportados explicitamente por el autor), ademas de endpoints gestionados del Hub por el tag `endpoints_compatible`. Otros servidores (TGI, Ollama, llama.cpp) no estan declarados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Notas |
|---|---|---|---|---|---|
| mt_slm_doc_extract-4b-general | 4,66 mil millones | no disponible | Extraccion de valores + bounding boxes condicionada por JSON Schema | microtensor-submission | SFT especializado; mismo graf de tensores que su base |
| Qwen/Qwen3.5-4B | no disponible en la informacion recibida | no disponible | Modelo multimodal general | Apache 2.0 | Modelo base; no especializado en extraccion con boxes |
| Otros modelos de extraccion documental | no disponible | no disponible | Extraccion documental | no disponible | No se dispone de modelos comparables en la informacion proporcionada |

No se dispone de datos suficientes para comparar rendimiento (benchmarks) frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia restringida: la licencia `microtensor-submission` es especifica de la plataforma Microtensor y remite a sus terminos; no consta que se permita uso comercial libre. Es necesario revisar `microtensor.cloud/terms` antes de cualquier despliegue.
- No es un modelo base heredado de Apache 2.0: aunque el modelo original Qwen/Qwen3.5-4B es Apache 2.0, los terminos de la licencia declarada por el autor modifican las condiciones de uso.
- Especializacion estrecha: el autor lo describe como modelo para la arena `doc_extract-4b-general`; no hay evidencia publicada de su comportamiento fuera de tareas de extraccion documental con schema.
- Riesgo de alucinacion: como modelo generativo via SFT, sin mecanismo de validacion propio, puede producir valores no presentes en la imagen o bounding boxes imprecisas; conviene validar la salida frente al JSON Schema y aplicar validacion humana en documentos criticos.
- Sin datos de idiomas: no se ha publicado que idiomas soporta; la extraccion en castellano o en otros idiomas distintos del de entrenamiento no esta garantizada.
- Sin datos de contexto: la longitud de contexto de la base no se detalla en la informacion recibida, lo que dificulta planificar documentos con muchas paginas o schemas extensos.
- Sin benchmarks: no existe publicacion de metricas (precision de campos o IoU de las cajas) que permita fijar expectativas de calidad.
- Repositorio recien creado: el modelo se publico el 29 de diciembre de 2026, sin descargas ni likes registrados, por lo que su robustez en produccion no esta contrastada.
- El peso del repositorio (9,3 GB) implica requisitos de almacenamiento y ancho de banda considerables en despliegues con aplicaciones de contenedor.

## Enlaces

- Hugging Face: https://huggingface.co/douglas-mc/mt_slm_doc_extract-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Terminos de la licencia Microtensor: https://www.microtensor.cloud/terms
