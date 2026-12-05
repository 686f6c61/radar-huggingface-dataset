# elrashid/Phi-4-mini-instruct-GPTQ-4bit

## Resumen

Phi-4-mini-instruct-GPTQ-4bit es una versión cuantizada a 4 bits mediante GPTQ del modelo microsoft/Phi-4-mini-instruct, publicada por el usuario elrashid. El modelo base es un transformer denso de aproximadamente 3.836 millones de parámetros (3,8B) desarrollado por Microsoft dentro de la familia Phi-4, orientado a instrucciones, razonamiento y generación de código en un tamaño que cabe en hardware de consumo. Esta variante concreta reduce el peso a unos 2,9 GB en el repositorio mediante cuantización GPTQ de 4 bits con tamaño de grupo 128.

La relevancia de esta ficha radica en que permite desplegar un modelo de la familia Phi-4 en GPUs de gama media o incluso en CPU, manteniendo la licencia MIT del modelo original. La cuantización se realizó con GPTQModel 7.12.2 sobre torch 2.13.0 y transformers 5.20.2, usando texto de calibración de allenai/c4 (revisión 1588ec454efa1a09f29cd18ddd04fe05fc8653a2, semilla 0).

No se dispone de información publicada en la model card sobre idiomas soportados, pipeline de uso ni resultados de benchmarks de esta variante cuantizada; los datos técnicos del modelo base deben consultarse en la ficha oficial de Microsoft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Phi-3/Phi-4, tag `phi3`), modelo base microsoft/Phi-4-mini-instruct |
| Parametros totales | 3.836.021.760 (3,8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (consultar model card del modelo base) |
| Tipos de cuantizacion | GPTQ 4 bits, group size 128 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 2,9 GB) |

## Arquitectura y entrenamiento

El modelo base microsoft/Phi-4-mini-instruct es un transformer denso de la familia Phi, etiquetado con el tag `phi3` en Hugging Face, con 3.836 millones de parámetros. Esta variante no reentrena el modelo: aplica cuantización post-entrenamiento GPTQ de 4 bits con tamaño de grupo 128, calibrada sobre el corpus allenai/c4 (revisión 1588ec454efa1a09f29cd18ddd04fe05fc8653a2, semilla 0). El proceso se ejecutó con GPTQModel 7.12.2, torch 2.13.0 y transformers 5.20.2, y el autor incluye un archivo `calibration_record.txt` con el número de fragmentos de calibración y la marca temporal de la cuantización.

No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) ni innovaciones arquitectónicas específicas más allá de lo que corresponde a la familia Phi-4-mini. Para esos datos debe consultarse la model card oficial de Microsoft.

## Capacidades

- Generación de texto e instrucciones: hereda las capacidades del modelo base Phi-4-mini-instruct para tareas de instrucción general.
- Razonamiento y matemáticas: el modelo base está orientado a tareas de razonamiento; esta variante conserva dichas capacidades sujetas a la pérdida de precisión de la cuantización a 4 bits.
- Generación de código: el modelo base incluye entrenamiento en código; no se documentan métricas específicas para esta variante.
- Tool calling / function calling: no confirmado en la información proporcionada para esta variante; debe verificarse contra la model card del modelo base.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información proporcionada.
- Capacidades multilingües: no disponible; la model card de esta variante no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPUs de consumo: con 2,9 GB de pesos en 4 bits, el modelo cabe en GPUs con 6-8 GB de VRAM, lo que permite ejecutar un modelo de la familia Phi-4 en estaciones de trabajo modestas o portátiles gaming.
- Prototipado rápido de asistentes conversacionales: al ser un modelo de 3,8B cuantizado, permite iterar sobre prompts y flujos de conversación con baja huella de memoria antes de escalar a modelos mayores.
- Generación de código en entornos con recursos limitados: útil para autocompletado o generación de fragmentos en editores y pipelines locales donde no hay acceso a GPUs de datacenter.
- Clasificación y extracción de información: tareas de procesamiento de texto por lotes en CPU o GPU de gama baja, aprovechando la licencia MIT para uso comercial.
- Educación e investigación: reproducción de experimentos con modelos Phi-4-mini en hardware asequible, incluyendo estudios sobre el impacto de la cuantización GPTQ 4 bits en la calidad de salida.
- Evaluación comparativa de cuantizaciones: sirve como punto de referencia para medir la degradación de GPTQ 4 bits frente al modelo original en tareas de razonamiento y código.
- Asistentes embebidos o de borde: el tamaño reducido permite integrarlo en aplicaciones de escritorio o servicios ligeros con requisitos de latencia moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB para los pesos en 4 bits, más overhead de KV cache y runtime; en la práctica, unos 4-6 GB según longitud de contexto y batch.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070, RTX 4090; GPUs de datacenter como A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en GPUs con 6 GB o más de VRAM; también es viable en CPU con suficiente RAM (unos 4-6 GB).
- Opciones de despliegue: GPTQ requiere backends compatibles, como vLLM, Text Generation Inference (TGI), AutoGPTQ o transformers con kernels GPTQ; llama.cpp y Ollama no cargan pesos GPTQ de forma nativa (requieren conversión a GGUF).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/Phi-4-mini-instruct-GPTQ-4bit | 3,8B | No disponible | GPTQ 4 bits, group 128 | MIT | Hugging Face (0 descargas) |
| microsoft/Phi-4-mini-instruct | 3,8B | No disponible en esta ficha | FP16/BF16 original | MIT | Hugging Face (oficial) |
| Otras variantes cuantizadas de Phi-4-mini (GGUF, AWQ) | 3,8B | Segun variante | GGUF/AWQ | MIT (heredada) | Hugging Face (comunidad) |

No se dispone de datos de rendimiento comparativo para esta variante; la comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- La cuantización GPTQ a 4 bits puede degradar la precisión en tareas de razonamiento matemático y generación de código frente al modelo original en FP16/BF16; no se han publicado evaluaciones que cuantifiquen esta pérdida.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño; no se documentan medidas específicas de mitigación en esta variante.
- No se declaran idiomas soportados en la model card de esta variante; el comportamiento multilingüe debe validarse empíricamente.
- La licencia MIT del modelo base se mantiene, pero el autor no ofrece garantías adicionales sobre la variante cuantizada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación del proceso de cuantización.
- No se especifica el pipeline de uso en Hugging Face, lo que puede complicar la integración automática con herramientas que dependen de ese metadato.
- Para producción, conviene validar la calidad de salida frente al modelo base y comprobar la compatibilidad del backend GPTQ elegido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elrashid/Phi-4-mini-instruct-GPTQ-4bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Dataset de calibración: https://huggingface.co/datasets/allenai/c4
- GPTQModel: https://github.com/ModelCloud/GPTQModel
