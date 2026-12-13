# JakeJamesDev/mdbr-leaf-mt-ONNX-Formamorph

## Resumen

Este repositorio no contiene un modelo original, sino una copia byte a byte de los ficheros ONNX cuantizados a q8 del modelo `MongoDB/mdbr-leaf-mt`, publicado por el usuario JakeJamesDev para el proyecto Formamorph. El modelo subyacente, desarrollado por MongoDB, es un codificador BERT de tipo MiniLM destinado a extracción de características y generación de embeddings de frases (feature-extraction), con una dimensión de vector de 1024 según el ejemplo de uso de la model card. La relevancia de esta copia concreta es de reproducibilidad: Formamorph compara vectores generados en el navegador y necesita que todos provengan exactamente de los mismos ficheros con los que se validó la aplicación.

El modelo base emplea la metodología de entrenamiento LEAF (descrita en arXiv:2509.12539, por Robin Vujanic y Thomas Rückstieß) sobre MiniLM-L6-v2 de Microsoft, y está pensado para búsqueda semántica y recuperación de pasajes, con un prefijo específico para consultas de búsqueda. Esta réplica mantiene la licencia Apache-2.0 del original y se distribuye exclusivamente en formato ONNX q8 para su uso con transformers.js en el navegador.

Al tratarse de una copia sin modificaciones, todas las capacidades, limitaciones y benchmarks deben consultarse en la model card oficial de MongoDB; este repositorio solo garantiza la integridad de los ficheros mediante hashes SHA-256 y no está afiliado ni respaldado por MongoDB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT tipo MiniLM (MiniLM-L6-v2 como modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (ONNX cuantizado, formato `model_quantized.onnx`) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx` y `onnx/model_quantized.onnx_data`), más `config.json`, `tokenizer.json` y `tokenizer_config.json` |
| Dimension de embedding | 1024 (según el ejemplo de la model card) |
| Pipeline | feature-extraction |
| Libreria | transformers.js |
| Revision del modelo base | `1ed41b22ce166d66c24f88ebfc340e1f03adb20f` |

## Arquitectura y entrenamiento

La arquitectura corresponde a MiniLM-L6-v2, un transformer codificador de 6 capas desarrollado por Microsoft, sobre el que MongoDB aplicó el método de entrenamiento LEAF para producir `mdbr-leaf-mt`. Esta réplica no ha sido entrenada, convertida ni modificada: los ficheros son copias byte a byte de la revisión `1ed41b22ce166d66c24f88ebfc340e1f03adb20f` del repositorio original, verificables mediante los hashes SHA-256 indicados en la model card. No se dispone en la información proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO; esos datos deben consultarse en la model card oficial de MongoDB.

La innovación relevante aquí es el formato de despliegue: exportación ONNX cuantizada a q8 pensada para ejecutarse en el navegador mediante transformers.js. El modelo expone una salida `sentence_embedding` que debe leerse directamente; la media de los vectores de tokens que devuelve el pipeline `feature-extraction` es un vector distinto y no equivalente. Para consultas de búsqueda se antepone el prefijo `Represent this sentence for searching relevant passages: `, mientras que los documentos no llevan prefijo.

## Capacidades

- Generación de embeddings de frases para búsqueda semántica y recuperación de pasajes (feature-extraction).
- Producción de un vector `sentence_embedding` de dimensión 1024, normalizable con norma L2.
- Distinción entre rol de consulta (con prefijo) y rol de documento (sin prefijo) para tareas de retrieval.
- Ejecución en el navegador del cliente mediante transformers.js y ONNX Runtime Web.
- Integridad verificable de los ficheros mediante SHA-256, lo que permite reproducir vectores idénticos entre sesiones.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio: es un codificador de embeddings, no un modelo generativo.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Búsqueda semántica en aplicaciones web sin backend: el modelo se ejecuta en el navegador con transformers.js y genera el vector de la consulta en el cliente, eliminando llamadas a un servidor de embeddings y reduciendo la latencia percibida.
- Reproducibilidad de índices vectoriales: al fijar esta copia concreta con hashes verificables, se garantiza que los vectores almacenados previamente y los nuevos provengan de los mismos pesos, evitando desviaciones por revisiones distintas del modelo.
- Recuperación de pasajes en documentación técnica en inglés: con el prefijo de consulta y el vector de 1024 dimensiones, se puede implementar un buscador de fragmentos relevante para bases de conocimiento.
- Deduplicación y agrupación de textos: calcular embeddings de documentos y aplicar similitud coseno para detectar duplicados o agrupar contenido temáticamente.
- Clasificación y filtrado ligero por similitud: comparar la consulta del usuario con un conjunto de plantillas o categorías predefinidas para enrutar peticiones en una interfaz.
- Aplicaciones de privacidad estricta: al ejecutarse íntegramente en el cliente, el texto del usuario no se envía a ningún servicio externo, lo que resulta adecuado para entornos con requisitos de confidencialidad.
- Prototipado rápido de motores de recomendación basados en contenido: indexar descripciones y recuperar ítems similares mediante vecinos más cercanos sobre los embeddings generados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta réplica remite explícitamente a la model card oficial de `MongoDB/mdbr-leaf-mt` para consultar benchmarks y detalles del modelo.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; al ser un MiniLM-L6 cuantizado a q8 y ejecutarse vía ONNX, la huella es reducida y apta para entornos de navegador.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU o con aceleración WebGPU en el navegador.
- Cabe en GPU de consumo: sí, por el tamaño reducido del modelo base MiniLM-L6 y la cuantización q8; no se especifican modelos concretos en la información disponible.
- Opciones de despliegue: transformers.js (principal, según la model card), ONNX Runtime y ONNX Runtime Web.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| JakeJamesDev/mdbr-leaf-mt-ONNX-Formamorph | no disponible (base MiniLM-L6) | no disponible | 1024 | apache-2.0 | ONNX q8 | Copia exacta de MongoDB/mdbr-leaf-mt para transformers.js |
| MongoDB/mdbr-leaf-mt | no disponible (base MiniLM-L6) | no disponible | 1024 | apache-2.0 | safetensors, ONNX y otros | Modelo original de MongoDB, incluye benchmarks |
| microsoft/MiniLM-L6-v2 | no disponible (L6) | no disponible | no disponible | apache-2.0 | safetensors, ONNX | Modelo base de Microsoft sobre el que se aplicó LEAF |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer diferencias cuantitativas entre estas alternativas.

## Limitaciones y advertencias

- No es un modelo original: es una copia sin cambios de los ficheros q8 de MongoDB/mdbr-leaf-mt; no debe citarse como modelo propio ni atribuirse a JakeJamesDev como autor de los pesos.
- El repositorio no está afiliado ni respaldado por MongoDB.
- Solo incluye los ficheros q8; otras precisiones y formatos deben obtenerse del repositorio oficial.
- El uso incorrecto de la salida (tomar la media de vectores de tokens del pipeline `feature-extraction` en lugar de `sentence_embedding`) produce vectores distintos y degrada la calidad de la búsqueda.
- Es imprescindible aplicar el prefijo de consulta solo a las búsquedas y no a los documentos; invertir esta convención afecta a la recuperación.
- Soporte limitado al inglés; el rendimiento en otros idiomas no está garantizado.
- Al ser un modelo de embeddings, no genera texto, no razona y no soporta tool calling ni agentes.
- Riesgo de alucinación no aplica directamente al no ser generativo, pero la recuperación puede devolver pasajes poco relevantes si los textos son ambiguos o están fuera del dominio de entrenamiento.
- Licencia Apache-2.0, que permite uso comercial manteniendo los avisos de atribución correspondientes al modelo original y al método LEAF.
- Para producción, conviene fijar la revisión y verificar los hashes SHA-256 indicados para garantizar la coherencia de los vectores almacenados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JakeJamesDev/mdbr-leaf-mt-ONNX-Formamorph
- Modelo original: https://huggingface.co/MongoDB/mdbr-leaf-mt
- Modelo base MiniLM-L6-v2: https://huggingface.co/microsoft/MiniLM-L6-v2
- Paper del método LEAF: https://arxiv.org/abs/2509.12539
- Proyecto Formamorph: https://github.com/JakeJamesDev/formamorph
