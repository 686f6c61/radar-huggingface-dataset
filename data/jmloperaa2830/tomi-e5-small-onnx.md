# jmloperaa2830/tomi-e5-small-onnx

## Resumen

`jmloperaa2830/tomi-e5-small-onnx` es una exportación a ONNX con cuantización dinámica int8 del modelo `intfloat/multilingual-e5-small`, publicada por el usuario `jmloperaa2830`. No se trata de un modelo nuevo ni reentrenado: es un artefacto de despliegue pensado para ejecutar búsqueda semántica en la CPU de un dispositivo TOMi 8, mediante el servicio `tomi_ai_llm`. Incluye el grafo `model.onnx`, el vocabulario en texto (`vocab.tsv`) y un fichero de configuración (`embed.json`) con prefijos y umbrales de similitud ajustados con preguntas en español sobre el centro de ayuda de TOMi.

El modelo base es un transformer encoder multilingüe de la familia E5, orientado a *feature extraction* y *sentence similarity*: genera embeddings de frase normalizados a partir de la media de los tokens. La relevancia práctica de esta ficha es limitada pero concreta: documenta un caso real de empaquetado de un modelo de embeddings para ARM64 con ONNX Runtime 1.32.0, con cuantización int8 y un tamaño de repositorio de 0,1 GB, lo que permite inferencia en CPU sin GPU.

Al estar cuantizado en int8 y orientado a un dispositivo concreto, el artefacto está fuertemente especializado: los umbrales incluidos en `embed.json` solo son válidos para el corpus con el que se calibraron (el centro de ayuda de TOMi) y deben recalibrarse para cualquier otro dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo base `intfloat/multilingual-e5-small`), exportado a ONNX |
| Parametros totales | no disponible (el modelo base es de clase "small"; la cifra exacta no figura en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | int8 (cuantizacion dinamica de ONNX Runtime) |
| Idiomas soportados | es, en (segun la model card; el modelo base es multilingue) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`), acompanado de `vocab.tsv` y `embed.json` |
| Libreria | onnx |
| Pipeline | feature-extraction |
| Plataforma objetivo | Linux aarch64 (ARM64), con `libonnxruntime.so` 1.32.0 incluida |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El artefacto no introduce cambios arquitectónicos respecto al modelo base `intfloat/multilingual-e5-small`: es un transformer encoder de la familia E5, cuyo uso previsto es la extracción de características y la similitud entre frases. La conversión a ONNX aplica cuantización dinámica int8 mediante ONNX Runtime, lo que reduce el peso del grafo y acelera la inferencia en CPU a costa de una pequeña pérdida de precisión numérica. La model card indica explícitamente que el modelo no se reentrenó.

El procedimiento de uso está documentado en la propia model card: se antepone el prefijo `query: ` a las preguntas y `passage: ` a los textos a indexar, y el vector resultante es la media de los embeddings de los tokens, normalizada. El fichero `embed.json` contiene los prefijos y los umbrales de similitud, ajustados con preguntas en español sobre el centro de ayuda de TOMi; el autor advierte de que para otros contenidos esos umbrales deben medirse de nuevo. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens utilizados ni si hubo fases de ajuste con RLHF o DPO.

## Capacidades

- Generación de embeddings de frase para búsqueda semántica y recuperación de información (pipeline `feature-extraction` / `sentence-similarity`).
- Similitud semántica entre consultas y pasajes mediante vectores normalizados.
- Soporte de prefijos diferenciados `query: ` y `passage: `, propios de la familia E5, para separar el rol de la consulta y del documento indexado.
- Multilingüe según el modelo base; la model card declara español e inglés como idiomas soportados.
- Ejecución en CPU sobre Linux aarch64 (ARM64) con ONNX Runtime 1.32.0.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo de razonamiento explícito: es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda semántica en el centro de ayuda de TOMi: el artefacto está calibrado precisamente para preguntas en español sobre ese corpus, con umbrales en `embed.json`; se usaría indexando los artículos como `passage: ` y las consultas de usuario como `query: `, y recuperando los pasajes con mayor similitud coseno.
- Asistente de atención al cliente en dispositivo embebido: al ejecutarse en CPU ARM64 con ONNX Runtime, permite recuperar respuestas relevantes sin conexión a un servicio en la nube ni GPU, integrándose en el servicio `tomi_ai_llm` del TOMi 8.
- Deduplicación y agrupación de incidencias: comparando embeddings de tickets o descripciones de problemas se pueden detectar duplicados y agrupar casos similares sin depender de coincidencia exacta de palabras.
- Enrutado de consultas a intenciones: los vectores de las consultas pueden compararse contra prototipos de cada intención para clasificar peticiones entrantes antes de pasarlas a un sistema de reglas o a un LLM.
- Recuperación aumentada (RAG) en entornos con recursos limitados: como recuperador ligero en pipelines donde el generador corre en otro servicio y solo se necesita un índice vectorial compacto en el dispositivo.
- Filtrado de contenido y moderación semántica: comparando el texto entrante contra una lista de ejemplos etiquetados y aplicando un umbral de similitud calibrado para el dominio concreto.
- Búsqueda bilingüe español-inglés: gracias al modelo base multilingüe, una consulta en español puede recuperar pasajes en inglés y viceversa, siempre que los umbrales se recalibren para el nuevo corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el artefacto está pensado para inferencia en CPU. El repositorio completo ocupa 0,1 GB, por lo que el modelo cuantizado en int8 cabe holgadamente en memoria RAM de un dispositivo embebido.
- GPU recomendadas: no se especifican; el caso de uso declarado es CPU sobre Linux aarch64.
- GPU de consumo: no es el escenario previsto, aunque al ser un grafo ONNX podría ejecutarse con el proveedor de ejecución de ONNX Runtime correspondiente si se dispusiera de él (no documentado en la model card).
- Opciones de despliegue: ONNX Runtime 1.32.0 para Linux aarch64, con la biblioteca `libonnxruntime.so` incluida en el repositorio; el servicio `tomi_ai_llm` del TOMi 8 es el consumidor declarado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `jmloperaa2830/tomi-e5-small-onnx` | no disponible (base "small") | no disponible | ONNX int8 | MIT | Exportación cuantizada para CPU ARM64, calibrada para el centro de ayuda de TOMi |
| `intfloat/multilingual-e5-small` | no disponible en la informacion | no disponible | safetensors (modelo base) | MIT | Modelo base original, multilingüe, sin cuantizar ni empaquetar para ARM64 |
| Otras exportaciones ONNX de E5-small | no disponible | no disponible | ONNX | MIT | No se dispone de datos concretos de alternativas comparables en la informacion proporcionada |

La comparación relevante es frente al modelo base: este artefacto añade cuantización int8, vocabulario en texto, configuración de umbrales y la biblioteca de ONNX Runtime para aarch64, a cambio de una posible pérdida de precisión numérica por la cuantización y de una especialización de umbrales a un dominio concreto.

## Limitaciones y advertencias

- Los umbrales de similitud de `embed.json` están ajustados con preguntas en español sobre el centro de ayuda de TOMi; para cualquier otro contenido deben recalibrarse, tal como advierte el autor.
- La cuantización dinámica int8 puede degradar ligeramente la calidad de los embeddings frente al modelo base en precisión completa; no se publican métricas que cuantifiquen esa pérdida.
- Es un modelo de embeddings: no genera texto ni razona, por lo que no debe usarse como sustituto de un LLM.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de recuperar pasajes semánticamente próximos pero irrelevantes si los umbrales no están bien calibrados.
- La model card declara solo español e inglés, aunque el modelo base es multilingüe; el rendimiento en otros idiomas no está verificado en este artefacto.
- La licencia MIT del modelo base y del artefacto permite uso comercial, pero la biblioteca ONNX Runtime incluida tiene su propia licencia MIT con ficheros `LICENSE-onnxruntime` y `ThirdPartyNotices-onnxruntime.txt` que deben respetarse en la redistribución.
- El artefacto está empaquetado para Linux aarch64; en otras plataformas habría que sustituir `libonnxruntime.so` por la build correspondiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día: no hay evidencia de uso en producción por terceros ni de mantenimiento continuado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jmloperaa2830/tomi-e5-small-onnx
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Publicación oficial de ONNX Runtime 1.32.0: https://github.com/microsoft/onnxruntime/releases/tag/v1.32.0
