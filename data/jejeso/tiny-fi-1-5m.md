# jejeso/Tiny-FI-1.5M

## Resumen

Tiny-FI-1.5M es un modelo de lenguaje de tipo decoder-only, de arquitectura Llama, entrenado desde cero con NumPy puro por el autor jejeso. Tiene 1.460.160 parametros (aproximadamente 1,46 millones), una longitud de contexto de 256 tokens y un vocabulario propio de 1181 tokens construido a partir de la propia muestra de entrenamiento. Su proposito es experimental: servir como demostracion minima de un modelo conversacional en finlandes con formato ChatML, no como sistema de produccion.

El entrenamiento se realizo integramente sobre el dataset jejeso/suomi-instruct-2747 (2591 ejemplos de entrenamiento y 156 de evaluacion), con inicializacion aleatoria (semilla 42), optimizador AdamW, 20 epocas y 12960 pasos de optimizacion, durante unas 154,5 minutos de computo activo. No parte de pesos preentrenados ni de una base modelo de terceros, lo que lo convierte en un caso de estudio reproducido desde cero y sin dependencias de PyTorch.

Es relevante para quienes investigan modelos de muy bajo coste y para el estudio de tokenizadores construidos ad hoc en lenguas de menores recursos, como el finlandes. Con solo 1,46M de parametros, su utilidad practica es limitada, pero ilustra el pipeline completo (tokenizacion, formato de chat, entrenamiento, evaluacion por perdida y serializacion en safetensors) en un entorno reducible a una unica maquina o incluso a un telefono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama decoder-only (RMSNorm, RoPE, SwiGLU, embeddings atados) |
| Parametros totales | 1.460.160 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors; no se declaran variantes cuantizadas) |
| Idiomas soportados | fi (finlandes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) |

Configuracion interna declarada: `hidden_size=160`, `num_hidden_layers=4`, `num_attention_heads=4`, `intermediate_size=448`, `vocab_size=1181`, `tie_word_embeddings=true`. Formato de chat: ChatML con etiquetas `<|im_start|>` y `<|im_end|>`.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo Llama con cuatro capas, dimension oculta de 160, cuatro cabezas de atencion y una capa feed-forward de 448 unidades ampliada con SwiGLU. Usa RMSNorm y RoPE como normalizacion y codificacion posicional, y ata los embeddings de entrada y de salida. El tokenizador es propietario: segmenta el texto en palabras Unicode y numeros, asigna tokens atomicos a las palabras mas frecuentes e incluye un mecanismo de respaldo por caracteres para las palabras raras. Los tokens especiales de ChatML son atomicos.

El entrenamiento se implemento en NumPy puro (forward, backward y AdamW escritos manualmente), sin PyTorch y sin peso preentrenado alguno. La perdida es cross-entropy de siguiente token sobre toda la conversacion en formato ChatML. Hiperparametros: learning rate de 0.003 con warmup lineal y decaimiento coseno, weight decay de 0.05, recorte global de gradiente de 1.0, tamano de lote de 4 conversaciones por paso de optimizacion, 20 epocas y 12960 pasos. El modelo se entrenó durante aproximadamente 154,5 minutos de computo activo, con interrupciones y reanudacion en un hilo y baja prioridad.

La seleccion del checkpoint se hizo por perdida de evaluacion. El mejor checkpoint por perdida sobre los tokens del asistente correspondio a la epoca 13 (1.7676) y es el publicado; su perdida de evaluacion sobre la secuencia completa fue 1.4937. El minimo de perdida de secuencia completa fue 1.4740 en la epoca 12. Al final del entrenamiento, la perdida de entrenamiento fue 0.5962 y la de evaluacion sobre secuencia completa 1.8263. El proceso es replicable con la semilla 42 y los scripts del repositorio.

## Capacidades

- Generacion de texto en finlandes con formato conversacional ChatML.
- Seguimiento basico de instrucciones cortas sobre preguntas factuales sencillas (por ejemplo, capital de Finlandia).
- Aritmetica elemental en casos simples, segun los ejemplos publicados (17 + 25 = 42).
- Traduccion muy limitada de expresiones cortas al finlandes (el ejemplo publicado de "Good morning!" devuelve "Hyvaa huomenta!").
- Generacion creativa basica (poesia, respuestas a instrucciones abiertas), con calidad muy variable.
- Capacidad de razonamiento multi-paso: no disponible; la ventana de 256 tokens limita la longitud de la interaccion.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de pensamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Estudio didactico de un pipeline completo de entrenamiento de un LLM: el repositorio permite reproducir tokenizacion, entrenamiento en NumPy, evaluacion y serializacion en safetensors con semilla fija, lo que lo hace util en cursos y talleres sobre fundamentos de transformers.
- Pruebas de tokenizadores ad hoc en finlandes: el tokenizador de palabra y caracter con vocabulario de 1181 tokens sirve para analizar cobertura y fragmentacion en una lengua de morfologia rica.
- Validacion de despliegue en entornos sin GPU: los pesos en safetensors y los scripts `tiny_lm.py` y `np_llama.py` permiten ejecutar inferencia en CPU o incluso en un telefono, como referencia de consumo minimo de memoria.
- Demostraciones de formato ChatML: al usar tokens atomicos `<|im_start|>` y `<|im_end|>`, puede emplearse para probar parsers de chat y plantillas de conversacion en sistemas propios.
- Investigacion sobre dinamicas de sobreajuste con datasets pequenos: los registros de perdida por epoca (minimo en epoca 12 y 13 y aumento posterior en validacion) ofrecen un ejemplo concreto de seleccion de checkpoint en un regimen de 2591 ejemplos.
- Integracion como caso base en pruebas de infraestructura de inferencia: sirve para validar carga de safetensors, generacion greedy con temperatura 0.0 y parada por ids especiales en entornos de CI sin dependencias pesadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos numericos de rendimiento son las perdidas de entrenamiento y evaluacion:

| Metrica | Valor |
|---|---|
| Perdida de evaluacion (tokens del asistente, epoca 13) | 1.7676 |
| Perdida de evaluacion (secuencia completa, epoca 13) | 1.4937 |
| Perdida de evaluacion (secuencia completa, minimo, epoca 12) | 1.4740 |
| Perdida de entrenamiento (final) | 0.5962 |
| Perdida de evaluacion (secuencia completa, final) | 1.8263 |
| Tamano del conjunto de evaluacion | 156 ejemplos |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 1,46M de parametros; en precision de 32 bits los pesos ocupan aproximadamente 5,8 MB, y en 16 bits unos 2,9 MB. No se publican variantes cuantizadas.
- GPU recomendadas: no requiere GPU; el repositorio esta disenado para ejecucion en NumPy puro sobre CPU.
- Cabe en GPU de consumo: si, en cualquier GPU consumer, aunque no es necesario su uso dado que el modelo cabe en memoria principal de un telefono.
- Opciones de despliegue: carga directa con los scripts del repositorio (`tiny_lm.py` y `np_llama.py`). La carga con Hugging Face Transformers es posible para pesos y config si se aportan los `input_ids` generados por `TinyTokenizer`; no hay tokenizer estandar compatible con `AutoTokenizer`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La generacion de ejemplo usa temperatura 0.0 con un maximo de 64 tokens nuevos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparacion de rendimiento con alternativas. Se comparan a continuacion caracteristicas objetivas con modelos finlandeses o de escala similar:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tiny-FI-1.5M | 1,46M | 256 tokens | Apache 2.0 | Hugging Face, safetensors, inferencia en NumPy |
| Poro-34B (Llama-2-34b fine-tuned en finlandes) | 34B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |
| Otros modelos miniatura (decenas de millones de parametros) | no disponible | no disponible | no disponible | no disponible |

La comparacion se limita a senalar que Tiny-FI-1.5M opera en una escala ordenes de magnitud inferior a los modelos finlandeses de uso general, por lo que no es directamente conmutable con ellos para tareas de produccion.

## Limitaciones y advertencias

- El propio autor declara que el modelo es experimental y no apto para produccion.
- Con 1,46M de parametros y 2591 ejemplos de entrenamiento, el conocimiento factual es minimo y no cubre eventos actuales; no es una fuente fiable de informacion.
- Riesgo alto de alucinacion: los ejemplos publicados muestran respuestas gramaticalmente simples, repeticion de frases aprendidas e incluso incoherencias (por ejemplo, "Se on Entin pelain... on Helsinta" tras responder correctamente que la capital es Helsinki).
- La ventana de contexto de 256 tokens impide conversaciones multi-turno largas.
- Solo se ha entrenado en finlandes; no se documenta capacidad multilingue.
- El tokenizador no es un tokenizador estandar de Hugging Face; `AutoTokenizer` no puede cargarlo, lo que complica la integracion con ecosistemas basados en Transformers.
- La licencia Apache 2.0 permite uso comercial, pero dadas las limitaciones tecnicas declaradas no se recomienda su utilizacion en aplicaciones de cara al usuario.
- El entrenamiento se ejecuto en un entorno muy limitado (un hilo, con interrupciones), lo cual condiciona la calidad del ajuste; las perdidas de validacion muestran sobreajuste desde la epoca 12-13.
- No se proporciona informacion sobre sesgos, datos de entrenamiento mas alla del dataset declarado ni evaluacion de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/jejeso/Tiny-FI-1.5M
- Dataset de entrenamiento: https://huggingface.co/datasets/jejeso/suomi-instruct-2747
