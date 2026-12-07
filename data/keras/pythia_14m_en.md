# keras/pythia_14m_en

## Resumen

`keras/pythia_14m_en` es un modelo de generacion de texto de tipo causal (CausalLM) publicado por el equipo de Keras en Hugging Face bajo el ecosistema KerasHub. Se trata de una implementacion de la arquitectura GPTNeoX con un tamano muy reducido: 6 capas, 4 cabezas de atencion y una dimension oculta de 128, lo que lo situa en el rango de los modelos de 14 millones de parametros. Su nombre sugiere una relacion con la familia Pythia de EleutherAI, aunque la model card no lo confirma explicitamente.

El modelo se distribuye como pesos compatibles con Keras 3, lo que permite ejecutarlo indistintamente sobre los backends de JAX, TensorFlow o PyTorch. Esta orientado a tareas de generacion de texto autoregresiva y su ventana de contexto alcanza los 2048 tokens. Por su tamano, no esta pensado para competicion con modelos de gran escala, sino como pieza de referencia, experimentacion educativa o pruebas de infraestructura dentro del ecosistema Keras.

La relevancia actual del modelo es fundamentalmente practica: demuestra el flujo de publicacion de modelos desde KerasHub y permite validar pipelines de inferencia multi-backend con un coste computacional minimo. No obstante, la informacion publicada por el autor es muy escasa (la model card esta autogenerada y sin completar), por lo que muchos datos tecnicos habituales no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPTNeoX (transformer decoder-only causal) |
| Parametros totales | aproximadamente 14 millones (segun identificador del modelo; no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (`max_sequence_length`) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 por defecto) |
| Idiomas soportados | no disponible (el sufijo `_en` sugiere ingles, sin confirmacion oficial) |
| Licencia | no disponible |
| Formato de pesos | pesos Keras (KerasHub); no se observan safetensors ni GGUF en el repositorio |
| Vocabulario | 50304 tokens |
| Capas | 6 |
| Cabezas de atencion | 4 |
| Dimension oculta | 128 |
| Dimension intermedia | 512 |
| Dropout | 0.0 |
| Activacion | GELU |
| Rotary percentage | 0.25 |
| Rotary max wavelength | 10000 |
| Layer norm epsilon | 1e-05 |
| Tie word embeddings | False |
| Backends soportados | JAX, TensorFlow, PyTorch (via Keras 3) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPTNeoX, con atencion causal, normalizacion de capa y activacion GELU. Incorpora atencion rotatoria parcial (rotary percentage de 0.25), lo que significa que solo una fraccion de las dimensiones de cada cabeza aplica embeddings posicionales rotatorios, con una longitud de onda maxima de 10000. El modelo no ata los embeddings de entrada y salida (`tie_word_embeddings: False`) y usa un vocabulario de 50304 tokens, coherente con el tokenizador de la familia GPTNeoX/Pythia.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens procesados, la composicion de los datos ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card indica que es un modelo entrenable (`trainable: True`) y que los pesos se almacenan en bfloat16. No se documentan innovaciones tecnicas adicionales mas alla del soporte multi-backend que aporta KerasHub.

## Capacidades

- Generacion de texto autoregresiva causal, con contexto de hasta 2048 tokens.
- Ejecucion sobre tres backends (JAX, TensorFlow y PyTorch) mediante la misma API de Keras 3.
- Entrenamiento y ajuste fino posteriores, ya que el modelo se publica como entrenable.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking ni capacidades de vision o audio.
- Capacidades multilingues: no disponibles; el sufijo `_en` apunta a un enfoque en ingles sin confirmacion.
- Alineacion con instrucciones: no documentada.

## Casos de uso

- Pruebas de integracion de KerasHub: sirve para validar que un pipeline de carga, tokenizacion e inferencia funciona correctamente en los tres backends antes de migrar a modelos mayores.
- Docencia y experimentacion: su tamano de 14 millones de parametros permite ejecutar experimentos de generacion de texto en CPU o en GPU de gama baja, con tiempos de iteracion muy cortos.
- Benchmark de infraestructura: util para medir latencia y throughput de frameworks de serving (por ejemplo, comparar el rendimiento de un mismo grafo en JAX frente a PyTorch) sin que el cuello de botella sea el modelo.
- Generacion de texto de relleno en pruebas de UI: permite poblar interfaces de chat o demos con texto sintetico coherente a nivel local, sin coste de API.
- Ajuste fino educativo: al ser entrenable, se puede usar para demostrar flujos de fine-tuning supervisado en Keras sobre datasets pequenos y controlados.
- Prototipado de pipelines de datos: util para comprobar el formateo de secuencias, el enmascaramiento causal y el calculo de perdida antes de escalar a modelos de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en bfloat16 para los pesos (14 millones de parametros), mas el coste de activaciones y cache KV para 2048 tokens, que es marginal.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; el modelo cabe holgadamente en tarjetas de gama baja como GTX 1650, RTX 3050 o incluso en iGPU con suficiente memoria compartida.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual e incluso en CPU.
- Opciones de despliegue: KerasHub con backend JAX, TensorFlow o PyTorch; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, dado que los pesos no se distribuyen en GGUF ni en safetensors estandar.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera una latencia de milisegundos por token en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| keras/pythia_14m_en | ~14 M | 2048 | no disponible | Hugging Face (KerasHub) | Pesos Keras, multi-backend |
| EleutherAI/pythia-14m | ~14 M | 2048 | Apache 2.0 (segun familia Pythia) | Hugging Face | Pesos PyTorch/safetensors, ampliamente usado |
| EleutherAI/pythia-70m | ~70 M | 2048 | Apache 2.0 | Hugging Face | Version mayor de la misma familia |

La comparativa con la familia Pythia original es la mas natural por nombre y tamano, pero no se dispone de confirmacion de que este modelo sea un port directo de `pythia-14m`; los datos de licencia y rendimiento del modelo de Keras no estan publicados.

## Limitaciones y advertencias

- La model card esta autogenerada y sin completar por el autor: faltan licencia, idiomas, datos de entrenamiento y evaluacion.
- Un modelo de 14 millones de parametros tiene una capacidad de razonamiento y conocimiento del mundo muy limitada; es esperable una alta tasa de incoherencias y alucinaciones en generacion libre.
- No hay informacion sobre sesgos del dataset de entrenamiento ni sobre filtros de seguridad aplicados.
- El sufijo `_en` sugiere un enfoque en ingles; el rendimiento en castellano es probablemente muy pobre y no esta evaluado.
- La licencia no esta declarada, lo que impide asumir permisos de uso comercial; debe consultarse con el autor antes de cualquier despliegue en produccion.
- El formato de pesos es especifico de KerasHub, lo que limita la compatibilidad con herramientas de serving habituales (vLLM, llama.cpp, TGI).
- No se documenta alineacion con instrucciones ni soporte de tool calling, por lo que no es adecuado como asistente conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keras/pythia_14m_en
- Documentacion de GPTNeoX en KerasHub: https://keras.io/api/keras_hub/models/gpt_neo_x
- Documentacion de model cards en Hugging Face: https://huggingface.co/docs/hub/model-cards
- Keras (sitio oficial): https://keras.io/
- Keras 3 multi-backend: https://keras.io/keras_3/
- Keras en Wikipedia: https://en.wikipedia.org/wiki/Keras
