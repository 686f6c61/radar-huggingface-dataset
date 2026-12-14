# Fikerk/labmap-embed

## Resumen

labmap-embed es una exportación a ONNX del modelo SapBERT-from-PubMedBERT-fulltext de Cambridge Language Technology Lab, publicada por el usuario Fikerk para el proyecto LabMap, una herramienta que mapea nombres locales de pruebas de laboratorio clínico al catálogo LOINC. No es un modelo generativo, sino un encoder BERT orientado a extracción de características (feature-extraction) que produce embeddings de entidades biomédicas en inglés.

El modelo se distribuye en formato ONNX (opset 17) con una variante cuantizada en int8 solo de pesos, pensada para ejecutarse tanto en el backend Python de LabMap con onnxruntime como en el navegador mediante transformers.js. Su relevancia radica en que permite normalizar terminología de laboratorio heterogénea (nombres locales, abreviaturas, variantes) hacia códigos LOINC estandarizados sin necesidad de GPU ni de infraestructura pesada.

El repositorio ocupa aproximadamente 0,1 GB y la model card no proporciona datos sobre número de parámetros, longitud de contexto máxima, composición del dataset de entrenamiento ni benchmarks. La información disponible se limita a la arquitectura base (PubMedBERT/SapBERT), el pipeline, el idioma (inglés) y la licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (SapBERT sobre PubMedBERT-fulltext) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card recomienda truncar a 128 tokens por texto) |
| Tipos de cuantizacion | ONNX fp32 y ONNX weight-only int8 (per-channel symmetric, MatMul y Gather, cómputo en fp32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), ficheros `onnx/model.onnx` y `onnx/model_quantized.onnx` |

## Arquitectura y entrenamiento

labmap-embed hereda la arquitectura de SapBERT-from-PubMedBERT-fulltext: un encoder BERT entrenado sobre PubMedBERT-fulltext y afinado con Self-Alignment Pretraining para representaciones de entidades biomédicas, según el trabajo de Liu et al. (NAACL 2021). SapBERT se entrena con objetivos de autoalineación que acercan embeddings de sinónimos y variantes de una misma entidad biomédica, lo que lo hace adecuado para tareas de resolución de entidades y similitud semántica en dominio clínico.

La contribución de esta ficha concreta es exclusivamente de empaquetado: exportación a ONNX con Hugging Face Optimum (task feature-extraction, opset 17) y una variante cuantizada en int8 solo de pesos. El fichero `labmap.json` documenta la estrategia de pooling usada por LabMap: token [CLS] con normalización L2. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un encoder de este tipo).

## Capacidades

- Generación de embeddings de texto biomédico en inglés para similitud semántica y resolución de entidades.
- Mapeo de nombres locales de pruebas de laboratorio a códigos LOINC mediante búsqueda por similitud vectorial.
- Pooling configurable: la model card especifica [CLS] con normalización L2 para el caso de uso de LabMap.
- Ejecución en navegador vía transformers.js y en backend Python vía onnxruntime.
- Inferencia CPU-friendly gracias a la variante cuantizada int8.
- No soporta generación de texto, tool calling, agentes, visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Normalización de catálogos de laboratorio: dado un listado de nombres locales de pruebas (por ejemplo, "glucosa basal", "hemoglobina glicosilada"), el modelo genera embeddings que se comparan por similitud coseno contra los embeddings de las descripciones LOINC para asignar el código correcto.
- Integración en sistemas LIS/HIS: el backend Python con onnxruntime puede incorporarse a pipelines de ingesta de resultados de laboratorio para estandarizar terminología antes de almacenar o intercambiar datos clínicos.
- Demo interactiva en navegador: la variante ONNX con transformers.js permite ofrecer una interfaz web donde el usuario pega nombres de pruebas y obtiene el mapeo LOINC sin enviar datos a un servidor, útil para entornos con requisitos de privacidad.
- Deduplicación de pruebas en bases de datos clínicas: agrupar entradas que representan la misma prueba con distintas grafías o abreviaturas mediante clustering sobre los embeddings.
- Búsqueda semántica en diccionarios biomédicos: recuperar entidades relacionadas (por ejemplo, sinónimos o pruebas estrechamente emparentadas) a partir de una consulta en lenguaje natural corta.
- Enriquecimiento de datasets de investigación: añadir códigos LOINC a registros de laboratorio no codificados para facilitar su reutilización en estudios multicéntricos.
- Validación de calidad terminológica: detectar entradas anómalas o mal etiquetadas comparando la similitud entre el nombre local y el código LOINC asignado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; por el tamaño del repositorio (0,1 GB) y la naturaleza del modelo (encoder BERT base con cuantización int8), la inferencia es viable en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime es suficiente, aunque el caso de uso principal es CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer, e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: onnxruntime (Python), transformers.js (navegador), ONNX Runtime Web; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un encoder de este tipo).
- Latencia y throughput: no disponibles. La model card indica procesar un texto por ejecución, truncado a 128 tokens, y recomienda la opción de sesión `session.disable_quant_qdq=1` en onnxruntime para plegar los pesos a fp32 como en onnxruntime-web.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| labmap-embed (esta ficha) | Encoder BERT ONNX (SapBERT) | no disponible (truncado a 128 tokens en uso) | Apache-2.0 | Hugging Face, transformers.js, onnxruntime |
| cambridgeltl/SapBERT-from-PubMedBERT-fulltext | Encoder BERT (modelo base) | 512 tokens (estándar BERT) | Apache-2.0 | Hugging Face (PyTorch) |
| Microsoft PubMedBERT | Encoder BERT biomédico | 512 tokens (estándar BERT) | MIT | Hugging Face (PyTorch) |

La diferencia principal de labmap-embed frente a sus antecesores es el empaquetado ONNX con cuantización int8 y la configuración de pooling documentada para el caso LOINC, no una mejora de capacidades del modelo subyacente. No se dispone de comparativas de rendimiento publicadas.

## Limitaciones y advertencias

- Solo soporta inglés; nombres de pruebas en otros idiomas requerirán traducción previa o un modelo distinto.
- Diseñado para textos cortos (la model card recomienda truncar a 128 tokens por texto); textos más largos perderán información.
- No es un modelo generativo: no puede responder preguntas ni producir texto, solo embeddings.
- Riesgo de mapeo incorrecto a LOINC si los nombres locales son ambiguos, muy abreviados o específicos de una institución; se recomienda validación humana en producción.
- La cuantización int8 puede introducir pequeñas diferencias en los embeddings frente a la versión fp32; la model card indica usar `session.disable_quant_qdq=1` en onnxruntime para replicar el comportamiento de onnxruntime-web.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evidencia pública de uso en producción.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base SapBERT y PubMedBERT tienen sus propias atribuciones (MIT para PubMedBERT) que deben respetarse.
- No hay información sobre sesgos del modelo base ni sobre evaluación en datos clínicos reales.

## Enlaces

- Hugging Face: https://huggingface.co/Fikerk/labmap-embed
- Modelo base SapBERT: https://huggingface.co/cambridgeltl/SapBERT-from-PubMedBERT-fulltext
- Paper de SapBERT (Liu et al., NAACL 2021): no disponible como enlace en la información proporcionada
- Repositorio de LabMap: no disponible en la información proporcionada
