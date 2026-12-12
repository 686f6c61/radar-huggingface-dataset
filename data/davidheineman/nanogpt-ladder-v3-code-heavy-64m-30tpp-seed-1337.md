# davidheineman/nanogpt-ladder-v3-code-heavy-64m-30tpp-seed-1337

## Resumen

NanoGPT 64M — Code heavy — 30 tokens per parameter es un modelo de lenguaje de pequeno tamano (64 millones de parametros) entrenado desde cero con el framework NanoGPT sobre una mezcla de datos con sesgo hacia codigo. Lo publica el usuario davidheineman en Hugging Face como parte de una linea de trabajo etiquetada "science-of-rl-data", orientada a estudiar el efecto de la composicion del corpus de preentrenamiento y del regimen de tokens por parametro sobre el comportamiento final del modelo.

El modelo se enmarca en una "escalera" (ladder) de variantes NanoGPT de distintos tamanos, mezclas de datos y presupuestos de entrenamiento; esta concreta corresponde al escalon de 64M con mezcla "code heavy" y 30 tokens por parametro, con semilla 1337. Su proposito no es competir en capacidad general, sino servir como punto de control reproducible para experimentos controlados sobre datos, escalado y, potencialmente, aprendizaje por refuerzo.

Es relevante ahora porque la comunidad de investigacion en torno a la "ciencia de los datos para RL" necesita modelos pequenos, baratos de entrenar y faciles de replicar que permitan aislar variables (proporcion de codigo, tokens por parametro, semilla) sin el coste de un modelo de gran escala. La ficha se limita a los datos disponibles en la model card, que es muy escueta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (implementacion NanoGPT) |
| Parametros totales | 64 millones (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato nativo PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch nativo NanoGPT); codigo en `model.py` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT implementado en NanoGPT, el framework minimo de Andrej Karpathy para preentrenar y afinar modelos de lenguaje. El repositorio incluye el codigo de arquitectura en `model.py` y los pesos finales en `model.pt`, lo que permite cargar el modelo sin dependencias de librerias de alto nivel. No se especifican en la model card el numero de capas, dimensiones ocultas, cabezas de atencion ni la longitud de contexto, por lo que esos hiperparametros solo pueden recuperarse inspeccionando `model.py`.

El entrenamiento se realizo sobre una mezcla de datos "code heavy" durante 30 tokens por parametro, es decir, aproximadamente 1.900 millones de tokens para 64M de parametros (cifra derivada del regimen declarado, no confirmada explicitamente en la model card). La semilla indicada es 1337. No se detalla la composicion exacta del dataset, el numero de pasos, la tasa de aprendizaje, ni si hubo etapas de ajuste fino supervisado o RLHF/DPO. La etiqueta "reinforcement-learning" del repositorio sugiere que el modelo forma parte de un estudio sobre datos para RL, pero la model card no describe ninguna etapa de RL aplicada a estos pesos. Tampoco se documentan innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.).

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano de 64M de parametros.
- Mayor familiaridad esperada con codigo que con texto general, dado el sesgo "code heavy" del corpus de preentrenamiento.
- Razonamiento de un solo paso y completado de patrones; no se documentan capacidades de razonamiento multi-paso.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Uso previsto como checkpoint de investigacion y como base para experimentos controlados, no como asistente de produccion.

## Casos de uso

- Investigacion sobre mezclas de datos: comparar esta variante "code heavy" con otras mezclas de la misma escalera para medir el efecto de la proporcion de codigo en el rendimiento downstream, manteniendo fijos tamano y presupuesto de tokens.
- Estudios de escalado de tokens por parametro: usar el regimen de 30 tokens por parametro como punto de la curva y contrastarlo con variantes de 10 o 100 tokens por parametro del mismo autor.
- Reproducibilidad de experimentos: la semilla 1337 y los pesos en `model.pt` permiten replicar exactamente el punto final del entrenamiento en estudios de variabilidad entre semillas.
- Base para experimentos de RL: al estar etiquetado como parte de "science-of-rl-data", puede servir como politica inicial en pipelines de RL sobre tareas de codigo, donde el sesgo del corpus es una variable de interes.
- Benchmarking de infraestructura: con 64M de parametros y un repo de 0,3 GB, es util para validar pipelines de entrenamiento e inferencia en NanoGPT antes de escalar a modelos mayores.
- Educacion y docencia: ilustrar el ciclo completo de preentrenamiento de un transformer desde cero con un coste computacional minimo y codigo legible.
- Pruebas de juguete en generacion de codigo: completar fragmentos cortos en entornos controlados donde la correccion no sea critica, siempre como referencia y no como herramienta de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en precision nativa ocupan aproximadamente 0,26 GB (64M parametros a 4 bytes); en fp16 unos 0,13 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia comoda; una RTX 3060, RTX 4090 o incluso una GPU integrada moderna son suficientes. Para reentrenar desde cero conviene una A100, H100 o RTX 4090, aunque el coste es bajo.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos diez anos y en muchas integradas.
- Opciones de despliegue: al estar en formato PyTorch nativo NanoGPT, el despliegue natural es cargar `model.pt` con `model.py` en un script de PyTorch. No hay pesos GGUF publicados, por lo que llama.cpp u Ollama requeririan una conversion previa. vLLM y TGI no soportan directamente este formato sin adaptacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera throughput muy alto y latencia de milisegundos en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de datos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoGPT 64M code heavy (este) | 64M | no disponible | Mezcla code heavy, 30 tokens/parametro | no disponible | Hugging Face, PyTorch nativo |
| Otras variantes de la escalera NanoGPT del mismo autor | 64M (presumiblemente) | no disponible | Distintas mezclas y regimenes de tokens | no disponible | Hugging Face |
| GPT-2 small (referencia historica) | 124M | 1024 tokens | WebText, texto general | MIT (pesos OpenAI) | Hugging Face, multiples formatos |
| Modelos tipo TinyLlama / SmolLM de ~100M | ~100M-135M | 2048 tokens | Corpus web y codigo a gran escala | Apache 2.0 en varios casos | Hugging Face, GGUF, vLLM |

La comparacion con GPT-2 small y con modelos pequenos modernos es solo orientativa: este checkpoint no busca rendimiento general, sino servir como unidad experimental reproducible. No se dispone de datos de benchmarks que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card no declara licencia; no puede asumirse uso comercial sin consultar al autor.
- No se declaran idiomas soportados; el comportamiento fuera del ingles (y del codigo) es incierto.
- Con 64M de parametros, la capacidad de razonamiento, la fidelidad factual y la coherencia en contextos largos son muy limitadas; el riesgo de alucinacion es alto en cualquier uso generativo abierto.
- El sesgo "code heavy" del corpus puede degradar el rendimiento en texto general y en tareas conversacionales.
- No hay informacion sobre sesgos de genero, raza o ideologicos del corpus de entrenamiento.
- No se documentan la longitud de contexto ni los hiperparametros de arquitectura; es necesario inspeccionar `model.py` antes de integrarlo.
- No hay pesos cuantizados publicados ni integracion con runtimes de inferencia estandar; el despliegue requiere codigo propio.
- No apto para produccion ni para decisiones automatizadas sin supervision; su uso previsto es la investigacion.
- El numero de descargas (38) y de likes (0) indica una adopcion muy baja y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-code-heavy-64m-30tpp-seed-1337
- Repositorio NanoGPT (framework de entrenamiento): https://github.com/karpathy/nanoGPT
- Perfil del autor en Hugging Face: https://huggingface.co/davidheineman
