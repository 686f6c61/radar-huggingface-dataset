# Jadro-ML/Nejtron-25M-Instruct-GGUF

## Resumen

Nejtron-25M-Instruct-GGUF es la distribucion en formato GGUF del modelo Nejtron-25M-Instruct, desarrollado por Jadro ML. Se trata de un modelo de lenguaje conversacional muy pequeno, con 24.648.192 parametros (aproximadamente 24,6 millones), entrenado desde cero sobre historias infantiles sencillas (TinyStories) y posteriormente ajustado mediante instrucciones sobre unos 20.000 chats simples en ingles. Su proposito no es competir con modelos de gran escala, sino ofrecer un asistente conversacional minimo que quepa en cualquier dispositivo y sirva como banco de pruebas para tecnicas de cuantizacion extrema.

La relevancia de esta publicacion reside en su caracter didactico y experimental: el autor distribuye practicamente todas las variantes de cuantizacion que ofrece llama.cpp, desde F16 (16,1 bits por peso) hasta Q1_0 (2,1 bits por peso), documentando en cada caso el tamano resultante y el deterioro cualitativo observado. Esto convierte al repositorio en una referencia practica sobre los limites de la compresion de pesos en modelos diminutos, donde la tabla de tokens (mantenida a mayor precision) representa una fraccion importante del total.

El modelo solo maneja ingles, no dispone de prompt de sistema y esta pensado para conversaciones cortas: saludar, responder preguntas simples, dar consejos basicos y contar historias breves. La licencia es Apache-2.0 y los pesos se distribuyen exclusivamente en GGUF para llama.cpp y las aplicaciones construidas sobre el (LM Studio, Ollama y similares).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 24.648.192 (aprox. 24,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, Q2_K_S, Q2_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, Q1_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna (numero de capas, dimension del modelo, mecanismo de atencion ni vocabulario). Se sabe que el modelo base Nejtron-25M-Instruct fue entrenado desde cero sobre TinyStories, un corpus de historias infantiles simples generado de forma sintetica (paper arXiv:2305.07759, de Ronen Eldan y Yuanzhi Li), y despues ajustado mediante instrucciones sobre aproximadamente 20.000 chats simples en ingles. Estos chats fueron generados con Qwen3.5-9B, un modelo con licencia Apache-2.0.

El proceso de cuantizacion se realizo con las herramientas `convert_hf_to_gguf.py` y `llama-quantize` de llama.cpp. Las variantes cuantizadas, salvo F16 y Q8_0, se generaron empleando una importance matrix calculada sobre 1.500 de los chats de entrenamiento. Un detalle tecnico relevante es que la tabla de tokens se mantiene a mayor precision en todas las variantes, lo que en un modelo tan pequeno eleva los bits por peso reales por encima de lo que sugiere el nombre del tipo de cuantizacion. Los ficheros incluyen la plantilla de chat, terminan cada respuesta con el token `<|end|>` y no anteponen el token `<s>` al prompt, reflejando el formato de entrenamiento.

## Capacidades

- Generacion de texto conversacional breve en ingles.
- Saludos y respuestas a preguntas simples.
- Consejos basicos y de sentido comun.
- Narracion de historias cortas y sencillas (herencia del entrenamiento en TinyStories).
- Formato de chat mediante plantilla integrada con turnos `<|user|>` y `<|assistant|>`, cerrados con `<|end|>`.
- Compatibilidad con API estilo OpenAI a traves de `llama-server`.
- Sin soporte de tool calling ni function calling documentado.
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin capacidades de vision, audio ni modo de razonamiento extendido.
- Sin prompt de sistema: el modelo no fue entrenado con esa estructura.

## Casos de uso

- Pruebas de cuantizacion extrema: el repositorio permite comparar el comportamiento del mismo modelo desde F16 hasta 1 bit, midiendo en que punto aparecen fallos como la perdida de identidad ("I am the Mosk Cloud") o la repeticion de una sola palabra. Es util para investigar los limites de las tecnicas IQ y Q de llama.cpp.
- Docencia y divulgacion: sirve para explicar de forma tangible que es un modelo de lenguaje, como se construye una plantilla de chat y como afecta la compresion de pesos a la calidad, sin necesidad de infraestructura GPU.
- Asistente conversacional de juguete en dispositivos embebidos: con ficheros de 15-26 MB, el modelo cabe en moviles, Raspberry Pi o navegadores, ofreciendo respuestas simples a preguntas cotidianas cuando no se requiere precision factual.
- Generacion de microcuentos para prototipos: util para pruebas de interfaces de lectura, aplicaciones infantiles o demos de generacion de texto donde el contenido no necesita ser veraz, solo coherente a corto plazo.
- Validacion de pipelines de llama.cpp: el modelo permite verificar rapidamente la integracion de `llama-cli`, `llama-server` y clientes compatibles con la API de OpenAI sin consumir recursos significativos.
- Benchmark de infraestructura: por su tamano minimo, sirve como carga de prueba para medir latencia, throughput y consumo de memoria de un despliegue antes de pasar a modelos mayores.
- Experimentos de ajuste fino de bajo coste: al ser entrenable en hardware modesto, puede utilizarse como base para estudiar el efecto de datos sinteticos o de instrucciones generadas por modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta observaciones cualitativas sobre la calidad de cada cuantizacion: hasta IQ2_XXS el modelo conversa correctamente; IQ1_M e IQ1_S escriben frases pero pierden la identidad; Q2_0 y Q1_0 estan rotos (ensalada de palabras y repeticion de una sola palabra, respectivamente).

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en cualquier cuantizacion; el fichero F16 ocupa 49,5 MB y el Q4_K_M 15,7 MB, por lo que el modelo cabe holgadamente en memoria unificada o incluso en cache de CPU.
- GPU recomendadas: cualquier GPU, incluida una GTX 1050 o una iGPU integrada; tambien funciona exclusivamente en CPU.
- Cabe en cualquier GPU de consumo, e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server` con `--jinja`), LM Studio, Ollama y cualquier aplicacion basada en llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera inferencia en milisegundos incluso en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Nejtron-25M-Instruct-GGUF | 24,6 M | no disponible | Ingles | Apache-2.0 | GGUF |
| TinyStories-1M / 33M (Eldan y Li) | 1 M / 33 M | no disponible | Ingles | no disponible en la informacion | safetensors |
| SmolLM-135M-Instruct (Hugging Face) | 135 M | 2.048 tokens (referencia externa) | Ingles | Apache-2.0 | safetensors, GGUF |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens (referencia externa) | Multilingue | Apache-2.0 | safetensors, GGUF |

La comparacion con TinyStories es la mas directa por origen de datos, aunque los datos concretos de esos modelos no se han verificado en la informacion proporcionada. Frente a SmolLM-135M o Qwen2.5-0.5B, Nejtron-25M es entre 5 y 20 veces mas pequeno, pero carece de contexto documentado, capacidades multilingues y tool calling, por lo que solo es comparable en el nicho de modelos conversacionales minimos.

## Limitaciones y advertencias

- Modelo entrenado exclusivamente en ingles; no soporta castellano ni otros idiomas.
- Entrenado sobre historias infantiles y chats simples: no tiene conocimiento factual fiable y alucinara con facilidad ante preguntas tecnicas, cientificas o de actualidad.
- Sin prompt de sistema, lo que impide imponer instrucciones globales de comportamiento.
- Longitud de contexto no documentada; se espera muy limitada por el tamano del modelo, aunque no se aporta el dato.
- Las cuantizaciones por debajo de IQ2_XXS degradan gravemente la coherencia; Q2_0 y Q1_0 estan explicitamente rotas.
- La tabla de tokens a mayor precision altera los bits por peso reales, por lo que los tamanos no escalan linealmente con el nombre de la cuantizacion.
- Licencia Apache-2.0 permite uso comercial, pero los datos TinyStories estan bajo CDLA-Sharing-1.0, lo que conviene revisar si se redistribuye el modelo o datos derivados.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso, lo que descarta su uso en pipelines automatizados complejos.
- Riesgo de sesgos heredados de los chats generados por Qwen3.5-9B y de las historias sinteticas de TinyStories.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Jadro-ML/Nejtron-25M-Instruct-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-25M-Instruct
- Paper de TinyStories: https://arxiv.org/abs/2305.07759
- llama.cpp: https://github.com/ggml-org/llama.cpp
