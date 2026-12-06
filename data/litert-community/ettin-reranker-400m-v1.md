# litert-community/ettin-reranker-400m-v1

## Resumen

Ettin-reranker-400m-v1 en formato LiteRT es la conversión a TensorFlow Lite (`.tflite`) del cross-encoder `cross-encoder/ettin-reranker-400m-v1`, publicada por la comunidad `litert-community`. Se trata de un reranker de recuperación de información que evalúa pares (consulta, pasaje) de forma conjunta y devuelve un logit de relevancia, la arquitectura de mayor precisión para reranking frente a los bi-encoders. El modelo está pensado para inferencia totalmente offline en CPU, sin GPU ni servicios externos.

La relevancia actual del artefacto es su orientación a despliegue en el borde: incluye la cabeza de scoring completa (CLS pooling, Dense+GELU, LayerNorm, Dense) dentro del grafo, expone tres firmas estáticas (128, 256 y 512 tokens) y ofrece una variante int8 de 413 MB con un pico de RSS de 1469 MiB, viable en hardware de consumo. El modelo base se apoya en el backbone ModernBERT de ettin-400m, con atención completa y ventana deslizante de ±64.

El repositorio pesa 1,2 GB, acumula 75 descargas y 0 likes en el momento de la consulta, y se distribuye bajo licencia Apache 2.0. No se declaran idiomas soportados en los metadatos, aunque el backbone ettin está orientado a inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder sobre backbone ModernBERT (ettin-400m) con cabeza de clasificación CLS pooling → Dense+GELU → LayerNorm → Dense |
| Parametros totales | 400M (según nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (firmas estáticas de 128, 256 y 512) |
| Tipos de cuantizacion | int8 dynamic-range (`wi8fc`, 413 MB) y fp16 con cómputo en float (797 MB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tflite` (LiteRT); el modelo base en safetensors/PyTorch |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: consulta y pasaje se tokenizan conjuntamente con la plantilla `[CLS] query [SEP] passage [SEP]` y atraviesan el transformer en una sola pasada, produciendo un único logit de relevancia. El backbone es ModernBERT de 400M parámetros (ettin-400m), que combina atención global con atención de ventana deslizante de ±64 tokens; la conversión construye ambas máscaras manualmente dentro del wrapper trazado con `litert_torch`. La cabeza de Sentence Transformers v5 (CLS pooling, Dense 1024→1024 con GELU, LayerNorm y Dense final) está incluida en el grafo, de modo que la salida es directamente el score.

La conversión no es un export de LLM sino un trazado multi-firma directo del backbone Hugging Face. El modelo devuelve logits crudos: la configuración de referencia fija `activation_fn` a Identity, por lo que no debe aplicarse sigmoid si se quiere mantener la escala del modelo base (aplicarla no altera el orden, solo la escala). No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Reranking de recuperación: puntúa pares (consulta, pasaje) y devuelve un logit de relevancia; mayor valor implica mayor relevancia.
- Integración en pipelines RAG: reordena los candidatos devueltos por un retriever bi-encoder antes de pasarlos al generador.
- Inferencia totalmente offline en CPU, sin dependencia de GPU ni de red.
- Tres firmas estáticas (128, 256, 512) con enrutamiento al menor tamaño que quepa, y truncado `longest_first` para pares de más de 512 tokens.
- Invariancia de padding verificada dentro del grafo: el mismo par produce el mismo score en las tres firmas (spread 0,0).
- No soporta tool calling, function calling, agentes ni generación de texto: es exclusivamente un modelo de ranking.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Reranking en pipelines RAG: tras recuperar 20-50 candidatos con un bi-encoder, invocar el modelo una vez por candidato y ordenar por score; el coste medido es de 20 invocaciones a `score_256` por consulta.
- Búsqueda semántica en dispositivos sin GPU: la variante int8 (413 MB, 1469 MiB de pico) permite ejecutar el reranker en portátiles y equipos de escritorio de consumo.
- Asistentes de documentación offline: aplicaciones de escritorio o herramientas internas que necesitan responder sobre corpus locales sin enviar datos a la nube.
- Filtrado de resultados en motores de búsqueda corporativos: reordenar los top-k de un índice léxico o vectorial para mejorar el hit@1 antes de mostrar resultados.
- Sistemas de preguntas y respuestas sobre bases documentales: seleccionar el pasaje más relevante entre abstracts o fragmentos recuperados, con nDCG@10 medido de 0,9563 en int8 sobre NanoSciFact.
- Evaluación y anotación de datasets de recuperación: puntuar pares de forma masiva y offline para generar juicios de relevancia preliminares.
- Aplicaciones de escritorio con requisitos de privacidad: al ejecutarse íntegramente en local, el contenido de las consultas y los documentos no sale del dispositivo.

## Benchmarks y rendimiento

Evaluación sobre NanoSciFact (50 claims × 20 candidatos, abstracts gold más negativos aleatorios; nDCG@10, MRR@10, hit@1):

| Variante | nDCG@10 | MRR@10 | hit@1 | Inversiones de ranking |
|---|---|---|---|---|
| PyTorch fp32 (referencia) | 0,9637 | 0,950 | 0,920 | — |
| LiteRT fp32 | 0,9637 | 0,950 | 0,920 | 0 |
| LiteRT fp16 | 0,9637 | 0,950 | 0,920 | 0 |
| LiteRT int8 (`wi8fc`) | 0,9563 | 0,940 | 0,900 | 2,8 % de pares dentro de lista |

Verificación con el ejemplo de la model card base: la referencia fp32 convertida puntúa los cuatro pasajes `[3,6339, 11,7127, 4,7563, 9,3698]` frente a los `[3,6875, 11,6875, 4,75, 9,375]` publicados en bf16, con diferencia máxima de 0,054 y ranking idéntico.

Latencia en CPU/XNNPACK, mediana de 10 ejecuciones, firmas al 75 % de ocupación, M4 Max Mac con 16 hilos:

| Variante | `score_256` | `score_512` |
|---|---|---|
| int8 (`wi8fc`) | 89,5 ms | 144,1 ms |
| fp16 | 110,7 ms | 188,7 ms |

Los corpus están submuestreados, por lo que los valores absolutos no son comparables con benchmarks publicados.

## Requisitos de hardware

- VRAM: no aplica, la inferencia es en CPU; el consumo se mide como RSS en memoria principal.
- Variante int8: 413 MB de fichero y 1469 MiB de pico de RSS (carga más invocación de las tres firmas, XNNPACK, 8 hilos).
- Variante fp16: 797 MB de fichero y 6379 MiB de pico de RSS; XNNPACK expande los pesos fp16 a fp32 por subgrafo, por lo que se recomienda solo en escritorio.
- Cabe en CPU de consumo sin GPU dedicada; no se requieren A100, H100 ni RTX 4090.
- Despliegue mediante el intérprete `ai_edge_litert` (API `Interpreter` y `get_signature_runner`) con XNNPACK.
- Throughput estimado: con int8 a `score_256`, unos 11 invokes por segundo en M4 Max con 16 hilos; el coste escala linealmente con el número de candidatos (20 candidatos ≈ 20 invokes).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Orientación |
|---|---|---|---|---|---|
| litert-community/ettin-reranker-400m-v1 | 400M | 512 | `.tflite` (int8, fp16) | Apache 2.0 | Reranking on-device en CPU |
| cross-encoder/ettin-reranker-400m-v1 | 400M | 512 | PyTorch/safetensors | Apache 2.0 | Reranking en servidor con GPU |
| Cross-encoders BERT-base (p. ej. ms-marco-MiniLM) | ~110M | 512 | PyTorch, ONNX | Apache 2.0 o MIT | Reranking ligero en servidor |

No se dispone de datos de benchmarks comparativos frente a estos modelos en la información proporcionada; la comparación se limita a parámetros, contexto, formato y licencia.

## Limitaciones y advertencias

- El score es un logit crudo: no aplicar sigmoid si se necesita la misma escala que la model card base; la ordenación no cambia, pero sí la magnitud.
- La variante int8 invierte el 2,8 % de los pares dentro de lista en NanoSciFact y baja hit@1 de 0,920 a 0,900; si la precisión del último punto de ranking es crítica y hay RAM suficiente, usar fp16.
- El coste es lineal con el número de candidatos: un cross-encoder requiere una invocación por par, lo que limita su uso con listas muy largas.
- Pares de más de 512 tokens se truncan con `longest_first`, recortando primero la parte más larga entre consulta y pasaje; puede perder información relevante.
- Idiomas soportados no declarados; el backbone ettin está orientado a inglés, por lo que el rendimiento en castellano no está verificado.
- Riesgo de alucinación no aplica directamente (no genera texto), pero el modelo puede asignar scores altos a pasajes léxicamente similares pero factualmente irrelevantes.
- No se han publicado análisis de sesgos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales, no detallados aquí.
- Modelo con muy baja adopción (75 descargas, 0 likes) y sin resultados de benchmarks publicados fuera de los tests internos del conversor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/ettin-reranker-400m-v1
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-400m-v1
- LiteRT (documentación): no disponible en la información proporcionada
- Paper o blog de conversión: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
