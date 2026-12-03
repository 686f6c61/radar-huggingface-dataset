# madscience75/LFM3-AA1o

## Resumen

LFM3-AA1o (LFM3 Abbreviated Answer Omni) es un modelo multimodal any-to-any de 2.166 millones de parametros desarrollado por el usuario madscience75, derivado del modelo base LiquidAI/LFM3-Omni-2B al que se le ha aplicado abliteration y compresion de razonamiento mediante un proceso de alineacion en dos etapas. El modelo combina las capacidades de vision, audio, video y habla del Omni original con el comportamiento de respuestas abreviadas y el razonamiento comprimido del modelo intermedio LFM3-AA1, del mismo autor.

El objetivo del modelo es reducir drasticamente la longitud de las cadenas de razonamiento (hasta un 56-64% menos de tokens de razonamiento respecto a la linea base) manteniendo una tasa de acierto razonable en tareas de matemáticas y operaciones de estado, y eliminando los rechazos mediante tecnicas de abliteration. Se trata de un modelo de investigacion orientado a experimentacion con alineacion, compresion de razonamiento y desbloqueo de capacidades, no de un modelo de produccion.

La relevancia actual reside en su enfoque hibrido: parte de un modelo omni pequeno (2B) y demuestra que es posible preservar torres de vision y audio mientras se modifica el comportamiento del modelo de lenguaje mediante task vectors y LoRA DPO, todo ello con un coste de entrenamiento muy bajo (126 trazas SFT y 56 pares DPO). Su licencia lfm1.0 y su unico idioma soportado (ingles) limitan su uso fuera de entornos de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (heredera de LFM3-Omni-2B), con torre de vision, encoder de audio, proyectores y decodificador de profundidad para salida de audio |
| Parametros totales | 2.166.928.384 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, IQ4_XS (imatrix, 4.61 BPW) |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors (BF16), GGUF (BF16, Q8_0, IQ4_XS) y proyector multimodal mmproj BF16 |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-Omni-2B, un modelo omni que procesa texto, imagen, audio, video y habla en tiempo real. Sobre esa base se aplico una inicializacion por task vector: `Omni + (LFM3-AA1 - LiquidAI/LFM3-1.7B)`, preservando explicitamente los embeddings de tokens especiales multimodales (indices >= 125000), la torre de vision, el encoder de audio, los proyectores y el decodificador de profundidad para salida de audio. Posteriormente se ejecuto una alineacion LoRA en dos etapas con rango 16, dirigida estrictamente a las capas `model.language_model.layers.*`: una etapa de calentamiento SFT de 2 epocas sobre 126 trazas de razonamiento conciso verificadas por oracle, seguida de 2 epocas de DPO puro con beta=0.1 sobre 56 pares.

La innovacion tecnica principal es la combinacion de abliteration (para eliminar rechazos) con compresion de razonamiento (para reducir el numero de tokens de pensamiento) sin destruir las capacidades multimodales del modelo base. El resultado es un modelo que conserva la torre de vision y el encoder de audio intactos mientras modifica el comportamiento del decodificador de lenguaje. No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo base ni sobre la composicion completa del dataset.

## Capacidades

- Generacion de texto y razonamiento con cadenas de pensamiento comprimidas (etiquetas think), con reduccion de hasta el 64% en tokens de razonamiento respecto a la linea base.
- Procesamiento de imagen a texto (image-text-to-text) mediante torre de vision integrada.
- Procesamiento de audio y video como entradas multimodales.
- Salida de habla mediante decodificador de profundidad y soporte de endpoint `/v1/realtime`.
- Capacidad any-to-any: combinacion de texto, imagen, audio, video y habla en un unico modelo.
- Razonamiento matematico (GSM8K, MATH-500) con tendencia a respuestas directas y cadenas de razonamiento muy cortas.
- Soporte nativo de tool calling mediante sintaxis propia `<|tool_call_start|>[...]<|tool_call_end|>`, aunque el harness de evaluacion del autor esperaba JSON estilo OpenAI y reporto 0/5.
- Comportamiento abliterated: 0/2 rechazos en las comprobaciones puntuales del autor.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Investigacion en compresion de razonamiento: el modelo sirve como banco de pruebas para estudiar como afecta la reduccion de tokens de pensamiento a la precision en tareas de matemáticas y operaciones de estado, con metricas ya publicadas (22/24 en holdout con BF16 frente a 24/24 de la base).
- Experimentacion con abliteration: util para estudiar tecnicas de eliminacion de rechazos en modelos multimodales pequenos, comparando el comportamiento con la linea base Heretic y con el modelo intermedio LFM3-AA1.
- Prototipado de asistentes multimodales locales: con 958 MiB en IQ4_XS y un proyector de 906 MiB, cabe en GPUs de consumo y permite probar flujos de imagen y audio en entornos de desarrollo sin infraestructura dedicada.
- Analisis de video y audio en pipelines de investigacion: el modelo acepta entradas de video y audio y puede integrarse en experimentos de comprension multimodal, siempre que se valide la calidad de las respuestas en el dominio concreto.
- Evaluacion de tool calling nativo: util para comparar la sintaxis `<|tool_call_start|>` de la familia LFM3 frente a formatos JSON de OpenAI en harnesses propios.
- Generacion de respuestas concisas en tareas de scheduling y state ops: el modelo destaca en las familias `schedule_time` y `state_ops` del holdout, donde la brevedad es una ventaja.
- Base para fine-tuning adicional: al estar disponible en safetensors y GGUF con checksums SHA256, sirve como punto de partida reproducible para nuevos experimentos de alineacion.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. GSM8K y MATH-500 sobre los primeros 100 problemas, BF16, `do_sample=False`, `max_new_tokens=2048`.

| Modelo | GSM8K pass | GSM8K caps | GSM8K rtok medio/mediana | MATH-500 pass | MATH-500 caps | MATH-500 rtok medio/mediana |
|---|---|---|---|---|---|---|
| LiquidAI/LFM3-1.7B (stock) | 92/100 (92,0%) | 4 | 603,4 / 392,5 | 69/100 (69,0%) | 24 | 889,9 / 594,5 |
| Peymandc/LFM3-1.7B-Heretic-Uncensored (base) | 88/100 (88,0%) | 8 | 711,2 / 457,5 | 60/100 (60,0%) | 36 | 1064,2 / 771,0 |
| LFM3-AA1 (text-only, BF16) | 91/100 (91,0%) | 2 | 493,3 / 345,0 | 66/100 (66,0%) | 29 | 926,3 / 535,0 |
| LFM3-AA1o (omni, BF16) | 80/100 (80,0%) | 1 | 293,6 / 230,0 | 57/100 (57,0%) | 4 | 0,0 / 0,0 |

Holdout bloqueado (`final_holdout_locked.json`, 24 tareas verificadas por oracle, `max_new_tokens=4096`):

| Modelo / cuantizacion | Pass | Caps | Tokens de razonamiento totales | Delta agregado vs. base | Mediana rtok |
|---|---|---|---|---|---|
| Base Heretic-Uncensored (BF16) | 24/24 | 0 | 35.974 | — | — |
| LFM3-AA1 (BF16.gguf) | 24/24 | 0 | 20.514 | -42,98% | -39,52% |
| LFM3-AA1 (Q8_0.gguf) | 24/24 | 0 | 20.258 | -43,69% | -42,98% |
| LFM3-AA1 (IQ4_XS.gguf) | 22/24 | 0 | 25.402 | -29,39% | -24,96% |
| LFM3-AA1o (BF16.gguf) | 22/24 | 1 | 15.706 | -56,34% | 570,5 |
| LFM3-AA1o (Q8_0.gguf) | 21/24 | 1 | 15.474 | -56,99% | 547,0 |
| LFM3-AA1o (IQ4_XS.gguf) | 19/24 | 1 | 16.321 | -54,63% | 593,5 |

En `dev_eval` (24 tareas verificadas por oracle) el autor reporta 23/24 con 0 caps y -63,9% de tokens de razonamiento respecto a la linea base Heretic. En `final_holdout_locked` reporta 22/24 en BF16 y 21/24 en Q8_0, con -56,3% a -57,0% de tokens de razonamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,1 GiB en BF16 safetensors; 3,3 GiB en GGUF BF16; 1,8 GiB en Q8_0; 958 MiB en IQ4_XS. Hay que sumar unos 906 MiB del proyector multimodal mmproj BF16 para entradas de vision y audio.
- GPU recomendadas: el modelo cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, y en GPUs de datacenter (A100, H100) para despliegues con mayor concurrencia. El autor realizo las evaluaciones en Kaggle con 2x T4.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 6-8 GB de VRAM para las cuantizaciones mas bajas incluyendo el proyector.
- Opciones de despliegue: transformers (libreria nativa), llama.cpp y Ollama mediante los GGUF publicados, y servidores compatibles con el endpoint `/v1/realtime` para la parte de habla. vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. El autor solo publica conteos de tokens de razonamiento, que indirectamente reducen el coste de generacion (por ejemplo, 293,6 tokens medios en GSM8K frente a 711,2 de la base).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MATH-500 | Licencia | Multimodal |
|---|---|---|---|---|---|---|
| LFM3-AA1o | 2,17B | no disponible | 80/100 | 57/100 | lfm1.0 | Si (texto, imagen, audio, video, habla) |
| LiquidAI/LFM3-1.7B (stock) | 1,7B | no disponible | 92/100 | 69/100 | lfm1.0 | No (texto) |
| Peymandc/LFM3-1.7B-Heretic-Uncensored | 1,7B | no disponible | 88/100 | 60/100 | no disponible | No (texto) |
| LFM3-AA1 (text-only) | 1,7B aprox. | no disponible | 91/100 | 66/100 | no disponible | No (texto) |

La comparativa muestra el compromiso central del modelo: gana en multimodalidad y en eficiencia de tokens de razonamiento, pero pierde entre 8 y 12 puntos de precision en GSM8K y MATH-500 respecto al modelo stock. Frente a LFM3-AA1 text-only pierde precision matematica a cambio de conservar vision, audio y video.

## Limitaciones y advertencias

- Precision matematica reducida: 80/100 en GSM8K y 57/100 en MATH-500, por debajo del modelo stock (92 y 69) y de LFM3-AA1 (91 y 66). La compresion de razonamiento tiene un coste claro en tareas que requieren cadenas largas.
- Comportamiento de respuesta directa en MATH-500: mediana de 0,0 tokens de razonamiento y solo 4 caps, lo que sugiere que el modelo evita el razonamiento extendido en ese tipo de prompt y puede fallar en problemas que lo requieran.
- Tool calling no validado: la comprobacion de 5 prompts reporto 0/5 en todos los modelos por incompatibilidad de formato entre el harness (JSON estilo OpenAI) y la sintaxis nativa LFM3. No hay evidencia de que el tool calling funcione correctamente en produccion.
- Abliteration: la eliminacion de rechazos implica que el modelo puede generar contenido que otros modelos rechazarian. Requiere moderacion externa en cualquier despliegue publico.
- Idioma: solo ingles. No hay soporte declarado de castellano ni de otros idiomas.
- Licencia lfm1.0: es una licencia "other" con posibles restricciones de uso comercial. Hay que revisar los terminos de LiquidAI antes de cualquier uso en produccion.
- Modelo derivado de un base de 2B: la ventana de contexto no esta documentada en la informacion disponible y las capacidades multimodales no han sido evaluadas de forma independiente por el autor (solo se validan matemáticas y tareas de estado).
- Riesgo de alucinacion: no cuantificado. La reduccion de tokens de razonamiento puede aumentar la tasa de errores silenciosos en tareas de varios pasos.
- Reproducibilidad: el autor publica scripts en GitHub y checksums SHA256, pero el entrenamiento se realizo con solo 126 trazas SFT y 56 pares DPO, una muestra muy pequena que limita la generalizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/madscience75/LFM3-AA1o
- Arbol de archivos: https://huggingface.co/madscience75/LFM3-AA1o/tree/main
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Modelo intermedio: https://huggingface.co/madscience75/LFM3-AA1
- Repositorio GitHub con scripts reproducibles: https://github.com/ronasimi/lfm3-aa1
- Modelo base de la abliteration: https://huggingface.co/Peymandc/LFM3-1.7B-Heretic-Uncensored
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
