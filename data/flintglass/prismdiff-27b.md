# flintglass/PrismDiff-27B

## Resumen

PrismDiff-27B es un ajuste fino por aprendizaje por refuerzo con verificación de ejecución (RLVR, variante PPO-clipped GRPO) del modelo base Qwen/Qwen3.8-27B, desarrollado por Flintglass Labs. Está especializado en una tarea muy concreta: la revisión automática de pull requests (PR) con alta precisión y baja tasa de falsos positivos, incluyendo la categorización de errores en 8 clases. El modelo se entrenó exclusivamente sobre el corpus sintético PrismDiff-Hard-Corpus, compuesto por diffs contrafactuales verificados por ejecución en 14 dominios de ingeniería distintos.

La relevancia del modelo radica en su enfoque de entrenamiento: en lugar de ajustar sobre revisiones humanas ruidosas, utiliza pares contrafactuales donde la corrección de cada diff está verificada por ejecución real del código. Esto permite al modelo distinguir entre cambios benignos y cambios con errores sutiles, un escenario donde los modelos generalistas tienden a producir muchos falsos positivos. En la evaluación sobre el conjunto hard_test (500 pares contrafactuales, 1.000 diffs de PR, 4 dominios no vistos), PrismDiff-27B alcanza un 77,20% de precisión por pares frente al 48,60% del base sin ajustar, y reduce la tasa de falsos positivos sobre cambios benignos difíciles del 38,20% al 4,80%.

El modelo tiene 27.781.427.952 parámetros (aproximadamente 27,8 mil millones), se distribuye en formato BF16 con pesos safetensors, y está publicado bajo licencia Apache-2.0. El repositorio ocupa 56,5 GB e incluye cuantizaciones GGUF en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; detalles internos no disponibles) |
| Parametros totales | 27.781.427.952 (~27,8 mil millones) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos principales); GGUF disponible en repositorio separado (niveles no especificados) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16); GGUF en flintglass/PrismDiff-27B-GGUF |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de Qwen3.8-27B (transformer denso de aproximadamente 27,8 mil millones de parámetros) y se ajusta mediante RLVR con una variante de GRPO con recorte tipo PPO. El entrenamiento se realizó exclusivamente sobre el corpus sintético flintglass/PrismDiff-Hard-Corpus, que contiene diffs de pull requests contrafactuales verificados por ejecución en 14 dominios de ingeniería. La verificación por ejecución significa que la etiqueta de corrección de cada diff no depende de un revisor humano, sino de la ejecución real del código, lo que reduce el ruido en las etiquetas y permite entrenar la detección de errores sutiles con señal objetiva.

El corpus se generó mediante un pipeline dual de modelos (openai/gpt-oss-120b y google/gemma-4-26b-a4b-it) bajo licencia Apache-2.0. Los conjuntos de entrenamiento, validación y test usan dominios de ingeniería estrictamente disjuntos y diffs únicos, aunque todos fueron sintetizados por el mismo pipeline. El checkpoint publicado (Step 50) se seleccionó exclusivamente sobre validation.jsonl (300 pares en 2 dominios disjuntos), con una precisión por pares de validación del 75,00%. No se detalla en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de los 14 dominios y el carácter sintético.

## Capacidades

- Generación de texto conversacional orientada a tareas de revisión de código.
- Revisión automática de pull requests y diffs de Git con juicio de corrección por pares contrafactuales.
- Detección de errores (bug detection) con énfasis en baja tasa de falsos positivos sobre cambios benignos difíciles.
- Categorización de errores en 8 clases.
- Razonamiento contrafactual: comparación de variantes de un mismo cambio para determinar cuál introduce un defecto.
- Salida concisa: el modelo entrenado reduce la longitud media de respuesta a 85,3 tokens frente a 111,3 del base, manteniendo mayor precisión.
- Capacidades multilingües: limitadas al inglés según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Revisión automática de pull requests en CI/CD: el modelo puede integrarse como paso de revisión en pipelines de integración continua para marcar diffs sospechosos antes del merge, aprovechando su baja tasa de falsos positivos (4,80% en cambios benignos difíciles) para no bloquear cambios legítimos.
- Triaje de errores en revisiones de código: con su categorización en 8 clases, permite etiquetar automáticamente los defectos detectados (por ejemplo, errores de concurrencia, de límites, de tipos) y enrutarlos al revisor o equipo adecuado.
- Filtrado de ruido en herramientas de análisis estático: el modelo puede actuar como segunda opinión sobre alertas de linters y analizadores, descartando falsos positivos mediante juicio contrafactual sobre el diff.
- Detección de regresiones en cambios pequeños: al estar entrenado sobre pares contrafactuales, es adecuado para detectar defectos introducidos por cambios de una o pocas líneas que las herramientas tradicionales pasan por alto.
- Asistencia a revisores humanos: generación de resúmenes concisos (media de 85,3 tokens) del riesgo de un PR, aptos para mostrarse como comentario automático en la interfaz de revisión.
- Auditoría de parches de seguridad: uso del modelo para revisar diffs de parches y señalar cambios que alteran comportamiento de forma sutil, con verificación por ejecución como referencia de entrenamiento.
- Evaluación comparativa de candidatos a merge: dado un par de variantes de un mismo cambio, el modelo puede indicar cuál es la correcta, útil en flujos de generación automática de código con selección de la mejor propuesta.

## Benchmarks y rendimiento

Evaluación sobre PrismDiff-Hard (hard_test, n = 500 pares contrafactuales / 1.000 diffs de PR, 4 dominios no vistos; temperature=0.0, max_tokens=384):

| Modelo | Precision por pares | F1 de errores | Tasa de falsos positivos (benignos dificiles) | Recall de errores | Precision de categoria (8 clases) | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|
| flintglass/PrismDiff-27B (Step 50) | 77,20% | 87,67% | 4,80% | 81,80% | 74,80% | 85,3 |
| Qwen/Qwen3.8-27B (base sin ajustar) | 48,60% | 75,83% | 38,20% | 84,40% | 67,60% | 111,3 |
| Gemma-4-31B-IT | 53,80% | 75,88% | 26,60% | 77,40% | 63,40% | 96,6 |
| Qwen3.8-27B | 51,80% | 76,49% | 35,00% | 83,60% | 66,00% | 113,1 |
| Qwen3.6-35B-A3B | 50,40% | 74,88% | 35,00% | 80,80% | 63,00% | 135,6 |
| GPT-OSS-120B | 47,00% | 74,62% | 41,80% | 84,40% | 63,80% | 145,8 |
| DeepSeek-V3.2 | 39,20% | 73,12% | 53,40% | 88,40% | 72,00% | 76,4 |

Nota: los baselines de modelos frontera se evaluaron zero-shot sin ajuste sobre este corpus. El modelo entrenado mejora al base en 28,60 puntos de precisión por pares y reduce los tokens medios un 23,4%, a costa de un recall de errores ligeramente inferior (81,80% frente a 84,40%).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 56 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 64-80 GB de VRAM para contexto moderado.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB, o múltiples GPUs de 40-48 GB (A6000, L40S) con paralelismo de tensor.
- Cuantizaciones GGUF: permiten reducir el requisito de VRAM por debajo de 24 GB según el nivel elegido (por ejemplo, Q4), lo que hace viable la inferencia en una RTX 4090 (24 GB) o RTX 3090, aunque los niveles exactos no se detallan en la información disponible.
- Opciones de despliegue: llama.cpp u Ollama para los GGUF; vLLM o TGI para los pesos safetensors en BF16 con throughput alto.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La salida media de 85,3 tokens sugiere respuestas cortas y por tanto latencias relativamente bajas en comparación con modelos que generan respuestas largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision por pares (PrismDiff-Hard) | Tasa de falsos positivos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PrismDiff-27B | ~27,8 mil millones | No disponible | 77,20% | 4,80% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3.8-27B (base) | ~27,8 mil millones | No disponible | 48,60% | 38,20% | No disponible en la informacion | Hugging Face |
| Gemma-4-31B-IT | ~31 mil millones | No disponible | 53,80% | 26,60% | No disponible en la informacion | Hugging Face |
| Qwen3.6-35B-A3B | ~35 mil millones (MoE, ~3 mil millones activos) | No disponible | 50,40% | 35,00% | No disponible en la informacion | Hugging Face |
| GPT-OSS-120B | ~120 mil millones | No disponible | 47,00% | 41,80% | No disponible en la informacion | OpenRouter / Hugging Face |
| DeepSeek-V3.2 | No disponible | No disponible | 39,20% | 53,40% | No disponible en la informacion | OpenRouter |

La comparación se limita al benchmark propio del autor; no se dispone de resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) para contextualizar el rendimiento general del modelo frente a alternativas.

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintético: todo el corpus fue generado por un pipeline dual de modelos, por lo que el modelo puede no generalizar a patrones de código o estilos de PR del mundo real no representados en los 14 dominios de entrenamiento.
- Sesgo de dominio: aunque el test usa dominios no vistos, todos los datos comparten el mismo generador; la distribución sintética puede diferir de la de repositorios reales.
- Idiomas: solo inglés; no se garantiza comportamiento en otros idiomas.
- Contexto: la longitud de contexto no se especifica en la información disponible, lo que impide garantizar el manejo de diffs muy grandes o repositorios extensos.
- Alucinación: como modelo generativo, puede producir justificaciones plausibles pero incorrectas sobre un diff; la salida debe tratarse como señal, no como veredicto definitivo.
- Recall ligeramente inferior al base (81,80% frente a 84,40%): el énfasis en baja tasa de falsos positivos puede hacer que algunos errores reales pasen desapercibidos.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3.8-27B tiene su propia licencia, cuyos términos deben verificarse por separado.
- Sin datos sobre tool calling ni capacidades de agente: no debe asumirse soporte para integraciones complejas sin validación previa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación externa muy limitado; conviene reproducir la evaluación antes de adoptarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismDiff-27B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismDiff-27B-GGUF
- Demo interactiva: https://huggingface.co/spaces/flintglass/PrismDiff-Demo
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
