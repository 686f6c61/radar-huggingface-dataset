# alphaedge-ai/gemma-3-270m-it-sin-32768

## Resumen

`gemma-3-270m-it-sin-32768` es una version recortada (trimmed) del modelo `google/gemma-3-270m-it` de Google, publicada por el usuario `alphaedge-ai`. El recorte se ha realizado mediante reduccion del vocabulario del tokenizer, pasando de 262.144 tokens a 32.768 tokens, lo que reduce el numero total de parametros un 54,76% (de 268.098.176 a 121.297.536 parametros) y deja el repositorio en unos 0,2 GB. El modelo esta optimizado para el idioma cingales (sinhalés, codigo `si`).

La tecnica de trimming consiste en minar los tokens mas frecuentes de un corpus del idioma objetivo (aqui 200.000 textos del dataset `lbourdois/fineweb-2-trimming`) y eliminar del vocabulario los tokens poco usados en ese idioma. El resultado es un modelo mucho mas pequeno en memoria que conserva la arquitectura y el comportamiento conversacional del modelo base, pero que pierde capacidad en idiomas distintos del cingales.

Es relevante porque demuestra una via practica para desplegar modelos de la familia Gemma 3 en entornos con recursos muy limitados y para un unico idioma, reduciendo el peso del embedding (que en modelos con vocabularios grandes supone una fraccion muy alta de los parametros totales). El modelo mantiene la licencia Gemma y la estructura de chat del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 121.297.536 (modelo recortado); 268.098.176 en el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas en el repo) |
| Idiomas soportados | cingales (`si`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 3, en su variante de texto (`gemma3_text`), derivado de `google/gemma-3-270m-it`. La modificacion respecto al base no afecta a las capas del transformer: se ha reducido exclusivamente el vocabulario del tokenizer de 262.144 a 32.768 tokens, lo que elimina el 87,50% de las entradas del vocabulario y reduce el numero de parametros del embedding y de la cabeza de salida. El total de parametros cae de 268.098.176 a 121.297.536 (54,76% menos).

El proceso de seleccion de tokens se realizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para el idioma cingales, conservando los 32.768 tokens mas relevantes para ese idioma. No se indica en la informacion disponible si hubo reentrenamiento posterior de las capas, ajuste fino adicional o calibracion tras el recorte; la model card solo describe el recorte de vocabulario y senala que el modelo "deberia comportarse de forma similar al original" con 32.768 tokens. El modelo base `gemma-3-270m-it` es una version instruction-tuned de Gemma 3 de 270M de parametros; los detalles de su entrenamiento (tokens, RLHF/DPO) no se recogen en la informacion proporcionada y pueden consultarse en el informe tecnico de Gemma 3 (arXiv:2503.19786).

## Capacidades

- Generacion de texto conversacional en cingales, con plantilla de chat (`apply_chat_template`) heredada del modelo base instruction-tuned.
- Razonamiento y generacion de texto general en cingales, limitado por el tamano de 121M de parametros.
- Soporte de generacion autoregresiva estandar con `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`).
- Compatibilidad con `text-generation-inference` y endpoints compatibles, segun los tags del repositorio.
- Capacidad multilingue muy reducida: al eliminar tokens no usados en cingales, el rendimiento en otros idiomas se degrada respecto al modelo base.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Generacion de texto en cingales en dispositivos con poca memoria: el modelo ocupa unos 0,2 GB en safetensors, por lo que puede cargarse en CPU o en GPUs de gama baja para tareas de generacion de texto en cingales.
- Prototipado rapido de asistentes conversacionales en cingales: la plantilla de chat del modelo base permite montar un chatbot multi-turno basico con `transformers` en pocas lineas de codigo.
- Despliegue en edge o entornos embebidos: al reducir el vocabulario a 32.768 tokens, la matriz de embedding y la cabeza de salida son mucho mas pequenas, lo que facilita la inferencia en dispositivos con RAM limitada.
- Filtrado y clasificacion de texto en cingales: el modelo puede usarse para tareas ligeras de generacion condicionada (resumenes cortos, reescritura, respuestas a preguntas simples) en un corpus en cingales.
- Base para ajuste fino (fine-tuning) en cingales: al tener menos parametros y un vocabulario especifico del idioma, el coste de ajuste fino y el tamano de los checkpoints son menores que en el modelo original.
- Evaluacion comparativa de tecnicas de trimming: el modelo sirve como referencia para medir la perdida de calidad al reducir el vocabulario de Gemma 3 de 262.144 a 32.768 tokens en un idioma concreto.
- Generacion de datos sinteticos o aumentacion de corpus en cingales en pipelines de bajo coste, siempre que la calidad exigida sea moderada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 121.297.536 parametros, en precision completa (fp32) ocuparia aproximadamente 0,45 GB de pesos; en bf16/fp16 unos 0,24 GB; en cuantizacion de 8 bits unos 0,12 GB y en 4 bits unos 0,06 GB, mas el overhead de activaciones y KV cache.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien cabe en GPUs de gama baja y en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 1-2 GB de VRAM libre, y tambien en CPU.
- Opciones de despliegue: `transformers` (libreria indicada en el repo), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`), y en general cualquier runtime compatible con safetensors; no se documentan conversiones a GGUF ni integracion con Ollama o llama.cpp en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-270m-it-sin-32768` | 121.297.536 | 32.768 | cingales | Gemma Terms of Use | Hugging Face (35 descargas, 0 likes) |
| `google/gemma-3-270m-it` | 268.098.176 | 262.144 | multilingue (segun model card original) | Gemma Terms of Use | Hugging Face (oficial de Google) |
| Otros modelos trimmed de Gemma 3 | no disponible | no disponible | no disponible | Gemma Terms of Use | no disponible |

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no frecuentes en cingales, por lo que el rendimiento en otros idiomas (incluido el castellano o el ingles) sera notablemente peor que en `google/gemma-3-270m-it`.
- Al ser un modelo de 121M de parametros, la capacidad de razonamiento, conocimiento factual y generacion de codigo es limitada; es propenso a alucinaciones en tareas que exigen conocimiento especifico.
- La model card no documenta evaluaciones de calidad tras el trimming; el autor solo afirma que "deberia comportarse de forma similar al original", sin datos que lo respalden.
- El modelo no esta afiliado ni respaldado por Google; el uso esta sujeto a los Gemma Terms of Use, que incluyen restricciones de uso comercial y una politica de uso prohibido que debe revisarse antes de desplegar en produccion.
- No se documentan longitudes de contexto, cuantizaciones oficiales ni resultados de benchmarks en la informacion disponible, por lo que cualquier decision de despliegue deberia ir precedida de una evaluacion propia en el dominio objetivo.
- El repositorio tiene muy poca traccion (35 descargas, 0 likes) y fue creado en 2026; no hay evidencia de mantenimiento ni de soporte comunitario.
- La tokenizacion de cingales con un vocabulario de 32.768 tokens puede producir secuencias mas largas que el tokenizer original en textos con caracteres poco frecuentes, lo que afecta al consumo de contexto y a la latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-sin-32768
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre la tecnica de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
