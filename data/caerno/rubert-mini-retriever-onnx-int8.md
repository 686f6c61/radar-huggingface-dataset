# caerno/rubert-mini-retriever-onnx-int8

## Resumen

`caerno/rubert-mini-retriever-onnx-int8` es una exportación a ONNX y cuantización a int8 del modelo de embeddings `sergeyzh/rubert-mini-retriever`, un encoder basado en RuBERT-mini de 26,3 millones de parámetros orientado a recuperación de información (retrieval) y similitud semántica de frases. El autor de la conversión es el usuario de Hugging Face `caerno`; los pesos originales pertenecen a `sergeyzh` y se distribuyen bajo licencia MIT. El resultado pesa 25 MB y está pensado para ejecutarse íntegramente en CPU sin dependencia de PyTorch, solo con `onnxruntime` y `tokenizers`.

El modelo resuelve el problema de generar embeddings de frases para búsqueda semántica en ruso (con soporte declarado también para inglés), en escenarios donde el despliegue debe ser ligero, sin GPU y con latencia baja. La cuantización int8 afecta también a la tabla de embeddings de tokens, lo que explica el tamaño reducido del artefacto. La ventana de contexto es de 512 tokens y la dimensión de salida es 312, correspondiente al vector CLS.

Su relevancia actual reside en la combinación de tamaño mínimo, ejecución en CPU y una calibración explícita de umbral de abstención (`abstain_below` = 0,433), lo que facilita integrar un mecanismo de "no hay respuesta fiable" en sistemas de búsqueda o RAG de bajo coste. No obstante, el repositorio tiene cero descargas y cero likes en el momento de la consulta, y la calibración del umbral se hizo sobre un conjunto interno pequeño (98 preguntas en ruso), por lo que debe validarse antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RuBERT-mini) exportado a ONNX; salida de embedding tipo sentence-similarity |
| Parametros totales | 26,3 M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncación configurada en el tokenizador) |
| Tipos de cuantizacion | int8 (incluida la tabla de embeddings de tokens) |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model_int8g.onnx`), tokenizador en `tokenizer.json`, metadatos en `meta.json` |
| Dimension de embedding | 312 (vector CLS) |
| Entradas del grafo ONNX | `ids` (int64, batch × tokens), `mask` (int64, batch × tokens) |
| Salida del grafo ONNX | `vec` (batch × 312) |
| Prefijos query/document | ninguno |
| Pooling | CLS |
| Umbral de abstención | `abstain_below` = 0,433 (coseno bruto) |
| Tamano del repositorio | 0,0 GB (artefacto de 25 MB segun la model card) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer encoder de tipo BERT en su variante mini (RuBERT-mini), con 26,3 millones de parámetros, adaptado para producir embeddings de frase mediante pooling del vector CLS. La exportación a ONNX conserva únicamente el encoder, con dos entradas (`ids` y `mask`) y una salida (`vec` de dimensión 312). No se incluye cabecera de clasificación ni capa de proyección adicional más allá de la que ya incorpora el modelo base.

La información disponible no detalla el proceso de entrenamiento del modelo original: no se especifican el número de tokens, la composición del dataset, ni si hubo etapas de ajuste contrastivo, RLHF o DPO. La model card de esta conversión se limita a describir el proceso de exportación y cuantización. Como referencia de calidad, el autor indica que el coseno mínimo entre los embeddings int8 y los del export fp32 es de 0,989 sobre el conjunto de paridad, lo que sugiere una degradación muy contenida por la cuantización. El umbral `abstain_below` se calibró sobre un conjunto interno de 98 preguntas en ruso, sin más detalles metodológicos.

## Capacidades

- Generación de embeddings de frases y documentos para búsqueda semántica y similitud textual (pipeline `sentence-similarity`).
- Recuperación de información (retrieval) en ruso, con soporte declarado también para inglés.
- Cálculo de similitud por producto escalar tras normalización L2 de los vectores (coseno).
- Procesamiento por lotes (`batch`) de textos de hasta 512 tokens.
- Ejecución en CPU exclusivamente mediante `onnxruntime` con `CPUExecutionProvider`, sin necesidad de PyTorch.
- Mecanismo de abstención mediante umbral calibrado (`abstain_below` = 0,433) para descartar respuestas poco fiables.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio: es un encoder de embeddings, no un modelo generativo.
- No dispone de modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Búsqueda semántica en corpus rusos: indexar documentos con el encoder y recuperar los más similares a una consulta mediante coseno; el tamaño de 25 MB permite desplegar el índice y el modelo en el mismo servidor de CPU.
- RAG ligero sin GPU: generar embeddings de fragmentos de documentación y de la pregunta del usuario en un pipeline de recuperación previo a un LLM generativo, reduciendo coste de infraestructura.
- Deduplicación y agrupación de textos: calcular similitud entre pares de frases o registros para detectar duplicados o clusters temáticos en catálogos y bases de datos.
- Filtrado de respuestas de baja confianza: usar `abstain_below` para que el sistema devuelva "sin respuesta fiable" cuando la mejor coincidencia no supere 0,433 de coseno, evitando respuestas erróneas en asistentes de FAQ.
- Clasificación zero-shot por similitud: comparar la embedding de un texto con las de etiquetas o prototipos de categoría para asignar clases sin entrenamiento adicional.
- Despliegue en entornos con recursos limitados: servicios en contenedores pequeños, dispositivos edge o funciones serverless donde no hay GPU y el presupuesto de memoria es de decenas de megabytes.
- Búsqueda bilingüe ruso-inglés en documentación técnica: aprovechar el soporte declarado de ambos idiomas para recuperar fragmentos en un idioma a partir de consultas en el otro, validando previamente la calidad en el par concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de calidad aportado es la paridad int8 frente a fp32: coseno mínimo de 0,989 sobre el conjunto de paridad. No hay cifras de MMLU, HumanEval, GSM8K ni métricas de retrieval (Recall@k, MRR, nDCG) en la model card.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para CPU. El artefacto ocupa 25 MB en disco y la memoria en ejecución es del orden de decenas de megabytes, dependiendo del tamaño de lote y de la longitud de secuencia.
- GPU recomendadas: no disponibles ni necesarias; el proveedor de ejecución indicado es `CPUExecutionProvider`.
- GPU de consumo: no aplica; puede ejecutarse en cualquier CPU moderna, incluidos portátiles y contenedores sin acelerador.
- Opciones de despliegue: `onnxruntime` (Python, con `CPUExecutionProvider`), `tokenizers` de Hugging Face para el tokenizador; integrable en servicios HTTP propios, funciones serverless o pipelines de búsqueda.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un encoder de 26,3 M de parámetros en int8 sobre CPU, se espera latencia baja por lote, pero no hay cifras publicadas que permitan cuantificarla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `caerno/rubert-mini-retriever-onnx-int8` | 26,3 M | 512 | ru, en | MIT | ONNX int8 | 25 MB, CPU only, umbral de abstención calibrado |
| `sergeyzh/rubert-mini-retriever` (base) | 26,3 M | 512 | ru, en | MIT | safetensors/PyTorch | Modelo original en fp32; requiere PyTorch |
| Export fp32 a ONNX del mismo modelo | 26,3 M | 512 | ru, en | MIT | ONNX fp32 | Referencia de paridad; mayor tamaño y sin cuantización |
| Otros retrievers multilingües de mayor tamaño (p. ej. familia multilingual-e5) | no disponible | no disponible | multilingüe | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada para una comparación numérica |

No se dispone de resultados de benchmarks comparativos publicados en la información disponible para establecer diferencias de rendimiento con alternativas.

## Limitaciones y advertencias

- Modelo de embeddings, no generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- Ventana de contexto limitada a 512 tokens; los textos más largos se truncan, lo que puede perder información relevante en documentos extensos.
- El umbral `abstain_below` = 0,433 se calibró sobre un conjunto interno de 98 preguntas en ruso; es un punto de partida y debe revalidarse sobre los datos propios antes de usarlo en producción.
- El soporte de inglés está declarado, pero no hay métricas publicadas que confirmen su calidad en ese idioma; conviene evaluarlo empíricamente.
- Riesgo de sesgos y alucinaciones inherente al modelo base: no se documentan análisis de sesgo ni evaluaciones de robustez en la model card.
- Repositorio con cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en producción ni mantenimiento activo.
- La licencia MIT permite uso comercial, pero se recomienda conservar la atribución a `sergeyzh` como autor de los pesos originales.
- La cuantización int8 introduce una degradación mínima medida (coseno mínimo 0,989 frente a fp32), pero esa cifra procede de un conjunto de paridad no descrito en detalle.
- No se especifican requisitos de normalización previa de textos ni recomendaciones de preprocesado específicas para ruso más allá del tokenizador original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/caerno/rubert-mini-retriever-onnx-int8
- Modelo base: https://huggingface.co/sergeyzh/rubert-mini-retriever
- Perfil del autor de los pesos originales: https://huggingface.co/sergeyzh
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a esta conversión.
