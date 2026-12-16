# LiamCarter/Llama-3-8B-LLM-Pruner-50pct-20261211

## Resumen

Llama-3-8B-LLM-Pruner-50pct-20261211 es una versión podada del modelo base meta-llama/Meta-Llama-3-8B, publicada por el usuario LiamCarter en Hugging Face. Se trata de un checkpoint experimental generado mediante poda estructurada con la herramienta LLM-Pruner, aplicando una tasa nominal del 50 % sobre la arquitectura original de Llama 3 8B. El proceso de poda se registró el 11 de diciembre de 2026 y tardó 32 segundos según el log del autor.

El interés de este checkpoint es fundamentalmente metodológico: sirve como línea base reproducible para estudiar el impacto de la poda estructurada al 50 % en un transformer denso de 8 000 millones de parámetros. No se ha realizado ningún ajuste fino posterior ni conversión de precisión, por lo que los pesos exportados reflejan el estado inmediato tras la poda.

El repositorio ocupa 10,4 GB y almacena un state dict en safetensors con anchuras de atención y FFN específicas por capa. No es un modelo listo para producción: requiere reconstruir la arquitectura con las dimensiones recogidas en `meta.json` antes de cargar los pesos, y no dispone de pipeline declarado ni de métricas de evaluación publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3), podado estructuradamente con LLM-Pruner |
| Parametros totales | No disponible (tasa nominal de poda del 50 % sobre Llama 3 8B; el porcentaje real de parámetros eliminados puede diferir) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Llama 3 8B, 8 192 tokens, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible (el autor indica que no se realizó conversión de dtype) |
| Idiomas soportados | No disponible |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors (`pruned_state_dict.safetensors`), con `meta.json` y `provenance.json` |

## Arquitectura y entrenamiento

El modelo parte de Meta-Llama-3-8B, un transformer denso de tipo decoder-only con atención multi-cabeza agrupada (GQA) y FFN SwiGLU. Sobre esa base se aplica poda estructurada con LLM-Pruner, que elimina canales o neuronas de forma que las proyecciones de atención y FFN quedan con anchuras reducidas por capa. El resultado se exporta como un diccionario de tensores puro, sin objeto LLM-Pruner nativo ni conversión de precisión.

No hubo entrenamiento adicional ni ajuste fino tras la poda: el autor lo indica explícitamente ("No fine-tuning or dtype conversion was performed"). Tampoco se documentan datos de entrenamiento propios, ya que el modelo hereda los de Llama 3 8B (no detallados en la información disponible). La innovación técnica destacable es la propia metodología de poda estructurada y el formato de exportación por capas, que exige reconstruir las dimensiones desde `meta.json` antes de cargar los pesos con `strict=True`.

## Capacidades

- Generación de texto heredada de Llama 3 8B, aunque degradada por la poda del 50 % (sin evaluación publicada).
- Razonamiento y matemáticas: capacidades esperables de Llama 3 8B, no verificadas tras la poda.
- Generación de código: capacidades esperables de Llama 3 8B, no verificadas tras la poda.
- Tool calling / function calling: no confirmado en la model card.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Línea base de investigación en poda estructurada: el checkpoint permite reproducir y comparar el efecto de LLM-Pruner al 50 % frente a otros métodos (SparseGPT, Wanda, ShortGPT) sobre el mismo modelo base, usando `meta.json` para reconstruir la arquitectura.
- Estudio de degradación por capa: al conservar anchuras específicas por capa, permite analizar qué proyecciones de atención y FFN son más sensibles a la poda y calibrar tasas de poda más conservadoras.
- Benchmark de pipelines de compresión: sirve para validar herramientas de carga y reconstrucción (por ejemplo, `rebuild_from_meta` de GRASPrune) antes de aplicar el flujo a modelos mayores.
- Experimentos de recuperación tras poda: punto de partida para probar ajuste fino de recuperación (LoRA, QLoRA) y medir cuánta capacidad se recupera respecto al Llama 3 8B original.
- Docencia y divulgación técnica: ejemplo práctico de poda estructurada con trazabilidad completa (`provenance.json`, timestamps, log de ejecución) para explicar el impacto de la compresión en modelos de 8B.
- Evaluación de requisitos de memoria: al reducir el tamaño del state dict a 10,4 GB, permite medir el ahorro de VRAM y comparar latencias frente al modelo original en GPUs consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, el state dict ocupa 10,4 GB en safetensors (probablemente fp16/bf16), por lo que la inferencia en media precisión requeriría del orden de 12-16 GB de VRAM sumando activaciones y KV cache; en cuantización de 4 bits podría bajar a 5-7 GB, aunque el autor no ha publicado cuantizaciones.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPUs con 16 GB o más (RTX 4090, A100 40GB, H100) en media precisión; en consumer de 8-12 GB requeriría cuantización.
- Cabe en consumer GPU: probablemente sí en RTX 4090 (24 GB) sin cuantizar; en GPUs de 8-12 GB solo con cuantización, no publicada.
- Opciones de despliegue: no hay pipeline declarado. La carga requiere reconstruir la arquitectura desde `meta.json` (función `rebuild_from_meta` de GRASPrune) y cargar `pruned_state_dict.safetensors` con `strict=True`; un loader estándar de Transformers no puede inferir las formas. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiamCarter/Llama-3-8B-LLM-Pruner-50pct-20261211 | No disponible (50 % nominal sobre 8B) | No disponible | Sin benchmarks publicados | llama3 | Hugging Face, 0 descargas, 0 likes |
| meta-llama/Meta-Llama-3-8B | 8 000 M | 8 192 tokens | Benchmarks oficiales publicados por Meta | llama3 | Hugging Face, modelo oficial |
| Otros checkpoints podados de Llama 3 8B (LLM-Pruner, SparseGPT, Wanda) | Variable según tasa | 8 192 tokens (heredado) | Variable, según método | llama3 | Repositorios comunitarios en Hugging Face |

## Limitaciones y advertencias

- La poda del 50 % degrada previsiblemente la calidad del modelo; no hay evaluación publicada que cuantifique la pérdida.
- El porcentaje del 50 % es la configuración nominal solicitada al método y puede diferir de la fracción real de parámetros eliminados, según advierte el propio autor.
- No es un checkpoint listo para producción: exige reconstruir la arquitectura desde `meta.json` y no funciona con loaders estándar de Transformers.
- No se ha realizado ajuste fino de recuperación ni conversión de precisión.
- Licencia llama3: restricciones de uso comercial y obligaciones de la Llama 3 Community License (incluida la política de uso aceptable en `USE_POLICY.md`).
- Sin datos de idiomas soportados ni de sesgos; hereda los sesgos de Llama 3 8B y los posibles artefactos de la poda.
- Riesgo de alucinación no evaluado; la poda puede incrementarlo.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni mantenimiento confirmado.
- El pipeline no está declarado y no se documentan cuantizaciones (GGUF, AWQ, GPTQ), lo que limita su despliegue en entornos de producción.

## Enlaces

- Hugging Face: https://huggingface.co/LiamCarter/Llama-3-8B-LLM-Pruner-50pct-20261211
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Ficheros del repositorio: `meta.json`, `provenance.json`, `pruned_state_dict.safetensors`, `LICENSE`, `Notice`, `USE_POLICY.md` (en la raíz del repositorio de Hugging Face)
- Repositorio de LLM-Pruner: no disponible en la información proporcionada
- Paper de LLM-Pruner: no disponible en la información proporcionada
- Blog o demo: no disponibles en la información proporcionada
