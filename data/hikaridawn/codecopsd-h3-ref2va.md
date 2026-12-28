# HikariDawn/CodecOPSD-H3-Ref2VA

## Resumen
CodecOPSD-H3-Ref2VA es un adaptador LoRA publicado por HikariDawn que acelera la generación de vídeo condicionada por referencias sobre el modelo base MiniMax-H3 Ref2VA de MiniMaxAI. El problema que ataca es el coste creciente de tokens de los generadores secuenciales: cada imagen o vídeo de referencia se añade a la secuencia de entrada, de modo que el coste de atención crece de forma abrupta al acumular referencias. La propuesta, denominada CodecOPSD, elimina tokens de condición redundantes mediante un códec de vídeo y entrena el LoRA sobre los tokens conservados con auto-destilación on-policy.

La relevancia práctica está en la reducción de cómputo: según la evaluación V1.0 del autor, el adaptador descarta en torno al 70 % de los tokens de condición en MiniMax-H3 Ref2VA con calidad casi sin cambios, acelera el denoising 1,87x y hasta 8,4x con más condiciones (tres vídeos de referencia, referencias de mayor resolución, más fotogramas y mayor tasa de descarte). En MiniMax-H3-Image elimina cerca del 65 % de los tokens de referencia y acelera el denoising unas 2x. El repo pesa 10,9 GB y es un adaptador (no un modelo completo), por lo que requiere cargar el modelo base.

Los detalles de arquitectura del base (transformer de difusión, número exacto de parámetros y longitud de contexto) no están disponibles en la información proporcionada; el adaptador es un LoRA de destilación con poda de tokens por códec, entrenado sobre MiniMax-H3. La variante V1.5 citada se entrenó conjuntamente en audio y vídeo con Pika H3 Flex, con mayor mezcla de anime, acción real y gameplay.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre MiniMax-H3 Ref2VA (adapter de difusión imagen-texto-a-vídeo, no disponible la arquitectura interna del base) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base no se cuantifica en la ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | minimax-h3-community-license-agreement (other) |
| Formato de pesos | No disponible (repo de 10,9 GB; librería minimax-h3) |
| Modelo base | MiniMaxAI/MiniMax-H3 (relación adapter) |
| Pipeline | image-text-to-video |
| Tarea | Reference-to-video generation |
| Tamaño del repo | 10,9 GB |
| Descargas / likes | 75.694 / 257 |
| Creado / actualizado | 2026-11-23 / 2026-12-27 |

## Arquitectura y entrenamiento
El adaptador está diseñado para modelos generadores secuenciales como MiniMax-H3 Ref2VA, MiniMax-H3-Image, Qwen-Image 2.1 y FLUX 3 Image Klein. En estos sistemas, cada imagen o vídeo de referencia se concatena a la secuencia de tokens de entrada, por lo que el coste de atención crece de forma acusada al añadir referencias o aumentar resolución y fotogramas. CodecOPSD aplica una poda de tokens de condición basada en un códec de vídeo: se seleccionan los tokens conservados y se descarta el resto (en el ejemplo del autor se reportan descartes del 53 % al 70 % por referencia, incluidos segmentos de greybox y de identidad).

Sobre esos tokens conservados se entrena un LoRA de destilación on-policy (on-policy self-distillation), de modo que el estudiante se ajusta con las salidas del propio profesor, no solo con datos fijos. En la variante V1.5 el LoRA se entrenó de forma conjunta en audio y vídeo con Pika H3 Flex y una mezcla más amplia de anime, acción real y gameplay. El autor reporta 1,87x de aceleración del denoising en V1.0 y hasta 8,4x con más condiciones. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades
- Generación de vídeo condicionada por referencias (reference-to-video) sobre MiniMax-H3 Ref2VA.
- Generación de vídeo con condiciones mixtas: imágenes de identidad de personajes, escenas y vídeos de referencia en greybox.
- Poda de tokens por códec que reduce la longitud de condición (reportada en un 53 %–70 % por referencia en ejemplos del autor).
- Aceleración del denoising del modelo base, 1,87x en V1.0 y hasta 8,4x con condiciones adicionales.
- Generación de audio en la variante V1.5 (entrenada conjuntamente en audio y vídeo).
- Tarea complementaria de reference-to-image en la variante CodecOPSD-H3-Image (repo separado).
- No se reporta soporte de tool calling, agentes ni modo de razonamiento explícito para este adaptador.
- Idiomas soportados: inglés en los prompts; no se detallan capacidades multilingües.

## Casos de uso
- Producción de vídeo con personajes consistentes a partir de varias imágenes de identidad: el LoRA permite mantener referencias múltiples sin que el coste de tokens explote, gracias a la poda del 53 %–65 % de un mech/monster en el ejemplo del autor.
- Generación de piezas largas en varios segmentos: como en el relato corto "Robot versus Monster" (768×1344, 737 fotogramas, 279.552 → 90.396 tokens, −68 %; denoising 348 s en 1x B200), se puede encadenar la generación de varios planos con las mismas referencias compartidas.
- Flujos de previsualización con greybox: la poda de vídeos de greybox (hasta −70 % en el ejemplo) facilita iterar sobre la composición antes de un render de mayor calidad.
- Producción acelerada en entornos con GPU de gama alta: los 1,87x a 8,4x de aceleración permiten reducir el tiempo de denoising en B200 y GPU de categoría datacenter.
- Prototipado de vídeo publicitario y de producto con referencias de escena e identidad, generando clips cortos sin coste creciente por cada referencia añadida.
- Investigación en destilación on-policy y poda de tokens: el repo sirve como referencia reproducible para aplicar CodecOPSD a otros modelos (MiniMax-H3-Image, Qwen-Image 2.1, FLUX 3 Image Klein en preparación).
- Generación de piezas con audio en la variante V1.5, al estar entrenada conjuntamente en audio y vídeo.

## Benchmarks y rendimiento
| Metrica | Valor |
|---|---|
| Tasa de descarte de tokens (MiniMax-H3 Ref2VA, V1.0) | ~70 % |
| Aceleracion del denoising (V1.0, condiciones estandar) | 1,87x |
| Aceleracion del denoising (hasta 3 refs, más resolución, más frames, mayor dropout) | 8,4x |
| Tasa de descarte en MiniMax-H3-Image | ~65 % |
| Aceleracion del denoising en MiniMax-H3-Image | ~2x |
| Ejemplo "Robot versus Monster" | 768x1344, 737 frames, 279.552 → 90.396 tokens (−68 %), 348 s de denoising en 1x B200 |
| MMLU / HumanEval / GSM8K | No aplica (modelo de generación de vídeo) |

No se han publicado en la información disponible resultados de benchmarks estándar (FVD, VBench, etc.) ni comparativas numéricas con otros adaptadores.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; depende del modelo base MiniMax-H3 y de la resolución/fotogramas, no puede inferirse del LoRA (repo de adaptador de 10,9 GB).
- El único dato concreto de hardware en la información es la ejecución del ejemplo corto en 1x B200 (348 s de denoising para 737 fotogramas a 768x1344).
- No hay datos publicados sobre si el pipeline completo cabe en GPU consumer (RTX 4090, etc.); no disponible.
- Opciones de despliegue: no se detallan en la información; el repo incluye una demo en Hugging Face Spaces (enlace abajo). Frameworks como vLLM, llama.cpp, Ollama o TGI no están confirmados para este adapter.
- Latencia y throughput: solo el informe de los 1,87x y hasta 8,4x de aceleración relativa del denoising respecto al base.

## Comparativa con modelos similares
| Modelo | Tipo | Base | Contexto | Descarte de tokens / aceleración | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CodecOPSD-H3-Ref2VA | LoRA de poda + destilación | MiniMax-H3 Ref2VA | No disponible | ~70 % tokens, 1,87x–8,4x | MiniMax-H3 Community License | HF (10,9 GB) |
| CodecOPSD-H3-Image | LoRA de poda + destilación | MiniMax-H3-Image | No disponible | ~65 % tokens, ~2x | MiniMax-H3 Community License | HF (repo separado) |
| CodecOPSD sobre Qwen-Image 2.1 | LoRA | Qwen-Image 2.1 | No disponible | "Coming soon" | No disponible | No disponible |
| CodecOPSD sobre FLUX 3 Image Klein | LoRA | FLUX 3 Image Klein | No disponible | "Coming soon" | No disponible | No disponible |
| MiniMax-H3 Ref2VA (base) | Generador secuencial | — | No disponible | Referencia (sin poda) | MiniMax-H3 Community License | HF |

No se dispone de comparativas numéricas con otros adaptadores de aceleración de vídeo.

## Limitaciones y advertencias
- Es un adaptador LoRA: no es autónomo, requiere cargar el modelo base MiniMax-H3 con la relación adapter y la librería minimax-h3.
- La poda descarta entre un 53 % y un 70 % de tokens por referencia; el autor afirma "calidad casi sin cambios", pero no se publique evaluación cuantitativa estándar (FVD/VBench) para verificar degradación.
- Sólo se declara idioma inglés; no se informa de capacidades multilingües.
- Riesgo de alucinación y artefactos en vídeo: no hay análisis publicado en la información; el modelo no está pensado para tareas de precisión factual.
- Licencia MiniMax-H3 Community License Agreement (other): hay que revisar términos de uso comercial y restricciones de redistribución antes de producción.
- El entrenamiento V1.5 (audio+vídeo con Pika H3 Flex) se describe de forma resumida y sin detalles de dataset ni de tokens; los resultados V1.5 no vienen con métricas.
- Los 8,4x de aceleración corresponden a condiciones específicas (tres vídeos de referencia, mayor resolución, más fotogramas y mayor tasa de descarte); no es un valor garantizado en todos los flujos.
- No hay información sobre cuantizaciones, VRAM mínima ni despliegue en GPU consumer.

## Enlaces
- Repo Hugging Face: https://huggingface.co/HikariDawn/CodecOPSD-H3-Ref2VA
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Variante H3-Image: https://huggingface.co/HikariDawn/CodecOPSD-H3-Image
- Modelo base H3-Image: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- GitHub: https://github.com/Kiteretsu77/CodecOPSD
- Página del proyecto: https://kiteretsu77.github.io/CodecOPSD_website/
- Paper (arXiv): https://arxiv.org/abs/2611.31184
- Demo HF Space (Ref2VA): https://huggingface.co/spaces/HikariDawn/CodecOPSD-H3-Ref2VA
- Demo HF Space (H3 Image): https://huggingface.co/spaces/HikariDawn/CodecOPSD-H3-Image
- Colección HF: https://huggingface.co/collections/HikariDawn/codecopsdopsd-6b04b49f98f5b4b68c5f7f9a
- Licencia: LICENSE en el repo de Hugging Face
