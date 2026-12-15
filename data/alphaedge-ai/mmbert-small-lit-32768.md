# alphaedge-ai/mmBERT-small-lit-32768

## Resumen

mmBERT-small-lit-32768 es una versión podada (trimmed) del encoder multilingüe jhu-clsp/mmBERT-small, especializada en lituano mediante reducción del vocabulario. El modelo conserva la arquitectura ModernBERT del original pero recorta el vocabulario de 256.000 a 32.768 tokens, eliminando los tokens poco frecuentes en lituano, lo que reduce el tamaño total de 140,5 millones a 54,8 millones de parámetros (un 61,01 % menos) y el repositorio a unos 0,2 GB.

El modelo está pensado para tareas de extracción de características (feature-extraction) y fill-mask en lituano, con una huella de memoria mucho menor que el original, lo que facilita su despliegue en entornos con recursos limitados. Lo publica alphaedge-ai bajo licencia MIT, derivado del trabajo de JHU CLSP sobre mmBERT y de la metodología de trimming documentada por el equipo de Hugging Face.

Es relevante ahora porque demuestra una técnica práctica de compresión de vocabulario para modelos multilingües: mantiene el rendimiento esperado en el idioma objetivo a cambio de perder cobertura en otros idiomas, un compromiso útil cuando solo se necesita un idioma concreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parámetros totales | 54.772.608 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el autor no detalla cuantizaciones) |
| Idiomas soportados | lituano (lt) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT de jhu-clsp/mmBERT-small, un encoder transformer multilingüe con atención modernizada. Sobre esa base, alphaedge-ai aplica la técnica de trimming: reduce el vocabulario de 256.000 a 32.768 tokens seleccionando los más relevantes para el lituano, lo que recorta el tamaño de la matriz de embeddings y, en consecuencia, el número total de parámetros en un 61,01 %.

El proceso de minería de vocabulario utilizó 200.000 textos del conjunto lbourdois/fineweb-2-trimming. No se detalla en la información disponible si hubo un reentrenamiento posterior a la poda ni el número de tokens de entrenamiento empleados; el autor indica que el modelo podado debería comportarse de forma similar al original en lituano, pero puede degradarse en otros idiomas al haberse eliminado tokens poco frecuentes en la selección.

## Capacidades

- Generación de representaciones vectoriales (feature-extraction) para textos en lituano.
- Relleno de máscaras (fill-mask) para tareas de predicción de tokens.
- Codificación de texto para búsqueda semántica y similitud entre frases.
- Soporte de clasificación de secuencias mediante cabezas adaptadas sobre el encoder.
- Capacidad multilingüe reducida: solo el lituano está garantizado; otros idiomas pueden degradarse por la poda del vocabulario.
- No dispone de tool calling, modo de razonamiento ni capacidades de visión o audio (es un encoder de texto).

## Casos de uso

- Búsqueda semántica en lituano: el modelo genera embeddings compactos (54,8 M de parámetros) que caben en memoria reducida y permiten indexar y recuperar documentos en lituano con baja latencia.
- Clasificación de textos en producción: al ser un encoder pequeño, puede ajustarse con una cabeza de clasificación para moderación de contenido, análisis de sentimiento o categorización de tickets en lituano.
- Relleno de máscaras para asistencia de escritura: la tarea fill-mask permite sugerir palabras en contextos lituanos, útil en correctores o editores.
- Extracción de características para RAG: sus representaciones sirven como encoder de recuperación en pipelines de generación aumentada con recuperación orientados a corpus lituanos.
- Despliegue en entornos con recursos limitados: el tamaño de 0,2 GB del repositorio y los 54,8 M de parámetros permiten ejecutarlo en CPU o en GPU consumer para servicios de embeddings a escala moderada.
- Procesamiento de grandes volúmenes de texto lituano: la reducción de vocabulario disminuye el coste de la matriz de embeddings y acelera la inferencia en tareas de codificación masiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 54,8 M de parámetros en fp32 el modelo ocupa aproximadamente 220 MB, y en fp16/bf16 alrededor de 110 MB, más el overhead de activaciones.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU es suficiente.
- Cabe en GPU consumer: sí, con amplio margen, dado su tamaño reducido.
- Opciones de despliegue: transformers (biblioteca indicada en la model card); no se detallan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-lit-32768 | 54.772.608 | 32.768 | lituano | MIT | no disponible |
| jhu-clsp/mmBERT-small (original) | 140.493.696 | 256.000 | multilingüe | no disponible en la información | no disponible |
| Otros encoders lituanos pequeños | no disponible | no disponible | lituano | no disponible | no disponible |

El modelo podado reduce parámetros y vocabulario respecto al original a cambio de cobertura lingüística; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- La poda del vocabulario elimina tokens poco frecuentes en lituano, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- Riesgo de alucinación no aplica de forma directa al ser un encoder, pero la predicción fill-mask puede producir sugerencias poco fiables fuera de dominio.
- No se han publicado benchmarks que respalden la afirmación de rendimiento similar al original; conviene validar en la tarea concreta antes de producción.
- La licencia MIT permite uso comercial, pero el modelo base jhu-clsp/mmBERT-small tiene su propia licencia que debe verificarse por separado.
- El contexto máximo no está documentado en la información disponible; no asumir ventanas largas sin comprobarlo.
- El modelo tiene muy pocas descargas (30) y ningún like, lo que indica escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-lit-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
