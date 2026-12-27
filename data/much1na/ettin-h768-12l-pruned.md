# much1na/ettin-h768-12L-pruned

## Resumen

Ettin-h768-12L-pruned es una versión podada del codificador jhu-clsp/ettin-encoder-150m, un modelo de tipo encoder de arquitectura ModernBERT desarrollado originalmente por JHU-CLSP. El autor del repositorio (much1na) ha reducido el número de capas de 22 a 12 seleccionando las capas [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 19, 20], lo que deja un codificador de aproximadamente 99,5 millones de parámetros. No se ha reentrenado tras la poda, por lo que mantiene los pesos originales de las capas conservadas.

El modelo está orientado a la tarea fill-mask (predicción de tokens enmascarados) en inglés y se publica bajo licencia MIT. Su interés principal es como experimento de compresión de un encoder ModernBERT: reduce alrededor de un 34 % de parámetros respecto al modelo base de 150M, lo que permite evaluar el impacto de la poda por capas en tareas de comprensión de lenguaje sin coste adicional de entrenamiento.

Con 27 descargas y 0 likes en el momento de la ficha, se trata de un artefacto de investigación reciente (creado el 24 de diciembre de 2026) más que de un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con RoPE y atención eficiente) |
| Parámetros totales | 99.504.832 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en` según la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de jhu-clsp/ettin-encoder-150m, un encoder de la familia ModernBERT de JHU-CLSP (tamaño de oculto 768, 22 capas en el original). La poda estructural reduce las capas a 12 conservando las capas [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 19, 20], lo que da un codificador de 768 dimensiones y 12 capas con aproximadamente 99,5M de parámetros.

No hubo reentrenamiento ni ajuste fino posterior a la poda según la model card. Se trata, por tanto, de una cirugía de red sin destilación ni recuperación de rendimiento, con el objetivo de medir cuánto se degrada la representación al eliminar capas intermedias y finales. No hay datos disponibles sobre el corpus de entrenamiento, número de tokens, composición del dataset ni técnicas de RLHF o DPO aplicadas al modelo base.

## Capacidades

- Predicción de tokens enmascarados (fill-mask) en inglés.
- Representaciones contextuales para tareas downstream de NLP (clasificación, NER, extracción de información) tras ajuste fino.
- Procesamiento bidireccional de secuencias mediante encoder ModernBERT.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo pensamiento, visión, audio): no disponible.

## Casos de uso

- Investigación sobre poda de redes: evaluar el compromiso entre parámetros eliminados y calidad de la representación comparando este modelo con el ettin-encoder-150m completo en tasks de GLUE.
- Prototipado rápido de clasificadores de texto en inglés: el codificador de 99M puede ajustarse para clasificación de reseñas, detección de spam o análisis de sentimiento en entornos con recursos limitados.
- Extracción de información y NER en inglés: usar las representaciones contextuales del encoder para etiquetado de entidades tras fine-tuning supervisado.
- Búsqueda semántica y recuperación densa: generar embeddings (con pooling adecuado) para indexación de documentos en inglés cuando se prioriza latencia baja sobre precisión máxima.
- Predicción de tokens enmascarados para validación lingüística o autocompletado en herramientas de escritura en inglés.
- Benchmark de referencia en estudios de compresión de modelos: como línea base de una poda no recuperada frente a estrategias de distilación o reentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,4 GB de pesos, alineado con el tamaño del repo de 0,4 GB.
- VRAM estimada en fp16/bf16: aproximadamente 200 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 y en Apple Silicon.
- Cabe en consumer GPU y en CPU.
- Opciones de despliegue: transformers, vLLM, TGI, ONNX Runtime; llama.cpp y Ollama no son el formato natural para un encoder fill-mask.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| much1na/ettin-h768-12L-pruned | 99,5M | No disponible | fill-mask | MIT | Hub de Hugging Face |
| jhu-clsp/ettin-encoder-150m | ~150M (según nombre) | No disponible | encoder | MIT | Hub de Hugging Face |
| ModernBERT-base | ~149M | No disponible en la información | encoder | MIT | Hub de Hugging Face |

La ventaja de esta variante es el menor tamaño (99,5M frente a ~150M del base) a cambio de un posible deterioro no medido en las tareas. La licencia MIT es permisiva en todos los casos.

## Limitaciones y advertencias

- El modelo no se ha reentrenado tras la poda: la representación puede degradarse significativamente respecto al base.
- No hay benchmarks publicados que cuantifiquen la pérdida de calidad; cualquier uso en producción debe validarse empíricamente.
- Solo soporta inglés según la model card.
- Únicamente tareas de fill-mask y representación; no genera texto autoregresivamente, no admite chat ni tool calling.
- Riesgo de sesgos heredados del corpus de preentrenamiento del modelo base, no documentados.
- Riesgo de alucinación en tareas de generación: no aplica de forma directa, pero sí puede producir predicciones de enmascarado incorrectas.
- Licencia MIT: uso comercial permitido con atribución.
- Contexto máximo no documentado en la ficha; no asumir ventanas largas sin verificar la configuración del tokenizador del base.

## Enlaces

- Hugging Face: https://huggingface.co/much1na/ettin-h768-12L-pruned
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-150m
- Repositorio de ModernBERT: no disponible en la información proporcionada
