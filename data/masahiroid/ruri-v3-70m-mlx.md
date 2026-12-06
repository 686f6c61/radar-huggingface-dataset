# masahiroid/ruri-v3-70m-mlx

## Resumen

ruri-v3-70m-mlx es una conversión al formato MLX del checkpoint de embeddings cl-nagoya/ruri-v3-70m, un modelo de recuperación semántica y embeddings para japonés. Lo publica masahiroid como conversión de formato, sin nuevo fine-tuning ni reemplazo del checkpoint original: el modelo base lo desarrolla cl-nagoya (Nagoya University). La relevancia es práctica: permite ejecutar un encoder de embeddings japonés de 70 millones de parámetros de forma nativa en Apple Silicon mediante MLX, sin depender de PyTorch en tiempo de inferencia.

La arquitectura subyacente es ModernBERT, un transformer encoder con atención de contexto largo. La conversión mantiene el pooling mean-aware de máscara y la normalización L2 del original, y conserva los prefijos de recuperación `検索クエリ: ` (consulta) y `検索文書: ` (documento). El export usa formas fijas y batch size 1, con truncado y padding a 128 tokens, por lo que no expone el contexto largo que sí soporta el checkpoint fuente.

Se trata de una conversión de baseline en F32, no de una cuantización de 4 bits, con validación numérica frente al checkpoint original: diferencia absoluta máxima de 5,66e-07 y similitud coseno mínima de 0,999999999996. El repo ocupa 0,3 GB y declara licencia Apache-2.0 para los pesos y MIT para el código de runtime y conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parametros totales | 70M (según el nombre del modelo base; no se detalla en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens en el export (formas fijas); el checkpoint fuente soporta contextos más largos, longitud exacta no disponible |
| Tipos de cuantizacion | F32 (baseline); no se ofrece 4-bit ni otras cuantizaciones en este repo |
| Idiomas soportados | Japonés (validado con prefijos y texto japonés); pruebas también en inglés y entrada vacía |
| Licencia | Apache-2.0 (pesos); MIT (runtime y conversor) |
| Formato de pesos | MLX (graph_mlx.py, ejecutor de grafo de formas fijas); no es un checkpoint de mlx-lm ni mlx-embeddings |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 70 millones de parámetros orientado a embeddings de recuperación en japonés. La conversión no reentrena ni ajusta: parte del checkpoint cl-nagoya/ruri-v3-70m en la revisión `07a8b0aba47d29d2ca21f89b915c1efe2c23d1cc` y traslada los pesos a MLX. La model card no detalla el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO; esa información corresponde al modelo base y no se incluye aquí.

La innovación de esta publicación es el runtime: un ejecutor de grafo de formas fijas implementado íntegramente en MLX (`graph_mlx.py`), sin delegar operaciones a PyTorch. El pipeline incluye tokenización, pooling mean-aware de máscara y normalización L2. Todos los componentes exportados usan batch size 1 y forma `input_ids` `[1, 128]` y `attention_mask` `[1, 128]`, con padding o truncado a 128 tokens. La validación numérica frente al checkpoint PyTorch original da una diferencia absoluta máxima de 5,6624413e-07 y una similitud coseno mínima de 0,999999999996, con casos de prueba que cubren prefijos de recuperación japoneses, texto japonés, inglés y entrada vacía.

## Capacidades

- Generación de embeddings de texto para recuperación y búsqueda semántica en japonés (salida de 384 dimensiones).
- Codificación de consultas y documentos con los prefijos originales `検索クエリ: ` y `検索文書: `.
- Pooling mean-aware de máscara y normalización L2 integrados en el pipeline de inferencia.
- Inferencia nativa en MLX sobre Apple Silicon, sin PyTorch en tiempo de ejecución.
- Procesamiento de entradas en japonés e inglés, además de entrada vacía (validadas en los tests).
- No es un modelo generativo: no soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Sin capacidades multilingües más allá del japonés y el inglés validados.

## Casos de uso

- Búsqueda semántica en documentación japonesa: indexar pasajes con el prefijo `検索文書: ` y consultar con `検索クエリ: ` para obtener vectores normalizados de 384 dimensiones listos para similitud coseno en un índice vectorial.
- Búsqueda en aplicaciones macOS o iOS con Apple Silicon: al ejecutarse en MLX, el encoder puede integrarse en apps nativas del ecosistema Apple para búsqueda local sin servicio externo.
- Deduplicación y agrupación de textos japoneses: calcular embeddings de registros y agrupar por similitud para detectar duplicados en catálogos o bases de datos.
- Clasificación de textos por similitud: usar los embeddings como features de entrada para clasificadores ligeros en pipelines de moderación o etiquetado de contenido japonés.
- Recuperación aumentada (RAG) en local: servir como retriever de un pipeline RAG sobre corpus japoneses en un portátil con chip Apple, con latencia baja al ser un modelo de 70M en F32.
- Prototipado y evaluación de sistemas de recuperación: al ser una conversión validada numéricamente contra el original, sirve para reproducir resultados de evaluación sin montar el stack PyTorch.
- Filtrado previo en pipelines de búsqueda híbrida: combinar los embeddings densos con BM25 u otros recuperadores léxicos para el primer estadio de ranking en japonés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas de equivalencia numérica con el checkpoint original: diferencia absoluta máxima de 5,6624413e-07 y similitud coseno mínima de 0,999999999996. No se declara mejora de calidad, robustez ni velocidad de dispositivo.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repo pesa 0,3 GB en F32; la inferencia requiere un margen adicional para activaciones, por lo que cabe holgadamente en cualquier Mac con Apple Silicon.
- Hardware objetivo: Apple Silicon (MLX). No está pensado para GPU NVIDIA ni para CPU x86 sin adaptación.
- Cabe en GPU de consumo del ecosistema Apple (M1 en adelante); no aplica a RTX 4090, A100 o H100 en su formato actual.
- Despliegue: runtime propio incluido (`graph_mlx.py` e `inference.py`); no es compatible como checkpoint de mlx-lm ni mlx-embeddings, y no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Dependencias probadas: MLX 0.32.4, NumPy 1.26.4, Transformers 4.57.3, PyTorch 2.14.1 y coremltools 9.0 en el entorno de conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| masahiroid/ruri-v3-70m-mlx | 70M | 128 tokens en el export | Japonés, inglés | Apache-2.0 (pesos), MIT (código) | MLX |
| cl-nagoya/ruri-v3-70m | 70M | Contexto largo (longitud exacta no disponible) | Japonés | Apache-2.0 | PyTorch (safetensors, presumiblemente) |
| masahiroid/ruri-v3-70m-coreml | 70M | 128 tokens en el export | Japonés, inglés | Apache-2.0 (pesos), MIT (código) | Core ML |
| masahiroid/ruri-v3-70m-coreai | 70M | 128 tokens en el export | Japonés, inglés | Apache-2.0 (pesos), MIT (código) | Core AI |

La comparación con otros encoders de embeddings japoneses de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El export trunca o rellena a 128 tokens: textos más largos pierden información, aunque el checkpoint fuente soporte contextos mayores.
- Batch size fijo de 1 y formas fijas: no apto para indexación masiva de alto throughput sin adaptar el runtime.
- Solo valida japonés e inglés; el rendimiento en otros idiomas no está documentado.
- Es un modelo de embeddings, no generativo: no sirve para chat, razonamiento ni generación de código.
- Riesgo de alucinación no aplica directamente al ser un encoder, pero los embeddings pueden producir recuperaciones irrelevantes en dominios muy alejados del entrenamiento original.
- Sesgos conocidos: no documentados en la model card; los sesgos del checkpoint original se heredan sin cambios.
- Licencia Apache-2.0 para los pesos y MIT para el código, ambas permisivas para uso comercial; conviene revisar los ficheros `LICENSE` y `CODE_LICENSE` incluidos.
- El runtime es código Python incluido en el repo: la model card recomienda revisarlo antes de ejecutarlo.
- No es un checkpoint estándar de mlx-lm ni mlx-embeddings; la integración requiere usar el ejecutor incluido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/ruri-v3-70m-mlx
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-70m
- Revisión del checkpoint fuente: https://huggingface.co/cl-nagoya/ruri-v3-70m/tree/07a8b0aba47d29d2ca21f89b915c1efe2c23d1cc
- Conversión Core ML: https://huggingface.co/masahiroid/ruri-v3-70m-coreml
- Conversión Core AI: https://huggingface.co/masahiroid/ruri-v3-70m-coreai
