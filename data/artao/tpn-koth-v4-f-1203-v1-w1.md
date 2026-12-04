# artao/tpn-koth-v4-f-1203-v1-w1

## Resumen

`artao/tpn-koth-v4-f-1203-v1-w1` es una cuantización GGUF en formato `Q8_0` del modelo `HuggingFaceTB/SmolLM2-135M-Instruct` de Hugging Face, publicada por el usuario artao dentro de la competición "King of the TPN" (koth-v4-f-1203, versión 1) organizada por True Performance Network. No se trata de un modelo entrenado desde cero, sino de un artefacto derivado del checkpoint `artao/c53-3`, que a su vez parte del SmolLM2-135M-Instruct original.

El modelo resuelve un problema muy concreto: proporcionar una versión cuantizada a 8 bits del SmolLM2-135M-Instruct con una fidelidad medida frente al modelo F16 de referencia (KL media de 0,00514 nats, reteniendo el 99,5 % de las predicciones del original y con un incremento de perplejidad del 0,4 %). Su relevancia es, por tanto, la de un experimento de evaluación de cuantización dentro de un marco de benchmarks, no la de un modelo de propósito general nuevo.

Arquitectura transformer decoder-only con 134.515.008 parámetros totales (135M), pensado para generación de texto conversacional en entornos con recursos muy limitados. La información pública disponible sobre el modelo es escasa: no se especifican licencia, idiomas ni detalles de entrenamiento propios, y las métricas publicadas se limitan a un único benchmark (Fluid Knowledge, puntuación 1,9) y a las comprobaciones de fidelidad de la cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parámetros totales | 134.515.008 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | Q8_0 (GGUF); el repo contiene un único archivo `SmolLM2-135M-Instruct-Q8_0.gguf` |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantización Q8_0); el modelo base original se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantización Q8_0 del SmolLM2-135M-Instruct, un transformer decoder-only de 135M de parámetros desarrollado por Hugging Face. No se ha realizado entrenamiento adicional sobre el checkpoint base: el artefacto publicado es el resultado de aplicar cuantización a 8 bits sobre el archivo GGUF derivado de `artao/c53-3`, que a su vez proviene del SmolLM2-135M-Instruct original (commit `12fd25f`). La model card no documenta el dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; esa información correspondería al modelo base de Hugging Face, no a este artefacto.

La innovación técnica destacable no está en la arquitectura, sino en el proceso de evaluación: el modelo ha sido validado dentro del marco TPN Workbench con una comparación de fidelidad token a token frente al modelo F16 de referencia. Se reporta una KL media de 0,00514 nats (99,5 % de retención de predicciones) y una divergencia por capas publicada como gráfico. La memoria GPU medida durante la evaluación fue de 589.824 KB (aproximadamente 576 MB), y la puntuación KL en el corpus privado de la competición fue de 0,02003 nats en P99 (KL score 0,9802).

## Capacidades

- Generación de texto conversacional en formato instruct, heredada del SmolLM2-135M-Instruct.
- Razonamiento básico y respuesta a instrucciones de complejidad baja, limitado por el tamaño de 135M de parámetros.
- Generación de código y matemáticas elementales, sin garantías de calidad propias de modelos mayores.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el tamaño del modelo lo hace poco adecuado para estas tareas.
- Capacidades multilingües: no disponible; la model card no documenta idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación de pipelines de cuantización: sirve como caso de referencia para validar la fidelidad de una cuantización Q8_0 frente al modelo F16 original, con métricas KL y de perplejidad ya publicadas.
- Prototipado rápido en local: al ocupar menos de 1 GB de VRAM medida, permite probar flujos de generación de texto en portátiles y entornos sin GPU dedicada.
- Pruebas de integración con llama.cpp y Ollama: el formato GGUF Q8_0 es directamente compatible con estos runners, lo que facilita validar pipelines de despliegue antes de escalar a modelos mayores.
- Generación de texto de baja latencia en dispositivos edge: su tamaño reducido permite ejecución en CPU y en dispositivos con memoria limitada para tareas de autocompletado o respuestas cortas.
- Benchmarking comparativo dentro de TPN Workbench: el modelo está pensado para participar en la competición koth-v4-f-1203 y compararse con otras cuantizaciones del mismo checkpoint base.
- Filtrado y clasificación de texto simple: tareas de etiquetado, resumen corto o reformulación donde no se requiere razonamiento profundo y prima el coste computacional.
- Educación y experimentación: útil para demostrar el efecto de la cuantización en la calidad de un modelo pequeño con métricas reproducibles.

## Benchmarks y rendimiento

| Benchmark | Puntuación | ± stderr | Setting | Fecha |
|---|---:|---|---|---|
| Fluid Knowledge · Q8_0 | 1,9 | – | 0-shot | 2026-12-02 |

| Comprobación de fidelidad | Comparado con | Cuantización | KL media | Retención | Perplejidad | Fecha |
|---|---|---|---:|---:|---:|---|
| Comparison | SmolLM2-135M-Instruct @ `12fd25f` | Q8_0 | 0,00514 | 99,5 % | +0,4 % | 2026-11-17 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. La puntuación KL en el corpus privado de la competición fue de 0,02003 nats en P99 (KL score 0,9802).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 576 MB medidos durante la evaluación (589.824 KB) para la cuantización Q8_0.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; el modelo cabe holgadamente en GTX 1650, RTX 3050, RTX 4060 y superiores. También es viable en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, y runners compatibles con GGUF. vLLM y TGI no están confirmados para este artefacto en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia muy baja en GPU y moderada en CPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| tpn-koth-v4-f-1203-v1-w1 (este) | 134.515.008 | no disponible | GGUF Q8_0 | no disponible | Hugging Face |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135M | no disponible en esta ficha | safetensors | no disponible en esta ficha | Hugging Face |
| artao/c53-3 (checkpoint de origen) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparación con alternativas de la misma categoría (por ejemplo, Qwen2.5-0.5B-Instruct o TinyLlama-1.1B) no está disponible en la información proporcionada, ya que no se aportan datos de rendimiento comparables.

## Limitaciones y advertencias

- El modelo base es de 135M de parámetros: su capacidad de razonamiento, conocimiento factual y generación de código es muy limitada en comparación con modelos de mayor tamaño.
- Riesgo elevado de alucinación en preguntas factuales, inherente a un modelo de este tamaño.
- La model card no especifica licencia, lo que impide confirmar si el uso comercial está permitido; debe consultarse la licencia del SmolLM2-135M-Instruct original antes de cualquier despliegue en producción.
- No se documentan idiomas soportados; el comportamiento multilingüe es incierto.
- La longitud de contexto no está especificada en la información disponible.
- El modelo se publica como artefacto de competición, con una única puntuación de benchmark (Fluid Knowledge, 1,9) y sin evaluación en tareas estándar; no debe considerarse un modelo validado para producción.
- La cuantización Q8_0 introduce una divergencia mínima pero no nula respecto al original (KL media de 0,00514 nats), aceptable para la mayoría de usos pero no idéntica al modelo F16.
- No hay información sobre sesgos conocidos ni sobre el proceso de alineación del modelo base en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artao/tpn-koth-v4-f-1203-v1-w1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Checkpoint de origen: https://huggingface.co/artao/c53-3
- TPN Workbench: https://bench.trueperformancenetwork.com
- Modelos TPN Workbench en Hugging Face: https://huggingface.co/models?other=tpn-workbench
