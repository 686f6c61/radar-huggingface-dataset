# Max-ng/Prime-Inkling-2-Mini-GGUF

## Resumen

Prime-Inkling-2-Mini es una modificación del modelo Inkling 2 Mini de Thinking Machines en la que se sustituyen los controladores de puerta (gate controllers) que operan por token en cada pasada del bloque de pesos compartidos por vectores de puerta fijos, ajustados en forma cerrada contra el modelo original. El resultado es una variante que reduce drásticamente el coste aritmético de las puertas (de 56,6 M a 0,44 M de multiplicaciones-sumas por token) y el tamaño de sus pesos (de 108 MiB a 1,69 MiB), manteniendo el resto de pesos idénticos a los del modelo base. No hay reentrenamiento: el autor, Max-ng, aplica el método descrito en el artículo "Loop Neural Networks for Parameter Sharing" (Ng y Wang, 2024).

El modelo base Inkling 2 Mini es un transformer con pesos compartidos en bucle (looped transformer), una arquitectura en la que un bloque de capas se reutiliza varias veces por token. El repositorio publicado es una cuantización GGUF en formato IQ4_NL de 17,5 GB, pensada para llama.cpp. Los pesos originales suman 26.042.515.968 parámetros (aproximadamente 26 mil millones), lo que sitúa al modelo en la gama alta de consumo de memoria para inferencia local.

La relevancia de esta ficha radica en dos factores: por un lado, documenta una técnica de compresión estructural (eliminación de controladores dinámicos por puertas fijas) que mejora la velocidad de decodificación sin pérdida apreciable de precisión en las pruebas del autor; por otro, advierte de que el GGUF requiere un build modificado de llama.cpp, ya que la versión estándar rechaza el archivo por tensores ausentes. Es, por tanto, una variante experimental orientada a usuarios con capacidad de compilar llama.cpp desde una rama específica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos compartidos en bucle (looped transformer) y puertas fijas por token |
| Parametros totales | 26.042.515.968 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL (único archivo publicado) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0, sujeta a la Model Acceptable Use Policy de Thinking Machines |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini emplea una arquitectura de transformer con compartición de parámetros en bucle: un bloque de pesos se recorre varias veces por token y, en cada pasada, un controlador de puerta específico modula la contribución del bloque. Prime-Inkling-2-Mini elimina ese controlador dinámico y lo reemplaza por vectores de puerta fijos, ajustados en forma cerrada contra el modelo original. No hay entrenamiento ni ajuste fino: todos los demás pesos son los originales de Inkling 2 Mini. Según el autor, la modificación reduce la aritmética de puertas por token de 56,6 M a 0,44 M de multiplicaciones-sumas y el peso de las puertas de 108 MiB a 1,69 MiB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. La model card del repositorio cuantizado no detalla estos aspectos y se limita a describir la modificación estructural y los resultados de evaluación del autor. La innovación técnica destacable es precisamente la sustitución de controladores dinámicos por puertas fijas, que el autor enmarca en el artículo de Ng y Wang (2024) sobre compartición de parámetros en redes neuronales en bucle.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` del repositorio.
- Razonamiento con modo de pensamiento (thinking mode) activable y desactivable, tal como reflejan las métricas de precisión "thinking on" y "thinking off" del autor.
- Inferencia compatible con llama.cpp y con la API de endpoints compatibles (`endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: el archivo IQ4_NL de 17,5 GB permite ejecutar un modelo de 26 mil millones de parámetros en una única GPU con 24 GB de VRAM, como una RTX 3090 o una RTX 4090, usando el build modificado de llama.cpp.
- Evaluación de técnicas de compresión estructural: investigadores interesados en compartición de parámetros y transformers en bucle pueden reproducir el ajuste de puertas fijas y comparar la pérdida en WikiText-2 (2,599 nats por token frente a 2,576 del original) y la precisión en held-out.
- Prototipado de asistentes conversacionales con razonamiento: el modo thinking permite alternar entre respuestas rápidas y cadenas de razonamiento más largas, útil para experimentar con presupuestos de cómputo variables en tareas de pregunta-respuesta.
- Inferencia en Apple Silicon: el autor reporta 37,8 tok/s en decodificación sobre un M3 Max, lo que hace viable su uso en portátiles de gama alta para tareas de generación de texto interactiva.
- Servicio de generación de texto autoalojado: mediante `llama-server` se puede exponer una API compatible con OpenAI para integrarla en aplicaciones internas, siempre que se compile la rama `prime-inkling` del repositorio de llama.cpp.
- Comparación de rendimiento entre variantes: el repositorio permite medir el impacto de las puertas fijas en velocidad de prefill (2.657 tok/s frente a 2.471 tok/s en RTX 3090) y decodificación, como base para estudios de eficiencia.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor y comparan Prime-Inkling-2-Mini con Inkling 2 Mini. No son benchmarks estándar (MMLU, HumanEval, GSM8K) sino métricas propias de precisión en held-out y pérdida de lenguaje.

| Metrica | Inkling 2 Mini | Prime-Inkling-2-Mini |
|---|---:|---:|
| Aritmética de puertas por token (multiply-adds) | 56,6 M | 0,44 M |
| Pesos de puertas | 108 MiB | 1,69 MiB |
| Velocidad de decodificación, Apple M3 Max | 33,6 tok/s | 37,8 tok/s |
| Velocidad de decodificación, RTX 3090 | 90,9 tok/s | 95,3 tok/s |
| Velocidad de prefill, RTX 3090 | 2.471 tok/s | 2.657 tok/s |
| Precisión held-out, thinking on (n = 130, greedy, límite 2.000 tokens) | 128 | 130 |
| Precisión held-out, thinking off (n = 486) | 258 | 264 |
| Pérdida WikiText-2 (nats por token) | 2,576 | 2,599 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo IQ4_NL ocupa 17,5 GB, por lo que se necesita al menos esa cantidad de memoria, más overhead de contexto y caché KV. Con contexto largo, el requisito puede superar los 20 GB.
- GPU recomendadas: RTX 3090 (24 GB) y RTX 4090 (24 GB) son suficientes para el archivo IQ4_NL; el autor reporta 95,3 tok/s en decodificación y 2.657 tok/s en prefill sobre RTX 3090. Para mayor margen de contexto, se recomiendan A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más de VRAM. En GPUs de 16 GB o menos no cabe el archivo IQ4_NL completo.
- Opciones de despliegue: llama.cpp con la rama `prime-inkling` del repositorio de Max-ng (obligatorio, ya que la versión estándar falla con error de tensor ausente). El autor proporciona instrucciones de compilación con `-DGGML_CUDA=ON` para CUDA y sin esa opción para macOS. No se mencionan vLLM, Ollama ni TGI como compatibles.
- Latencia y throughput estimados: 37,8 tok/s en decodificación sobre Apple M3 Max; 95,3 tok/s en decodificación y 2.657 tok/s en prefill sobre RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| Prime-Inkling-2-Mini | 26,0 B | No disponible | Apache 2.0 | GGUF en HF | Requiere llama.cpp modificado |
| Inkling 2 Mini (base) | 26,0 B | No disponible | Apache 2.0 | Pesos originales en HF | Controladores de puerta dinámicos |
| Alternativas de tamaño similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos verificables en la información proporcionada |

La única comparación con datos concretos es frente al modelo base Inkling 2 Mini, recogida en la sección de benchmarks. No se dispone de información sobre otros modelos de la misma categoría (mismo tamaño o misma tarea) que permita una comparativa adicional fiable.

## Limitaciones y advertencias

- El GGUF no funciona con llama.cpp estándar: requiere compilar la rama `prime-inkling` del repositorio de Max-ng. Hasta que el cambio se fusione en upstream, la experiencia de uso es frágil y depende de un fork.
- Solo se publica una cuantización (IQ4_NL, 17,5 GB). No hay variantes Q4_K_M, Q5_K_M, Q8_0 ni FP16, lo que limita el ajuste fino entre calidad y memoria.
- La pérdida en WikiText-2 empeora ligeramente respecto al original (2,599 frente a 2,576 nats por token), aunque la precisión en held-out mejora en las pruebas del autor. Los tamaños de muestra son pequeños (n = 130 y n = 486), por lo que las diferencias de precisión no son estadísticamente concluyentes.
- Riesgo de alucinación: no cuantificado en la información disponible. Al ser un modelo de 26 mil millones de parámetros sin datos publicados de benchmarks estándar, no se puede estimar su tasa de alucinación.
- Sesgos conocidos: no disponibles. La model card no documenta sesgos ni evaluaciones de seguridad.
- Idiomas soportados: no disponibles. No se puede confirmar el rendimiento en castellano ni en otros idiomas distintos del inglés.
- Restricciones de licencia: Apache 2.0, pero sujeta a la Model Acceptable Use Policy de Thinking Machines, que cubre también las versiones modificadas. Es necesario revisar dicha política antes de un uso comercial.
- El proyecto no está afiliado ni respaldado por Thinking Machines; es una modificación de terceros.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas que requieran ventanas largas sin verificación empírica.
- El autor reporta una actualización del 6 de diciembre de 2026 con hasta un 33 % menos de "thinking" manteniendo la precisión, pero no se detallan los cambios técnicos de esa revisión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Max-ng/Prime-Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del método y resultados: https://github.com/max-ng/prime-inkling-2-mini
- Fork de llama.cpp con el cambio de puertas fijas: https://github.com/max-ng/llama.cpp
- Artículo: Loop Neural Networks for Parameter Sharing (Ng y Wang, 2024): https://arxiv.org/abs/2409.14199
- Política de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
