# davidheineman/nanogpt-ladder-v3-chat-heavy-32m-10tpp-seed-1337

## Resumen

NanoGPT 32M — Chat heavy — 10 tokens per parameter es un modelo de lenguaje de pequeno tamano (32 millones de parametros) publicado por el usuario davidheineman bajo el paraguas de su proyecto "ladder-v3". Se trata de un checkpoint de investigacion orientado al estudio cientifico de datos de entrenamiento y de aprendizaje por refuerzo (etiqueta "science-of-rl-data"), no de un modelo pensado para produccion. El nombre del repositorio indica que fue preentrenado sobre una mezcla de datos con enfasis en conversacion ("chat heavy") durante 10 tokens por parametro, con semilla 1337.

El modelo sigue la implementacion clasica de NanoGPT (un transformer decoder-only tipo GPT-2 simplificado), distribuido en formato nativo de PyTorch (`model.pt`) junto con el codigo de arquitectura en `model.py`. El repositorio ocupa apenas 0,1 GB y acumula 30 descargas, lo que confirma su caracter experimental y de nicho.

Su relevancia es metodologica: sirve como punto de comparacion en escaleras ("ladder") de experimentos que varian el tamano del modelo, la composicion del dataset o el numero de tokens por parametro, para aislar el efecto de cada decision de entrenamiento. No debe confundirse con un asistente conversacional listo para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo NanoGPT (GPT-2 simplificado) |
| Parametros totales | 32M (segun nombre del repositorio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato nativo PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch nativo), codigo en `model.py` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only al estilo NanoGPT, la implementacion minimalista de GPT-2 mantenida por Andrej Karpathy. El repositorio incluye `model.py` con el codigo de la arquitectura y `model.pt` con los pesos finales en formato nativo, lo que implica que para cargar el modelo hay que usar el codigo proporcionado en lugar de una libreria estandar como `transformers`.

El entrenamiento se realizo sobre una "chat-heavy mixture" (mezcla de datos con predominio de conversacion) durante 10 tokens por parametro, es decir, aproximadamente 320 millones de tokens vistos. La semilla 1337 sugiere que forma parte de una familia de ejecuciones replicadas con distintas semillas para medir varianza. No se especifica en la model card si hubo RLHF, DPO, SFT posterior ni detalles sobre la composicion exacta del dataset. El tag "reinforcement-learning" del repositorio apunta a que el modelo se usa como base o sujeto de experimentos de RL sobre datos, no a que haya sido entrenado con RL.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano de 32M parametros.
- Modelado de conversacion: el preentrenamiento con mezcla "chat heavy" favorece la continuacion de dialogos, aunque sin garantias de coherencia multi-turno.
- No hay evidencia de soporte de tool calling ni function calling.
- No hay evidencia de capacidades de agente ni de razonamiento multi-paso.
- Capacidades multilingues: no documentadas; probablemente limitadas al idioma dominante de la mezcla de entrenamiento (no especificado).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre ciencia de datos de RL: el checkpoint sirve como punto de referencia en una escalera de experimentos que comparan mezclas de datos (chat-heavy frente a otras) manteniendo fijo el presupuesto de tokens por parametro.
- Estudio de leyes de escalado a pequena escala: con 32M parametros y 10 tokens por parametro, permite reproducir curvas de perdida en hardware modesto y validar hipotesis antes de escalar.
- Reproducibilidad y analisis de varianza entre semillas: al existir variantes con semilla 1337 y probablemente otras, se puede medir la dispersion de resultados atribuible a la inicializacion.
- Baseline en experimentos de RLHF o DPO a escala reducida: su tamano permite iterar rapidamente en pipelines de preferencia antes de trasladarlos a modelos mayores.
- Docencia y formacion: util para explicar el funcionamiento interno de un transformer GPT-2 sin la complejidad de un modelo grande.
- Pruebas de infraestructura de entrenamiento e inferencia: validar scripts de carga, tokenizacion y evaluacion con un modelo que cabe en cualquier GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (32M parametros x 4 bytes ≈ 128 MB de pesos), mas el coste del contexto y del codigo de inferencia.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU para pruebas puntuales.
- Cabe holgadamente en cualquier GPU consumer e integrada; tambien es viable en CPU.
- Opciones de despliegue: al usar formato PyTorch nativo con `model.py`, no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion previa. Requiere cargar `model.pt` con el codigo del repositorio.
- Latencia y throughput: no disponibles; por el tamano, se espera muy baja latencia en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NanoGPT 32M chat-heavy (este) | 32M | no disponible | no disponible | PyTorch nativo | Hugging Face, 30 descargas |
| GPT-2 small (OpenAI) | 124M | 1024 | MIT | safetensors, PyTorch | Ampliamente disponible |
| NanoGPT base (Karpathy) | ~124M | 1024 | MIT | PyTorch nativo | GitHub y Hugging Face |
| SmolLM-135M (Hugging Face) | 135M | 2048 | Apache 2.0 | safetensors, GGUF | Hugging Face |

La comparacion con GPT-2 small y SmolLM es orientativa por tamano y categoria (modelos pequenos de investigacion), no por rendimiento medido, ya que no hay benchmarks publicados para este checkpoint.

## Limitaciones y advertencias

- Sin licencia declarada: no se puede asumir permiso de uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- Modelo de 32M parametros: la calidad de generacion sera muy inferior a la de modelos de miles de millones de parametros; alta propension a incoherencias y alucinaciones.
- Sin informacion sobre el dataset de entrenamiento: se desconocen sesgos, composicion idiomatica y posibles contaminaciones.
- Contexto no documentado: no se puede planificar su uso en conversaciones largas sin verificar experimentalmente la ventana efectiva.
- Formato no estandar: requiere el `model.py` del repositorio; no hay soporte en herramientas de inferencia populares.
- Orientado a investigacion: no apto para produccion sin evaluacion previa exhaustiva.
- Sin garantias de soporte ni mantenimiento por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-chat-heavy-32m-10tpp-seed-1337
- Repositorio NanoGPT de referencia: https://github.com/karpathy/nanoGPT
