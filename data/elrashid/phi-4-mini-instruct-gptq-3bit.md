# elrashid/Phi-4-mini-instruct-GPTQ-3bit

## Resumen

Phi-4-mini-instruct-GPTQ-3bit es una cuantizacion de 3 bits del modelo microsoft/Phi-4-mini-instruct, publicada por el usuario elrashid. Se trata de una version comprimida del modelo original de Microsoft, orientada a reducir el espacio en disco y los requisitos de memoria para facilitar su despliegue en entornos con recursos limitados. El resultado ocupa 2,5 GB en el repositorio, frente a los aproximadamente 7 GB que requeriria el modelo en precision completa (fp16).

La cuantizacion se ha realizado con GPTQModel 7.12.2, sobre torch 2.13.0 y transformers 5.20.2, usando un tamano de grupo de 128 y un conjunto de calibracion derivado de allenai/c4 (revision 1588ec454efa1a09f29cd18ddd04fe05fc8653a2, semilla 0). El modelo resultante conserva la licencia MIT del modelo base y mantiene la arquitectura phi3 con 3.634.695.168 parametros totales.

Este artefacto es relevante para quienes necesitan ejecutar Phi-4-mini-instruct en GPUs de consumo o en entornos con VRAM ajustada, a costa de una perdida de precision que el autor no documenta con metricas. No es un modelo nuevo ni un ajuste fino: es una conversión de pesos que hereda las capacidades y limitaciones del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | phi3 (transformer decoder-only) |
| Parametros totales | 3.634.695.168 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GPTQ de 3 bits, tamano de grupo 128 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es phi3, un transformer decoder-only con 3.634.695.168 parametros, tal como se refleja en los safetensors del repositorio. Al tratarse de una cuantizacion, no hay entrenamiento nuevo: los pesos se han convertido a 3 bits mediante GPTQ, un metodo de cuantizacion post-entrenamiento que minimiza el error de reconstruccion capa a capa usando un conjunto de calibracion. En este caso, la calibracion emplea allenai/c4 en una revision concreta y semilla 0, con un tamano de grupo de 128.

El proceso se ejecuto con GPTQModel 7.12.2 sobre torch 2.13.0 y transformers 5.20.2. El repositorio incluye un fichero calibration_record.txt con el numero de fragmentos de calibracion y la marca temporal de la cuantizacion. No se documentan datos sobre el entrenamiento original de Phi-4-mini-instruct (composicion del dataset, numero de tokens, si hubo RLHF o DPO) en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Phi-4-mini-instruct, aunque la cuantizacion a 3 bits puede degradar tareas que requieren precision numerica o razonamiento encadenado.
- Generacion de codigo: el modelo base esta orientado a tareas de codigo y matematicas; esta version conserva esa orientacion con la perdida de calidad propia de la cuantizacion.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para esta cuantizacion concreta.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPUs de consumo: con 2,5 GB de pesos, el modelo cabe en tarjetas con 6-8 GB de VRAM, lo que permite ejecutar un modelo de 3,6 mil millones de parametros en equipos de gama media sin necesidad de cuantizacion adicional en tiempo de ejecucion.
- Prototipado rapido de asistentes conversacionales: al ocupar poco espacio, se puede cargar y descargar rapidamente en notebooks y entornos de desarrollo para iterar sobre prompts y flujos de dialogo antes de pasar a un modelo mayor.
- Inferencia en el borde o en contenedores con memoria limitada: el tamano reducido facilita empaquetar el modelo en imagenes Docker pequenas o en dispositivos con restricciones de RAM/VRAM.
- Generacion de codigo en entornos de CI/CD con recursos acotados: para tareas de autocompletado o generacion de fragmentos de codigo en runners modestos, siempre que se valide la calidad frente al modelo original.
- Educacion e investigacion: util para estudiar el impacto de la cuantizacion a 3 bits comparando salidas con el modelo base en tareas controladas.
- Servicio de bajo coste para tareas de clasificacion o extraccion de texto: cuando la precision extrema no es critica, el ahorro de memoria y el throughput pueden compensar la perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye metricas de degradacion por cuantizacion ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB para los pesos en 3 bits, mas overhead de activaciones y cache KV (dependiente de la longitud de contexto).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070, RTX 4090; en datacenter, A100, H100 o L4 para despliegues por lotes.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM, siempre que el contexto no sea muy largo.
- Opciones de despliegue: vLLM, TGI y transformers con soporte GPTQ; llama.cpp y Ollama solo si se dispone de una conversion a GGUF (no incluida en este repositorio).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| elrashid/Phi-4-mini-instruct-GPTQ-3bit | 3.634.695.168 | no disponible | MIT | Hugging Face, 0 descargas |
| microsoft/Phi-4-mini-instruct | 3.634.695.168 (aprox.) | no disponible | MIT | Hugging Face, modelo base |
| Otras cuantizaciones de Phi-4-mini-instruct | 3.634.695.168 (aprox.) | no disponible | MIT | Hugging Face (comunidad) |

La comparativa se limita al modelo base y a otras conversiones comunitarias, ya que no se dispone de datos de rendimiento para esta cuantizacion. La diferencia principal frente al modelo base es el tamano (2,5 GB frente a aproximadamente 7 GB en fp16) y la perdida de precision asociada al formato de 3 bits.

## Limitaciones y advertencias

- La cuantizacion a 3 bits puede degradar de forma notable tareas de razonamiento matematico, codigo y recuperacion exacta de informacion; no hay metricas publicadas que cuantifiquen esa perdida.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia; no hay evidencia de validacion por parte de la comunidad.
- No se documentan los idiomas soportados ni la longitud de contexto efectiva tras la cuantizacion.
- Riesgo de alucinacion inherente al modelo base, potencialmente amplificado por la cuantizacion agresiva.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base.
- Licencia MIT: permite uso comercial, pero el autor remite a la licencia del modelo fuente; conviene verificar los terminos de microsoft/Phi-4-mini-instruct antes de un despliegue en produccion.
- El formato GPTQ requiere un runtime compatible (vLLM, TGI, transformers con GPTQ); no es directamente utilizable en llama.cpp u Ollama sin conversion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elrashid/Phi-4-mini-instruct-GPTQ-3bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
- GPTQModel: https://github.com/ModelCloud/GPTQModel
