# Jadro-ML/Nejtron-1-25M-Instruct-GGUF

## Resumen

Nejtron-1-25M-Instruct-GGUF es la distribucion en formato GGUF del modelo de chat Nejtron-1-25M-Instruct, desarrollado por Jadro ML. Se trata de un modelo de lenguaje extremadamente pequeno, con 24,6 millones de parametros, entrenado desde cero sobre historias infantiles sencillas (TinyStories) y posteriormente ajustado mediante instrucciones sobre aproximadamente 20.000 conversaciones simples en ingles. Su proposito no es competir con modelos de gran escala, sino ofrecer una alternativa minima, ligera y ejecutable en practicamente cualquier dispositivo.

La relevancia de esta publicacion reside en su caracter didactico y experimental: demuestra que un modelo de menos de 25 millones de parametros puede mantener conversaciones basicas (saludos, preguntas simples, consejos sencillos y cuentos cortos) cuando se entrena con datos muy acotados y se cuantiza en un rango completo de precisiones, desde F16 hasta 1 bit. El repositorio GGUF incluye todas las variantes de cuantizacion que ofrece llama.cpp, lo que permite estudiar el impacto de la compresion en un modelo de este tamano.

El modelo esta pensado para ejecutarse con llama.cpp y las aplicaciones construidas sobre el (LM Studio, Ollama y similares), y su licencia Apache-2.0 facilita su uso y redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la configuracion interna en la informacion disponible) |
| Parametros totales | 24.648.192 (24,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, Q2_K_S, Q2_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, Q1_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de tratarse de un modelo transformer de 24,6 millones de parametros. El entrenamiento se realizo en dos fases: primero un preentrenamiento desde cero sobre TinyStories, un corpus de historias infantiles sencillas en ingles (paper arXiv:2305.07759, de Ronen Eldan y Yuanzhi Li, bajo licencia CDLA-Sharing-1.0), y despues un ajuste de instrucciones sobre aproximadamente 20.000 conversaciones simples en ingles generadas con Qwen3.5-9B (Apache-2.0).

Las cuantizaciones (salvo F16 y Q8_0, que no la usan) se generaron con una matriz de importancia calculada sobre 1.500 de las conversaciones de entrenamiento, mediante `convert_hf_to_gguf.py` y `llama-quantize` de llama.cpp. La tabla de tokens se mantiene a mayor precision en todas las variantes, lo que explica que los bits por peso efectivos sean superiores a los que sugiere el nombre del tipo de cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles: saludos, respuestas a preguntas simples, consejos sencillos y cuentos cortos.
- Formato de chat con plantilla integrada en los ficheros GGUF: `<|user|>...<|end|><|assistant|>...<|end|>`.
- Detencion automatica al final de cada respuesta mediante el token `<|end|>`.
- No incorpora system prompt en el formato de chat.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Prototipado y educacion: el modelo permite experimentar con inferencia local en llama.cpp, LM Studio u Ollama en un portatil o incluso en un movil, con ficheros de entre 6,5 MB y 49,5 MB, lo que lo hace ideal para ensenar conceptos de cuantizacion y despliegue.
- Estudio del efecto de la cuantizacion: el repositorio incluye todas las variantes de llama.cpp desde F16 hasta 1 bit, permitiendo comparar calidad y tamano en un mismo modelo (por ejemplo, IQ2_XXS sigue conversando, IQ1_M e IQ1_S pierden coherencia de identidad, Q2_0 y Q1_0 estan rotos).
- Chatbot de juguete o demo: integrable en una pagina local mediante `llama-server` con API estilo OpenAI, para mostrar un asistente conversacional minimo sin coste de infraestructura.
- Generacion de cuentos cortos infantiles en ingles: su entrenamiento sobre TinyStories le permite producir narraciones breves y simples, util como generador de texto de ejemplo en pruebas de pipelines.
- Pruebas de integracion de llama.cpp: por su reducido tamano, sirve como modelo de smoke test para validar instalaciones de llama.cpp, plantillas Jinja (`--jinja`) y flujos de servidor local.
- Investigacion sobre modelos pequenos: util como linea base en estudios de escalado, destilacion o ajuste de instrucciones con presupuestos minimos de computo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en todas las cuantizaciones; F16 ocupa 49,5 MB y las variantes de 4 bits rondan los 15-16 MB.
- GPU recomendadas: cualquier GPU, incluida una iGPU o incluso CPU pura; no se requiere GPU dedicada.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, GTX 1650, iGPU) y en dispositivos moviles o Raspberry Pi.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), LM Studio, Ollama y cualquier aplicacion construida sobre llama.cpp. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una generacion muy rapida incluso en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Nejtron-1-25M-Instruct-GGUF | 24,6 M | No disponible | Ingles | Apache-2.0 | GGUF | Entrenado sobre TinyStories y ~20.000 chats |
| Nejtron-1-25M-Instruct (base) | 24,6 M | No disponible | Ingles | Apache-2.0 | Safetensors | Modelo original sin cuantizar |
| TinyStories-based models (referencia) | Variable (tipicamente 1M-33M) | No disponible | Ingles | Variable | Variable | Familia de modelos del paper arXiv:2305.07759 |

No se dispone de datos comparativos de rendimiento con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Tamano muy reducido (24,6 M de parametros): la calidad conversacional es muy limitada; solo maneja saludos, preguntas simples, consejos basicos y cuentos cortos.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Riesgo elevado de alucinacion y de incoherencia, especialmente en cuantizaciones por debajo de IQ2_XXS: IQ1_M e IQ1_S pierden la identidad ("I am the Mosk Cloud"), y Q2_0 y Q1_0 estan rotos (word salad o repeticion de una palabra).
- No dispone de system prompt en el formato de chat, lo que limita el control del comportamiento.
- Longitud de contexto no documentada; no es apto para tareas que requieran contexto largo.
- No soporta tool calling, agentes, vision ni razonamiento avanzado.
- Aunque la licencia es Apache-2.0, los datos de TinyStories estan bajo CDLA-Sharing-1.0 y las conversaciones se generaron con Qwen3.5-9B (Apache-2.0); conviene revisar las implicaciones de licencia de los datos de entrenamiento antes de un uso comercial.
- No apto para produccion en tareas que requieran fiabilidad factual o precision.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Instruct-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Instruct
- Paper TinyStories: https://arxiv.org/abs/2305.07759
- llama.cpp: https://github.com/ggml-org/llama.cpp
