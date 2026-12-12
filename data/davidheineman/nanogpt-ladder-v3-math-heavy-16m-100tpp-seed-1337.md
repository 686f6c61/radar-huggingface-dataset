# davidheineman/nanogpt-ladder-v3-math-heavy-16m-100tpp-seed-1337

## Resumen

NanoGPT 16M — Math heavy — 100 tokens per parameter es un modelo de lenguaje de pequeno tamano (16 millones de parametros) entrenado desde cero con el framework NanoGPT sobre una mezcla de datos con alta proporcion de contenido matematico. Lo desarrolla el usuario davidheineman y forma parte de una familia de modelos etiquetada como "ladder v3", orientada a la investigacion sobre ciencia de los datos de entrenamiento y aprendizaje por refuerzo (science-of-rl-data, reinforcement-learning).

El modelo no esta pensado como un asistente conversacional ni como un producto final, sino como una pieza experimental dentro de una escalera (ladder) de modelos de distintos tamanos y mezclas de datos, que permite estudiar como afectan la composicion del corpus y el presupuesto de tokens por parametro al comportamiento del modelo. El sufijo "100tpp" indica que se entrenó con 100 tokens por parametro, es decir, aproximadamente 1.600 millones de tokens, y "seed-1337" fija la semilla de inicializacion y mezcla para hacer el experimento reproducible.

Su relevancia es metodologica: ofrece un punto de comparacion controlado y reproducible para estudiar el efecto de una mezcla rica en matematicas en un transformer decoder-only muy pequeno. No es un modelo competitivo en benchmarks generales ni esta destinado a despliegues en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (NanoGPT) |
| Parametros totales | 16 millones (16M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato nativo PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch nativo), codigo en `model.py` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de NanoGPT, una implementacion minimalista de un transformer decoder-only con atencion causal, pensada para entrenamiento e investigacion en PyTorch. Con 16 millones de parametros se situa en el rango de los modelos de juguete o de laboratorio, muy por debajo de los modelos de uso practico. El repositorio incluye el codigo de arquitectura en `model.py` y los pesos finales en `model.pt`, lo que permite reconstruir el modelo sin dependencias de frameworks de alto nivel.

El entrenamiento se realizó sobre una "mezcla math-heavy", es decir, un corpus con una proporcion elevada de contenido matematico, durante 100 tokens por parametro (aproximadamente 1.600 millones de tokens). La semilla 1337 sugiere que el experimento forma parte de una serie controlada en la que se varian la mezcla de datos y el presupuesto de computo manteniendo fija la inicializacion. No se dispone de informacion sobre el numero exacto de tokens, la composicion detallada del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano del modelo.
- Exposicion a contenido matematico durante el preentrenamiento, lo que puede reflejarse en la generacion de expresiones y razonamientos aritmeticos simples.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Investigacion sobre mezclas de datos: comparar este modelo con otras variantes de la ladder para medir el efecto de una mezcla math-heavy en el comportamiento del modelo.
- Reproducibilidad de experimentos: la semilla fija y el formato nativo permiten replicar el entrenamiento y las evaluaciones en entornos de laboratorio.
- Estudios de scaling a pequena escala: analizar como varia el rendimiento con el presupuesto de tokens por parametro en modelos de 16M.
- Docencia y formacion: usar el codigo de `model.py` y los pesos como ejemplo didactico de un transformer decoder-only completo y entrenable.
- Pruebas de infraestructura: validar pipelines de entrenamiento, evaluacion y serializacion con un modelo de bajo coste computacional.
- Baseline para experimentos de RL sobre datos: servir como punto de partida en estudios de science-of-rl-data antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa para 16M de parametros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente todas las tarjetas actuales (RTX 3060, RTX 4090, etc.) e incluso en hardware integrado.
- Opciones de despliegue: el formato nativo es PyTorch (`model.pt` con `model.py`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, aunque seria posible exportarlo a otros formatos con trabajo adicional.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NanoGPT 16M math-heavy 100tpp (este) | 16M | no disponible | no disponible | Hugging Face |
| Otras variantes de la ladder v3 de davidheineman | no disponible | no disponible | no disponible | Hugging Face |
| GPT-2 small (referencia de tamano) | 124M | 1024 | MIT (segun publicacion original) | Amplia |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de 16M de parametros: capacidad linguistica y de razonamiento muy limitada; no apto para tareas de produccion.
- Riesgo elevado de alucinacion y de generar texto incoherente, especialmente fuera del dominio matematico.
- Sesgos conocidos: no documentados, pero heredados de la mezcla de datos de entrenamiento no especificada.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Licencia no disponible: no se puede asumir permiso para uso comercial; conviene contactar con el autor antes de cualquier uso mas alla de la investigacion.
- Orientado a experimentacion en ciencia de datos de entrenamiento, no a despliegue como asistente.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-math-heavy-16m-100tpp-seed-1337
- Repositorio NanoGPT (referencia de la arquitectura): https://github.com/karpathy/nanoGPT
