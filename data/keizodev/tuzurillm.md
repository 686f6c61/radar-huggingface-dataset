# keizodev/tuzurillm

## Resumen

TuzuriLM 140M es un modelo de lenguaje experimental de tipo decoder-only, desarrollado por el usuario keizodev, especializado en diálogo en japonés. Se trata de un modelo pequeño, de aproximadamente 138,4 millones de parámetros, entrenado desde cero (no es un fine-tune de un modelo existente) y posteriormente ajustado mediante SFT sobre cuatro conjuntos de datos públicos de conversación en japonés. Su relevancia es fundamentalmente investigadora: sirve como artefacto de referencia para estudiar el entrenamiento de modelos conversacionales pequeños en japonés y la cadena de procedencia de datos.

La arquitectura es un transformer decoder-only clásico con 16 capas, tamaño oculto de 768, 12 cabezas de atención, FFN de 2.048 con SwiGLU, RMSNorm, RoPE y weight tying entre embeddings de entrada y salida. El contexto arquitectónico es de 2.048 tokens, aunque el ajuste SFT se realizó con una longitud máxima de 384 tokens. El vocabulario es de 32.768 tokens con tokenizador SentencePiece.

El modelo se distribuye en formato PyTorch nativo con pesos safetensors en float32, y no está integrado en `transformers.AutoModelForCausalLM`, lo que implica que requiere cargar la implementación incluida en el repositorio. El autor lo describe explícitamente como un artefacto experimental de investigación, no como un asistente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `TuzuriDecoderOnly` (transformer decoder-only) |
| Parametros totales | 138.437.376 (~138,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (arquitectura); 384 tokens en SFT |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | no disponible |
| Formato de pesos | safetensors (float32), checkpoint de reanudacion `.pt` |
| Capas transformer | 16 |
| Tamano oculto | 768 |
| Cabezas de atencion | 12 |
| Tamano FFN | 2.048 (SwiGLU) |
| Vocabulario | 32.768 |
| Tokenizador | SentencePiece (`tokenizer_v4.model`) |
| Codificacion posicional | RoPE (`rope_theta = 10000.0`) |
| Normalizacion | RMSNorm |
| Embeddings | pesos compartidos (weight tying) |
| Framework | PyTorch (no integrado en `transformers`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only estándar con 16 capas, 768 dimensiones ocultas, 12 cabezas de atención y una FFN de 2.048 unidades con activación SwiGLU. Usa RMSNorm para normalización, RoPE con `rope_theta = 10000.0` para codificación posicional, y comparte pesos entre los embeddings de entrada y la cabeza de salida (weight tying). El objetivo de entrenamiento es predicción autorregresiva del siguiente token. Los pesos se almacenan en float32.

El checkpoint base se entrenó desde cero con pesos inicializados aleatoriamente. Posteriormente se realizó un epoch de SFT conversacional en japonés: 5.000 pasos de optimizador con learning rate máximo de 3e-6, longitud máxima de secuencia de 384 tokens y autocast FP16. La mezcla de datos SFT contiene 110.000 conversaciones filtradas (80.000 de entrenamiento, 4.000 de validación, 4.000 de test en turnos de asistente) procedentes de cuatro datasets Apache-2.0: `kunishou/oasst1-chat-44k-ja` (25.000 registros), `kunishou/oasst2-chat-68k-ja` (35.000), `shisa-ai/shisa-v2.1-sharegpt` (30.000) y `OysterCoreAI/SFT-General-Japanese-60K` (20.000). El filtrado incluyó comprobaciones de ratio de japonés, eliminación de PII y secretos, filtrado de peticiones inseguras, deduplicación exacta y aproximada, y balanceo por categorías. Los detalles de selección y revisión se documentan en `reports/hf_dataset_sources.json`, `reports/dataset_audit.json` y `reports/DATA_ATTRIBUTION.md`.

## Capacidades

- Generación de texto autorregresiva en japonés con estilo conversacional.
- Diálogo multi-turno en japonés, entrenado específicamente sobre datos de conversación (OASST1, OASST2, ShareGPT y SFT general).
- Respuesta a instrucciones en japonés dentro de los límites del ajuste SFT.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al japonés; no se declaran otros idiomas.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.
- No se documenta plantilla de chat ni prompt template exacto usado durante el SFT.

## Casos de uso

- Investigación sobre entrenamiento de modelos conversacionales pequeños en japonés: el repositorio incluye informes de procedencia de datos, auditoría y evaluación, lo que permite reproducir y auditar la cadena de entrenamiento.
- Estudio de técnicas de filtrado y balanceo de datos: los informes `dataset_audit.json` y `DATA_ATTRIBUTION.md` documentan reglas de selección por fuente, útiles para experimentos de curación de datasets.
- Referencia para comparativas de modelos pequeños: con 138,4 M de parámetros y contexto de 2.048 tokens, sirve como línea base en experimentos controlados frente a otros modelos japoneses del mismo orden de magnitud.
- Docencia y formación: su tamaño reducido (654 MB en float32) permite ejecutarlo en entornos con recursos limitados para demostrar el ciclo completo de entrenamiento SFT.
- Pruebas de integración de cargadores safetensors: el repositorio incluye `load_safetensors_example.py` con carga verificada `strict=True`, útil para validar pipelines de carga de pesos personalizados.
- Análisis de fallos de generación: los ejemplos de smoke test incluidos documentan problemas de repetición, útiles para estudiar modos de fallo en modelos pequeños.
- Prototipado de diálogo en japonés en entornos de investigación donde no se requiere calidad de producción.

## Benchmarks y rendimiento

El autor solo publica una comparación interna de pérdida de entropía cruzada a nivel de token sobre 4.000 turnos de asistente en holdout:

| Metrica | Baseline | Tras SFT adicional |
|---|---:|---:|
| Validation loss | 2,86471 | 2,83758 |
| Test loss | 2,82015 | 2,79254 |

La diferencia en test loss es de −0,02761. El propio autor advierte que se trata de una evaluación interna pequeña, no un benchmark general, y que una menor pérdida de token no demuestra por sí sola mejor seguimiento de instrucciones, precisión factual o calidad conversacional.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,65 GB solo para pesos, más memoria para activaciones y KV cache; en la práctica, menos de 2 GB para secuencias cortas.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: sí, en tarjetas con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.), e incluso en CPU para secuencias cortas.
- Opciones de despliegue: no hay integración con vLLM, TGI, llama.cpp ni Ollama; el despliegue requiere PyTorch nativo con la implementación `trainer.py` y el tokenizador SentencePiece incluidos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Integracion |
|---|---:|---|---|---|
| TuzuriLM 140M (este) | ~138,4 M | 2.048 (384 en SFT) | no disponible | PyTorch nativo, sin `transformers` |
| Modelos japoneses pequeños tipo GPT-2 small / tiny | ~100-150 M | variable | variable | `transformers` habitual |
| Modelos SFT japoneses de tamano medio | cientos de millones a miles de millones | variable | variable | `transformers` habitual |

No se dispone de datos de benchmarks comparativos publicados en la información proporcionada que permitan una comparación cuantitativa rigurosa con alternativas concretas. La comparativa anterior es orientativa por categoría y tamano.

## Limitaciones y advertencias

- Modelo explícitamente experimental: el autor lo describe como artefacto de investigación, no como asistente de producción.
- Los ejemplos de smoke test incluidos muestran problemas de repetición y otros fallos de generación.
- Contexto efectivo limitado a 384 tokens en el ajuste SFT, muy por debajo de los 2.048 tokens que soporta la arquitectura.
- Solo japonés; no se declaran capacidades multilingües.
- No hay plantilla de chat ni prompt template documentados, lo que dificulta reproducir el comportamiento conversacional exacto.
- Riesgo de alucinación elevado por el tamano reducido del modelo y la ausencia de benchmarks de precisión factual.
- Sesgos potenciales heredados de los datasets de conversación utilizados (OASST1, OASST2, ShareGPT y SFT general en japonés), no evaluados por el autor.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- No integrado en `transformers`; requiere cargar la implementación incluida, lo que complica su integración en pipelines estándar.
- Los targets de entrenamiento provienen de conversaciones upstream y no fueron autorados por el modelo; conviene revisar las licencias de cada dataset antes de redistribuir datos derivados.
- El checkpoint de reanudación completo ocupa 1,76 GB adicionales; el repo total es de 3,1 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keizodev/tuzurillm
- Página del proyecto y demo: https://llmresearch.site
- Dataset `kunishou/oasst1-chat-44k-ja`: https://huggingface.co/datasets/kunishou/oasst1-chat-44k-ja
- Dataset `kunishou/oasst2-chat-68k-ja`: https://huggingface.co/datasets/kunishou/oasst2-chat-68k-ja
- Dataset `shisa-ai/shisa-v2.1-sharegpt`: https://huggingface.co/datasets/shisa-ai/shisa-v2.1-sharegpt
- Dataset `OysterCoreAI/SFT-General-Japanese-60K`: https://huggingface.co/datasets/OysterCoreAI/SFT-General-Japanese-60K
