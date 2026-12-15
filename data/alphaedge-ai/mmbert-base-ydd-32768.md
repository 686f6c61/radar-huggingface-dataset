# alphaedge-ai/mmBERT-base-ydd-32768

## Resumen

mmBERT-base-ydd-32768 es una versión podada (trimmed) del codificador multilingüe jhu-clsp/mmBERT-base, desarrollada por alphaedge-ai y especializada para el idioma yiddish (código ISO 639-3 `ydd`). El proceso de trimming reduce el vocabulario original de 256.000 a 32.768 tokens mediante minería sobre 125.061 textos del conjunto lbourdois/fineweb-2-trimming, lo que recorta el tamaño del modelo un 55,86 % (de 306.939.648 a 135.497.472 parámetros) y el vocabulario un 87,20 %.

Se trata de un modelo de tipo encoder ModernBERT orientado a extracción de características y fill-mask, con licencia MIT y pesos en safetensors. Su interés radica en que permite desplegar un codificador multilingüe moderno con una huella de memoria mucho menor para tareas de procesamiento del lenguaje natural en yiddish, un idioma de bajos recursos donde los modelos grandes suelen ser costosos de servir.

Al estar podado para yiddish, el modelo conserva el rendimiento esperado para ese idioma pero pierde cobertura en el resto de lenguas del vocabulario original; no es adecuado como codificador multilingüe general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base aparece como `base_model:quantized`) |
| Idiomas soportados | yiddish (`ydd`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un encoder transformer multilingüe presentado en el artículo "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). ModernBERT incorpora mejoras sobre BERT clásico como RoPE, atención con ventana deslizante alterna y capas de normalización modernizadas, orientadas a mayor eficiencia y contexto más largo.

El entrenamiento propio de esta variante consiste en un proceso de trimming: se minó el vocabulario a partir de 125.061 textos del dataset lbourdois/fineweb-2-trimming para seleccionar los 32.768 tokens más relevantes para yiddish, y se recortaron las filas correspondientes de la matriz de embeddings y de la capa de salida. No se indica en la información disponible si hubo reentrenamiento posterior, ajuste fino o fases de RLHF/DPO.

## Capacidades

- Extracción de características (embeddings contextuales) para yiddish.
- Rellenado de máscaras (fill-mask) sobre texto en yiddish.
- Codificación de texto para tareas posteriores de clasificación, NER, similitud semántica o recuperación.
- Soporte de tokenización específica para yiddish con vocabulario reducido a 32.768 tokens.
- No dispone de generación de texto autorregresiva, tool calling, capacidades de agente ni visión, al ser un encoder.
- Capacidad multilingüe limitada: el propio autor advierte que puede no funcionar bien en otros idiomas distintos del yiddish.

## Casos de uso

- Clasificación de documentos en yiddish: usar los embeddings del modelo como entrada a un clasificador ligero para categorizar noticias, correos o formularios en yiddish, aprovechando su huella reducida frente al modelo base.
- Reconocimiento de entidades nombradas (NER) en corpus yiddish: ajustar una cabeza de token classification sobre las representaciones del encoder para extraer personas, lugares y organizaciones.
- Búsqueda semántica en archivos históricos o periodísticos en yiddish: generar embeddings de pasajes y consultas para un motor de recuperación vectorial, con menor coste de memoria que el mmBERT-base completo.
- Rellenado de huecos en textos digitalizados: emplear la cabeza fill-mask para restaurar palabras faltantes en transcripciones OCR de documentos en yiddish.
- Filtrado y deduplicación de datasets en yiddish: calcular similitud entre documentos mediante embeddings para depurar corpus de entrenamiento o archivos lingüísticos.
- Servicio de inferencia en entornos con recursos limitados: desplegar el encoder en CPU o GPUs modestas para pipelines de análisis textual en yiddish, dado que el modelo ocupa aproximadamente 0,5 GB en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 0,55 GB solo para pesos (135,5 M de parámetros); en fp16/bf16 aproximadamente 0,27 GB; en int8 alrededor de 0,14 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; también funciona en CPU para cargas por lotes moderadas.
- Cabe holgadamente en GPU consumer y en entornos sin GPU dedicada.
- Opciones de despliegue: transformers (biblioteca indicada en la model card), y potencialmente ONNX Runtime o servidores de embeddings compatibles con encoder; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-ydd-32768 | 135.497.472 | 32.768 | yiddish (`ydd`) | MIT | Versión podada de mmBERT-base |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | multilingüe | no disponible en la informacion | Modelo base original, mayor huella |
| Otros encoders para yiddish (p. ej. variantes de XLM-R o BERT multilingüe) | no disponible | no disponible | multilingüe | no disponible | No se aportan datos comparativos en la informacion disponible |

La comparación directa más relevante es con su modelo base: el podado reduce parámetros un 55,86 % y vocabulario un 87,20 %, a cambio de perder cobertura fuera del yiddish.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede no rendir bien en idiomas distintos del yiddish, ya que se eliminaron tokens no usados en la lengua seleccionada.
- Al ser un encoder de fill-mask, no genera texto libre ni soporta tool calling o razonamiento multi-paso.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede producir predicciones de máscara incorrectas en dominios especializados.
- La longitud de contexto no está documentada en la información disponible; conviene verificar la del modelo base antes de usarlo con secuencias largas.
- Licencia MIT: permite uso comercial con atribución, pero el modelo base y los datasets de minería pueden tener sus propias condiciones que conviene revisar.
- El modelo tiene un uso muy reducido en el Hub (4 descargas, 0 likes en el momento de la consulta), por lo que la validación comunitaria es escasa.
- No se han publicado benchmarks que confirmen que el rendimiento se mantiene respecto al modelo base en yiddish.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-ydd-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Artículo mmBERT: https://arxiv.org/abs/2509.06888
