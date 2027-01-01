# LiquidAI/LFM3-1.7B-Base

## Resumen

LFM3-1.7B-Base es el checkpoint preentrenado (text-only) de la familia LFM3 de Liquid AI, del que deriva el modelo ajustado LFM3-1.7B orientado a agentes locales. Emplea una arquitectura tri-híbrida de 24 capas que combina 13 convoluciones cortas con compuerta (gated short convolutions), 5 capas de atención de ventana deslizante y 6 capas de atención global, con 1.728.801.536 parámetros totales y un vocabulario de 128.000 tokens.

El modelo se ha preentrenado con 22 billones (22T) de tokens; los últimos 3,5T corresponden a datos de mid-training curados con trazas agénticas y llamadas a herramientas, y amplían la ventana de contexto hasta 256K tokens (entrada más salida). Su diseño está pensado para el edge: a 4 bits ocupa aproximadamente 1 GB de memoria, por lo que cabe en cualquier móvil o portátil.

Es relevante ahora porque Liquid AI publica este checkpoint base como punto de partida para preentrenamiento continuado y postentrenamiento propio, dentro de una familia que incluye variantes base, de texto, visión, audio, omni y decisión. La ficha se centra en el checkpoint base, no en el modelo conversacional ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tri-híbrida: 24 capas (13 convoluciones cortas con compuerta, 5 atención de ventana deslizante, 6 atención global) |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256K tokens (entrada + salida) |
| Tipos de cuantizacion | 4 bits (citado en model card, ~1 GB de memoria); otros formatos no disponibles |
| Idiomas soportados | 17: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es tri-híbrida, con 24 capas repartidas entre tres mecanismos: 13 capas de convolución corta con compuerta, 5 capas de atención de ventana deslizante y 6 capas de atención global. Esta combinación busca reducir el coste de la atención completa en contextos largos manteniendo capacidad de recuperación a larga distancia, y es coherente con la meta de despliegue en edge con una ventana de 256K tokens. El vocabulario tiene 128.000 tokens y el checkpoint es solo de texto, aunque la familia LFM3 incluye variantes multimodales.

El preentrenamiento abarca 22T tokens. Los últimos 3,5T son datos de mid-training curados que incluyen trazas agénticas y llamadas a herramientas, y que extienden el contexto hasta 256K tokens. No se especifican en la información disponible la composición detallada del dataset ni si hubo RLHF o DPO; al tratarse de un checkpoint base preentrenado, no se describe un ajuste de alineamiento. Tampoco se detallan innovaciones adicionales como decodificación especulativa.

## Capacidades

- Generación de texto en modo autocompletado y continuación, al ser un checkpoint base preentrenado.
- Base para preentrenamiento continuado y postentrenamiento propio (SFT, instruct-tuning, DPO/RLHF).
- Exposición a trazas agénticas y llamadas a herramientas durante el mid-training, lo que facilita especializarlo en flujos con tool calling.
- Razonamiento y código: capacidades no verificadas en la información disponible al no haber benchmarks publicados.
- Multilingüe: 17 idiomas declarados, incluidos español, inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, vietnamita, tailandés, indonesio, hindi, ruso y polaco.
- Contexto largo de hasta 256K tokens (entrada + salida), útil para documentos extensos y conversaciones largas.
- No incluye visión ni audio (el checkpoint es solo de texto; esas capacidades pertenecen a otras variantes de la familia LFM3).
- No dispone de modo "thinking" ni etiquetas think en este checkpoint base.

## Casos de uso

- Preentrenamiento continuado en dominio: partir de este checkpoint para especializar el modelo en un corpus propio (legal, médico, industrial) aprovechando sus 22T tokens de preentrenamiento y su contexto de 256K.
- Postentrenamiento de agentes locales: usar las trazas agénticas y llamadas a herramientas del mid-training como base para SFT y DPO orientados a ejecución de herramientas en dispositivos.
- Asistentes en dispositivos de borde: con ~1 GB en cuantización de 4 bits, se puede integrar en móviles y portátiles para autocompletado, resumen y chat sin conexión.
- Procesamiento de documentos largos: el contexto de 256K tokens permite resumir, extraer entidades o responder preguntas sobre contratos, informes o expedientes extensos en una sola pasada.
- Generación de código y explicaciones en entornos con recursos limitados: al ser base, se puede ajustar para tareas de completado de código en IDE con presupuesto de memoria reducido.
- Análisis multilingüe: soporte declarado en 17 idiomas, adecuado para clasificación, resumen o traducción en mercados con español, portugués, árabe, hindi o vietnamita.
- Base para investigación en arquitecturas híbridas: permite evaluar el equilibrio entre convoluciones con compuerta y atención global frente a transformers clásicos en tareas de contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: aproximadamente 1 GB con cuantización de 4 bits (dato de la model card); el repo en safetensors ocupa 3,5 GB, coherente con pesos en mayor precisión.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU consumer moderna de 8 GB o más puede ejecutarlo en 4 bits; en precisión completa, una GPU con 6-8 GB es suficiente.
- Cabe en GPU consumer: sí, por su tamaño de 1,73B parámetros; también en telefonía y portátiles según la model card.
- Opciones de despliegue: transformers (librería declarada); otros runners como vLLM, llama.cpp, Ollama o TGI no aparecen en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Base | 1,73B | 256K | Sin benchmarks publicados en la información disponible | lfm1.0 (other) | Hugging Face, transformers |
| LFM3-1.7B (ajustado) | no disponible | no disponible | no disponible | lfm1.0 | Hugging Face |
| Alternativas de ~1-2B de otros autores | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

No se dispone de datos suficientes de modelos comparables para una tabla cuantitativa.

## Limitaciones y advertencias

- Es un checkpoint base preentrenado: no está alineado ni ajustado para instrucciones, por lo que no debe usarse directamente como asistente conversacional.
- Riesgo de alucinación: inherente a un modelo preentrenado sin postentrenamiento documentado; no hay datos de evaluación.
- Sesgos conocidos: no disponible; dependen de los datos de preentrenamiento, sin composición detallada publicada.
- Limitaciones de idioma y contexto: con 17 idiomas declarados, el rendimiento por idioma no está evaluado; el contexto de 256K deriva del mid-training, sin evidencia de calidad en los extremos.
- Licencia lfm1.0 (etiquetada "other"): posee restricciones específicas que deben revisarse antes de uso comercial; no se detallan en la información disponible.
- Producción: no hay benchmarks, tasas de alucinación ni requisitos de latencia publicados; cualquier despliegue debería ir precedido de evaluación propia.
- No incluye capacidades de visión, audio ni tool calling listo para producción; estas requieren ajuste posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Modelo ajustado LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Colección LFM3: https://huggingface.co/collections/LiquidAI/lfm3
- Blog de lanzamiento: https://www.liquid.ai/blog/lfm3
- Documentación: https://docs.liquid.ai/lfm/getting-started/welcome
- Consola/API: https://console.liquid.ai/dashboard
- Playground: https://playground.liquid.ai/
- Referencia arXiv declarada en los tags del Hub: arxiv:2612.00514 (sin URL completada en la información disponible)
