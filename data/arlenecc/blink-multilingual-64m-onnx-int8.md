# arlenecc/blink-multilingual-64M-onnx-int8

## Resumen

`arlenecc/blink-multilingual-64M-onnx-int8` es una exportación a ONNX con cuantización int8 de `minishlab/blink-multilingual-64M`, un modelo de embeddings estáticos de tipo model2vec. No es un modelo generativo: se trata de una única tabla de embeddings de tokens de 250.000 entradas por 256 dimensiones, sobre la que se aplica mean pooling y normalización L2 para producir vectores de 256 dimensiones. El autor de la exportación es el usuario `arlenecc`; el modelo original es de minishlab.

El problema que resuelve es el de obtener representaciones vectoriales multilingües (más de 100 idiomas) con un coste de inferencia mínimo: al no haber capas de transformer, la inferencia se reduce a un lookup de tabla, un pooling y una normalización. Esto lo hace adecuado para búsqueda semántica, deduplicación, clustering y clasificación ligera en entornos con CPU o dispositivos con poca memoria.

La relevancia de esta versión concreta reside en el empaquetado: un único `model.onnx` de 64 MB con los pesos int8 embebidos (sin fichero sidecar `model.onnx.data`), un `tokenizer.json` WordPiece y una clase de integración en Swift (`BlinkStaticEmbedding.swift`) que reproduce exactamente el pipeline del tokenizer de Python, validada sobre 48 muestras multilingües con coincidencia 48/48 en los IDs de token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estáticos (model2vec): tabla de embeddings de tokens + mean pooling + normalización L2, sin capas de transformer |
| Parametros totales | Tabla de 250.000 × 256 entradas de embedding (64M según el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de atención; el tokenizer aplica `FixedLength(100)` para dividir rachas largas en fragmentos de ≤100 escalares Unicode |
| Tipos de cuantizacion | int8 con escala global única `max(abs(fp32))/127` (equivalente a `quantize_to="int8"` de model2vec); el modelo original está en fp32 |
| Idiomas soportados | 100+ idiomas (según la model card) |
| Licencia | No disponible |
| Formato de pesos | ONNX (int8 embebido en `model.onnx`, 64 MB, sin sidecar); origen fp32 en safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de un modelo de embeddings estáticos de model2vec: una tabla de embeddings de tokens de 250.000 filas por 256 columnas. No hay capas de atención ni de feed-forward, ni mecanismo de contexto posicional. El grafo ONNX hace gather de los IDs int8, cast a float32, aplica máscara a `[UNK]` (id 1) y al padding, ejecuta mean pooling sobre los tokens y normaliza L2 el vector resultante. Como la salida está normalizada L2, la escala global de cuantización int8 se cancela, de modo que no se necesita nodo de dequantización.

El tokenizer es un WordPiece original con vocabulario de 220.000 entradas y 30.002 tokens añadidos. Configuración relevante: `BertNormalizer` con lowercase, `strip_accents=false` y `handle_chinese_chars=true` (inserción de espacios alrededor de caracteres CJK); `BertPreTokenizer` que divide por espacios y puntuación; `FixedLength(100)` para rachas largas; y matching greedy longest-match de WordPiece sobre escalares Unicode, lo que permite manejar correctamente marcas combinantes del tailandés. Los tokens añadidos (palabras completas en chino y japonés como `一个` o `日本`) se emparejan sobre el texto crudo antes de la normalización, con prioridad del más largo.

No se dispone de información sobre el dataset de entrenamiento del modelo original (número de tokens, composición, ni si hubo ajuste con RLHF/DPO), más allá de la indicación de cobertura de 100+ idiomas. La validación publicada de esta exportación es de fidelidad numérica, no de calidad de entrenamiento: la similitud coseno entre el ONNX int8 y la referencia model2vec int8 es 1.000 (mínimo = media = máximo) y frente al fp32 original el mínimo es 0,99928, la media 0,99954 y el máximo 0,99973, verificado con onnxruntime 1.31 en CPU, grafo de opset 18 y ejes dinámicos de batch y secuencia.

## Capacidades

- Generación de embeddings de texto de 256 dimensiones, normalizados L2, para similitud coseno y búsqueda vectorial.
- Representación multilingüe de 100+ idiomas, con validación explícita en inglés, chino, japonés, tailandés y textos mixtos.
- Tokenización WordPiece fiel al tokenizer original, con soporte de tokens añadidos CJK y marcas combinantes.
- Inferencia en CPU con onnxruntime, con ejes dinámicos de batch y de secuencia.
- Integración nativa en Swift mediante `BlinkStaticEmbedding.swift`, que incluye el tokenizer WordPiece y depende de `onnxruntime-swift-package-manager`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni uso como agente: es exclusivamente un codificador de texto a vector.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Búsqueda semántica multilingüe: indexar documentos en varios idiomas con vectores de 256 dimensiones y recuperar por similitud coseno; la ausencia de capas de transformer permite indexar grandes volúmenes en CPU y mantener el índice compacto (256 floats por documento, 1 KB en fp32 o 256 bytes en int8).
- Deduplicación de contenidos: detectar documentos o titulares casi duplicados entre idiomas comparando embeddings normalizados; el coste por documento es un lookup de tabla más un pooling, adecuado para pasadas masivas offline.
- Clustering y etiquetado temático: agrupar tickets, reseñas o noticias por similitud vectorial antes de un clasificador ligero; el modelo sirve como extractor de características congelado.
- Filtrado previo en pipelines RAG: primera etapa de recuperación barata en CPU que reduce candidatos antes de un reranker más pesado, útil cuando el presupuesto de latencia es bajo.
- Clasificación de texto en el dispositivo: en aplicaciones Swift/iOS, usar `BlinkStaticEmbedding` para convertir consultas o mensajes en vectores y alimentar un clasificador local sin enviar datos a un servidor.
- Enrutado de idioma o detección de similitud entre consultas de usuario: comparar la consulta entrante con prototipos por idioma o por intención para decidir la rama de un sistema de atención al cliente.
- Análisis de similitud entre frases en herramientas de evaluación: calcular similitud coseno entre respuestas generadas y referencias en pipelines de evaluación automática multilingüe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MTEB, MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos numéricos publicados son de fidelidad de la conversión:

| Comparación | Similitud coseno |
|---|---|
| ONNX int8 vs referencia model2vec int8 | 1,000 (mín = media = máx) |
| ONNX int8 vs model2vec fp32 original | mín 0,99928 / media 0,99954 / máx 0,99973 |
| Tokenizer Swift vs tokenizer Python (48 muestras) | 48/48 IDs de token idénticos |

## Requisitos de hardware

- VRAM/RAM para inferencia: el fichero `model.onnx` ocupa 64 MB con los pesos int8 embebidos; en CPU la memoria de trabajo es del orden de decenas de MB adicionales para el tokenizer (vocabulario de 220.000 entradas y 30.002 tokens añadidos) y los buffers de entrada.
- GPU recomendadas: no se requiere GPU; el modelo está pensado para CPU (`CPUExecutionProvider`). Cualquier GPU con soporte de onnxruntime podría ejecutarlo, pero no aporta ventaja significativa frente a CPU por el reducido coste computacional.
- Cabe en cualquier GPU consumer y en dispositivos móviles; también en Raspberry Pi y entornos sin acelerador.
- Opciones de despliegue: onnxruntime en Python (ejemplo incluido `example_python.py`), onnxruntime-swift-package-manager en Swift/iOS, y el paquete original `model2vec>=0.10` para la versión de referencia. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de embeddings estáticos.
- Latencia y throughput: no se han publicado cifras concretas. Por la naturaleza del modelo (gather + pooling + normalización) se espera una latencia muy baja por lote en CPU, pero no hay mediciones en la información disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Dimensiones | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| `arlenecc/blink-multilingual-64M-onnx-int8` | Embeddings estáticos (model2vec) | 256 | 100+ | No disponible | ONNX int8 |
| `minishlab/blink-multilingual-64M` | Embeddings estáticos (model2vec) | 256 | 100+ | No disponible en la información | safetensors fp32 |
| `minishlab/potion-base-8M` | Embeddings estáticos (model2vec) | No disponible en la información | No disponible en la información | No disponible en la información | safetensors |
| Modelos de embeddings con encoder (p. ej. familia multilingual-e5) | Transformer encoder | 384–1024 típicamente | Multilingüe | Variable según modelo | safetensors / ONNX |

La comparación cuantitativa de rendimiento frente a alternativas no está disponible: no hay resultados de benchmarks publicados en la información proporcionada. La diferencia clave frente a los encoders tipo transformer es el coste de inferencia (lookup frente a pasada completa por capas) y la ausencia de ventana de contexto con atención.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, razonamiento, código ni respuestas; solo vectores de 256 dimensiones.
- Sin ventana de contexto con atención: el tokenizer trocea rachas largas con `FixedLength(100)` y el pooling es una media simple sobre tokens, por lo que la representación de documentos largos pierde estructura y orden.
- La calidad de los embeddings depende del modelo base `minishlab/blink-multilingual-64M`; no hay benchmarks publicados que permitan verificar su rendimiento en tareas concretas.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene consultar la licencia del modelo original antes de usarlo en producción.
- La cuantización int8 introduce una pérdida mínima pero medible frente al fp32 (similitud coseno mínima 0,99928), aceptable para búsqueda y clustering, pero a considerar si se requiere fidelidad numérica estricta.
- Riesgo de alucinación no aplica en el sentido habitual al no generar texto, pero sí existe riesgo de falsos positivos en similitud coseno cuando los textos comparten tokens frecuentes o son muy cortos.
- Sesgos: no hay información sobre sesgos del modelo original ni sobre la composición de su dataset de entrenamiento.
- La integración en Swift está validada sobre 48 muestras; no hay evidencia publicada de cobertura exhaustiva en todos los idiomas declarados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el pipeline no está declarado: es una exportación reciente y sin adopción verificada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arlenecc/blink-multilingual-64M-onnx-int8
- Modelo original: https://huggingface.co/minishlab/blink-multilingual-64M
- Paquete model2vec: https://pypi.org/project/model2vec/ (referenciado en la model card como `model2vec>=0.10`)
- onnxruntime-swift-package-manager: dependencia citada en la model card para la integración Swift (sin URL explícita en la información disponible)
