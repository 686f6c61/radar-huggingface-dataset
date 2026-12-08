# 96kevinli29/Qwen3-4B-R1-Distill

## Resumen

Qwen3-4B-R1-Distill es un ajuste fino de Qwen3-4B-Base, desarrollado por 96kevinli29 en colaboración con la comunidad Sea-Fill, orientado a la resolución de problemas matemáticos mediante razonamiento largo paso a paso. El modelo parte de la base densa de 4.022 millones de parámetros de Qwen3 y se entrena con SFT de parámetros completos sobre trazas de razonamiento verificadas extraídas de DeepSeek-R1 a través del dataset OpenR1-Math-220k.

La propuesta es una destilación de estilo R1 sobre una base compacta: el modelo genera un bloque de razonamiento (etiquetas think) y después emite la respuesta final dentro de `\boxed{}`. El autor publica además una versión reentrenada con pesos en float32 (`fp32/`) que supera claramente a los pesos originales entrenados en bfloat16, y cuatro variantes adicionales (`variants/b` a `variants/e`) con distinto preprocesado de las mismas trazas.

Es relevante para quien busque un modelo pequeño, con licencia Apache 2.0 y desplegable en una sola GPU de consumo, especializado en matemáticas de competición (AIME, AMC, MATH-500) y con un formato de salida predecible y fácil de parsear. No es un modelo de propósito general: está entrenado solo con matemáticas y no se ha ajustado para seguridad conversacional ni para uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino completo sobre Qwen3-4B-Base |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado con secuencias de hasta 16k; en vLLM se configura `max_model_len=20480` |
| Tipos de cuantizacion | Pesos publicados en float32 y bfloat16; no se documentan GGUF ni otras cuantizaciones oficiales |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Base y se somete a un ajuste fino de parámetros completos (no LoRA) durante 5 épocas, con batch size 32, learning rate 2e-5 y longitud de secuencia de hasta 16k tokens. El token de fin de secuencia se fija a `<|im_end|>`. Los datos de entrenamiento son 5.585 problemas matemáticos con trazas de razonamiento largo generadas por DeepSeek-R1 (procedentes de OpenR1-Math-220k), filtrados para conservar únicamente trazas verificadas como correctas.

El formato de entrenamiento usa la plantilla de chat de Qwen: el turno del asistente contiene un bloque de razonamiento (etiquetas think) seguido de la solución final, y se añade al prompt el sufijo "Please reason step by step, and put your final answer within \boxed{}." El autor publica una variante principal reentrenada con pesos en float32 (mismo dataset, mismo schedule, checkpoint final en el paso 870) que obtiene mejores resultados que los pesos originales en bfloat16, además de cuatro variantes (`b` a `e`) entrenadas sobre versiones con distinto preprocesado de las mismas trazas.

## Capacidades

- Razonamiento matemático de competición con cadena de pensamiento larga (long-CoT).
- Generación de soluciones paso a paso en un bloque de razonamiento delimitado por etiquetas think.
- Emisión de la respuesta final en formato `\boxed{}`, fácil de extraer por parseo.
- Resolución de problemas de teoría de números, álgebra, combinatoria y geometría de nivel AIME/AMC.
- Generación de texto conversacional básico mediante la plantilla de chat de Qwen.
- No soporta de forma nativa tool calling ni function calling (no entrenado para ello).
- No está ajustado para razonamiento multi-paso con agentes ni para uso de herramientas externas.
- Capacidad multilingüe limitada: declarado solo para inglés.
- No dispone de visión ni audio.

## Casos de uso

- Generación de soluciones matemáticas verificables: el modelo produce razonamiento completo y respuesta en `\boxed{}`, lo que permite parsear y comprobar automáticamente el resultado en pipelines de evaluación.
- Bancos de problemas y material educativo: sirve para generar soluciones detalladas paso a paso de ejercicios de nivel preuniversitario y de competición, con la traza de razonamiento incluida.
- Evaluación comparativa de modelos pequeños en matemáticas: al estar especializado y tener benchmarks publicados (AIME, AMC, MATH-500), es útil como referencia en estudios de destilación sobre bases de 4B.
- Investigación en destilación de razonamiento: las variantes `b` a `e` y los checkpoints intermedios permiten estudiar el efecto del preprocesado de trazas y del número de épocas.
- Verificación automática de respuestas: la salida estructurada con `\boxed{}` facilita la integración en sistemas de corrección automática de problemas matemáticos.
- Despliegue en hardware de consumo para prototipado: con 4.022 millones de parámetros y pesos en bfloat16 (unos 8 GB), cabe en GPUs de consumo para experimentación local con vLLM o transformers.
- Generación de datasets sintéticos de razonamiento matemático: puede producir trazas largas que, tras filtrado por verificación, alimenten otros entrenamientos.

## Benchmarks y rendimiento

Resultados publicados por el autor. Modo thinking, temperatura 0.6, top-p 0.95, top-k 20, presupuesto de 16.384 tokens, coincidencia estricta de respuesta (una respuesta cortada antes de la respuesta final cuenta como incorrecta).

Modelo principal (checkpoint raíz, época 5, paso 870):

| Benchmark | Este modelo | Qwen3-4B-Base |
|---|---|---|
| AIME 2025 (avg@32) | 22.4 | – |
| AIME 2026 (avg@32) | 19.2 | 6.9 |
| AMC 2025 (avg@32) | 53.6 | 32.5 |
| MATH-500 (avg@8) | 81.1 | 69.3 |
| GPQA Diamond (avg@4) | 27.0 | – |

Variante reentrenada en float32 (`fp32/`):

| Carpeta | AIME 2025 avg@32 | AIME 2026 avg@32 | AIME 2025 pass@32 | AIME 2026 pass@32 |
|---|---|---|---|---|
| `fp32` | 25.7 | 26.0 | 57 | 60 |
| `fp32/variants/b` | 23.6 | 23.2 | 50 | 60 |
| `fp32/variants/c` | 23.4 | 24.9 | 67 | 60 |
| `fp32/variants/d` | 22.5 | 22.6 | 50 | 63 |
| `fp32/variants/e` | 25.9 | 22.5 | 57 | 57 |

Variantes en bfloat16:

| Carpeta | AIME 2025 | AIME 2026 | AMC 2025 | MATH-500 | GPQA Diamond |
|---|---|---|---|---|---|
| `variants/b` | 20.9 | 20.6 | 50.6 | 80.5 | 26.9 |
| `variants/c` | 20.1 | 20.7 | 55.3 | 82.8 | 23.6 |
| `variants/d` | 20.1 | 19.7 | 52.6 | 81.7 | 26.1 |
| `variants/e` | 20.6 | 19.4 | 49.8 | 80.1 | 24.9 |

## Requisitos de hardware

- Pesos en float32: aproximadamente 16 GB por modelo (según la model card).
- Pesos en bfloat16: alrededor de 8 GB, cargables en GPUs de consumo de gama alta (RTX 4090 de 24 GB, RTX 3090 de 24 GB).
- Para contexto largo (16k-20k tokens) se necesita memoria adicional para la caché KV; con 24 GB se puede operar con margen en bfloat16.
- GPUs de datacenter recomendadas para mayor throughput: A100, H100, L40S.
- Despliegue soportado: vLLM (documentado en la model card con `max_model_len=20480`) y transformers (`AutoModelForCausalLM`).
- No se documentan cifras de latencia ni throughput en la información disponible.
- El repositorio completo ocupa 281,6 GB por incluir múltiples variantes y checkpoints intermedios; conviene descargar solo la subcarpeta necesaria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Matemáticas (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-R1-Distill | 4.022 M | 16k entrenamiento / 20k en vLLM | AIME 2026 avg@32: 19.2; MATH-500 avg@8: 81.1 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Base | 4.022 M | Contexto nativo de Qwen3 (no detallado aquí) | AIME 2026 avg@32: 6.9; MATH-500 avg@8: 69.3 | Apache 2.0 | Hugging Face |
| Qwen3-4B (instruct) | 4.022 M | Contexto nativo de Qwen3 | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparación directa solo es posible con Qwen3-4B-Base, para el que el autor publica cifras. Frente a la base, la mejora es notable en AIME 2026 (19.2 frente a 6.9) y MATH-500 (81.1 frente a 69.3), a costa de un formato de salida largo y especializado. No se dispone de datos comparativos con otros destilados de R1 de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con matemáticas: no está ajustado para seguridad conversacional ni para uso de herramientas; su uso como asistente general es inadecuado.
- Muchas respuestas a problemas difíciles agotan el presupuesto de 16k tokens antes de llegar a la respuesta final, lo que cuenta como fallo en la evaluación estricta.
- Riesgo de alucinación en el razonamiento: las trazas pueden contener pasos plausibles pero incorrectos; conviene verificar la respuesta final de forma externa.
- Solo declarado para inglés; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantías del autor y con la obligación habitual de atribución.
- El repositorio incluye checkpoints intermedios y variantes no evaluadas en benchmarks; solo el checkpoint raíz y las variantes documentadas tienen métricas publicadas.
- El tamaño del repositorio (281,6 GB) puede complicar la descarga completa; se recomienda descargar únicamente la subcarpeta de interés.
- No hay datos publicados sobre sesgos demográficos ni sobre robustez frente a prompts adversarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-R1-Distill
- Modelo base Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Organización Qwen: https://huggingface.co/Qwen
- Dataset OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Comunidad Sea-Fill: https://huggingface.co/SeaFill2025
