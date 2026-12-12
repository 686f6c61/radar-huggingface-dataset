# davidheineman/nanogpt-ladder-v3-chat-heavy-8m-30tpp-seed-1337

## Resumen

NanoGPT 8M — Chat heavy — 30 tokens per parameter es un modelo de lenguaje de escala minima (8 millones de parametros) desarrollado por el usuario davidheineman en el contexto de la iniciativa "science-of-rl-data", orientada al estudio empirico de los datos empleados en aprendizaje por refuerzo. Se trata de una reproduccion de la arquitectura NanoGPT (un transformer decoder-only de estilo GPT) preentrenada sobre una mezcla de datos denominada "chat-heavy" durante 30 tokens por parametro, es decir, aproximadamente 240 millones de tokens de entrenamiento.

El modelo no esta pensado como un asistente de produccion, sino como una pieza de investigacion: forma parte de una "escalera" (ladder) de configuraciones que permiten comparar el efecto de distintas mezclas de datos y presupuestos de computo sobre el comportamiento final del modelo. Su interes actual reside en que facilita experimentos controlados y de bajo coste sobre como la composicion del corpus (en este caso, con peso elevado de datos conversacionales) influye en el aprendizaje, algo relevante para quienes investigan recetas de datos y ajuste fino.

Por su tamano (8M de parametros) y su contexto no documentado, las capacidades practicas son muy limitadas: no debe confundirse con un modelo conversacional utilizable. La ficha se centra en describir sus especificaciones, su encaje en la investigacion y sus restricciones, indicando explicitamente cuando un dato no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (NanoGPT, estilo GPT) |
| Parametros totales | 8 millones (8M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch nativo (`model.pt`), codigo de arquitectura en `model.py` |

## Arquitectura y entrenamiento

La arquitectura corresponde a NanoGPT, una implementacion minimalista y de referencia de un transformer decoder-only con atencion causal, pensada para entrenamiento e investigacion en PyTorch. El modelo tiene 8 millones de parametros y se ha preentrenado sobre una mezcla de datos "chat-heavy" durante 30 tokens por parametro, lo que equivale a unos 240 millones de tokens vistos durante el entrenamiento. El nombre incluye la semilla `seed-1337`, lo que sugiere que forma parte de una serie de ejecuciones replicadas con distintas semillas para controlar la varianza experimental.

No se dispone de informacion detallada sobre la composicion exacta del dataset, el numero de pasos, la tasa de aprendizaje, el uso de RLHF/DPO ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). La etiqueta `reinforcement-learning` y el contexto "science-of-rl-data" indican que el modelo se enmarca en un estudio sobre datos para RL, pero la model card no documenta si el entrenamiento incluye una fase de ajuste por refuerzo o si el modelo es solo la base preentrenada sobre la que se aplicarian dichas tecnicas.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano del modelo (8M de parametros).
- Entrenamiento sobre una mezcla con peso elevado de datos conversacionales ("chat-heavy"), lo que puede producir salidas con formato de dialogo, aunque sin garantias de coherencia.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- No se documenta modo de razonamiento (thinking), vision ni audio.

## Casos de uso

- Investigacion sobre recetas de datos: el modelo sirve como punto de comparacion en una "escalera" de configuraciones para medir como la mezcla chat-heavy afecta al comportamiento frente a otras mezclas, con coste de computo minimo.
- Experimentos de ablacion con semillas: la inclusion de `seed-1337` permite replicar ejecuciones y estimar la varianza entre semillas en estudios de ciencia de datos para RL.
- Docencia y formacion: util para explicar el ciclo completo de preentrenamiento de un transformer en PyTorch con un modelo que se entrena en minutos y cabe en cualquier GPU.
- Pruebas de infraestructura: sirve como modelo "smoke test" en pipelines de entrenamiento, evaluacion o despliegue antes de escalar a modelos mayores.
- Estudio de escalado de tokens por parametro: permite analizar el efecto de 30 tokens por parametro frente a otros presupuestos en un regimen de computo muy reducido.
- Generacion de texto de juguete: adecuado para demos tecnicas o tests de integracion donde se necesita un modelo pequeno que produzca tokens, sin expectativas de calidad conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (8M de parametros en fp32 ocupan unos 32 MB de pesos); el cuello de botella sera el runtime, no la memoria.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) e incluso CPU es suficiente; tambien cabe en GPUs de portatil.
- Cabe en cualquier GPU consumer, incluidas las integradas, dado el reducido tamano.
- Opciones de despliegue: PyTorch nativo con `model.py` y `model.pt`; la conversion a GGUF o su uso en llama.cpp, Ollama o vLLM no esta documentada y requeriria trabajo adicional.
- Latencia y throughput: no disponibles; por el tamano, se espera un throughput muy alto y latencia de milisegundos en hardware moderno, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NanoGPT 8M (este modelo) | 8M | no disponible | no disponible | Hugging Face |
| GPT-2 small | 124M | 1024 tokens | MIT (pesos OpenAI) | Hugging Face |
| TinyLlama 1.1B | 1.1B | 2048 tokens | Apache 2.0 | Hugging Face |
| Pythia 70M | 70M | 2048 tokens | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de escala reducida usados en investigacion; no se dispone de datos de rendimiento del modelo para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Tamano minimo (8M de parametros): la calidad del texto generado sera muy baja y no es apta para uso en produccion ni para tareas reales de asistencia.
- Riesgo elevado de alucinacion y de incoherencia, inherente a un modelo de esta escala entrenado con un presupuesto de tokens muy limitado.
- Licencia no disponible: no puede asumirse permiso para uso comercial; es necesario contactar con el autor antes de cualquier uso fuera de investigacion.
- Idiomas no declarados: se desconoce la cobertura linguistica y es probable que este sesgada hacia el idioma dominante del corpus de entrenamiento.
- Contexto no documentado: no se puede planificar su uso en conversaciones multi-turno largas sin verificar experimentalmente la ventana efectiva.
- Sesgos desconocidos: al no documentarse la composicion del dataset, no es posible evaluar sesgos de genero, raza u otros.
- Formato de pesos propietario de NanoGPT: requiere el codigo de `model.py` para cargar los pesos, lo que complica su integracion en ecosistemas estandar.
- No apto para despliegue en produccion sin una evaluacion previa exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-chat-heavy-8m-30tpp-seed-1337
- Repositorio NanoGPT (implementacion de referencia): https://github.com/karpathy/nanoGPT
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos asociados a este modelo concreto.
