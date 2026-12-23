# billytesterman/clef-flash-dcide-ONNX

## Resumen

clef-flash-dcide-ONNX es una exportación cuantizada a ONNX Runtime del modelo Cloudflare/clef-flash, publicada por el usuario billytesterman. Se trata de un modelo de decisión multimodal construido sobre un backbone Qwen3.5 de 9B de parámetros con una cabeza de esquema conjunta (joint schema head), capaz de procesar texto, JSON, imágenes y vídeo. Su propósito es responder preguntas de tipo test, elección múltiple o puntuación sobre opciones, devolviendo logits por opción en lugar de texto libre.

El repositorio contiene dos grafos ONNX: el backbone junto con la cabeza de decisión, cuantizado en 4 y 8 bits mediante `MatMulNBits`, y el codificador visual en fp16. El objetivo de esta exportación es ejecutar el modelo en CPU con ONNX Runtime y las ops contribuidas de Microsoft, sin necesidad de GPU, mediante la herramienta dcide. El repositorio ocupa 11,6 GB y la licencia es Apache-2.0, heredada del modelo base.

Su relevancia radica en que demuestra una ruta de despliegue en CPU para un modelo multimodal de 9B con posicionamiento rotatorio 3D (mrope) compatible con Qwen3.5, con una precisión verificada frente al modelo PyTorch original (desplazamiento máximo de probabilidad de 0,017 y ninguna respuesta alterada en el conjunto de referencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con atención lineal (linear attention) y cabeza de esquema conjunta (joint schema head) |
| Parametros totales | 9B (backbone Qwen3.5) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (proyecciones gate y up del MLP), 8 bits (down del MLP, proyecciones de atención y atención lineal), bf16 (embeddings, LM head, normas, convoluciones cortas y cabeza de esquema); codificador visual en fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (onnxruntime) |

## Arquitectura y entrenamiento

El modelo base clef-flash es un backbone Qwen3.5 de 9B con atención lineal y una cabeza de esquema conjunta que consume peticiones serializadas por `encode_record` (de `joint_schema_model.py` de Cloudflare). Cada petición incluye `input_ids`, `token_positions`, `position_ids` en 3D (posiciones rotatorias de Qwen3.5 según `get_rope_index`, intercaladas sobre `mrope_section`), `vision_features` para los placeholders de imagen y vídeo, y los spans de preguntas y opciones. La salida son logits por opción; la respuesta de una pregunta es el softmax de los logits de sus opciones.

Esta exportación parte del grafo fp32 de ollaya-dev/clef (commit `17f0b0ad64efb65d273590632833508766b2aae6`), que sus autores ajustaron al modelo PyTorch de Cloudflare con una diferencia de 4,3e-5. Sobre ese grafo se reescriben las matrices del backbone como `MatMulNBits` (bloque 32, asimétrico, nivel de precisión 4) y se adapta la lectura de medios al formato de Qwen3.5: los ángulos rotatorios provienen de posiciones 3D y las filas del codificador visual sustituyen a los embeddings de los placeholders de imagen y vídeo. Para texto puro, las tres posiciones coinciden, de modo que las respuestas de texto se mantienen idénticas al original (dentro de 1e-7). Los scripts de exportación son `internal/tools/quantize/export_clef_flash.py` y `export_qwen35_vision.py` en dcide. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de decisiones sobre opciones: preguntas de tipo nulo (0), elección múltiple (1) y puntuación (2), devolviendo logits por opción.
- Procesamiento multimodal: texto, JSON, imágenes y vídeo (el codificador visual procesa parches de 16 píxeles y devuelve características de 4096 dimensiones; para vídeo se invoca por pares de fotogramas y se concatenan las filas).
- Posicionamiento rotatorio 3D compatible con Qwen3.5 (mrope), con `position_ids` de forma [3, seq].
- Serialización de peticiones token a token equivalente a `encode_record`, incluyendo píxeles y posiciones 3D de cada imagen y par de fotogramas.
- Ejecución en CPU mediante ONNX Runtime con las ops contribuidas `com.microsoft`.
- No se documenta soporte de tool calling, agentes, modo thinking ni capacidades multilingües específicas.

## Casos de uso

- Evaluación automática de cuestionarios: el modelo recibe preguntas con opciones y devuelve logits por opción, permitiendo elegir la respuesta de mayor probabilidad en exámenes o encuestas sin generar texto libre.
- Clasificación de imágenes con justificación estructurada: el codificador visual sustituye los placeholders de imagen y la cabeza de esquema puntúa opciones sobre el contenido visual, útil para etiquetado o control de calidad en línea de producción.
- Análisis de vídeo en CPU: con clips de pocos fotogramas (el conjunto de referencia incluye un clip de 8 fotogramas), se pueden responder preguntas sobre secuencias de vídeo sin GPU.
- Despliegue en entornos sin GPU: al ejecutarse en ONNX Runtime con ops contribuidas, encaja en servidores de CPU o estaciones de trabajo modestas, con latencias de 2 a 5 s para unos cientos de tokens y unos 23 s para una imagen de 1600 tokens.
- Validación de pipelines de decisión: la equivalencia token a token con `encode_record` permite usar este repositorio como referencia para verificar que una implementación propia serializa peticiones correctamente.
- Integración en aplicaciones de escritorio o edge: el formato ONNX y la cuantización 4/8 bits reducen el coste de memoria frente al modelo fp32, facilitando su inclusión en herramientas locales de decisión.
- Procesamiento de documentos con imagen y texto (formularios, capturas): combinando `question_spans` y `option_spans` se pueden puntuar opciones extraídas de un documento escaneado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí reporta métricas de fidelidad frente al modelo PyTorch de Cloudflare en fp32, sobre el conjunto `internal/d1/testdata/reference_clef.json` (tres peticiones de texto, cinco con imágenes y un clip de 8 fotogramas):

| Metrica | Resultado |
|---|---|
| Similitud coseno del codificador visual frente a la torre PyTorch | 0,99993 o mejor |
| Grafo fp32 de Ollaya reescrito, con características de la torre PyTorch | Idéntico hasta 4 decimales |
| Grafos de este repositorio juntos | Desplazamiento máximo de probabilidad 0,017; ninguna respuesta cambió |
| Latencia en CPU de escritorio | 2-5 s para unos cientos de tokens; ~23 s para una imagen de 1600 tokens |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio pesa 11,6 GB en disco. El modelo está pensado para ejecución en CPU con ONNX Runtime, por lo que no requiere VRAM dedicada.
- GPU recomendadas: no disponibles; el caso de uso documentado es CPU de escritorio.
- Cabe en GPU de consumo: no disponible (el formato ONNX con ops `com.microsoft` está orientado a CPU; no se documenta ejecución en GPU).
- Opciones de despliegue: ONNX Runtime con ops contribuidas `com.microsoft`, y la herramienta dcide (https://github.com/xen0bit/dcide). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2-5 s por petición de unos cientos de tokens y ~23 s para una imagen de 1600 tokens en CPU de escritorio; throughput no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. Como referencias de la misma familia o propósito:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| billytesterman/clef-flash-dcide-ONNX | 9B (backbone Qwen3.5) | no disponible | Apache-2.0 | ONNX cuantizado 4/8 bits | Exportación para CPU con dcide |
| Cloudflare/clef-flash | 9B (backbone Qwen3.5) | no disponible | Apache-2.0 | PyTorch | Modelo base original |
| ollaya-dev/clef | 9B (backbone Qwen3.5) | no disponible | no disponible | ONNX fp32 | Exportación fp32 de referencia |

No se conocen resultados de benchmarks comparativos entre estos modelos en la información disponible.

## Limitaciones y advertencias

- Es un modelo de decisión sobre opciones, no un generador de texto libre: la salida son logits por opción y la petición debe serializarse con el formato de `encode_record`.
- Requiere ONNX Runtime con las ops contribuidas `com.microsoft`; no funciona en runtimes ONNX que no las incluyan.
- La cuantización introduce un desplazamiento máximo de probabilidad de 0,017 frente al modelo fp32; aunque ninguna respuesta cambió en el conjunto de referencia, en casos límite podría alterar decisiones.
- El repositorio tiene solo 13 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026: es una exportación reciente y poco validada por la comunidad.
- No se documentan idiomas soportados, sesgos conocidos ni riesgos de alucinación específicos.
- La licencia Apache-2.0 permite uso comercial, pero el archivo LICENSE corresponde a Cloudflare y conviene verificar las condiciones del modelo base.
- El contexto máximo no está documentado; las latencias crecen con la longitud (unos 23 s para 1600 tokens de imagen en CPU).
- No se documenta soporte de tool calling, agentes ni modo thinking.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/billytesterman/clef-flash-dcide-ONNX
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Exportación fp32 de referencia: https://huggingface.co/ollaya-dev/clef
- Herramienta dcide: https://github.com/xen0bit/dcide
