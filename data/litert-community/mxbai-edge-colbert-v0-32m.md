# litert-community/mxbai-edge-colbert-v0-32m

## Resumen

mxbai-edge-colbert-v0-32m es un recuperador de información basado en interacción tardía (ColBERT) desarrollado originalmente por Mixedbread AI y convertido a formato LiteRT (`.tflite`) por la comunidad litert-community para su ejecución en dispositivos. El modelo parte de un backbone ModernBERT de 32 millones de parámetros y produce un vector unitario de 64 dimensiones por cada token, puntuado mediante MaxSim. Su propósito es habilitar búsqueda semántica y RAG completamente offline en CPU, sin GPU ni servicios en la nube.

La relevancia de esta conversión radica en que el artefacto int8 ocupa solo 39 MB y alcanza un pico de memoria residente de 144 MiB al invocar las cuatro firmas, lo que lo hace viable en móviles, portátiles modestos y dispositivos embebidos. La cabeza de proyección (384→768→768→64, plegada en una sola matriz) y la normalización L2 por token están dentro del grafo, de modo que el host solo necesita implementar el cálculo de MaxSim.

El modelo conserva la calidad del original en las comprobaciones publicadas: reproduce las puntuaciones MaxSim del ejemplo de la model card base hasta el cuarto decimal y mantiene el orden de ranking en un corpus de 600 documentos, con una pérdida de solo 0,008 en nDCG@10 al pasar de PyTorch a int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con cabeza de proyección ColBERT y normalización L2 por token |
| Parametros totales | 32 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens por firma (48, 128, 256, 512); consultas truncadas a 47 tokens y documentos a 511 |
| Tipos de cuantizacion | int8 dynamic-range (`_wi8fc.tflite`, 39 MB) y fp16 con cómputo en float (`_fp16.tflite`, 67 MB) |
| Idiomas soportados | no disponible (evaluado en inglés en NanoSciFact) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT `.tflite` (modelo base en safetensors vía `mixedbread-ai/mxbai-edge-colbert-v0-32m`) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32M parámetros que genera embeddings contextualizados de 384 dimensiones, proyectados a 64 dimensiones por token mediante una cabeza lineal (384→768→768→64) plegada en una única matriz dentro del grafo LiteRT. Cada vector se normaliza a norma L2 unitaria, de forma que el producto escalar equivale al coseno. La puntuación se realiza con MaxSim: para cada vector de consulta se toma el máximo producto escalar sobre los vectores del documento conservados y se suman los resultados.

La conversión replica el stack de referencia PyLate. Los detalles del contrato de host son críticos: el texto debe pasarse a minúsculas (`do_lower_case` activo), el padding usa el id 50284 (`[MASK]`) y no el 50283 de `config.json`, la consulta inserta `[Q]` (id 50368) en la posición 1 tras `[CLS]` y el documento inserta `[D]` (id 50369). En documentos se aplica la skiplist de ColBERT: se descartan los vectores cuyos tokens sean uno de los 32 caracteres de puntuación ASCII, conservando `[CLS]`, `[D]` y `[SEP]`. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de embeddings de recuperación por token (64 dimensiones, normalizados L2) para búsqueda semántica densa con interacción tardía.
- Puntuación MaxSim para ranking fino entre consulta y documento, con mayor precisión que un único vector por documento.
- Ejecución completamente offline en CPU mediante LiteRT y XNNPACK, sin dependencia de red.
- Cuatro firmas estáticas de longitud (48, 128, 256, 512) con salida bit a bit idéntica entre firmas para el mismo texto.
- Soporte de indexación en servidor con el modelo PyTorch y consulta en dispositivo con el artefacto int8 (escenario de despliegue validado).
- Capacidad multilingüe: no disponible en la información proporcionada; las evaluaciones publicadas son en inglés.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un modelo de extracción de características.

## Casos de uso

- Búsqueda semántica en aplicaciones móviles: indexar un corpus local de documentos con el modelo PyTorch en servidor y consultar en el dispositivo con el artefacto int8 de 39 MB, sin conexión y con 144 MiB de pico de memoria.
- RAG en el edge para asistentes offline: recuperar pasajes relevantes de una base de conocimiento local antes de pasarlos a un LLM pequeño, manteniendo toda la pipeline en el dispositivo.
- Búsqueda en documentación técnica embebida: desplegar el modelo en un portátil o dispositivo con CPU y 8 hilos para consultas sobre manuales de hasta 512 tokens por fragmento.
- Filtrado y deduplicación de corpus: usar los embeddings por token y MaxSim para detectar pasajes casi duplicados en pipelines de limpieza de datos, aprovechando la skiplist de puntuación para reducir ruido.
- Recuperación en aplicaciones de privacidad estricta: procesar consultas y documentos sensibles sin enviar datos a servicios externos, dado que el modelo corre íntegramente en CPU local.
- Motor de búsqueda en asistentes de escritorio o herramientas CLI: integrar el intérprete LiteRT en una aplicación de escritorio para búsqueda sobre notas, correos o ficheros locales con latencia de milisegundos y sin GPU.
- Evaluación de recuperación en entornos con recursos limitados: usar el artefacto fp16 (67 MB) como referencia bit-exacta frente a PyTorch para validar implementaciones propias del contrato de host.

## Benchmarks y rendimiento

| Prueba | Metrica | PyTorch fp32 | fp16 | int8 |
|---|---|---|---|---|
| Ejemplo de la model card base (Red Planet) | Puntuaciones MaxSim | reproduce [11.2081, 11.5308, 11.4104, 11.4756] al cuarto decimal | idéntico a PyTorch | Mars en primera posición |
| NanoSciFact (600 docs, 50 claims, inglés) | nDCG@10 | 0,8644 | idéntico a PyTorch | 0,8564 |
| NanoSciFact | recall@5 | 0,920 | idéntico a PyTorch | 0,920 |
| NanoSciFact | hit@1 | 0,780 | idéntico a PyTorch | 0,780 |
| Recuperación cruzada (docs en PyTorch, consultas en int8) | nDCG@10 | no disponible (dato truncado en la información) | no disponible | no disponible |

El pico de RSS medido es de 144 MiB para int8 y 676 MiB para fp16 (carga e invocación de las cuatro firmas, XNNPACK, 8 hilos, M4 Max). El fp16 es bit-exacto frente a PyTorch pero XNNPACK expande los pesos fp16 a fp32 por subgrafo, de ahí su pico aproximadamente 10 veces el tamaño de fichero.

## Requisitos de hardware

- VRAM: no aplica; el modelo corre en CPU. Memoria RAM estimada: 144 MiB de pico para int8 y 676 MiB para fp16 con las cuatro firmas cargadas.
- GPU recomendadas: ninguna necesaria; el artefacto está optimizado para CPU con XNNPACK. Para indexación masiva en servidor puede usarse el modelo PyTorch original en GPU.
- Cabe en cualquier GPU de consumo, pero no está pensado para ella; también cabe en dispositivos móviles y embebidos.
- Opciones de despliegue: intérprete LiteRT (`ai_edge_litert.interpreter.Interpreter`) con `num_threads=8`; tokenizador vía `transformers.AutoTokenizer` del modelo base. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no se publican cifras concretas de latencia o tokens por segundo en la información disponible; solo el pico de RSS en M4 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| mxbai-edge-colbert-v0-32m (LiteRT) | 32M | 512 tokens | tflite (int8/fp16) | Apache 2.0 | Recuperación ColBERT en dispositivo, 39 MB int8 |
| mixedbread-ai/mxbai-edge-colbert-v0-32m (base) | 32M | 512 tokens | safetensors | Apache 2.0 | Referencia PyTorch, requiere framework completo |
| Otros recuperadores ColBERT de mayor tamano | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se han publicado en la información disponible comparaciones directas con alternativas de la misma categoría más allá del modelo base del que deriva.

## Limitaciones y advertencias

- El contrato de host es estricto: omitir el paso a minúsculas, usar el pad id 50283 en lugar de 50284 o no insertar `[Q]`/`[D]` en la posición correcta altera los resultados.
- Los documentos de más de 512 tokens deben trocearse; no hay soporte de contexto largo.
- La skiplist de puntuación es obligatoria en documentos; no aplicarla degrada la calidad de recuperación.
- El modelo está evaluado en inglés (NanoSciFact); el rendimiento en otros idiomas no está documentado.
- Con 32M parámetros, los márgenes de ranking son estrechos (aproximadamente 0,1 en el ejemplo Red Planet), por lo que pequeños errores de implementación pueden alterar el orden.
- El artefacto fp16 consume unas 10 veces su tamaño en memoria por la expansión interna de XNNPACK; se recomienda int8 para despliegue en dispositivo.
- Riesgo de alucinación: no aplica directamente al ser un modelo de recuperación, pero los pasajes recuperados pueden ser irrelevantes si el corpus no cubre la consulta.
- Sesgos: no se documentan sesgos específicos en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar los términos del modelo base de Mixedbread AI.

## Enlaces

- Hugging Face (conversión LiteRT): https://huggingface.co/litert-community/mxbai-edge-colbert-v0-32m
- Modelo base: https://huggingface.co/mixedbread-ai/mxbai-edge-colbert-v0-32m
