# alphaedge-ai/mmBERT-base-new-16384

## Resumen

mmBERT-base-new-16384 es una versión recortada (trimmed) del modelo encoder multilingüe jhu-clsp/mmBERT-base, publicada por alphaedge-ai y especializada en la lengua newari mediante reducción del vocabulario. El proceso de trimming reduce el vocabulario original de 256.000 tokens a 16.384 tokens, lo que disminuye el número de parámetros de 306.939.648 a 122.914.560 (un 59,96% menos) y reduce el tamaño del repositorio a 0,5 GB.

El modelo mantiene la arquitectura ModernBERT del original y está pensado para tareas de extracción de características y fill-mask en newari, con una huella de memoria mucho menor que el modelo base. Es relevante para despliegues en entornos con recursos limitados o para aplicaciones centradas exclusivamente en esa lengua, ya que el recorte del vocabulario elimina tokens poco frecuentes en el idioma objetivo.

Al estar basado en mmBERT, hereda el enfoque de encoder moderno multilingüe con atención eficiente, aunque su rendimiento fuera del newari puede degradarse al haberse eliminado tokens de otras lenguas del vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | newari (new) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de jhu-clsp/mmBERT-base, un encoder multilingüe de arquitectura ModernBERT presentado en el paper arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). ModernBERT combina atención con rotatory position embeddings, capas de atención eficiente y un diseño optimizado para inferencia en secuencias largas.

La adaptación consiste en un proceso de trimming de vocabulario: se minaron 89.471 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes en newari y se recortó el vocabulario de 256.000 a 16.384 tokens. No se dispone de información sobre reentrenamiento adicional, datos de ajuste fino ni técnicas de RLHF/DPO en la información proporcionada.

## Capacidades

- Extracción de características (feature-extraction) para representaciones de texto en newari.
- Relleno de máscaras (fill-mask) mediante la cabeza de lenguaje enmascarado.
- Codificación de texto para tareas downstream como clasificación, NER o similitud semántica.
- Soporte multilingüe limitado: el recorte de vocabulario está optimizado para newari y puede degradar el rendimiento en otras lenguas.
- Compatible con la librería transformers y con endpoints de Hugging Face (endpoints_compatible).
- No se documentan capacidades de generación autoregresiva, tool calling, agentes, visión ni audio.

## Casos de uso

- Clasificación de textos en newari: usar las representaciones del encoder como entrada para un clasificador ligero en tareas de moderación o categorización de contenido, aprovechando el menor tamaño del modelo.
- Extracción de entidades nombradas (NER): afinar el encoder sobre corpus anotados en newari para identificar personas, lugares y organizaciones en documentos.
- Búsqueda semántica en newari: generar embeddings de documentos y consultas para un sistema de recuperación de información, con una huella de memoria reducida frente al modelo base.
- Relleno de máscaras para corrección o asistencia de escritura: utilizar la pipeline fill-mask para sugerir tokens faltantes en textos en newari.
- Análisis de sentimiento en redes sociales: codificar publicaciones en newari y entrenar un cabezal de clasificación binaria o multiclase.
- Despliegue en entornos con recursos limitados: servir el modelo en CPU o GPU de gama baja gracias a sus 122,9 millones de parámetros y 0,5 GB de pesos.
- Investigación lingüística computacional sobre newari: obtener representaciones contextuales para estudios de similitud léxica o análisis morfológico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos más overhead de activaciones; en fp16/bf16 alrededor de 0,25 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU para lotes pequeños.
- Cabe holgadamente en GPU consumer de gama baja e incluso en entornos sin GPU.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), endpoints de Hugging Face; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-new-16384 | 122.914.560 | 16.384 | no disponible | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | no disponible | no disponible en la informacion | Hugging Face |
| mBERT (bert-base-multilingual-cased) | ~178M | 119.547 | 512 | Apache 2.0 | Hugging Face |

El modelo recortado ofrece un 59,96% menos de parámetros que su base y un vocabulario mucho más pequeño, a costa de perder cobertura multilingüe. Frente a mBERT, es más pequeño en parámetros pero está especializado en newari.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otras lenguas; el rendimiento fuera del newari puede degradarse notablemente.
- Riesgo de alucinación y errores en fill-mask, especialmente con tokens raros o fuera del dominio de newari.
- No se documenta la longitud de contexto soportada; conviene verificar en la configuración del modelo antes de usarlo en producción.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base jhu-clsp/mmBERT-base.
- El modelo tiene un número muy bajo de descargas (5) y likes (0), lo que sugiere poca validación comunitaria.
- No se han publicado benchmarks que respalden el rendimiento declarado por el autor.
- Es un modelo encoder, no un generador: no debe usarse para tareas de generación de texto libre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-new-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
