# navediqbal/Qwen2.5-VL-7B-Math-RL

## Resumen
Qwen2.5-VL-7B-Math-RL es un ajuste fino del modelo vision-language Qwen2.5-VL-7B-Instruct realizado por el usuario navediqbal mediante aprendizaje por refuerzo (GRPO) sobre el conjunto de datos MathVista. El modelo hereda la arquitectura y el conocimiento visual general de Qwen2.5-VL-7B, pero lo especializa en razonamiento matemático y resolución de problemas lógicos a partir de imágenes, aislando siempre pasos intermedios en etiquetas de razonamiento y un bloque de solución numérica final.

Su relevancia radica en que aborda la tarea de matemáticas con entrada visual (leer figuras geométricas, mediciones, diagramas o problemas de física desde imágenes) con un modelo de 7.612 millones de parámetros que cabe en tarjetas gráficas de consumo en cuantizaciones bajas y ofrece pesos en formato GGUF además de safetensors originales. 

El modelo fue publicado el 23 de diciembre de 2026 bajo licencia Apache 2.0 y ha acumulado 1.608 descargas en el Hub, lo que refleja interés por una alternativa local y reforzada con RL para tareas matemáticas multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (familia Qwen2.5-VL) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones no detalladas en la informacion disponible) |
| Idiomas soportados | ingles (tag `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos originales), GGUF (repo de 29.4 GB) |

## Arquitectura y entrenamiento
El modelo parte de `unsloth/Qwen2.5-VL-7B-Instruct`, un transformer multimodal de la familia Qwen2.5-VL encargado de procesar imágenes y texto. El ajuste se realizó con Unsloth y TRL aplicando GRPO (Generative Reward Policy Optimization) sobre una versión filtrada del dataset AI4Math/MathVista, restringiendo el entrenamiento a problemas con respuesta numérica exacta.

Durante el entrenamiento se usaron dos funciones de recompensa: una de formato, que exige que el modelo estructure la salida con etiquetas `<REASONING>` / `</REASONING>` para el desarrollo y `<SOLUTION>` / `</SOLUTION>` para la respuesta final, y penaliza la generación repetitiva del token `addCriterion` (un artefacto conocido en el RL de Qwen 2.5 VL con visión); y otra de corrección, que extrae el número del bloque de solución y lo compara por coincidencia exacta con la verdad de referencia.

## Capacidades
- Razonamiento visual: lectura e interpretación de figuras, diagramas, mediciones y problemas de física o geometría presentados como imagen.
- Razonamiento matemático paso a paso: el modelo descompone problemas complejos en bloques de razonamiento antes de ofrecer la respuesta numérica final.
- Salida estructurada: genera de forma consistente etiquetas de razonamiento y solución (`<REASONING>...</REASONING>` y `<SOLUTION>...</SOLUTION>`), lo que facilita el parseo programático.
- Capacidades generales heredadas de Qwen2.5-VL-7B-Instruct: comprensión de imagen y texto, conversación multimodal y generación de descripciones.
- Compatibilidad con endpoints del Hub (`endpoints_compatible`) y con el formato conversacional.
- Especialización en problemas con respuesta numérica; no se documentan capacidades explícitas de tool calling, agentes multi-paso, visión para OCR general ni audio en la información disponible.

## Casos de uso
- Corrección automática de ejercicios matemáticos: se envía al modelo la imagen de un problema resuelto y el bloque `<SOLUTION>` permite validar la respuesta numérica de forma automática sin modelos auxiliares.
- Asistencia en física e ingeniería: lectura de diagramas y datos visuales (mediciones, vectores, planos) acompañados de preguntas numéricas, aprovechando su entrenamiento en problemas tipo impulse-momentum.
- Tutoría educativa: explicaciones paso a paso en inglés para estudiantes que suben fotografías de problemas de geometría o estadística, con el desarrollo visible en el bloque de razonamiento.
- Pipelines de evaluación con RL: ejemplo funcional de GRPO con recompensas de formato y exactitud, útil como referencia para ajustar modelos de visión en otros dominios numéricos.
- Procesamiento por lotes en Servidor: convertir ejercicios escaneados en pares (razonamiento, respuesta) para construir bases de datos de referencia, gracias al formato fijo de las etiquetas.
- Despliegue local en estaciones de trabajo: al disponer de pesos GGUF, se puede integrado en interfaces locales de agentes de estudio o notebooks sin servidor externo.
- Análisis de gráficos con preguntas cuantitativas: extracción de valores numéricos de barras, tablas o curvas cuando la tarea requiere contestar con un número concreto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM en precisión completa (fp16/bf16): aproximadamente 15-16 GB, viable en A100 40 GB, H100 80 GB, A6000 o RTX 4090 24 GB.
- En cuantización GGUF de 4 bits: en torno a 5-7 GB, lo que permite ejecución en RTX 3060 12 GB, RTX 4070 y superiores.
- Cabe en GPU de consumo: sí, en RTX 4090 (fp16) y en RTX 3060/4070 con GGUF cuantizado.
- Opciones de despliegue: llama.cpp u Ollama para GGUF; vLLM o TGI para safetensors en fp16/bf16; notebooks con Unsloth/TRL para reentrenamiento.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-VL-7B-Math-RL | 7.612 M | no disponible | Matematicas visuales con formato de razonamiento | Apache 2.0 | Hugging Face (GGUF y safetensors) |
| Qwen2.5-VL-7B-Instruct | 7.600 M aprox. | no disponible | Vision-language general | Apache 2.0 | Hugging Face |
| MathVista (dataset) | no aplica | no aplica | Benchmark de matematicas visuales | no disponible | Hugging Face (AI4Math) |

No se dispone en la información proporcionada de cifras comparativas de rendimiento entre estas alternativas; la diferencia principal respecto a Qwen2.5-VL-7B-Instruct es el ajuste por refuerzo sobre MathVista y la salida forzada con bloques de razonamiento y solución numérica.

## Limitaciones y advertencias
- Modelo especializado en respuestas numéricas: problemas con solucion textual no numérica no están cubiertos por el entrenamiento (dataset filtrado para respuestas numéricas) y puede degradar su precisión.
- Idiomas: tag `language: en`; no hay evidencia documentada de buen rendimiento en español u otros idiomas.
- Riesgo de alucinación en la lectura de imágenes complejas o de baja calidad, y necesidad de validar la extracción correcta del bloque `<SOLUTION>` en producción.
- Posible resistencia al formato en prompts fuera de distribución: si no se pide explicitamente la estructura, el modelo puede desviarse del esquema entrenado.
- Artefactos de RL documentados por el autor (`addCriterion` repetitivo), mitigados mediante penalización but no eliminados de forma garantizada.
- Licencia Apache 2.0: permite uso comercial y modificaciones, con la obligación de mantener avisos y atribuciones; no incluye garantías.
- Tamaño del repo: 29.4 GB, lo que exige espacio en disco significativo y puede complicar descargas en entornos limitados.
- Contexto y longitud máxima no documentados; el comportamiento con entradas muy largas no está garantizado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/navediqbal/Qwen2.5-VL-7B-Math-RL
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-VL-7B-Instruct
- Dataset MathVista (AI4Math/MathVista): https://huggingface.co/datasets/AI4Math/MathVista
- Unsloth (repositorio): https://github.com/unslothai/unsloth
