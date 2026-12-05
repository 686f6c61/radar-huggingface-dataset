# elrashid/gemma-2-2b-it-GPTQ-3bit

## Resumen

Gemma 2 2B IT cuantizado con GPTQ a 3 bits es una versión comprimida del modelo instructivo de Google, publicada por el usuario elrashid. El objetivo es reducir el peso en disco y la VRAM necesaria para ejecutar el modelo base (2.487.824.640 parámetros) manteniendo, en la medida de lo posible, la calidad de las respuestas conversacionales. El repositorio ocupa 2,0 GB, lo que lo sitúa en el rango de modelos desplegables en GPU de consumo.

El modelo base, google/gemma-2-2b-it, es un transformer decoder-only de la familia Gemma 2 de Google, ajustado para instrucciones. Esta versión concreta aplica cuantización GPTQ de 3 bits con tamaño de grupo 128, generada con GPTQModel 7.12.2, torch 2.13.0 y transformers 5.20.2, usando allenai/c4 como corpus de calibración.

La relevancia de esta ficha es doble: por un lado, documenta una alternativa de bajo coste para inferencia local de un modelo instructivo pequeño; por otro, advierte de que se trata de una cuantización de terceros sin métricas de calidad publicadas, por lo que su adopción en producción exige validación propia. No se dispone de información sobre pipeline, idiomas ni benchmarks en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma 2) |
| Parámetros totales | 2.487.824.640 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | GPTQ 3 bits, group size 128 |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (repo de 2,0 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (PTQ) del checkpoint google/gemma-2-2b-it. La arquitectura subyacente es la de Gemma 2, un transformer decoder-only; la información proporcionada no detalla capas, dimensiones ocultas ni mecanismos de atención específicos. El proceso de cuantización se realizó con GPTQModel 7.12.2 sobre torch 2.13.0 y transformers 5.20.2, con tamaño de grupo 128, que es el valor habitual para equilibrar compresión y fidelidad en GPTQ.

El corpus de calibración fue allenai/c4 en la revisión 1588ec454efa1a09f29cd18ddd04fe05fc8653a2 con semilla 0. El autor indica que el archivo calibration_record.txt contiene el número de piezas de calibración y la marca temporal del proceso. No se documentan datos de entrenamiento del modelo base, ni si hubo RLHF, DPO u otras fases de alineación, más allá de que se trata de la variante instructiva oficial de Google.

## Capacidades

- Generación de texto conversacional e instrucciones, heredadas del modelo base instructivo.
- Razonamiento y respuesta a preguntas de propósito general, sujeto a la degradación propia de una cuantización de 3 bits.
- Generación de código y matemáticas básicas, sin métricas publicadas para esta versión cuantizada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para esta versión.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no enumera idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Prototipado local de asistentes conversacionales: el tamaño de 2,0 GB permite cargar el modelo en equipos con VRAM limitada para validar flujos de chat antes de invertir en infraestructura mayor.
- Evaluación de cuantizaciones GPTQ de 3 bits: sirve como referencia para comparar la pérdida de calidad frente al modelo base en tareas concretas de la organización.
- Generación de texto en entornos con restricciones de memoria: útil en portátiles con GPU de gama media donde un modelo de 2B en precisión completa no cabría con comodidad.
- Clasificación y extracción de información simple: tareas de etiquetado o resumen de textos cortos donde la latencia importa más que la precisión máxima.
- Base para ajuste fino ligero (LoRA/QLoRA) sobre el checkpoint cuantizado, si el framework de destino lo soporta; requiere verificación previa de compatibilidad.
- Docencia y experimentación: permite ilustrar el efecto de la cuantización GPTQ en un modelo pequeño y ampliamente documentado como Gemma 2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de perplejidad, MMLU, HumanEval ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 2,0 GB en safetensors; con overhead de activaciones y caché KV, se puede estimar un consumo en el rango de 3 a 4 GB, aunque no hay medición oficial en la información proporcionada.
- GPU recomendadas: no disponible; por tamaño, encaja en GPU de consumo con al menos 4-6 GB de VRAM.
- Cabe en GPU de consumo: previsiblemente sí en modelos como RTX 3060, RTX 4060 o superiores; requiere validación empírica.
- Opciones de despliegue: al ser GPTQ, los backends habituales son GPTQModel, AutoGPTQ, vLLM y TGI; llama.cpp y Ollama no consumen directamente pesos GPTQ, por lo que habría que reconvertir a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/gemma-2-2b-it-GPTQ-3bit | 2.487.824.640 | no disponible | GPTQ 3 bits | gemma | Hugging Face |
| google/gemma-2-2b-it | 2.487.824.640 (aprox.) | no disponible | BF16/FP16 original | gemma | Hugging Face |
| Otras cuantizaciones de gemma-2-2b-it | 2.487.824.640 | no disponible | 4/8 bits (GGUF, GPTQ, AWQ) | gemma | Hugging Face |

La comparación relevante es contra el checkpoint original de Google y contra cuantizaciones de mayor precisión. La ventaja de esta versión es el menor tamaño en disco (2,0 GB); la desventaja es la falta de métricas que cuantifiquen la pérdida de calidad frente al original.

## Limitaciones y advertencias

- Cuantización de 3 bits: la degradación de calidad respecto al modelo base no está medida ni documentada; puede ser notable en tareas de razonamiento y código.
- Sin benchmarks ni evaluación publicada: no hay evidencia objetiva de rendimiento en esta versión concreta.
- Sesgos: no documentados en la información proporcionada; hereda los del modelo base, que tampoco se detallan aquí.
- Riesgo de alucinación: presente como en cualquier modelo generativo; la cuantización agresiva puede incrementarlo.
- Idiomas: no se especifican; no se debe asumir soporte multilingüe sin validación.
- Licencia gemma: el uso comercial está sujeto a los términos de la licencia Gemma de Google; es responsabilidad del usuario revisarlos antes de desplegar.
- Autor de terceros: no es una publicación oficial de Google; conviene verificar la integridad de los pesos y la reproducibilidad del proceso.
- Compatibilidad de despliegue: requiere backends que soporten GPTQ; no es directamente utilizable en llama.cpp u Ollama sin conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elrashid/gemma-2-2b-it-GPTQ-3bit
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Corpus de calibración: https://huggingface.co/datasets/allenai/c4
- Herramienta de cuantización: https://github.com/ModelCloud/GPTQModel
