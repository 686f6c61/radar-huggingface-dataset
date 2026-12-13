# adityabhushannagar/Dhir-2B-think-LiteRT

## Resumen

Dhir-2B-think-LiteRT es una conversión al formato LiteRT (TFLite) del modelo zenteiq-ai/Dhir-2B-think, un transformer denso de aproximadamente 2.000 millones de parámetros. La conversión la publica el usuario adityabhushannagar y su propósito es empaquetar el modelo en un formato optimizado para inferencia en dispositivos, de modo que pueda ejecutarse fuera de stacks de GPU tradicionales. El repositorio contiene únicamente pesos cuantizados en tres variantes (int8, int4 y mixta int4/int8), sin publicar benchmarks de calidad.

El modelo base emplea una arquitectura densa con atención de consultas agrupadas (GQA), normalización en proyecciones q/k y embeddings atados, remapeada internamente a un formato compatible con Qwen3. La longitud de contexto declarada es de 16.384 tokens, y el artefacto principal es un fichero model.tflite con caché KV de 16.411 posiciones y firmas prefill_128, prefill_1024 y decode.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue derivado, no de un modelo nuevo. Resulta útil para quien necesite ejecutar un modelo de 2B en entornos LiteRT con cuantización agresiva, pero el autor advierte explícitamente de que solo se han realizado pruebas de humo sobre CPU con unos pocos prompts cortos y que no se ejecutaron evaluaciones de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con GQA, q/k-norm y embeddings atados (remapeado a formato Qwen3) |
| Parametros totales | ~2B (según el nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | INT8; mixta INT4 block-32 en MLP/expertos con INT8 en atención; INT4 block-32 completa |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite (LiteRT), sin bundle .litertlm; tokenizer incluido por carpeta |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de unos 2B parámetros con atención de consultas agrupadas, normalización sobre las proyecciones de query y key, y embeddings atados entre entrada y salida. La conversión remapea la arquitectura original a un formato compatible con Qwen3 y genera un fichero TFLite con caché KV de 16.411 posiciones y tres firmas de ejecución: prefill_128, prefill_1024 y decode. El repositorio ofrece tres variantes en carpetas separadas: int8, int4 (INT4 block-32 en todas las capas) y mixed-int4-int8 (INT4 block-32 en MLP/expertos con INT8 en atención, e INT4 también en embedding y lm_head).

No se dispone de información sobre el dataset de entrenamiento, el número de tokens procesados ni si se aplicaron fases de RLHF o DPO en el modelo original. La model card de esta conversión no documenta el proceso de entrenamiento, únicamente el de conversión y cuantización. El nombre del modelo sugiere soporte de modo de razonamiento mediante etiquetas think, pero no se detalla su funcionamiento ni se aportan métricas.

## Capacidades

- Generación de texto autoregresiva con decodificación por prefill y decode en LiteRT.
- Razonamiento en modo extendido presumiblemente mediante etiquetas think, según el nombre del modelo base; no documentado en la model card de la conversión.
- Procesamiento de prompts largos gracias a una ventana de 16.384 tokens.
- Inferencia en CPU mediante LiteRT, sin necesidad de GPU.
- Tres perfiles de cuantización para ajustar el equilibrio entre tamaño, velocidad y calidad.
- Soporte de tool calling, function calling, agentes, visión, audio o multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Inferencia en dispositivos de borde: el formato TFLite y las variantes INT4 permiten ejecutar un modelo de 2B en hardware con recursos limitados, como mini-PC o placas con CPU moderna, sin depender de CUDA.
- Prototipado de asistentes locales sin conexión: con 16.384 tokens de contexto se pueden mantener conversaciones multi-turno y procesar documentos de longitud media en un entorno aislado.
- Aplicaciones móviles o embebidas con LiteRT: la firma decode y la caché KV integrada facilitan la integración en runtimes LiteRT ya existentes en apps Android o Linux embebido.
- Evaluación comparativa de cuantizaciones: las tres carpetas permiten medir empíricamente la degradación de calidad entre INT8, INT4 e INT4/INT8 mixta sobre las mismas tareas.
- Procesamiento de texto por lotes en CPU: para pipelines donde no hay GPU disponible y el throughput no es crítico, la variante INT8 ofrece un punto de partida razonable.
- Base para experimentos de ajuste fino o destilación: el artefacto sirve como referencia de conversión para quienes quieran replicar el pipeline sobre otros modelos Qwen3-like.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que solo se realizaron pruebas de humo con unos pocos prompts cortos sobre CPU y que no se ejecutaron evaluaciones de calidad.

## Requisitos de hardware

- VRAM: no aplica de forma directa; el modelo está pensado para ejecución en CPU mediante LiteRT. El tamaño del repositorio es de 4,5 GB, repartido entre las tres variantes.
- GPU recomendadas: no disponibles; el artefacto no está orientado a GPU.
- GPU de consumo: irrelevante para este formato; la ejecución objetivo es CPU.
- Opciones de despliegue: runtime LiteRT (TFLite), con las firmas prefill_128, prefill_1024 y decode. No se proporciona bundle .litertlm, por lo que hay que cargar el model.tflite y el tokenizer de cada carpeta por separado.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Dhir-2B-think-LiteRT | ~2B | 16.384 | TFLite (INT8/INT4) | Apache-2.0 | Conversión de despliegue; sin benchmarks |
| zenteiq-ai/Dhir-2B-think | ~2B | 16.384 (heredado) | Safetensors (presumible) | Apache-2.0 | Modelo base original; pesos sin cuantizar |
| Qwen3-1.7B | 1,7B | No disponible en esta ficha | Safetensors, GGUF | Apache-2.0 | Referencia de arquitectura similar; datos no verificados aquí |

La comparación con alternativas de la misma categoría (modelos densos de ~2B para despliegue en dispositivo) no está documentada en la información disponible; los datos de la tercera fila son orientativos y no proceden de la búsqueda.

## Limitaciones y advertencias

- Solo se han realizado pruebas de humo: no hay evidencia publicada de calidad, coherencia ni robustez tras la cuantización.
- La cuantización INT4 block-32, especialmente en la variante completa, puede degradar de forma notable tareas de razonamiento y matemáticas; no se ha medido esa degradación.
- No se documentan los idiomas soportados ni el comportamiento multilingüe.
- No se detalla el proceso de entrenamiento del modelo base, lo que dificulta evaluar sesgos conocidos.
- Riesgo de alucinación inherente a modelos de 2B; sin benchmarks no es posible acotarlo.
- El repositorio no incluye bundle .litertlm, por lo que la integración requiere gestionar manualmente tokenizer y fichero TFLite.
- La licencia Apache-2.0 permite uso comercial, pero al ser una conversión de un modelo de terceros conviene verificar la licencia y condiciones del modelo base zenteiq-ai/Dhir-2B-think antes de producción.
- El autor del repositorio no es el autor del modelo original; la trazabilidad del proceso de conversión no está auditada externamente.
- Fecha de creación del repositorio: 2026-12-13; con 0 descargas y 0 likes, no hay evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/adityabhushannagar/Dhir-2B-think-LiteRT
- Modelo base: https://huggingface.co/zenteiq-ai/Dhir-2B-think
- LiteRT (documentación de Google): no disponible en la búsqueda
- Paper, blog o demo del modelo: no disponible en la búsqueda
