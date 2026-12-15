# alphaedge-ai/mmBERT-small-kaz-32768

## Resumen

mmBERT-small-kaz-32768 es una versión recortada (trimmed) del modelo codificador multilingüe jhu-clsp/mmBERT-small, desarrollada por alphaedge-ai y optimizada específicamente para el idioma kazajo (código `kk`). El recorte se ha realizado mediante reducción del vocabulario: de los 256.000 tokens originales se ha pasado a 32.768, lo que elimina un 87,20% del vocabulario y reduce el tamaño del modelo de 140.493.696 a 54.772.608 parámetros (un 61,01% menos).

El modelo conserva la arquitectura ModernBERT del original y está pensado para tareas de extracción de características y fill-mask en kazajo, con una huella de memoria mucho menor que el modelo base. Es relevante para despliegues en entornos con recursos limitados donde se necesite procesar texto en kazajo sin cargar el vocabulario completo de 256.000 tokens. El repositorio ocupa 0,2 GB y se distribuye en formato safetensors bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 54.772.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kazajo (kk) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de jhu-clsp/mmBERT-small, un encoder multilingüe de arquitectura ModernBERT descrito en el paper arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). La modificación aplicada es el método de trimming, que reduce el vocabulario del tokenizador y de la matriz de embeddings a 32.768 tokens seleccionados para el kazajo, eliminando los tokens poco frecuentes en ese idioma. Según la model card, el proceso de minería de vocabulario utilizó 200.000 textos del dataset lbourdois/fineweb-2-trimming.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo fases de ajuste adicionales tras el recorte. La model card indica que el modelo recortado debería comportarse de forma similar al original en kazajo, pero advierte de que puede rendir peor en otros idiomas porque se han eliminado tokens no usados habitualmente en el idioma seleccionado.

## Capacidades

- Extracción de características (feature-extraction) y representaciones de texto en kazajo.
- Relleno de máscaras (fill-mask) mediante el pipeline de transformers.
- Codificación de texto para tareas downstream como clasificación, búsqueda semántica o clustering, siempre que el corpus esté en kazajo.
- Procesamiento de texto en kazajo con un vocabulario reducido que disminuye el coste de memoria de la capa de embeddings.
- No dispone de capacidades generativas, de razonamiento multi-paso, de tool calling ni de visión, al ser un encoder.
- Soporte multilingüe limitado: el recorte de vocabulario está orientado a kazajo y la model card advierte de que otros idiomas pueden degradarse.

## Casos de uso

- Clasificación de textos en kazajo: el modelo puede usarse como encoder para extraer embeddings y entrenar un clasificador ligero (por ejemplo, detección de spam o categorización de noticias) con un coste de memoria muy inferior al del mmBERT-small completo.
- Búsqueda semántica en corpus kazajos: generar embeddings de documentos y consultas para un sistema de recuperación, aprovechando que el vocabulario reducido acelera la tokenización y reduce el tamaño de la matriz de embeddings.
- Relleno de máscaras para corrección o autocompletado: el pipeline fill-mask permite sugerir tokens en textos kazajos, útil en herramientas de edición o validación lingüística.
- Preprocesamiento en pipelines de NLP para kazajo: integrar el modelo como extractor de características en un pipeline de transformers antes de tareas como NER o análisis de sentimiento, con despliegue en CPU o GPU de gama baja.
- Prototipado en entornos con recursos limitados: al ocupar 0,2 GB en el repositorio y 54,7 M de parámetros, es adecuado para pruebas rápidas en portátiles o contenedores sin GPU dedicada.
- Fine-tuning específico de dominio en kazajo: servir de punto de partida para ajustar un encoder pequeño a un dominio concreto (legal, médico, financiero) cuando el corpus esté en kazajo y se quiera minimizar el coste de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de 54,7 M de parámetros en safetensors (aproximadamente 0,2 GB en fp32), la inferencia cabe en CPU y en GPU consumer con muy poca memoria; no se dispone de cifras exactas de VRAM publicadas.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente, aunque no hay datos oficiales.
- Cabe en GPU consumer: sí, por el tamaño del modelo (54,7 M de parámetros), aunque no se especifican modelos concretos.
- Opciones de despliegue: transformers (librería indicada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-kaz-32768 | 54.772.608 | no disponible | kazajo (kk) | MIT | Hugging Face |
| jhu-clsp/mmBERT-small (base) | 140.493.696 | no disponible | multilingüe | no disponible en la informacion | Hugging Face |
| Otros encoders pequeños para kazajo | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es con el modelo base jhu-clsp/mmBERT-small: el recorte reduce parámetros un 61,01% y vocabulario un 87,20%, a cambio de perder cobertura multilingüe fuera del kazajo. No se dispone de datos de benchmarks que permitan comparar el rendimiento entre ambos.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco usados en kazajo, por lo que el rendimiento en otros idiomas puede degradarse respecto al mmBERT-small original.
- La model card advierte explícitamente de que el modelo puede no funcionar bien en idiomas distintos del kazajo.
- Al ser un encoder, no genera texto ni mantiene conversaciones; no es adecuado para tareas generativas.
- No se han publicado benchmarks que validen el rendimiento tras el recorte; la afirmación de que "debería comportarse de forma similar" al original es una expectativa del autor, no un dato medido.
- Riesgo de sesgos y alucinaciones: no disponible en la información proporcionada; al ser un encoder de representaciones, el riesgo de alucinación generativa no aplica, pero los sesgos del corpus de entrenamiento (fineweb-2) no están documentados.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset de minería.
- El modelo tiene pocas descargas (28) y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-kaz-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
