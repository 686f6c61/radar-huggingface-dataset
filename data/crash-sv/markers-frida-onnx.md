# crash-sv/markers-frida-onnx

## Resumen

`crash-sv/markers-frida-onnx` es una exportación a ONNX en precisión completa (fp32) del codificador del modelo de embeddings `ai-forever/FRIDA`, un transformer de tipo encoder con vectores de salida de 1536 dimensiones desarrollado por el equipo de ai-forever (SberDevices). El repositorio no entrena ni modifica pesos: reproduce fielmente la revisión `aed004da8d09c33f6a51240fd9f5bcc625225b67` del modelo base en formato ONNX Runtime, con opset 17.

El modelo resuelve tareas de extracción de características y similitud semántica en ruso e inglés, devolviendo el vector del token `[CLS]` sin normalizar. Su relevancia práctica reside en que permite ejecutar FRIDA sin dependencias de PyTorch, con grafos dinámicos en batch y longitud, lo que facilita el despliegue en entornos ligeros, CPU o DirectML (Windows).

El paquete ocupa 3,3 GB e incluye `model.onnx`, `model.onnx.data` y el `tokenizer.json` original del modelo base. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base: ai-forever/FRIDA) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entradas con longitud dinamica) |
| Tipos de cuantizacion | fp32 (sin cuantizar); el autor no publica variantes int8/fp16 |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17): `model.onnx` + `model.onnx.data` |
| Dimension de embedding | 1536 (salida `cls`, sin normalizar) |
| Entradas | `input_ids`, `attention_mask` (int64, batch y longitud dinamicos, padding id 0) |
| Libreria | onnx |

## Arquitectura y entrenamiento

El modelo es la exportación del codificador de `ai-forever/FRIDA`, un encoder de tipo transformer orientado a generación de embeddings de texto. La exportación a ONNX mantiene los pesos en fp32 sin alteraciones y usa opset 17, con batch y longitud de secuencia dinámicos, lo que permite procesar lotes variables sin recompilar el grafo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. El autor de la exportación valida la fidelidad numérica frente al modelo PyTorch en 13 459 lemas en ruso (similitud coseno ≥ 0,9999996) y 326 frases cortas (coseno ≥ 0,9999998), tanto en ONNX Runtime CPU como en DirectML. La convención de uso incluye prefijos de tarea en texto plano antes de la entrada (por ejemplo, `paraphrase: `).

## Capacidades

- Extracción de características: genera un vector de 1536 dimensiones por entrada a partir del token `[CLS]`.
- Similitud semántica y búsqueda vectorial: los embeddings permiten calcular similitud coseno tras aplicar normalización L2.
- Soporte bilingüe ruso-inglés.
- Prefijos de tarea (por ejemplo, `paraphrase: `) para condicionar el embedding a la tarea.
- Ejecución en ONNX Runtime (CPU y DirectML) con batch y longitud dinámicos.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en corpus rusos: indexar documentos con los embeddings de 1536 dimensiones y recuperar por vecino más cercano en una base vectorial (FAISS, Qdrant, pgvector), aprovechando el soporte nativo del ruso.
- Deduplicación de contenidos: comparar pares de textos con similitud coseno para detectar duplicados o casi duplicados en pipelines de ingesta de datos.
- Clasificación de texto por similitud: usar el prefijo de tarea adecuado y comparar el embedding de la consulta con prototipos por clase, sin entrenar un cabezal.
- Reranking ligero: recalcular la relevancia de candidatos recuperados por un buscador léxico mediante similitud coseno entre consulta y documento.
- Despliegue en entornos sin PyTorch: servir el modelo con ONNX Runtime en CPU o DirectML en Windows, reduciendo dependencias y huella de instalación.
- Filtrado de datos de entrenamiento: calcular similitud entre muestras para eliminar contenido redundante o detectar fugas entre conjuntos de train y test.
- Moderación por proximidad semántica: comparar entradas de usuario con frases de referencia para señalar contenido cercano a patrones conocidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta métricas de fidelidad de la exportación frente al modelo PyTorch (coseno ≥ 0,9999996 en 13 459 lemas rusos y ≥ 0,9999998 en 326 frases cortas, en ONNX Runtime CPU y DirectML).

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio pesa 3,3 GB en fp32; la inferencia requiere cargar esos pesos completos en memoria (aproximadamente 3,3 GB de RAM o VRAM, más el overhead de activaciones según batch y longitud).
- GPU recomendadas: no disponible; el autor solo valida ONNX Runtime CPU y DirectML.
- GPU de consumo: cabe en GPUs con al menos 4 GB de VRAM si se ejecuta en DirectML o CUDA con ONNX Runtime; no se han publicado pruebas concretas por modelo.
- Opciones de despliegue: ONNX Runtime (CPU y DirectML confirmados); vLLM, llama.cpp, Ollama y TGI no son aplicables a un encoder ONNX de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| crash-sv/markers-frida-onnx | no disponible | no disponible | ru, en | MIT | ONNX (fp32) |
| ai-forever/FRIDA (base) | no disponible | no disponible | ru, en | MIT | PyTorch/safetensors (según modelo base) |
| Otros encoders multilingües (p. ej. familia multilingual-e5) | no disponible en la informacion proporcionada | no disponible | multilingüe | no disponible | no disponible |

La única comparación directa disponible es con el modelo base `ai-forever/FRIDA`: misma arquitectura y pesos, pero este repositorio ofrece el grafo ONNX para ejecución sin PyTorch. No se dispone de datos de rendimiento comparado con otras alternativas.

## Limitaciones y advertencias

- Solo cubre ruso e inglés; el rendimiento en otros idiomas no está documentado.
- El vector de salida no está normalizado: es obligatorio aplicar normalización L2 antes de calcular similitud coseno.
- Es un modelo de embeddings: no genera texto ni admite tool calling, agentes o razonamiento multi-paso.
- El padding debe usar el id 0 y las entradas deben ser int64; un preprocesado incorrecto degrada los embeddings.
- No se han publicado benchmarks de calidad downstream (MTEB u similares) en la información disponible.
- La licencia MIT se hereda del modelo base; conviene verificar las condiciones del modelo original antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria adicional.
- El tamaño de 3,3 GB en fp32 puede ser excesivo para entornos con memoria muy limitada; no se publican variantes cuantizadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/crash-sv/markers-frida-onnx
- Modelo base: https://huggingface.co/ai-forever/FRIDA
- Revisión del modelo base exportada: `aed004da8d09c33f6a51240fd9f5bcc625225b67`
