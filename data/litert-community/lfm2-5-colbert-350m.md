# litert-community/LFM2.5-ColBERT-350M

## Resumen
LFM2.5-ColBERT-350M (LiteRT) es una exportación a formato `.tflite` del modelo LiquidAI/LFM2.5-ColBERT-350M, un retriever multilingüe de arquitectura de interacción tardía (late interaction) con 350 millones de parámetros y cola densa de 128 dimensiones por token. Lo publica la comunidad litert-community con el objetivo de ejecutar recuperación de información directamente en dispositivos (móvil, escritorio) sin depender de un servidor.

A diferencia de un bi-encoder denso clásico, el modelo emite un vector de 128 dimensiones por cada posición del token y puntúa documentos con MaxSim (máximo producto escalar por vector de consulta, sumado), una estrategia ColBERT. Esta ficha describe la versión LiteRT, que ofrece dos recetas: int8 de rango dinámico (370 MB) y fp16 (710 MB), ambas con grafos estáticos de batch 1 y firmas `encode_32`, `encode_128`, `encode_256` y `encode_512`.

Su relevancia reside en que permite construir índices multilingües en el propio dispositivo con una pérdida de calidad prácticamente nula respecto al modelo PyTorch original y una huella de memoria de 1,2 GiB en el caso int8, verificado en iPhone 17 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ColBERT (interacción tardía, multi-vector) basado en el backbone Liquid/LFM2.5; exportado a LiteRT con convoluciones cortas (kernel 3) |
| Parametros totales | 350M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada; firmas estáticas hasta 512 posiciones (consultas 32, documentos hasta 512) |
| Tipos de cuantizacion | int8 de rango dinámico (`wi8fc`: linears + embedding en int8, convs en float) y fp16 (pesos fp16, cómputo float) |
| Idiomas soportados | en, es, de, fr, it, pt, ar, sv, no, ja, ko (11 idiomas) |
| Licencia | lfm1.0 (ver LICENSE en el repositorio del modelo base) |
| Formato de pesos | `.tflite` (LiteRT); el modelo base upstream LiquidAI/LFM2.5-ColBERT-350M está en formato original de PyTorch/Transformers |

Tamaños y diseños de firma:

| Fichero | Receta | Tamaño | Destino |
|---|---|---|---|
| `LFM2.5-ColBERT-350M_wi8fc.tflite` | int8 de rango dinámico | 370 MB | móvil y escritorio |
| `LFM2.5-ColBERT-350M_fp16.tflite` | fp16 | 710 MB | escritorio (5,8 GiB pico en iPhone 17 Pro) |

## Arquitectura y entrenamiento
El modelo es un retriever ColBERT de interacción tardía construido sobre el backbone LFM2.5 de 350M. Su salida es un tensor float32 de forma `[1, S, 128]` donde cada posición contiene un vector L2-normalizado. La puntuación de recuperación se realiza en host mediante MaxSim: para cada vector de consulta mantenido se toma el producto escalar máximo sobre los vectores documentales mantenidos y se suman. El grafo es idéntico para consultas y documentos; la diferencia se aplica en el host.

El contrato de host (procedente de `pylate` 1.6.0 y de `config_sentence_transformers.json`) requiere tokenización especial: las consultas se tokenizan a 31 con `padding="max_length"` y se rellena con EOS (id 7), se inserta `[Q] ` (id 64400) en la posición 1 tras BOS, se mantienen los 32 vectores para puntuar (incluidas las posiciones de expansión, que transportan señal aunque nada atienda a ellas), y el documento se tokeniza a 511 insertando `[D] ` (id 64401) en la posición 1. Los documentos conservan las posiciones con `attention_mask == 1` y token id fuera de la skiplist de 32 signos de puntuación del repositorio. El token de pad debe ser 7, no 0: el modelo no anula sus estados de padding deliberadamente (rellenar con 0 altera la salida con 0,34 de diferencia absoluta máxima).

No se ofrecen en la información proporcionada detalles del preentrenamiento, datos de entrenamiento, número de tokens ni si hubo fases de RLHF/DPO en el modelo base. La model card solo documenta que la exportación LiteRT es sin pérdida respecto a PyTorch y que el int8 no introduce degradación medible.

## Capacidades
- Generación de embeddings multilingües de tipo multi-vector (128 dimensiones por token) para recuperación de información.
- Ranking de documentos mediante puntuación MaxSim (interacción tardía), más preciso y con mejor generalización que un bi-encoder denso a coste de mayor tamaño de índice.
- Firmas estáticas `encode_32` (consultas), `encode_128`, `encode_256` y `encode_512` (documentos); el resultado es bit a bit idéntico entre firmas para las posiciones conservadas.
- Ejecución on-device en iPhone (int8 verificado bit-exacto) y en escritorio (macOS con XNNPACK).
- Soporte de 11 idiomas: inglés, español, alemán, francés, italiano, portugués, árabe, sueco, noruego, japonés y coreano.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-step. Su tarea es extracción de características (`feature-extraction`) para retrieval.

## Casos de uso
- Búsqueda semántica en el dispositivo: para una aplicación móvil de notas o correo, el modelo indexa documentos localmente con `encode_512` y consultas con `encode_32` sin enviar datos a la nube, gracias a su pico de 1,2 GiB en int8 y su multilingüismo.
- Recuperación sobre documentos internos en escritorio: pipelines con XNNPACK en macOS/Linux que generan índices ColBERT (276 vectores por documento documentados en la evaluación) y puntúan con MaxSim.
- Emparejamiento pregunta-respuesta sobre base de conocimiento (RAG ligero): en una app móvil sin red, se lanzan consultas de 32 tokens contra un índice local de fichas y se rankean por MaxSim.
- Asistente de búsqueda multilingüe con cruces de idioma: una misma consulta en español puede recuperar documentos en francés, inglés o árabe por la cobertura de 11 idiomas del backbone.
- Indexación de boletines o avisos legales en dispositivos de campo: el formato `.tflite` con firmas fijas se integra bien en aplicaciones LiteRT/Android/iOS con memoria acotada (370 MB de pesos).
- Filtrado y ranking de resultados de un motor BM25: se combina la recuperación léxica existente con la puntuación MaxSim del modelo para reordenar los documentos candidatos on-device.
- Recuperación sobre corpus científicos de baja densidad (caso NanoSciFact): el modelo ha sido evaluado en ese dominio con nDCG@10 de 0,8626 en int8, lo cual respalda su uso en literatura técnica.

## Benchmarks y rendimiento

Calidad frente a la referencia PyTorch a la misma forma con padding (NanoSciFact, 600 documentos, 50 consultas, 165 778 vectores documentales, 276 vectores por documento):

| Variante | Coseno por token vs PyTorch | nDCG@10 | recall@5 | hit@1 |
|---|---|---|---|---|
| PyTorch fp32 (referencia con padding) | — | 0.8625 | 0.900 | 0.760 |
| fp16 | 1.000000 | 0.8625 | 0.900 | 0.760 |
| int8 (wi8fc) | 0.9986 | 0.8626 | 0.920 | 0.760 |

Velocidad en Mac Apple Silicon, XNNPACK, 16 hilos, 20 iteraciones tras warmup:

| Variante | encode_32 | encode_128 | encode_256 | encode_512 |
|---|---|---|---|---|
| int8 (wi8fc) | 24.8 ms | 44.1 ms | 68.0 ms | 118.8 ms |
| fp16 | 30.2 ms | 66.3 ms | 101.9 ms | 181.2 ms |
| fp32 | 24.5 ms | 53.1 ms | 88.9 ms | 178.2 ms |

Velocidad en iPhone 17 Pro, XNNPACK, 6 hilos:

| Variante | carga+delegate | pico de memoria | encode_32 | encode_128 | encode_512 | vs Mac |
|---|---|---|---|---|---|---|
| int8 (wi8fc) | 0.77 s | 1254 MiB | 30 ms | 40–64 ms | 180 ms | coseno 1.000000, diff máxima 0.0 |
| fp16 | 1.42 s | 5786 MiB | 136 ms | 87–248 ms | 447 ms | coseno 1.000000, diff máxima 3e-07 |

## Requisitos de hardware
- VRAM/memoria estimada: int8 requiere un pico de 1,2 GiB (1254 MiB medido en iPhone 17 Pro); fp16 requiere 5,8 GiB (5786 MiB) en el mismo dispositivo.
- GPU recomendadas: no se documentan GPU dedicadas concretas; la model card se centra en CPU con XNNPACK (escritorio y móvil). Hay una sección "GPU (re-export 2026-08-13)" pero su contenido está truncado en la información disponible.
- ¿Cabe en GPU de consumo? No hay datos sobre GPU de consumo en la información proporcionada; en móvil de gama alta (iPhone 17 Pro) sí cabe con la variante int8.
- Opciones de despliegue: LiteRT (`.tflite`) con XNNPACK; el modelo base LiquidAI/LFM2.5-ColBERT-350M puede servirse con `pylate` 1.6.0 y frameworks compatibles con sentence-transformers/PyTorch.
- Latencia y throughput: en Mac (16 hilos) la variante int8 tarda 24,8 ms para consultas de 32 tokens y 118,8 ms para documentos de 512 tokens; en iPhone 17 Pro (6 hilos) son 30 ms y 180 ms respectivamente. No se especifica throughput en documentos por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / firmas | Tipo de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-ColBERT-350M (este, LiteRT) | 350M | firmas estáticas hasta 512 | Multi-vector (128d/token, MaxSim) | lfm1.0 | Hugging Face, litert-community |
| LFM2.5-Embedding-350M (LiteRT) | 350M | no disponible | Vector único por texto (bi-encoder denso) | lfm1.0 | Hugging Face, litert-community |
| LiquidAI/LFM2.5-ColBERT-350M (base) | 350M | sin empaquetado `.tflite` (PyTorch) | Multi-vector (128d/token, MaxSim) | lfm1.0 | Hugging Face, LiquidAI |

Comparativa cualitativa: LFM2.5-ColBERT-350M ofrece mayor precisión y generalización que el modelo de embedding denso equivalente, a cambio de un índice mucho mayor (un vector por token). El modelo base PyTorch y esta exportación LiteRT comparten pesos; la versión LiteRT añade formatos `.tflite` y contratos de host para ejecución en dispositivo.

## Limitaciones y advertencias
- El modelo no funciona sin respetar el contrato de host: inserción de `[Q] ` y `[D] ` en la posición 1, padding con token 7 (EOS) y no con 0, skiplist de puntuación para documentos y retención de las posiciones de expansión en consultas. Ignorar esto degrada la salida (medido 0,34 de diferencia absoluta máxima al rellenar con 0).
- Las formas de firma son estáticas y con padding, mientras que `pylate` codifica documentos sin padding. La diferencia de vectores es coseno 0,9957 por token y la puntuación pasa de 0,8777 (sin padding) a 0,8625 (con padding) en el conjunto de 50 consultas; esa brecha está dentro de un error estándar, por lo que no se puede concluir si afecta de forma real a la calidad de recuperación.
- Comparar un índice on-device con uno construido en servidor con `pylate` puede producir diferencias de vectores por el padding, aunque la firma entre sí sea bit a bit consistente.
- La variante fp16 no es adecuada para móvil en la práctica: 5,8 GiB de pico de memoria y además es más lenta que fp32 en CPU porque XNNPACK desempaqueta pesos fp16 a fp32 en tiempo de ejecución.
- Al ser multi-vector, el tamaño del índice crece linealmente con la longitud de los documentos (276 vectores por documento documentados en la evaluación); planificar el almacenamiento en consecuencia.
- No es un modelo generativo: no debe usarse para redacción, respuesta directa ni tareas de razonamiento o tool calling.
- Licencia `lfm1.0` ("other"): existen restricciones específicas del modelo base; revisar el fichero LICENSE del repositorio antes de un uso comercial.
- No se detallan sesgos conocidos ni datos de entrenamiento en la información disponible; la cobertura lingüística se limita a 11 idiomas.

## Enlaces
- Hugging Face (esta versión LiteRT): https://huggingface.co/litert-community/LFM2.5-ColBERT-350M
- Modelo base LiquidAI/LFM2.5-ColBERT-350M: https://huggingface.co/LiquidAI/LFM2.5-ColBERT-350M
- Versión densa LFM2.5-Embedding-350M (LiteRT): https://huggingface.co/litert-community/LFM2.5-Embedding-350M
- Repositorio `pylate` (referencia del contrato de host): no se proporciona URL directa; se menciona `pylate` 1.6.0 en la model card.
