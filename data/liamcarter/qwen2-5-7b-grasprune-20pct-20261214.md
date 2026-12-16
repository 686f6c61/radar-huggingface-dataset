# LiamCarter/Qwen2.5-7B-GRASPrune-20pct-20261214

## Resumen

Qwen2.5-7B-GRASPrune-20pct-20261214 es un derivado podado estructuralmente de Qwen/Qwen2.5-7B, publicado por el usuario LiamCarter en Hugging Face. El modelo aplica la técnica GRASPrune con una tasa nominal de poda del 20 % sobre los pesos y la arquitectura del modelo base, generando un checkpoint con dimensiones de capa reducidas y metadatos por capa específicos de GRASPrune.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5-7B, pero con capas de dimensión reducida tras la poda. El repositorio ocupa 12,6 GB y se distribuye como un diccionario de estado en safetensors materializado, que requiere una utilidad externa de reconstrucción (GRASPrune) y un snapshot local del modelo base para cargarse correctamente.

Su relevancia es metodológica: sirve como línea base reproducible de poda estructurada al 20 % sobre un modelo ampliamente utilizado, útil para investigar compromisos entre eficiencia y rendimiento, aunque no se han publicado evaluaciones de calidad tras la poda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), podado estructuralmente con GRASPrune |
| Parametros totales | No disponible (derivado de Qwen2.5-7B con poda nominal del 20 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-7B) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`pruned_state_dict.safetensors`) con metadatos en `meta.json` y `provenance.json` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B, un transformer decoder-only con atención completa y RoPE, y le aplica una poda estructural mediante GRASPrune con una tasa nominal del 20 %. La poda modifica tanto los pesos como la arquitectura: las dimensiones de las capas se reducen y se registran en `meta.json`, mientras que `provenance.json` documenta la revisión exacta del modelo base utilizada. El proceso de poda se ejecutó el 14 de diciembre de 2026 entre las 22:11:22 y las 22:22:32 (hora de Pekín), con una duración de 670 segundos.

No se ha realizado un reentrenamiento o fine-tuning posterior a la poda según la información disponible: el checkpoint es el resultado directo de la poda estructural. La carga requiere el módulo Python externo GRASPrune y la utilidad `rebuild.load_pruned_model`, que lee las dimensiones de capa de `meta.json` antes de cargar los pesos podados. El tokenizador se toma del modelo base. El entorno de evaluación del autor usó Transformers 4.51.0.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen2.5-7B, sujetos a la degradación introducida por la poda del 20 %.
- Capacidad de código y matemáticas del modelo base, potencialmente reducida tras la poda.
- Soporte de tool calling y function calling heredado de Qwen2.5-7B (no verificado tras la poda).
- Capacidades multilingües del modelo base (no verificadas tras la poda).
- No se documentan capacidades especiales adicionales (modo thinking, visión, audio) en la información disponible.

## Casos de uso

- Investigación en poda estructurada: línea base reproducible para comparar métodos de poda al 20 % sobre Qwen2.5-7B, con registro de tiempos, metadatos y checksums que facilitan la replicación experimental.
- Evaluación de compromisos eficiencia-rendimiento: medir la degradación en tareas de generación, código y matemáticas frente al modelo base sin podar, usando el mismo tokenizador y pipeline de Transformers.
- Desarrollo de utilidades de reconstrucción: el repositorio sirve para probar y validar el flujo de carga con GRASPrune (`load_pruned_model`), incluyendo la lectura de dimensiones desde `meta.json`.
- Experimentos de destilación o recuperación: punto de partida para estudiar si un fine-tuning posterior recupera parte del rendimiento perdido por la poda.
- Despliegue en entornos con restricciones de memoria: al reducir dimensiones de capa, el modelo podado puede ocupar menos memoria que el base, aunque no se han publicado mediciones concretas de VRAM.
- Benchmarking de frameworks de inferencia: comparar el comportamiento de vLLM, llama.cpp o TGI con arquitecturas podadas y metadatos personalizados, verificando compatibilidad de carga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 12,6 GB en safetensors, lo que sugiere pesos en bfloat16 cercanos a ese tamaño. La poda del 20 % debería reducir el requisito respecto a Qwen2.5-7B, pero no hay mediciones publicadas.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del checkpoint (12,6 GB) es plausible que requiera GPUs con al menos 16 GB de VRAM en bfloat16, pero es una estimación no verificada.
- Opciones de despliegue: la carga documentada usa Transformers 4.51.0 junto con la utilidad externa GRASPrune (`rebuild.load_pruned_model`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-GRASPrune-20pct-20261214 | No disponible (base 7B, poda nominal 20 %) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-7B | 7B | 128K tokens (según documentación del base) | Benchmarks públicos del base | Apache 2.0 | Hugging Face, ampliamente usado |
| Otros derivados podados de Qwen2.5-7B | No disponible | No disponible | No disponible | Variable | No disponible en la información proporcionada |

## Limitaciones y advertencias

- La poda estructural del 20 % sin reentrenamiento posterior suele degradar el rendimiento en razonamiento, código y matemáticas; no se han publicado evaluaciones que cuantifiquen esta pérdida.
- La carga no es estándar: requiere el módulo Python externo GRASPrune y un snapshot local de Qwen/Qwen2.5-7B en la revisión indicada en `provenance.json`; no funciona con un `from_pretrained` convencional.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el 16 de diciembre de 2026; no hay evidencia de validación por la comunidad.
- No se documentan idiomas soportados ni tipos de cuantización; la compatibilidad con herramientas de cuantización (GGUF, AWQ, GPTQ) no está verificada.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribución y las condiciones del modelo base Qwen2.5-7B.
- Riesgo de alucinación y sesgos: heredados del modelo base y potencialmente amplificados por la poda; no hay análisis publicado.
- Al ser un derivado de investigación sin benchmarks, no se recomienda su uso en producción sin una evaluación previa propia.

## Enlaces

- Hugging Face: https://huggingface.co/LiamCarter/Qwen2.5-7B-GRASPrune-20pct-20261214
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Metadatos de poda: `./provenance.json` (en el repositorio)
- Checksums: `./SHA256SUMS` (en el repositorio)
- Licencia: `./LICENSE` (Apache 2.0, en el repositorio)
