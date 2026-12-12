# davidheineman/nanogpt-ladder-v3-chat-heavy-16m-10tpp-seed-1337

## Resumen

NanoGPT 16M — Chat heavy — 10 tokens per parameter es un modelo de lenguaje de pequeno tamano (16 millones de parametros) entrenado con la arquitectura NanoGPT, la implementacion minimalista de GPT-2 en PyTorch creada por Andrej Karpathy. Lo desarrolla el usuario davidheineman en el contexto de un proyecto de investigacion sobre la ciencia de los datos en aprendizaje por refuerzo (etiqueta `science-of-rl-data`), y se distribuye como un checkpoint de pesos finales en formato nativo de PyTorch (`model.pt`) junto con el codigo de arquitectura (`model.py`).

El modelo se ha preentrenado sobre una mezcla de datos orientada a conversacion ("chat heavy") durante 10 tokens por parametro, lo que equivale a unos 160 millones de tokens de entrenamiento. Esta escala es deliberadamente reducida: el objetivo no es competir en capacidad con modelos de produccion, sino servir como unidad experimental reproducible para estudiar como la composicion de los datos de entrenamiento afecta al comportamiento del modelo. El sufijo `seed-1337` indica que forma parte de una serie de ejecuciones con semillas fijas, pensadas para comparaciones controladas.

Por su tamano, es relevante para quienes investigan dinamicas de entrenamiento a escala pequena, ablaciones de mezcla de datos y reproducibilidad de experimentos, no para despliegues reales de generacion de texto. No se dispone de informacion publica sobre licencia, idiomas soportados ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-2 (implementacion NanoGPT) |
| Parametros totales | 16M (aproximadamente 16 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch nativo (`model.pt`); codigo de arquitectura en `model.py` |
| Tokens de entrenamiento | 10 tokens por parametro (aproximadamente 160M tokens) |
| Mezcla de datos | "chat heavy" (orientada a conversacion) |
| Semilla | 1337 |
| Libreria | PyTorch |
| Tamano del repositorio | 0,1 GB |
| Descargas | 29 |
| Likes | 0 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo GPT-2 implementado con NanoGPT, el codigo de referencia de Karpathy que reproduce fielmente el bloque transformer original (atencion multi-cabeza causal, capas feed-forward con activacion Gelu, normalizacion de capa pre-LN y embeddings posicionales aprendidos). Con 16 millones de parametros, se situa en la misma escala que GPT-2 small recortado o que los modelos de juguete usados en docencia e investigacion de dinamicas de entrenamiento.

El entrenamiento consistio en un preentrenamiento de lenguaje autorregresivo estandar (prediccion del siguiente token con entropia cruzada) sobre una mezcla de datos etiquetada como "chat heavy", es decir, con mayor peso de datos conversacionales frente a texto generico. La duracion se fija en 10 tokens por parametro, un regimen de computo muy por debajo de las leyes de escala habituales (que recomiendan del orden de 20 tokens por parametro o mas) y coherente con un experimento controlado de ablacion de datos. No se documenta en la model card el uso de RLHF, DPO ni tecnicas de alineacion posteriores; la etiqueta `reinforcement-learning` del repositorio parece referirse al marco de investigacion (ciencia de los datos en RL) mas que a un ajuste por refuerzo aplicado al modelo. Tampoco se especifican innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento.

## Capacidades

- Generacion de texto autorregresiva basica a nivel de token, limitada por el reducido numero de parametros.
- Modelado de lenguaje condicionado a contexto conversacional, dado el sesgo "chat heavy" de la mezcla de entrenamiento.
- Reproduccion de experimentos de entrenamiento con semilla fija (1337), util para comparaciones controladas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; no se especifican idiomas.
- No se documentan capacidades especiales como modo de pensamiento (etiquetas think), vision o audio.

## Casos de uso

- Investigacion sobre mezclas de datos: el modelo sirve como punto de comparacion en ablaciones donde se varia la proporcion de datos conversacionales frente a texto generico, manteniendo fijos arquitectura, semilla y presupuesto de tokens.
- Reproducibilidad de experimentos: al incluir la semilla 1337 y los pesos finales, permite replicar exactamente una ejecucion concreta y verificar resultados de terceros.
- Docencia de entrenamiento de LLM: con 16M de parametros y 0,1 GB de repositorio, se puede entrenar y ejecutar en una unica GPU de consumo, lo que lo hace adecuado para practicas de preentrenamiento y ajuste fino.
- Pruebas de infraestructura y pipelines: sirve como modelo de humo para validar herramientas de serializacion, carga de checkpoints PyTorch y scripts de evaluacion antes de escalar a modelos mayores.
- Estudio de leyes de escala a escala reducida: permite medir perdida frente a tokens por parametro en el regimen de 10 tokens por parametro y contrastar con predicciones teoricas.
- Analisis de sesgos y comportamiento conversacional en modelos pequenos: al estar entrenado con mezcla "chat heavy", es un sujeto de estudio para observar como el sesgo de dominio aparece ya en modelos de 16M de parametros.
- Generacion de texto de baja exigencia en entornos con recursos minimos: puede producir continuaciones de texto cortas en CPU, aunque sin garantias de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 (16M de parametros ocupan aproximadamente 64 MB en pesos); el repositorio completo pesa 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; no requiere A100 ni H100.
- Cabe holgadamente en GPU de consumo: GTX 1050 Ti, GTX 1650, RTX 3050, RTX 4060 y superiores; tambien funciona en CPU.
- Opciones de despliegue: carga directa con PyTorch usando `model.py` y `model.pt`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que los pesos estan en formato nativo de NanoGPT y no en safetensors ni GGUF.
- Latencia y throughput: no disponibles; por el tamano del modelo, la inferencia en GPU de consumo seria del orden de milisegundos por token, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Formato |
|---|---|---|---|---|---|
| NanoGPT 16M chat heavy (este modelo) | 16M | no disponible | 10 tokens/parametro, mezcla chat heavy | no disponible | PyTorch (`model.pt`) |
| GPT-2 small (OpenAI) | 124M | 1024 tokens | WebText, aproximadamente 20 tokens/parametro | MIT (pesos publicos) | PyTorch, safetensors, GGUF (via conversion) |
| NanoGPT de referencia (Karpathy) | configurable (tipicamente 10M-124M) | configurable | Shakespeare o OpenWebText | MIT (codigo) | PyTorch |
| TinyLlama 1.1B | 1,1B | 2048 tokens | 3 billones de tokens | Apache 2.0 | safetensors, GGUF |

La comparacion con GPT-2 small y TinyLlama es solo orientativa: este modelo es dos ordenes de magnitud menor en parametros y no dispone de evaluaciones publicadas que permitan contrastar rendimiento. Su interes es metodologico, no competitivo.

## Limitaciones y advertencias

- Capacidad muy limitada: con 16M de parametros y 10 tokens por parametro, la calidad de generacion sera baja y propensa a incoherencias y repeticiones.
- Riesgo alto de alucinacion: el modelo no tiene conocimiento factual fiable y puede generar afirmaciones falsas con aparente fluidez.
- Sesgos desconocidos: la mezcla "chat heavy" puede introducir sesgos de dominio y de estilo conversacional no documentados; no se han publicado analisis de sesgo.
- Limitaciones de contexto e idioma: no se especifican la longitud de contexto ni los idiomas de entrenamiento, por lo que no se puede garantizar un comportamiento correcto fuera del ingles o de textos cortos.
- Licencia no disponible: no hay terminos publicados, lo que impide confirmar si el uso comercial esta permitido; se recomienda contactar con el autor antes de cualquier uso en produccion.
- Formato no estandar: los pesos en `model.pt` requieren el codigo de `model.py` del repositorio; no hay conversion documentada a safetensors, GGUF ni a formatos de servidores de inferencia.
- No apto para produccion: sin benchmarks, sin alineacion documentada y con un numero de descargas muy bajo (29), no debe usarse en sistemas reales de atencion al cliente, generacion de codigo ni agentes.
- Fecha de creacion futura en los metadatos (2026): conviene verificar la integridad y procedencia del repositorio antes de reutilizarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-chat-heavy-16m-10tpp-seed-1337
- Repositorio NanoGPT de Andrej Karpathy (arquitectura de referencia): https://github.com/karpathy/nanoGPT
- Repositorio nanochat de Andrej Karpathy (proyecto relacionado de entrenamiento a escala reducida): https://github.com/karpathy/nanochat
- Perfil del autor en Hugging Face: https://huggingface.co/davidheineman
