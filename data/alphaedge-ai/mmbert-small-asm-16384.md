# alphaedge-ai/mmBERT-small-asm-16384

## Resumen

mmBERT-small-asm-16384 es una versión recortada (trimmed) del codificador multilingüe jhu-clsp/mmBERT-small, adaptada específicamente al asamés (código de idioma `as`). El recorte se ha realizado mediante reducción del vocabulario: de los 256.000 tokens originales se conservan 16.384, lo que elimina el 93,60 % del vocabulario y reduce el modelo de 140.493.696 a 48.481.152 parámetros (una reducción del 65,49 %). El modelo lo publica alphaedge-ai bajo licencia MIT y está pensado para extracción de características y fill-mask en asamés.

La relevancia de esta variante está en el ahorro de memoria y en la especialización lingüística: al descartar los tokens poco frecuentes en asamés, el modelo mantiene un comportamiento esperado similar al original para ese idioma con una huella mucho menor (el repositorio ocupa 0,2 GB). La contrapartida es que el rendimiento en otros idiomas puede degradarse, porque los tokens eliminados del vocabulario ya no están disponibles.

El modelo se distribuye en formato transformers/safetensors, con pipeline `fill-mask`, y se apoya en la arquitectura ModernBERT del modelo base (paper mmBERT, arXiv:2509.06888). El dataset de minería empleado para seleccionar el vocabulario es lbourdois/fineweb-2-trimming, con 200.000 textos analizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), según el modelo base mmBERT-small |
| Parametros totales | 48.481.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base se etiqueta como `quantized` respecto al original, pero no se detallan esquemas de cuantización) |
| Idiomas soportados | asamés (`as`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, heredado de jhu-clsp/mmBERT-small, un codificador multilingüe presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (Marone et al., 2025). No se trata de un modelo generativo, sino de un encoder orientado a representaciones y tareas de fill-mask.

El proceso de adaptación no es un reentrenamiento completo, sino un recorte de vocabulario (trimming): se analizaron 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes en asamés y se conservaron 16.384 de los 256.000 originales. Como consecuencia, la matriz de embeddings de entrada se reduce drásticamente, lo que explica la caída de parámetros de 140,5 M a 48,5 M. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo fases de RLHF/DPO (no aplicables a un encoder de este tipo).

## Capacidades

- Extracción de características (embeddings) para textos en asamés, gracias a su pipeline `feature-extraction`.
- Relleno de máscaras (fill-mask) en asamés, útil para predicción de tokens enmascarados.
- Codificación contextual de secuencias para tareas downstream (clasificación, NER, similitud semántica) mediante fine-tuning.
- Soporte multilingüe limitado: el vocabulario recortado está optimizado para asamés, por lo que el rendimiento en otros idiomas puede degradarse.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es un encoder, no un modelo generativo.
- No se menciona modo de razonamiento ni etiquetas think en la información disponible.

## Casos de uso

- Clasificación de textos en asamés: usar los embeddings del modelo como entrada de un clasificador (por ejemplo, detección de spam o categorización de noticias) tras un fine-tuning ligero, aprovechando su bajo coste de memoria.
- Reconocimiento de entidades nombradas (NER) en asamés: el encoder proporciona representaciones contextuales que se pueden afinar para etiquetar personas, lugares y organizaciones en corpus asamés.
- Búsqueda semántica y recuperación de documentos en asamés: generar embeddings de documentos y consultas para un motor de búsqueda vectorial, con un modelo de 48,5 M de parámetros que cabe en CPU.
- Relleno de máscaras para corrección o autocompletado léxico: usar la tarea fill-mask para sugerir tokens faltantes en frases en asamés, útil en herramientas de asistencia de escritura.
- Sistemas de moderación de contenido en asamés: clasificar comentarios o publicaciones con un modelo pequeño y desplegable en entornos con recursos limitados.
- Análisis de similitud y deduplicación de corpus asamés: calcular similitud coseno entre embeddings para detectar documentos duplicados o casi duplicados en pipelines de curación de datos.
- Investigación lingüística sobre asamés: obtener representaciones para estudiar patrones léxicos y sintácticos en corpus de este idioma poco representado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que el modelo recortado "debería comportarse de forma similar al original" en asamés, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de 48,5 M de parámetros, la inferencia en fp32 ocupa aproximadamente 0,2 GB de pesos; en fp16/bf16, alrededor de 0,1 GB. El repositorio completo pesa 0,2 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100/H100. Una RTX 4090 o incluso una GPU de gama baja (RTX 3060, T4) lo ejecuta con holgura.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer actual e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), y por su tamaño, también es viable en ONNX Runtime o en servidores de inferencia ligeros. No se mencionan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a modelos generativos).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-asm-16384 | 48,5 M | no disponible | asamés | MIT | Versión recortada del mmBERT-small |
| jhu-clsp/mmBERT-small | 140,5 M | no disponible | multilingüe | no disponible en la información | Modelo base original, vocabulario de 256.000 tokens |
| Otras variantes trimmed de mmBERT-small | no disponible | no disponible | según idioma | MIT (según el patrón de la familia) | Mismo método de recorte para otros idiomas |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario está optimizado para asamés; el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens poco frecuentes en el idioma objetivo.
- Es un encoder de fill-mask/feature-extraction, no un modelo generativo: no sirve para chat, generación libre ni razonamiento multi-paso.
- Riesgo de alucinación: no aplica de forma directa al no ser generativo, pero las predicciones de fill-mask pueden ser incorrectas en contextos ambiguos.
- No hay benchmarks publicados que validen el rendimiento tras el recorte; la afirmación de comportamiento similar al original es una expectativa del autor, no un dato medido.
- La longitud de contexto no está especificada en la información disponible, lo que limita la planificación de tareas con secuencias largas.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base jhu-clsp/mmBERT-small (no detalladas aquí) por si imponen requisitos adicionales.
- El modelo tiene muy poca tracción (29 descargas, 0 likes en el momento de la consulta), por lo que no hay evidencia comunitaria de su robustez en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-asm-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
