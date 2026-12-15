# alphaedge-ai/mmBERT-small-kir-16384

## Resumen

mmBERT-small-kir-16384 es una versión podada (trimmed) del codificador multilingüe jhu-clsp/mmBERT-small, optimizada específicamente para el idioma kirguís (código `ky`). El autor, alphaedge-ai, ha reducido el vocabulario original de 256.000 tokens a 16.384, lo que disminuye el número de parámetros de 140.493.696 a 48.481.152 (un 65,49 % menos) y reduce drásticamente la huella de memoria del modelo.

El modelo mantiene la arquitectura ModernBERT del original y está pensado para tareas de extracción de características y fill-mask en kirguís. Al eliminar los tokens poco frecuentes en ese idioma, se obtiene un modelo mucho más ligero que debería comportarse de forma similar al original en kirguís, aunque pierde capacidad para otros idiomas.

Es relevante porque permite desplegar un codificador multilingüe moderno en entornos con recursos limitados para una lengua de bajos recursos como el kirguís, con licencia MIT y compatibilidad con la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 48.481.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kirguís (`ky`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de jhu-clsp/mmBERT-small, un codificador multilingüe basado en ModernBERT presentado en el paper mmBERT: A Modern Multilingual Encoder with Annealed Language Learning (arXiv:2509.06888). La arquitectura es un encoder transformer con atención bidireccional, adecuado para tareas de representación y fill-mask.

La adaptación consiste en una poda de vocabulario (trimming) sobre el modelo base. Según la model card, se utilizaron 200.000 textos del conjunto lbourdois/fineweb-2-trimming para minar la frecuencia de tokens en kirguís y conservar únicamente los 16.384 más relevantes. No se indica en la información disponible si hubo reentrenamiento adicional tras la poda ni detalles sobre datos de entrenamiento originales, RLHF o DPO.

## Capacidades

- Extracción de características (embeddings) para textos en kirguís.
- Relleno de máscaras (fill-mask) en kirguís.
- Codificación bidireccional de contexto, útil para clasificación y recuperación.
- No soporta generación de texto autoregresiva (es un encoder, no un decoder).
- No se indica soporte de tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al kirguís tras la poda de vocabulario.

## Casos de uso

- Clasificación de textos en kirguís: usar los embeddings del encoder como entrada para un clasificador ligero en tareas como detección de spam o categorización de noticias.
- Búsqueda semántica y recuperación: generar embeddings de documentos y consultas en kirguís para un motor de búsqueda vectorial con bajo coste de memoria.
- Relleno de máscaras en herramientas de edición: completar palabras en kirguís en correctores o asistentes de escritura.
- Análisis de sentimiento en redes sociales: fine-tuning del encoder sobre corpus kirguís para monitorizar opiniones.
- Sistemas de preguntas y respuestas extractivas: usar el modelo como codificador en un pipeline de QA sobre documentos en kirguís.
- Procesamiento en dispositivos con recursos limitados: al tener 48 millones de parámetros, puede ejecutarse en CPU o GPUs de gama baja para tareas de inferencia por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,2 GB de pesos (48,5 M de parámetros), más overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: transformers (según la model card), y potencialmente ONNX o llama.cpp si se convierte, aunque no se indica soporte explícito.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia |
|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-kir-16384 | 48,5 M | no disponible | kirguís | MIT |
| jhu-clsp/mmBERT-small | 140,5 M | no disponible | multilingüe | MIT |
| Modelos encoder kirguís específicos | no disponible | no disponible | kirguís | no disponible |

El modelo podado reduce un 65,49 % los parámetros respecto al original, a costa de perder cobertura multilingüe. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: limitado por ser un encoder de fill-mask, pero puede producir rellenos incorrectos en contextos ambiguos.
- Limitaciones de contexto o idioma: el vocabulario podado elimina tokens de otros idiomas, por lo que el rendimiento fuera del kirguís será deficiente.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución.
- Caveats para producción: no se han publicado benchmarks; conviene validar el rendimiento en la tarea concreta antes de desplegar. La longitud de contexto no está documentada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-kir-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
