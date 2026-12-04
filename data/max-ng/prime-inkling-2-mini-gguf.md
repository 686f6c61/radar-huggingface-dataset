# Max-ng/Prime-Inkling-2-Mini-GGUF

## Resumen

Prime-Inkling-2-Mini es una modificación del modelo Inkling 2 Mini de Thinking Machines, publicada por Max-ng como cuantización GGUF lista para llama.cpp. La modificación sustituye los controladores de puerta (gate controllers) que el modelo base aplica en cada pasada de su bloque de pesos compartidos por vectores de puerta fijos, ajustados en forma cerrada contra el modelo original. No hay reentrenamiento: todos los demás pesos son los del modelo base.

El modelo base emplea una arquitectura de transformer con bucles (looped transformer) en la que un bloque de pesos se reutiliza varias veces, y cada pasada se combina mediante un controlador de puerta que se ejecuta por token. Esa puerta consume 56,6 millones de multiplicaciones-sumas por token y 108 MiB de pesos. La variante Prime reduce esa carga a 0,44 millones de operaciones y 1,69 MiB, lo que se traduce en mejoras de velocidad de decodificación y prefill con una precisión prácticamente idéntica en las evaluaciones reportadas.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de compresión estructural (eliminación de parámetros de puerta mediante ajuste en forma cerrada) aplicable a arquitecturas con pesos compartidos; por otro, advierte de que el artefacto GGUF requiere un build parcheado de llama.cpp y no funciona con la versión estándar. El modelo tiene 26.042.515.968 parámetros y se distribuye en una única cuantización IQ4_NL de 17,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) y bloque de pesos compartidos; puertas fijas por token en lugar de controlador aprendido |
| Parametros totales | 26.042.515.968 |
| Parametros activos | no disponible (no es MoE; el bucle reutiliza pesos, no los activa de forma dispersa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL (única incluida en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0, sujeta a la Model Acceptable Use Policy de Thinking Machines |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors no se incluye en este repo |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer con bucles: un bloque de pesos compartidos se aplica repetidamente y cada pasada se fusiona mediante un controlador de puerta que se evalúa para cada token. Prime-Inkling-2-Mini elimina ese controlador y lo reemplaza por vectores de puerta fijos, ajustados en forma cerrada contra las activaciones del modelo original. Según la model card, el resto de pesos no se modifica y no se realiza ningún entrenamiento adicional. La innovación se describe en el artículo "Loop Neural Networks for Parameter Sharing" (Ng y Wang, 2024, arXiv:2409.14199).

El ahorro estructural es medible: la aritmética de puerta por token pasa de 56,6 millones de multiplicaciones-sumas a 0,44 millones, y los pesos de puerta de 108 MiB a 1,69 MiB. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo fases de RLHF o DPO. La model card del autor de la cuantización tampoco detalla el proceso de calibración de la cuantización IQ4_NL más allá de la mención a un fichero imatrix en las etiquetas del repo.

## Capacidades

- Generación de texto conversacional, según el pipeline declarado (text-generation) y la etiqueta "conversational".
- Modo de razonamiento ("thinking") con límite de tokens configurable: las evaluaciones reportadas distinguen entre thinking activado y desactivado.
- Razonamiento multi-paso dentro de un único turno, gracias al mecanismo de bucles del transformer.
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible") en el ecosistema de Hugging Face.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de consumo: la cuantización IQ4_NL de 17,5 GB permite ejecutar un modelo de 26.000 millones de parámetros en tarjetas con 24 GB de VRAM, como una RTX 3090 o RTX 4090, usando llama.cpp.
- Inferencia en Apple Silicon: la model card reporta 37,8 tok/s en decodificación sobre un M3 Max, lo que hace viable su uso interactivo en portátiles de gama alta.
- Servicio conversacional de baja latencia: con 95,3 tok/s de decodificación y 2.657 tok/s de prefill en RTX 3090, es adecuado para chat multi-turno donde el tiempo hasta el primer token importa.
- Investigación sobre compresión de arquitecturas: sirve como caso práctico para estudiar la sustitución de controladores aprendidos por parámetros ajustados en forma cerrada, comparando pérdida y precisión frente al modelo base.
- Evaluación de pipelines de razonamiento: el modo thinking con límite de 2.000 tokens permite medir el equilibrio entre precisión y coste computacional en tareas de razonamiento.
- Prototipado de asistentes locales sin conexión: al ejecutarse con llama.cpp en hardware de consumo, encaja en escenarios de privacidad donde los datos no pueden salir del dispositivo.
- Benchmarking de cuantizaciones: útil para comparar el impacto de IQ4_NL frente a otras cuantizaciones del modelo base, aunque en este repo solo se publica una.

## Benchmarks y rendimiento

Datos reportados en la model card del autor (comparación entre Inkling 2 Mini y Prime-Inkling-2-Mini):

| Metrica | Inkling 2 Mini | Prime |
|---|---:|---:|
| Aritmética de puerta por token (multiplicaciones-sumas) | 56,6 M | 0,44 M |
| Pesos de puerta | 108 MiB | 1,69 MiB |
| Velocidad de decodificación, Apple M3 Max | 33,6 tok/s | 37,8 tok/s |
| Velocidad de decodificación, RTX 3090 | 90,9 tok/s | 95,3 tok/s |
| Velocidad de prefill, RTX 3090 | 2.471 tok/s | 2.657 tok/s |
| Precisión en held-out, thinking activado (n = 130, greedy, límite 2.000 tokens) | 128 | 130 |
| Precisión en held-out, thinking desactivado (n = 486) | 258 | 264 |
| Pérdida WikiText-2 (nats por token) | 2,576 | 2,599 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,5 GB solo para los pesos en IQ4_NL, más overhead de contexto y caché KV; en la práctica requiere tarjetas de 24 GB o más para contextos amplios.
- GPU recomendadas: RTX 3090 y RTX 4090 (24 GB) para ejecución local; A100 y H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090 y modelos con 24 GB o más; en tarjetas de 16 GB no cabe sin reducir contexto o aplicar cuantizaciones más agresivas, que no se distribuyen en este repo.
- Apple Silicon: funciona en M3 Max según los datos del autor (37,8 tok/s en decodificación); en Mac se compila sin la flag CUDA.
- Opciones de despliegue: llama.cpp con el parche de puertas fijas (rama `prime-inkling` del repositorio del autor). La versión estándar de llama.cpp rechaza el fichero con un error de tensor faltante. No se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: 95,3 tok/s de decodificación y 2.657 tok/s de prefill en RTX 3090; 37,8 tok/s de decodificación en Apple M3 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Prime-Inkling-2-Mini | 26,0 B | no disponible | Apache 2.0 + política de uso | GGUF (IQ4_NL) | Requiere llama.cpp parcheado |
| Inkling 2 Mini (base) | 26,0 B | no disponible | Apache 2.0 + política de uso | safetensors | Controlador de puerta completo; 108 MiB de pesos de puerta |
| Otras cuantizaciones del mismo base | 26,0 B | no disponible | Apache 2.0 | GGUF | No disponibles en este repo |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- El fichero GGUF no funciona con llama.cpp estándar: requiere el build de la rama `prime-inkling` hasta que el cambio se fusione en upstream. Esto limita su uso en infraestructuras existentes.
- Solo se publica una cuantización (IQ4_NL); no hay opciones de menor precisión para hardware con menos VRAM ni versiones de mayor precisión para evaluación.
- La pérdida WikiText-2 empeora ligeramente en la variante Prime (2,599 frente a 2,576 nats por token), lo que sugiere una degradación pequeña pero medible en modelado de lenguaje.
- Las cifras de precisión held-out proceden de muestras reducidas (n = 130 y n = 486) y no sustituyen a benchmarks estandarizados.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el comportamiento general de modelos de lenguaje de este tamaño.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Restricciones de licencia: Apache 2.0, pero sujeta a la Model Acceptable Use Policy de Thinking Machines, que cubre también versiones modificadas. El proyecto no está afiliado ni respaldado por Thinking Machines.
- Longitud de contexto no documentada: planificar el despliegue sin asumir una ventana concreta hasta verificarla con el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Max-ng/Prime-Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del método y resultados completos: https://github.com/max-ng/prime-inkling-2-mini
- Build parcheado de llama.cpp: https://github.com/max-ng/llama.cpp (rama `prime-inkling`)
- Artículo: Loop Neural Networks for Parameter Sharing, arXiv:2409.14199 — https://arxiv.org/abs/2409.14199
- Política de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
