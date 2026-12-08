# komeijishiki/Qwen4-35B-N20B-A3B-Uncensored-EXL3-SC-4.22bpw-H8-V8-NG8

## Resumen

Este repositorio contiene una cuantización EXL3 del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) multimodal desarrollado originalmente por el equipo Qwen de Alibaba. La versión aquí publicada, obra del usuario komeijishiki, aplica primero una abliteración ortogonal de la dirección de rechazo y después una cuantización de alta precisión con ExLlamaV3, empleando una receta personalizada que combina un dataset de autocalibración en chino con Hessianos ponderados por afinidad de expertos (MoE Affinity-Weighted Hessians, `-mae 0.01`). El resultado es un modelo de 10.516.133.504 parámetros reales en safetensors, con el decodificador de texto promediando 4,22 bits por peso (bpw) y capas de atención, cabeza de salida y visión en 8 bits.

El modelo base Qwen4-35B-A3B combina un MoE de 35B parámetros con un módulo N-gram de 20B, lo que da nombre al sufijo "N20B-A3B". Está diseñado para tareas de texto e imagen-a-texto (pipeline `image-text-to-text`), con soporte para inglés y chino. La versión cuantizada busca reducir el peso del modelo hasta unos 41,9 GB de repositorio manteniendo una fidelidad alta respecto al BF16 original, lo que permite desplegarlo en GPUs de gama alta de consumo y profesional con suficiente VRAM.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una cuantización EXL3 de receta agresiva pero con capas críticas en 8 bits, una abliteración que elimina los mecanismos de rechazo del modelo base, y un enfoque multimodal (visión) dentro de un MoE. Esto lo hace interesante para investigadores que necesitan un modelo sin censura para estudios de alineación, y para desarrolladores que quieren exprimir un MoE multimodal en hardware limitado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con atención híbrida GDN/QSA y módulo N-gram |
| Parámetros totales | 10.516.133.504 (según safetensors del repo cuantizado) |
| Parámetros activos | No disponible (el nombre indica A3B, es decir, ~3B activos en el modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | EXL3 (ExLlamaV3) a 4,22 bpw en el decodificador de texto; cabeza, visión y N-gram a 8 bits; MTP a 6 bits |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con un backbone de texto y un módulo de visión, más un componente N-gram de 20B parámetros que da soporte a la generación y probablemente a la decodificación especulativa o al modelado de secuencias largas. La arquitectura de atención es híbrida, combinando capas GDN (Gated Delta Network, un tipo de atención lineal) con capas QSA (atención estándar con softmax), según se deduce de la model card. El modelo original se distribuye en BF16 y fue entrenado por el equipo Qwen; no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La versión de este repositorio añade dos procesos sobre el checkpoint BF16 oficial. Primero, una abliteración ortogonal que proyecta fuera del espacio de pesos la dirección de rechazo, eliminando la tendencia del modelo a negarse a responder ciertas peticiones. Segundo, una cuantización EXL3 con receta personalizada: el decodificador de texto se cuantiza a 4,22 bpw de media (excluyendo `lm_head`), mientras que las capas de atención, la cabeza de salida, el módulo de visión y el N-gram se mantienen en 8 bits, y el módulo MTP (multi-token prediction) en 6 bits. La calibración usa un dataset de autocalibración (SC) en chino centrado en conversación cotidiana, acertijos y escritura creativa, y aplica Hessianos ponderados por afinidad de expertos con `-mae 0.01`, calibrando cada experto de forma independiente. Esta innovación busca preservar la calidad de los expertos menos activos, que en una cuantización MoE ingenua suelen degradarse.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Comprensión de imágenes y respuesta texto-a-imagen (pipeline `image-text-to-text`), gracias al módulo de visión conservado en 8 bits.
- Razonamiento y resolución de acertijos, reforzado por el dataset de calibración centrado en brain teasers.
- Escritura creativa, incluyendo narrativa y composición libre.
- Modo sin censura (abliterated): el modelo no aplica los mecanismos de rechazo del base, por lo que responde a peticiones que el original declinaría.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a inglés y chino según los tags del repo.
- Posible decodificación especulativa o multi-token prediction gracias al módulo MTP en 6 bits y al N-gram de 8 bits, aunque la model card no detalla su uso en inferencia.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo abliterated permite estudiar cómo se comporta un MoE multimodal cuando se elimina la dirección de rechazo, comparando respuestas con el base Qwen4-35B-A3B en experimentos controlados.
- Generación creativa sin restricciones: escritores e investigadores pueden usar el modelo para narrativa, guiones o poesía donde el base aplicaría filtros, aprovechando la calibración en escritura creativa.
- Análisis de imágenes en chino e inglés: al conservar el módulo de visión en 8 bits, se puede usar para descripción de imágenes, OCR semántico o respuesta a preguntas visuales en ambos idiomas.
- Despliegue en hardware de consumo de gama alta: con 4,22 bpw y ~10,5B parámetros reales, el modelo cabe en GPUs con 24-48 GB de VRAM usando ExLlamaV3, lo que permite ejecutar un MoE multimodal en una RTX 4090 o A6000.
- Evaluación de recetas de cuantización: sirve como caso de estudio para medir el impacto de los Hessianos ponderados por afinidad de expertos frente a cuantizaciones MoE estándar, comparando perplejidad y calidad de generación.
- Prototipado de asistentes conversacionales bilingües: para equipos que necesitan un modelo conversacional en inglés y chino con contexto largo y visión, sin las restricciones de contenido del base, en fases de investigación y desarrollo.
- Experimentos de decodificación especulativa: el módulo MTP en 6 bits y el N-gram en 8 bits permiten probar técnicas de aceleración de inferencia en ExLlamaV3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 41,9 GB en safetensors; con overhead de ExLlamaV3 y caché KV, se recomienda al menos 48 GB de VRAM para contexto largo, y unos 44-46 GB para contexto corto.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX A6000 48 GB, RTX 6000 Ada 48 GB. En GPUs de 24 GB (RTX 4090, 3090) no cabe el modelo completo en una sola tarjeta; sería necesario repartir entre varias GPUs o reducir contexto.
- ¿Cabe en consumer GPU? En una sola RTX 4090 de 24 GB no cabe. En configuraciones multi-GPU (2× RTX 4090 con 48 GB combinados) sí es viable con ExLlamaV3, aunque el reparto entre tarjetas añade latencia.
- Opciones de despliegue: ExLlamaV3 (librería nativa del repo), con servidor compatible con la API de OpenAI si se usa el backend de ExLlama. No es compatible con llama.cpp, Ollama ni vLLM en su formato EXL3 actual.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-N20B-A3B-Uncensored-EXL3-SC-4.22bpw (este) | 10,5B reales (MoE 35B + N-gram 20B) | No disponible | Apache 2.0 | EXL3 safetensors | Abliterated, multimodal, cuantización 4,22 bpw |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE + 20B N-gram | No disponible | Apache 2.0 | BF16 safetensors | Modelo original con censura y sin cuantizar |
| Otras cuantizaciones EXL3 del mismo base | Similar | No disponible | Apache 2.0 | EXL3 | Sin abliteración ni receta SC personalizada |

No se dispone de datos de benchmarks para comparar el rendimiento relativo entre estas variantes.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido dañino, ilegal o éticamente problemático; no es apto para aplicaciones de producción orientadas al público sin moderación externa.
- Riesgo de alucinación inherente al modelo base y potencialmente agravado por la cuantización a 4,22 bpw en el decodificador de texto.
- Idiomas limitados a inglés y chino; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad ni la seguridad del modelo abliterated; el uso comercial conlleva responsabilidad legal sobre el contenido generado.
- El formato EXL3 solo es compatible con ExLlamaV3; no se puede cargar en llama.cpp, Ollama o vLLM, lo que limita las opciones de despliegue.
- El contexto máximo no está documentado en la información disponible, lo que impide planificar aplicaciones con ventanas largas.
- La calibración se hizo con un dataset en chino centrado en conversación y creatividad, por lo que la calidad en tareas técnicas o de código podría degradarse más que en el base.
- El modelo tiene 393 descargas y 10 likes en el momento de la ficha; es una publicación reciente (diciembre de 2026) sin validación comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/komeijishiki/Qwen4-35B-N20B-A3B-Uncensored-EXL3-SC-4.22bpw-H8-V8-NG8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- ExLlamaV3 (librería de inferencia): no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada
