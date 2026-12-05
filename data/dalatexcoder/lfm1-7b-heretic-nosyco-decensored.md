# dalatexcoder/LFM1.7B-heretic-nosyco-decensored

## Resumen

LFM1.7B-heretic-nosyco-decensored es un ajuste fino del modelo LFM3-1.7B de Liquid AI, desarrollado por el usuario dalatexcoder. Se trata de una variante "decensored" (también etiquetada como "abliterated" y "heretic") del modelo base, a la que además se le ha aplicado un proceso de reducción de sicofancia ("nosyco"). El modelo parte de dalatexcoder/LFM3-1.7B-heretic-ara, que a su vez deriva del LFM3-1.7B original de Liquid AI.

El modelo conserva la arquitectura LFM3 (Liquid Foundation Model 3) de Liquid AI, una familia de modelos diseñados para despliegue en el edge (dispositivos con recursos limitados). Con 1.728.801.536 parámetros totales, está pensado para ejecutarse en hardware modesto, incluyendo portátiles y dispositivos de consumo. El ajuste fino se realizó en un Apple M4 durante aproximadamente 6 horas y 40 minutos, según la model card.

La relevancia de esta variante radica en dos modificaciones concretas: la eliminación de los mecanismos de rechazo y censura del modelo base (decensoring/abliteration) y la reducción de la sicofancia, es decir, la tendencia del modelo a dar la razón al usuario aunque esté equivocado. El resultado es un modelo que responde de forma más directa y honesta, sin las restricciones de seguridad del original, lo que lo hace adecuado para investigación sobre alineación y para aplicaciones donde se requiere franqueza sin filtros, pero con riesgos evidentes de contenido dañino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (Liquid Foundation Model 3), transformer con custom_code |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (other) |
| Formato de pesos | safetensors |
| Tamano del repo | 3.5 GB |
| Libreria | transformers |
| Modelo base | dalatexcoder/LFM3-1.7B-heretic-ara |
| Hardware de entrenamiento | Apple M4 |
| Horas de entrenamiento | ~6,67 h |

## Arquitectura y entrenamiento

La arquitectura subyacente es LFM3 de Liquid AI, una familia de modelos disenada para inferencia en el edge. La model card remite explicitamente a LiquidAI/LFM3-1.7B para los detalles arquitectonicos, y no proporciona informacion adicional sobre la composicion del dataset de entrenamiento original ni sobre el numero de tokens utilizados.

El proceso de ajuste fino realizado por dalatexcoder consistio en dos etapas sobre el modelo base: primero una variante "heretic-ara" (decensored/abliterated) y despues una reduccion de sicofancia ("nosyco"). No se detallan en la model card los hiperparametros de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas como RLHF o DPO. El entrenamiento se llevo a cabo en un Apple M4 durante aproximadamente 6 horas y 40 minutos, lo que sugiere un ajuste ligero (probablemente LoRA o similar) dado el tamano del modelo.

## Capacidades

- Generacion de texto conversacional en 17 idiomas (ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol, vietnamita, tailandes, indonesio, hindi, ruso, polaco y arabe).
- Respuestas sin censura ni rechazos ante consultas que el modelo base rechazaria, gracias al proceso de decensoring.
- Reduccion de la sicofancia: menor tendencia a validar afirmaciones incorrectas del usuario.
- Generacion de texto general y conversacion multi-turno.
- Capacidades de razonamiento y codigo: no confirmadas explicitamente en la informacion disponible; dependen del modelo base LFM3-1.7B.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y sicofancia: el modelo permite estudiar como un ajuste fino reduce la tendencia a adular al usuario, comparando respuestas con el modelo base en escenarios donde el usuario afirma algo incorrecto.
- Investigacion sobre decensoring y abliteration: util para analizar que comportamientos de seguridad se eliminan y como afecta al rendimiento general, en entornos controlados de laboratorio.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido narrativo que el modelo base rechazaria por politicas de contenido, en contextos donde el usuario asume la responsabilidad del material generado.
- Despliegue en edge: con 1,7 mil millones de parametros, cabe en dispositivos de consumo y portatiles, permitiendo inferencia local sin conexion en aplicaciones de escritorio.
- Prototipado rapido de asistentes conversacionales: su tamano reducido permite iterar rapidamente en local con transformers antes de escalar a modelos mayores.
- Evaluacion comparativa de variantes: sirve como punto de referencia en estudios que comparan modelos censurados frente a decensored en tareas de utilidad y seguridad.
- Traduccion y conversacion multilingue: cobertura de 17 idiomas para tareas basicas de generacion de texto en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,5 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa de 4-6 GB en total).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,8-2,5 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 1-1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090); para cuantizacion 4 bits, GPUs con 4 GB o incluso CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 6 GB o mas en FP16, y en GPUs de 4 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria nativa, requiere custom_code), potencialmente llama.cpp/Ollama si se generan pesos GGUF (no confirmado), vLLM y TGI (compatibilidad no confirmada con la arquitectura LFM3).
- Latencia y throughput: no disponible en la informacion proporcionada.
- El propio autor entreno el ajuste en un Apple M4, lo que confirma viabilidad en hardware de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LFM1.7B-heretic-nosyco-decensored | 1,73 B | no disponible | lfm1.0 | Variante decensored y sin sicofancia |
| LiquidAI/LFM3-1.7B | 1,73 B | no disponible | lfm1.0 | Modelo base original, con censura y alineacion |
| dalatexcoder/LFM3-1.7B-heretic-ara | 1,73 B | no disponible | lfm1.0 | Variante decensored previa, sin reduccion de sicofancia |
| Qwen2.5-1.5B | 1,54 B | 32.768 | Apache 2.0 | Alternativa de tamano similar, con licencia permisiva |

## Limitaciones y advertencias

- El modelo es explicitamente decensored y "puede generar contenido danino", segun advierte el propio autor. No debe desplegarse en produccion orientada a usuarios sin filtros adicionales.
- Riesgo elevado de alucinacion: al ser un modelo de 1,7 B parametros y haber sido modificado para reducir la sicofancia, puede generar afirmaciones erroneas con mayor confianza.
- La reduccion de sicofancia puede traducirse en respuestas mas bruscas o menos cooperativas en contextos donde la validacion del usuario es deseable.
- La licencia lfm1.0 ("other") impone restricciones que deben revisarse antes de cualquier uso comercial; no es una licencia permisiva tipo Apache o MIT.
- No se documentan los datos de entrenamiento del ajuste fino, lo que impide evaluar sesgos introducidos.
- Cobertura multilingue declarada de 17 idiomas, pero sin datos de rendimiento por idioma; la calidad en idiomas distintos del ingles no esta verificada.
- Longitud de contexto no documentada, lo que limita la planificacion de aplicaciones con ventanas largas.
- El proceso de abliteration puede degradar capacidades generales (razonamiento, codigo) respecto al modelo base; no hay benchmarks que lo confirmen o desmientan.
- Uso no recomendado en atencion al cliente, educacion o cualquier aplicacion donde el contenido generado pueda causar dano sin supervision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dalatexcoder/LFM1.7B-heretic-nosyco-decensored
- Modelo base del ajuste: https://huggingface.co/dalatexcoder/LFM3-1.7B-heretic-ara
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-1.7B
- Paper de referencia sobre impacto ambiental (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
