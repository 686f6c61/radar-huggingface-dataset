# litert-community/Nemotron-3-Nano-4B

## Resumen

Nemotron-3-Nano-4B en formato LiteRT-LM es una conversión del modelo base NVIDIA-Nemotron-3-Nano-4B-BF16 de NVIDIA, empaquetada por la comunidad litert-community para inferencia en dispositivo (on-device) mediante el runtime LiteRT-LM de Google. El modelo original es un modelo de razonamiento de 4.000 millones de parámetros con una pila híbrida de tres tipos de capa: Mamba2, MLP y atención agrupada (GQA), lo que reduce drásticamente el estado en memoria frente a un transformer denso.

Su relevancia radica en que traslada un modelo de razonamiento de NVIDIA al ecosistema LiteRT-LM, con ficheros `.litertlm` cuantizados (int8 e int4) que permiten ejecutar el modelo en teléfonos, portátiles y Macs con GPU sin necesidad de infraestructura de servidor. El repositorio ocupa 25,9 GB e incluye varias variantes de pesos; la variante int8 pesa 4,13 GB y la int4 para GPU 2,62 GB. La ventana de contexto efectiva declarada en esta conversión es de 4.096 tokens.

El proyecto está orientado a desarrolladores que necesitan un modelo de razonamiento ejecutable en el borde (edge), con soporte de modo de pensamiento mediante etiquetas think y plantilla de chat tipo ChatML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 21 capas Mamba2 (selective scan) + 17 capas MLP + 4 capas de atención GQA (42 capas en total) |
| Parametros totales | 4B (según nombre del modelo; no se detalla el desglose) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (presupuesto de KV declarado en esta conversión) |
| Tipos de cuantizacion | int8 dinámico en lineales y embedding; int4 en bloques de 32 con int8 en output layer y embedding (variantes GPU); convs y scan en float |
| Idiomas soportados | No disponible |
| Licencia | nvidia-nemotron-open-model-license (otra) |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base en BF16 |
| Geometria | Hidden 3.136, 40 cabezas query / 8 KV, Mamba 96 cabezas × 80 dim (estado 128, conv 4, 8 grupos), vocabulario 131.072, embeddings no atados |
| Estado en memoria | 50 buffers de estado (42 Mamba + 8 KV) |
| Libreria | litert-lm |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 |

## Arquitectura y entrenamiento

La arquitectura es una pila híbrida de tres tipos de capa: 21 capas Mamba2 con selective scan, 17 capas MLP sin estado y 4 capas de atención con query grouping (GQA, 40 cabezas query y 8 KV). Solo las 4 capas de atención mantienen caché KV (con un presupuesto de 4.096 tokens en esta conversión); las capas Mamba2 mantienen un estado de convolución y SSM de tamaño constante, y las MLP no mantienen estado. En total, 50 buffers de estado (42 de Mamba y 8 de KV), lo que hace que el uso de memoria permanezca casi plano al crecer la longitud de contexto.

La geometría declarada incluye hidden size de 3.136, vocabulario de 131.072 tokens, embeddings no atados y estados Mamba de 128 con convolución de 4 y 8 grupos. El modelo funciona como modelo de razonamiento con etiquetas think y plantilla de chat ChatML. No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; esos datos corresponden al modelo base de NVIDIA y no están incluidos en esta ficha.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think).
- Plantilla de chat ChatML con soporte de turnos multi-turno.
- Copia y seguimiento de detalles en textos largos (verificado en la model card con un número de 48 dígitos copiado correctamente en 12 de 12 pruebas sobre textos de 1.216 a 3.676 tokens).
- Responder preguntas de conocimiento general (MMLU con 630–646 aciertos de 1.000 según la variante).
- Resolución de problemas matemáticos de tipo GSM8K (la model card menciona la prueba con las preguntas 0–99 y modo de pensamiento activado, sin cifra final en la información disponible).
- Conversaciones de varios turnos (3 de 3 correctas en la variante GPU; 2 de 3 en la int8).
- Inferencia en dispositivo en CPU y GPU mediante LiteRT-LM.
- No se declaran capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Asistente de razonamiento en teléfono móvil: el modelo puede ejecutarse en CPU en un Galaxy S26 con 12,9 tok/s de decodificación y 4,06 s de TTFT, lo que permite integrar un asistente de razonamiento con modo de pensamiento sin conexión a la nube.
- Aplicaciones de escritorio en Mac con aceleración GPU: con la variante int4 para GPU en un M4 Max se obtienen 1.829 tok/s de prefill y 137 tok/s de decode con 3,86 GB de pico de memoria, adecuado para asistentes locales en editores o herramientas de productividad.
- Procesamiento de documentos con memoria acotada: el estado casi constante de las capas Mamba2 permite mantener sesiones largas dentro de los 4.096 tokens de contexto sin crecimiento desproporcionado de memoria, útil en resúmenes y extracción de datos en dispositivos con RAM limitada.
- Automatización de atención al cliente en el borde: conversaciones multi-turno con plantilla ChatML y presupuesto de contexto de 4.096 tokens, ejecutables en portátiles o equipos de kiosco sin servidor remoto.
- Tareas de verificación y copia exacta de datos: la model card documenta 12 de 12 aciertos copiando un número de 48 dígitos en textos de hasta 3.676 tokens, lo que resulta adecuado para validación de formularios o extracción de identificadores.
- Evaluación y prototipado de modelos híbridos: el repositorio permite comparar variantes int8 e int4 y medir prefill, decode y memoria en distintos硬ware, útil para investigadores que estudian el rendimiento de arquitecturas Mamba2 en dispositivo.
- Educación y tutores locales de matemáticas: con el modo de pensamiento activado y capacidad de razonamiento paso a paso, puede usarse en aplicaciones educativas sin dependencia de servicios externos.

## Benchmarks y rendimiento

Resultados declarados en la model card (no se han publicado resultados adicionales en la información disponible):

| Prueba | Variante GPU int4 | Variante int8 |
|---|---|---|
| Ocho preguntas cortas | 7 de 8 correctas | 8 de 8 correctas |
| Detalle en texto de 1.548 tokens | correcto | correcto |
| Conversación de tres turnos | 3 de 3 correctas | 2 de 3 correctas |
| Copia de número de 48 dígitos (1.216–3.676 tokens) | 12 de 12 correctas | 12 de 12 correctas |
| MMLU, sin ejemplos, thinking off | 630 de 1.000 | 646 de 1.000 |
| GSM8K, preguntas 0–99, thinking on | no disponible el resultado numérico | no disponible el resultado numérico |

Rendimiento medido (LiteRT-LM 0.21.0, contexto 2.048, caché desactivada):

| Hardware | Fichero | Prefill 1024 (tok/s) | Decode 256 (tok/s) | Memoria pico |
|---|---|---|---|---|
| M5 Max (GPU) | GPU int4 | 2.077,16 | 156,43 | 3,78 GB |
| M5 Max (GPU) | int8 | 1.158,86 | 92,10 | 7,96 GB |
| M4 Max (GPU) | GPU int4 | 1.829,33 | 137,03 | 3,86 GB |
| M4 Max (GPU) | int8 | 1.029,73 | 84,48 | 8,02 GB |
| Mac Studio M4 Max (GPU, 0.16.0) | int8 | 803 (prefill) | 83,3 | — (TTFT 331 ms) |
| Galaxy S26 (CPU, 0.16.0) | int8 | 53 (prefill) | 12,9 | — (TTFT 4,06 s) |

Nota: en un Galaxy S26 con GPU y LiteRT-LM 0.16.0 la ejecución no completó (run_error, 2026-09-05).

## Requisitos de hardware

- Memoria: la variante int4 GPU ocupa 2,62 GB en disco y unos 3,8 GB de memoria pico de proceso en Mac; la int8 ocupa 4,13 GB en disco y unos 8,0 GB de pico.
- GPU recomendadas: Apple Silicon (M4 Max, M5 Max) con LiteRT-LM 0.20.0 o superior para la variante GPU; Mac Studio M4 Max validado con 0.16.0 para int8.
- Cabe en GPU de consumo: sí en Apple Silicon de gama alta; en teléfonos se recomienda CPU (la ejecución en GPU de una versión anterior de int8 falló en Galaxy S26).
- Opciones de despliegue: LiteRT-LM (runtime oficial), con soporte de `litert-lm benchmark` y `litert-lm-api`.
- Latencia y throughput: en Galaxy S26 (CPU) 12,9 tok/s de decode y TTFT de 4,06 s; en Mac Studio M4 Max 83,3 tok/s de decode y TTFT de 331 ms; en M5 Max con GPU int4 156,43 tok/s de decode.
- Requisito de versión: la variante GPU necesita LiteRT-LM 0.20.0 o posterior (0.21.0 recomendada); la variante int8 se ha comprobado desde 0.19.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Nano-4B (LiteRT-LM, este) | 4B | 4.096 | nvidia-nemotron-open-model-license | `.litertlm` (int4/int8) | litert-community en Hugging Face |
| NVIDIA-Nemotron-3-Nano-4B-BF16 | 4B | no disponible | nvidia-nemotron-open-model-license | safetensors BF16 | NVIDIA en Hugging Face |
| Alternativas de 4B en edge (p. ej. otros modelos LiteRT-LM) | no disponible | no disponible | no disponible | `.litertlm` | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada; la comparación se limita a las dos variantes del mismo modelo (int4 GPU frente a int8) documentadas en la model card.

## Limitaciones y advertencias

- Ventana de contexto limitada a 4.096 tokens en esta conversión; no apta para tareas que requieran contextos más largos.
- La variante int4 GPU muestra menor precisión que la int8 en MMLU (630 frente a 646 de 1.000) y en preguntas cortas (7/8 frente a 8/8), aunque es más rápida y ocupa menos memoria.
- Las respuestas pueden diferir entre la variante GPU y la int8 incluso con los mismos pesos lógicos, según advierte la model card.
- En teléfonos se recomienda CPU; la ejecución en GPU de una versión anterior de int8 falló en Galaxy S26.
- Licencia NVIDIA Nemotron Open Model License: es necesario revisar sus términos antes de uso comercial; no es una licencia permisiva estándar como Apache 2.0 o MIT.
- No se declaran idiomas soportados; la model card solo menciona pruebas con texto en inglés, por lo que el rendimiento en castellano no está verificado.
- No se documentan capacidades de tool calling, agentes ni visión; no deben asumirse.
- No se han publicado datos de sesgos, tasas de alucinación ni evaluación de seguridad en la información disponible.
- El repositorio ocupa 25,9 GB por incluir varias variantes; conviene descargar solo el fichero necesario.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Nemotron-3-Nano-4B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Ficha de compatibilidad edge: https://github.com/john-rocky/edge-compat/blob/main/cards/nemotron-3-nano-4b-int8/CARD.md
- Script de verificación de calidad: https://github.com/john-rocky/hf-to-litertlm/blob/main/scripts/verify_quality.py
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
