# FINAL-Bench/Darwin-2B-Opus

## Resumen

Darwin-2B-Opus es un modelo de generación de texto de 1.880 millones de parámetros desarrollado por FINAL-Bench (VIDRAFT_LAB), construido sobre el modelo base Qwen/Qwen3.5-2B mediante un ajuste fino supervisado (SFT) con adaptadores LoRA que posteriormente se fusionaron en los pesos completos. Forma parte de la serie Darwin V8, una familia de modelos destilados cuyo objetivo es inyectar los estilos de razonamiento de Claude Opus 4.5/4.6 y Sonnet 4.6 en arquitecturas abiertas de menor tamaño. Es el miembro más ligero de la familia Darwin, que incluye variantes de 4B, 9B, 27B y 31B.

El modelo resuelve el problema de obtener trazas de razonamiento de alta calidad en un formato desplegable sin dependencias adicionales: el adaptador LoRA se fusiona en el modelo base, de modo que el resultado es un checkpoint autónomo de tipo transformers con pesos en safetensors. La arquitectura es la de Qwen3.5, descrita por el autor como "hybrid attention", e incorpora un refuerzo específico del razonamiento en coreano (el 15% del dataset de entrenamiento son problemas matemáticos en coreano y un 2% trazas de pensamiento en ese idioma).

Su relevancia actual radica en que demuestra un pipeline de destilación de bajo coste (29 minutos de entrenamiento en 8 GPU B200, 9.762 muestras, loss final de 0,837) que produce un modelo de 2B con capacidades de razonamiento estructurado en inglés y coreano, publicable bajo licencia Apache 2.0 y ejecutable en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (hybrid attention), transformer con atención híbrida |
| Parámetros totales | 1.881.825.088 (≈1,88B; el autor lo denomina "2.3B" en la model card) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantización | no disponible en la información proporcionada (repo en safetensors bf16; se anuncia una versión ONNX cuantizada para WebGPU) |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); ONNX anunciado como versión futura |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B congelado y aplica un ajuste fino supervisado con LoRA de configuración all-linear, rango 16 y alpha 32, tasa de aprendizaje 2e-4 (regla V8: diez veces la de un full fine-tuning), 2 épocas en bf16 sobre 8 GPU B200 con DDP. El entrenamiento duró 29 minutos y la loss bajó de 0,991 a 0,837 (−15%), con una precisión de token que pasó del 73,9% al 76,6%. Posteriormente el adaptador LoRA se fusionó en los pesos del modelo base, dando lugar a un checkpoint completo independiente.

El dataset consta de 9.762 muestras tras filtrado: 4.422 de razonamiento general (45%, trazas de Opus 4.5/4.6 y Sonnet 4.6), 1.960 de matemáticas en inglés (20%, DeepSeek-v3.2 OpenR1-Math), 1.680 de código en inglés (17%, DeepSeek-v3.2 CodeReasoning y GPT-5 Codex), 200 de pensamiento en coreano (2%) y 1.500 de matemáticas en coreano (15%, orca-math-word-problems-korean). La innovación principal es la destilación de respuestas pregeneradas por modelos profesor (Claude Opus/Sonnet) en lugar de depender de RLHF, combinada con la filosofía "LoRA Without Regret" del autor.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia (apply_chat_template).
- Razonamiento matemático paso a paso, con salida en LaTeX y verificación de resultados, en inglés y coreano.
- Razonamiento lógico y resolución de problemas con explicación explícita de reglas de inferencia.
- Generación de código con docstring y análisis de complejidad algorítmica (validado en pruebas del autor con detección de números primos).
- Razonamiento en coreano reforzado: cálculo de salarios, sistemas de ecuaciones y problemas verbales.
- Soporte multilingüe limitado a inglés, coreano, chino y japonés según los metadatos del repo.
- Estilo de razonamiento destilado de Claude Opus/Sonnet, con trazas de pensamiento estructuradas (etiquetas think según la model card).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Tutoría de matemáticas en coreano: el modelo resuelve problemas verbales y sistemas de ecuaciones mostrando el desarrollo paso a paso en coreano, gracias a las 1.500 muestras específicas de matemáticas coreanas del dataset.
- Asistente de cálculo laboral y financiero: cálculo de nóminas, salarios por hora y conversiones de divisas con justificación numérica, como demuestra el ejemplo de la model card con el salario mínimo coreano.
- Generación de código en pipelines de desarrollo: producción de funciones con docstring y análisis de complejidad para tareas acotadas, integrable en flujos de revisión automatizada donde un modelo de 2B reduce coste frente a alternativas mayores.
- Razonamiento lógico en inglés para entornos educativos: problemas de ordenación y comparación con explicación de la propiedad transitiva, útil en plataformas de ejercicios autoevaluados.
- Despliegue en hardware de consumo o edge: al ocupar unos 3,8 GB en bf16 y caber cuantizado en GPU de gama media, sirve para asistentes locales sin conexión en aplicaciones de escritorio.
- Prototipado rápido de destilación: sirve como referencia reproducible del pipeline Darwin V8 (LoRA all-linear, merge y despliegue) para equipos que quieran replicar la receta sobre otros modelos base.
- Filtrado y preprocesamiento de datos en coreano: clasificación y reescritura de textos con razonamiento breve en un modelo ligero que puede ejecutarse en lote.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GPQA Diamond (198 preguntas) | 37,37% (74/198) | Precisión bruta |
| GPQA Diamond (extracción de respuesta) | 50,7% | Sobre respuestas extraíbles correctamente |
| Prueba cualitativa propia (5 problemas) | 5/5 correctos | 3 en inglés (matemáticas, lógica, código) y 2 en coreano (salario, ecuaciones) |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible. El autor sitúa el 37,37% de GPQA Diamond como el mejor nivel para un modelo de 2B según su propia comparación, sin datos verificables de terceros.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 3,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica unos 5-6 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: A100, H100 o B200 para entrenamiento y serving de alto rendimiento; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más en bf16 y en tarjetas de 4 GB con cuantización.
- Opciones de despliegue: transformers (soporte oficial), vLLM y TGI (compatibles con la arquitectura Qwen3.5, no verificados por el autor), llama.cpp/Ollama solo si se generan pesos GGUF (no publicados); se anuncia una versión ONNX para WebGPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darwin-2B-Opus | ≈1,88B | 4.096 | 37,37% | Apache 2.0 | Hugging Face |
| Darwin-4B-Opus | no disponible | no disponible | no disponible | Apache 2.0 (según serie) | Hugging Face |
| Darwin-9B-Opus | no disponible | no disponible | no disponible | Apache 2.0 (según serie) | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ≈2B | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparación con modelos de otros fabricantes de tamaño similar (por ejemplo, variantes de 2B de Llama o Gemma) no está disponible en la información proporcionada. El autor solo ofrece datos comparativos internos de la familia Darwin (31B con 85,9% y 27B con 86,9% en GPQA), que no son directamente comparables por diferencia de escala.

## Limitaciones y advertencias

- Escala reducida: con 1,88B de parámetros el conocimiento enciclopédico es limitado y aumenta el riesgo de alucinación en preguntas factuales.
- Contexto corto: entrenado con max_length de 4.096 tokens, por lo que no es adecuado para documentos largos ni conversaciones muy extensas.
- Rendimiento en GPQA moderado: 37,37% bruto y 50,7% sobre respuestas extraíbles, lejos de los modelos grandes de la propia familia.
- Cobertura idiomática limitada a inglés, coreano, chino y japonés; no se documenta soporte de castellano.
- Sesgos: el dataset de destilación proviene de modelos comerciales (Claude Opus/Sonnet) y de datasets públicos, por lo que puede heredar sesgos de esos profesores; no se documenta ninguna evaluación de sesgos.
- Licencia Apache 2.0 para el modelo, pero los datos de entrenamiento tienen licencias individuales que deben revisarse para uso comercial.
- No se documenta soporte de tool calling ni de agentes; no debe asumirse en producción.
- El pipeline de entrenamiento es de bajo coste (29 minutos), lo que sugiere una validación limitada; conviene evaluar en el dominio propio antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-2B-Opus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Adaptador LoRA: https://huggingface.co/FINAL-Bench/Darwin-2B-Opus-LoRA
- Versión ONNX (anunciada): https://huggingface.co/FINAL-Bench/Darwin-2B-Opus-ONNX
- Darwin-31B-Opus: https://huggingface.co/FINAL-Bench/Darwin-31B-Opus
- Darwin-27B-Opus: https://huggingface.co/FINAL-Bench/Darwin-27B-Opus
- Darwin-9B-Opus: https://huggingface.co/FINAL-Bench/Darwin-9B-Opus
- Darwin-4B-Opus: https://huggingface.co/FINAL-Bench/Darwin-4B-Opus
- Paper de la familia Darwin: https://huggingface.co/papers/2605.14386
