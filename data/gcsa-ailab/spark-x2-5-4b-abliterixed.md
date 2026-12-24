# GCSA-AiLab/Spark-X2.5-4B-Abliterixed

## Resumen

Spark-X2.5-4B-Abliterixed es una derivación comunitaria no oficial del modelo Spark-X2.5-4B de XHToken, publicada por GCSA-AiLab. Se trata de un modelo denso de 4B parámetros (4,11B en BF16) orientado a generación de texto, con una ventana de contexto nativa de hasta 1.048.576 tokens, entrenado sobre unos 20 billones de tokens y con soporte declarado para más de 200 idiomas. La derivación aplica una modificación experimental de la conducta de rechazo ("abliteration") propia de la familia Abliterix v24 trial 3.

El repositorio funciona como archivo público que agrupa tres versiones cuantizadas del mismo modelo: BF16, FP8 y NVFP4, con un tamaño total de 38,1 GB. Es relevante ahora porque permite desplegar un modelo de contexto extremadamente largo en hardware local moderado mediante cuantización, y porque los pesos están preparados para `transformers`, `compressed-tensors` y vLLM.

La arquitectura alterna capas de atención de ventana deslizante con capas de atención completa (una completa cada tres deslizantes), lo que reduce el coste de cómputo en documentos largos. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención mixta: 36 capas, 27 de ventana deslizante y 9 de atención completa |
| Parámetros totales | Aproximadamente 4,11B en BF16 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens (especificación del modelo original; el contexto utilizable depende del archivo, runtime y memoria) |
| Tipos de cuantización | BF16, FP8, NVFP4 (formatos `compressed-tensors`) |
| Idiomas soportados | Más de 200 según el modelo original; no se detallan idiomas concretos |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repositorio de 38,1 GB con subdirectorios BF16, FP8 y NVFP4) |
| Tipo de tarea | Texto a texto (text-generation) |
| Librería | Transformers; compatible con vLLM y endpoints |

## Arquitectura y entrenamiento

El modelo base Spark-X2.5-4B es un transformer denso de 36 capas que intercala 27 capas de atención de ventana deslizante con 9 capas de atención completa, una cada tres capas deslizantes. Este esquema reduce el coste computacional al procesar documentos largos manteniendo la capacidad de atención global periódica. Según la model card, fue preentrenado con aproximadamente 20 billones de tokens y posteriormente refinado mediante aprendizaje por refuerzo y destilación de múltiples profesores, orientado a razonamiento, programación, seguimiento de instrucciones y uso de herramientas.

La derivación de GCSA-AiLab corresponde a la familia Abliterix v24 trial 3 y modifica experimentalmente el comportamiento de rechazo del modelo. No se especifican detalles de los datos ni del procedimiento de abliteración en la información disponible. Tampoco hay datos sobre composición del dataset de preentrenamiento, número exacto de tokens de RL o método concreto de destilación. Se ha eliminado o modificado la conducta de rechazo, por lo que los mecanismos de seguridad originales pueden verse alterados.

## Capacidades

- Generación de texto en más de 200 idiomas según el modelo original (no se detallan idiomas concretos).
- Razonamiento y seguimiento de instrucciones mediante RL y destilación multprofesor.
- Generación de código, según el refinamiento declarado del modelo base.
- Uso de herramientas (tool calling), declarado en el objetivo de entrenamiento del modelo base.
- Contexto largo de hasta 1.048.576 tokens nativos, útil para documentos extensos.
- Modo texto a texto únicamente; no se declaran capacidades de visión, audio ni multimodalidad.
- Conducta de rechazo modificada experimentalmente (abliteration), lo que afecta a las respuestas ante solicitudes consideradas sensibles.

## Casos de uso

- Análisis de documentos extensos: con hasta 1.048.576 tokens de contexto nativo, el modelo puede procesar contratos, informes o libros completos en una sola pasada sin trocear el texto, aunque la memoria disponible limitará el contexto efectivo en hardware local.
- Asistencia a la programación: el modelo base fue refinado para código y tool calling, por lo que puede integrarse en asistentes de edición que invocan herramientas para consultar repositorios o ejecutar linters.
- Resúmenes y extracción de información en corpus multiidioma: su soporte declarado de más de 200 idiomas permite resumir y clasificar documentos en idiomas distintos con un único modelo desplegado localmente.
- Chatbots y agentes locales: al caber en GPUs de consumo en cuantizaciones FP8/NVFP4, puede desplegarse como motor de conversación multi-turno con contexto prolongado en entornos donde los datos no deben salir de la máquina.
- Procesamiento de registros y trazabilidad: el contexto largo permite analizar secuencias de logs o historiales de conversación extensos sin perder referencias, útil en auditoría técnica.
- Generación de contenido creativo y prototipado de instrucciones: adecuado para experimentar con prompts largos y seguimiento de instrucciones en pruebas internas, siempre que se validen las salidas por la modificación del comportamiento de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 requiere aproximadamente 8-9 GB de pesos más overhead de contexto; FP8 aproximadamente 4-5 GB; NVFP4 aproximadamente 2-3 GB, con el coste extra de las cachés de atención, que crece con la longitud de contexto.
- GPU recomendadas: A100, H100 o L40S para contextos muy largos; RTX 4090 (24 GB) puede ejecutar la versión BF16 completa o FP8 con contextos amplios; tarjetas de 8-16 GB pueden ejecutar NVFP4 o FP8 con contexto reducido.
- Cabe en GPU de consumo: sí, en cuantizaciones FP8 y NVFP4 en tarjetas de 8 GB o más; BF16 completo requiere en la práctica 12-16 GB para dejar margen a contextos largos.
- Opciones de despliegue: vLLM (etiquetado como compatible), Transformers, y servicios de endpoints compatibles; los formatos `compressed-tensors` están orientados a vLLM. No se menciona soporte específico de llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El uso de FP8 o NVFP4 reducirá la memoria y puede mejorar el throughput frente a BF16, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed (este) | 4,11B densos | Hasta 1.048.576 tokens | Apache-2.0 | Hugging Face (repositorio archivado con tres cuantizaciones) |
| Spark-X2.5-4B (original) | 4,11B densos | Hasta 1.048.576 tokens | Apache-2.0 | Hugging Face (XHToken) |
| No disponible | — | — | — | — |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada; la única comparación fiable es frente al modelo base, del que esta versión se diferencia por la modificación experimental del comportamiento de rechazo y la disponibilidad de cuantizaciones empaquetadas.

## Limitaciones y advertencias

- Riesgo de alucinación: no se publican evaluaciones; los modelos de 4B tienden a inventar datos en tareas factuales o de cálculo complejo.
- Sesgos conocidos: no hay documentación sobre sesgos de los datos de entrenamiento ni análisis lingüístico por idioma.
- Contexto e idioma: aunque el modelo declara hasta 1.048.576 tokens y más de 200 idiomas, el contexto real depende del runtime y la memoria, y no se detallan los idiomas concretos que funcionan con calidad.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y aviso de cambios, siempre que se respete la licencia del modelo base; no hay cláusulas adicionales declaradas.
- Seguridad: la abliteración modifica experimentalmente la conducta de rechazo y puede reducir o alterar las protecciones del modelo original; la model card pide validar las salidas y los mecanismos de seguridad antes de usarlo, y cumplir la legislación aplicable.
- Modelo derivado no oficial: no procede de XHToken y no está respaldado por el autor original; conviene verificar la calidad y la estabilidad antes de producción.
- Rendimiento no verificado: sin benchmarks ni datos de throughput, no es posible garantizar su rendimiento frente al modelo base.
- Repositorio de 38,1 GB: descargar el repositorio completo es costoso; la model card recomienda descargar únicamente la cuantización deseada.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuración del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Licencia del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/LICENSE
- Versión NVFP4: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-NVFP4
- Versión FP8: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-FP8
- Versión BF16: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-BF16
- Subdirectorio BF16 del archivo: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/tree/main/BF16
- Subdirectorio FP8 del archivo: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/tree/main/FP8
- Subdirectorio NVFP4 del archivo: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/tree/main/NVFP4
- Guía de uso en inglés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/en.md
- Guía de uso en chino simplificado: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/zh-CN.md
- Guía de uso en chino tradicional: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/zh-TW.md
- Guía de uso en japonés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/ja.md
- Guía de uso en coreano: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/ko.md
- Guía de uso en francés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/fr.md
- Guía de uso en portugués: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/pt.md
- Detalles técnicos en inglés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/technical-en.md
- Detalles técnicos en chino simplificado: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/technical-zh-CN.md
