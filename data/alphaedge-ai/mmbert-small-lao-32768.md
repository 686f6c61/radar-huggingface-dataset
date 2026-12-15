# alphaedge-ai/mmBERT-small-lao-32768

## Resumen

mmBERT-small-lao-32768 es una versión recortada (trimmed) del encoder multilingüe jhu-clsp/mmBERT-small, desarrollada por alphaedge-ai y optimizada específicamente para el idioma lao mediante reducción del vocabulario. El proceso de trimming elimina los tokens poco relevantes para el lao, pasando de un vocabulario de 256.000 tokens a 32.768, lo que reduce el tamaño del modelo un 61,01% (de 140,5 millones a 54,8 millones de parámetros) y su huella de memoria de forma proporcional.

El modelo conserva la arquitectura ModernBERT del original y está pensado para tareas de extracción de características y fill-mask en lao, con una ventana de contexto de 32.768 tokens (de ahí el sufijo del nombre). Es relevante porque permite desplegar un encoder multilingüe moderno en entornos con recursos limitados cuando solo se necesita trabajar con lao, manteniendo un rendimiento cercano al modelo completo a una fracción del coste de memoria.

La model card advierte explícitamente de que el rendimiento puede degradarse en otros idiomas, ya que los tokens no habituales en lao fueron eliminados del vocabulario. El modelo se publica bajo licencia MIT y en formato safetensors compatible con la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 54.772.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (según el sufijo del nombre) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | lao (lo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del base jhu-clsp/mmBERT-small, un encoder transformer multilingüe presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888, Marone et al., 2025). ModernBERT emplea mejoras sobre BERT clásico como rotary position embeddings (RoPE), atención con ventanas locales combinada con atención global y capas de normalización modernas, lo que permite contextos largos de hasta 32.768 tokens.

Sobre el modelo base no se ha realizado un reentrenamiento completo, sino una reducción del vocabulario mediante la técnica de trimming documentada en el blog de Hugging Face "Introduction to Trimming" (Bourdois et al., 2026). El vocabulario se recortó de 256.000 a 32.768 tokens usando 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes para el lao. El resultado es un modelo del 61,01% del tamaño original con la misma arquitectura y capacidades de representación para lao, pero con cobertura léxica reducida para el resto de idiomas.

## Capacidades

- Extracción de características (feature-extraction): genera embeddings contextuales para textos en lao, útil para clasificación, clustering y búsqueda semántica.
- Fill-mask: predicción de tokens enmascarados, tarea para la que está etiquetado el pipeline.
- Comprensión de contexto largo: ventana de hasta 32.768 tokens, adecuada para documentos extensos en lao.
- Codificación de texto para tareas downstream: puede usarse como backbone congelado o fine-tuned para clasificación de secuencias, NER y QA extractivo.
- No dispone de generación de texto autoregresiva, tool calling ni capacidades de agente: es un encoder, no un modelo generativo.
- Capacidad multilingüe muy limitada: solo el lao está garantizado; otros idiomas pueden degradarse por la reducción del vocabulario.

## Casos de uso

- Búsqueda semántica en lao: usar los embeddings del modelo para indexar y recuperar documentos en lao con un motor vectorial; el contexto de 32.768 tokens permite codificar pasajes largos sin truncar.
- Clasificación de documentos en lao: fine-tuning de la cabeza de clasificación sobre el encoder para categorizar noticias, formularios o textos administrativos en lao con bajo coste de memoria (54,8 M de parámetros).
- Named Entity Recognition en lao: ajuste fino para extraer entidades (personas, lugares, organizaciones) de textos en lao, aprovechando el vocabulario recortado específicamente para ese idioma.
- Rellenado de huecos (fill-mask) para corrección o autocompletado: el pipeline nativo del modelo permite predecir tokens enmascarados en frases en lao, útil en herramientas de asistencia de escritura.
- Detección de similitud y deduplicación: calcular similitud coseno entre embeddings para agrupar documentos duplicados o casi duplicados en corpus en lao.
- Servicio de embeddings en producción con recursos limitados: al ocupar aproximadamente 0,2 GB en el repositorio, puede desplegarse en CPU o en GPUs de gama baja para servir embeddings en lao con latencia baja.
- Investigación lingüística sobre lao: análisis de representaciones y probing de propiedades sintácticas o semánticas del lao con un modelo compacto y de licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadísticas de tamaño (vocabulario de 256.000 a 32.768 tokens, reducción del 87,20%; parámetros de 140.493.696 a 54.772.608, reducción del 61,01%) y afirma que el modelo recortado "debería rendir de forma similar al original" en lao, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB en fp32 para los pesos (54,8 M de parámetros), alrededor de 0,11 GB en fp16/bf16; el consumo real depende del batch y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; funciona bien en RTX 3060, RTX 4090, A100 o H100, aunque estas últimas están sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer, según la model card), y por compatibilidad con safetensors y arquitectura ModernBERT, también es susceptible de usarse con TGI, vLLM o llama.cpp si existe soporte para ModernBERT en esas herramientas (no confirmado en la información disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-lao-32768 | 54,8 M | 32.768 | lao | MIT | Version recortada del mmBERT-small |
| jhu-clsp/mmBERT-small | 140,5 M | 32.768 | multilingue | no disponible en la informacion | Modelo base original, vocabulario de 256.000 tokens |
| jhu-clsp/mmBERT-base | no disponible en la informacion | 32.768 | multilingue | no disponible en la informacion | Version base de la familia mmBERT |

La ventaja principal del modelo recortado frente al mmBERT-small original es el menor tamaño (61,01% menos parámetros) y menor huella de memoria, a cambio de perder cobertura léxica fuera del lao. Frente a encoders multilingües clásicos como XLM-RoBERTa o mBERT no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del lao: la model card advierte de que los tokens no comunes en lao se eliminaron del vocabulario, por lo que el modelo "puede no rendir bien para otros idiomas".
- Riesgo de alucinación en fill-mask: como todo modelo de enmascarado, puede predecir tokens plausibles pero incorrectos; no debe usarse como fuente de verdad sin verificación.
- No es un modelo generativo: no puede usarse para generación de texto libre, chat, tool calling ni agentes.
- Sesgos: no se documentan sesgos específicos en la información disponible; al derivar de un modelo entrenado con datos web (fineweb-2), es esperable heredar sesgos de ese corpus.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo base jhu-clsp/mmBERT-small tiene su propia licencia que conviene verificar antes de explotarlo comercialmente.
- Caveat de producción: el modelo tiene muy pocas descargas (29) y ningún like en el momento de la consulta, lo que sugiere poca validación comunitaria; conviene evaluarlo con datos propios antes de desplegarlo.
- Contexto largo: aunque el nombre indica 32.768 tokens, no se documenta en la model card el rendimiento real en secuencias de esa longitud tras el trimming.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-lao-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
