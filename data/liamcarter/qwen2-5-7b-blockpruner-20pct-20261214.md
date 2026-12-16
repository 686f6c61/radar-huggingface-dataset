# LiamCarter/Qwen2.5-7B-BlockPruner-20pct-20261214

## Resumen

Qwen2.5-7B-BlockPruner-20pct-20261214 es un derivado podado de forma estructurada del modelo base Qwen/Qwen2.5-7B, publicado por el usuario LiamCarter en Hugging Face. La poda se ha realizado con la técnica BlockPruner, que elimina bloques completos de atención y de MLP en lugar de pesos individuales, de modo que la arquitectura resultante mantiene una estructura densa pero con menos capas. El modelo conserva el tokenizador y la configuración del Qwen2.5-7B original y se distribuye en formato safetensors con un fichero de configuración adicional (`blockpruner_config.json`) que lista los bloques eliminados.

El checkpoint tiene 6.070.428.160 parámetros en los pesos almacenados (frente a los aproximadamente 7.600 millones del Qwen2.5-7B sin podar), lo que refleja la reducción nominal del 20 % aplicada. El repositorio ocupa 12,1 GB y la licencia es Apache 2.0, heredada del modelo base. La poda se ejecutó el 14 de diciembre de 2026 en 639 segundos según los registros del autor.

Su relevancia es acotada: se trata de un checkpoint experimental de poda estructural, sin métricas de evaluación publicadas y sin pipeline declarado en el Hub. Resulta útil como referencia para estudiar el impacto de BlockPruner sobre Qwen2.5-7B y como base para experimentos de compresión, pero no hay evidencia publicada de que mantenga las capacidades del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), con bloques de atención y MLP eliminados mediante BlockPruner |
| Parametros totales | 6.070.428.160 (según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen2.5-7B soporta hasta 131.072 tokens, pero no se confirma que se mantenga tras la poda) |
| Tipos de cuantizacion | No disponible; los pesos se publican en safetensors, presumiblemente en bfloat16 |
| Idiomas soportados | No disponibles en los metadatos del Hub |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors fragmentado (sharded) con índice de shards, más `blockpruner_config.json` con la lista de bloques eliminados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B, un transformer decoder-only con atención de tipo Qwen2 (RoPE, GQA y SwiGLU en el MLP). Sobre esa base se aplica BlockPruner, una técnica de poda estructurada que elimina bloques completos de atención y de MLP del decodificador. El resultado se reconstruye en tiempo de carga: el runner compatible con Qwen lee `del_block_list` desde `blockpruner_config.json`, reconstruye las capas del decodificador, omite las ramas eliminadas durante la inferencia y verifica el recuento de parámetros restante.

No se ha realizado ningún reentrenamiento ni ajuste posterior a la poda según la información disponible: el proceso consistió únicamente en la poda (639 segundos, del 14 de diciembre de 2026 a las 22:22:32 al 22:33:11, hora de Pekín) y la posterior subida al Hub. No hay datos sobre el conjunto de calibración, la composición de datos de entrenamiento ni si se aplicó destilación o recuperación de rendimiento tras la poda. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva heredada de la arquitectura Qwen2.5-7B, sujeta a la degradación que introduzca la poda del 20 % (no cuantificada).
- Razonamiento, código y matemáticas: capacidades esperables del modelo base, pero sin evaluación publicada tras la poda.
- Soporte de tool calling / function calling: no confirmado tras la poda; el modelo base Qwen2.5-7B lo soporta, pero no hay verificación en este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles en los metadatos; el modelo base Qwen2.5-7B es multilingüe (más de 29 idiomas), pero no se ha verificado su preservación.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el modelo base Qwen2.5-7B es solo texto.

## Casos de uso

- Estudio experimental de poda estructurada: usar este checkpoint como punto de comparación frente a Qwen2.5-7B sin podar para medir la pérdida de calidad por bloque eliminado, cargando el modelo con el runner de BlockPruner y evaluando en tareas estándar (MMLU, HumanEval, GSM8K).
- Investigación sobre compresión de modelos: analizar qué bloques de atención y MLP elimina BlockPruner en un modelo Qwen2 de 7B y correlacionar la lista `del_block_list` con la importancia de cada capa.
- Prototipado en entornos con memoria limitada: al reducirse el número de parámetros a 6.070 millones, el checkpoint ocupa menos VRAM que el original (aproximadamente 12,1 GB en bfloat16), lo que permite probar inferencia en GPUs de 16 GB con cuantización.
- Generación de texto en pipelines internos no críticos: tareas de resumen, clasificación o extracción de información donde una ligera degradación de calidad sea aceptable a cambio de menor coste de inferencia.
- Base para fine-tuning posterior: partir de un modelo ya comprimido para ajustar con LoRA o QLoRA en dominios concretos y recuperar parte del rendimiento perdido por la poda.
- Benchmarking de runners de poda: validar la implementación del runner de BlockPruner (`load_pruned_model`) y la reconstrucción de capas frente a otros formatos de checkpoint podado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de perplejidad, ni comparaciones con el modelo base sin podar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12,1 GB en bfloat16 (tamaño del repositorio), unos 6-7 GB en cuantización de 8 bits y unos 3,5-4 GB en cuantización de 4 bits (estimaciones basadas en el número de parámetros; no verificadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para inferencia en bfloat16 sin cuantizar; RTX 4090 (24 GB) para bfloat16 con margen o para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bfloat16 y en GPUs de 8-16 GB (RTX 3060 Ti, RTX 4070, RTX 4080) con cuantización de 4 u 8 bits.
- Opciones de despliegue: el autor indica que debe usarse el runner de BlockPruner compatible con Qwen (`blockpruner_code.runner.load_pruned_model`) con el paquete BlockPruner instalado y Transformers 4.51.0. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato con bloques eliminados probablemente requiera conversión previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-BlockPruner-20pct (este) | 6.070 M | No disponible | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-7B (base) | ~7.600 M | 131.072 tokens | Publicados por Qwen (MMLU, HumanEval, GSM8K, etc.) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-3B | ~3.100 M | 32.768 tokens | Publicados por Qwen | Apache 2.0 | Hugging Face |
| Mistral-7B-v0.3 | ~7.200 M | 32.768 tokens | Publicados por Mistral | Apache 2.0 | Hugging Face |

La comparativa con otros checkpoints podados de Qwen2.5-7B no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No hay evaluación publicada del impacto de la poda del 20 %: se desconoce la degradación en razonamiento, código, matemáticas y multilingüismo.
- El modelo requiere un runner externo (BlockPruner) y Transformers 4.51.0; no es un checkpoint estándar cargable con `AutoModelForCausalLM` sin reconstruir las capas.
- Los metadatos no declaran idiomas soportados ni pipeline; no se puede asumir que el multilingüismo del Qwen2.5-7B se mantenga.
- No se ha verificado la longitud de contexto efectiva tras la poda; el valor de 131.072 tokens corresponde al modelo base, no a este checkpoint.
- Riesgo de alucinación: no cuantificado; en modelos podados sin recuperación de rendimiento suele aumentar, pero no hay datos.
- Sesgos conocidos: no documentados específicamente para este checkpoint; hereda los del modelo base Qwen2.5-7B.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del código de BlockPruner, que son dependencias externas.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de validación por la comunidad.
- La model card incluye texto en chino (registro de poda) y referencias a ficheros de procedencia (`provenance.json`, `SHA256SUMS`) que conviene verificar antes de confiar en el checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/LiamCarter/Qwen2.5-7B-BlockPruner-20pct-20261214
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Fichero de configuración de poda: https://huggingface.co/LiamCarter/Qwen2.5-7B-BlockPruner-20pct-20261214/blob/main/blockpruner_config.json
- Metadatos de procedencia: https://huggingface.co/LiamCarter/Qwen2.5-7B-BlockPruner-20pct-20261214/blob/main/provenance.json
- Checksums: https://huggingface.co/LiamCarter/Qwen2.5-7B-BlockPruner-20pct-20261214/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/LiamCarter/Qwen2.5-7B-BlockPruner-20pct-20261214/blob/main/LICENSE
