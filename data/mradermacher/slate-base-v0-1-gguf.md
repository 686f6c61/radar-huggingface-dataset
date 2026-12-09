# mradermacher/Slate-Base-v0.1-GGUF

## Resumen

Slate-Base-v0.1-GGUF es la colección de cuantizaciones estáticas en formato GGUF del modelo Slate-Base-v0.1, desarrollado originalmente por baranyalcin y convertido a GGUF por mradermacher. Se trata de un modelo de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) especializado en extracción de información y generación de salidas estructuradas conforme a esquemas JSON. La relevancia de esta versión radica en que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados, algo imposible con los pesos originales en precisión completa.

El modelo está etiquetado con los tags information-extraction, structured-output y json-schema, lo que lo posiciona como una herramienta orientada a tareas de parsing y transformación de datos no estructurados en formatos validables. Su licencia Apache 2.0 facilita la integración en productos comerciales sin restricciones adicionales.

Esta ficha se centra en la versión GGUF publicada por mradermacher, que ofrece 12 variantes de cuantización desde Q2_K (0,8 GB) hasta f16 (3,2 GB). No se dispone de información sobre la longitud de contexto, la composición del dataset de entrenamiento ni resultados de benchmarks en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (detalle no disponible) |
| Parametros totales | 1.543.714.304 (~1,5 B) |
| Parametros activos | no disponible (no es MoE según los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Slate-Base-v0.1 más allá de que se trata de un transformer con 1.543.714.304 parámetros. No se especifican el número de capas, la dimensión oculta, el número de cabezas de atención ni la longitud de contexto nativa. Tampoco se documentan los datos de entrenamiento: ni el número de tokens, ni la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

La especialización declarada en extracción de información, salidas estructuradas y esquemas JSON sugiere que el modelo fue entrenado o ajustado para tareas de generación condicionada por esquema, pero no se aportan detalles técnicos sobre ese proceso. La versión GGUF es una conversión estática realizada con herramientas de cuantización de llama.cpp; el autor de la conversión indica que no ha generado cuantizaciones ponderadas con imatrix.

## Capacidades

- Generación de texto en inglés.
- Extracción de información estructurada a partir de texto libre.
- Generación de salidas conformes a esquemas JSON (json-schema).
- Soporte de conversación multi-turno (tag conversational).
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Extracción de entidades y campos desde documentos: el modelo puede recibir texto no estructurado y devolver un JSON validable contra un esquema predefinido, útil para digitalizar facturas, contratos o formularios.
- Enriquecimiento de pipelines de datos: integrado en un proceso ETL, convierte registros de texto libre en columnas estructuradas listas para bases de datos relacionales.
- Parsing de respuestas de APIs no documentadas: dado un esquema JSON, el modelo normaliza respuestas heterogéneas en un formato común.
- Preprocesamiento para sistemas RAG: extrae metadatos estructurados (autor, fecha, tema) de fragmentos de texto antes de indexarlos en un almacén vectorial.
- Validación y limpieza de datos: genera JSON conforme a esquema que puede validarse automáticamente con librerías como jsonschema, reduciendo errores de formato en producción.
- Despliegue en local o en el borde: gracias a las cuantizaciones de 0,8 a 1,7 GB, puede ejecutarse en portátiles y dispositivos con poca VRAM para tareas de extracción sin depender de la nube.
- Clasificación y etiquetado estructurado: asignación de categorías y campos tipados a partir de texto, con salida directamente consumible por código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 1 GB (Q2_K) y 2 GB (Q8_0) para los pesos; f16 requiere unos 3,5 GB. Hay que sumar la memoria para el contexto y el KV cache, que depende de la longitud de contexto configurada (no documentada).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM puede ejecutar las cuantizaciones Q4_K_M o Q5_K_M; una RTX 3060 de 12 GB o superior permite f16 y contextos amplios. Para despliegue en servidor, A100 o H100 no son necesarias dado el tamaño del modelo.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU con 4 GB o más, e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF como llama-cpp-python o text-generation-webui. vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput: no disponibles. Al tratarse de un modelo de ~1,5 B, se espera una latencia baja en GPU consumer, pero no se aportan cifras medidas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparativas con alternativas de extracción estructurada ni de tamaño similar.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Slate-Base-v0.1-GGUF | ~1,5 B | no disponible | Apache 2.0 | GGUF |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés según la model card; el rendimiento en castellano u otros idiomas no está garantizado.
- No se documenta la longitud de contexto, lo que impide planificar el truncado de documentos largos con precisión.
- Riesgo de alucinación inherente a los modelos generativos: las salidas JSON pueden contener campos inventados o valores inconsistentes con el esquema si no se validan externamente.
- No hay información sobre sesgos conocidos ni sobre el dataset de entrenamiento, por lo que no puede evaluarse su comportamiento en dominios sensibles.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar la calidad de la salida estructurada; se recomienda Q4_K_M o superior para tareas de extracción.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su rendimiento frente a alternativas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base podría tener condiciones adicionales no reflejadas en esta conversión; conviene revisar la model card original de baranyalcin/Slate-Base-v0.1.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Slate-Base-v0.1-GGUF
- Modelo base: https://huggingface.co/baranyalcin/Slate-Base-v0.1
- Página de descargas del conversor: https://hf.tst.eu/model#Slate-Base-v0.1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
