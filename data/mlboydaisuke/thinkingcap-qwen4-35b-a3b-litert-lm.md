# mlboydaisuke/ThinkingCap-Qwen4-35B-A3B-LiteRT-LM

## Resumen

ThinkingCap-Qwen4-35B-A3B-LiteRT-LM es una cuantización en un único archivo `.litertlm` del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, preparada por mlboydaisuke para ejecutarse con LiteRT-LM en la GPU (Metal) de Macs con Apple silicon o en CPU de equipos x86-64. ThinkingCap es a su vez un fine-tune de Qwen/Qwen4-35B-A3B, un modelo de arquitectura MoE de 35.000 millones de parámetros totales con 3.000 millones activos, y conserva la misma arquitectura y configuración.

El archivo empaqueta tokenizador, plantilla de chat, encoder de visión y pesos cuantizados (int4 en expertos enrutados, atención principal y embeddings; int8 en algunos pesos densos como la cabeza de salida) en 29,40 GB. El pipeline es image-text-to-text y el modelo piensa antes de responder, con un parámetro `reasoning_effort` configurable. Su relevancia radica en ofrecer un MoE de 35B con capacidades de visión y razonamiento ejecutable en hardware de consumo (un Apple M4 Max o una CPU Linux de 4 hilos, con picos de memoria de 19,2-20,0 GB).

La ficha se basa únicamente en la información de la model card y los metadatos de Hugging Face; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Qwen/Qwen4-35B-A3B (transformer con expertos enrutados); incluye encoder de visión |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | 2.048 tokens en las pruebas realizadas (conversación + respuesta + thinking); el modelo original soporta mucho más, cifra exacta no disponible |
| Tipos de cuantizacion | int4 (expertos enrutados, pesos de atención principal, embeddings), int8 (algunos pesos densos, incluida la cabeza de salida), algunos tensores pequeños sin cuantizar |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), archivo único de 29,40 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de 35B parámetros totales con 3B activos, fine-tune de Qwen/Qwen4-35B-A3B realizado por bottlecapai. La model card indica que ThinkingCap mantiene la misma arquitectura y configuración que Qwen4-35B-A3B, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esos datos no están disponibles.

La innovación de esta versión concreta es el empaquetado para LiteRT-LM: se cuantizaron los pesos del autor (revisión `e13234b05e4466749db31a4e994583f8634bdba3`) en el mismo grafo que `qwen4-35b-a3b.litertlm` de litert-community/Qwen4-35B-A3B. El encoder de visión procede de ese grafo (los 333 tensores de visión del checkpoint original son idénticos a los de Qwen), y el tokenizador y la plantilla de chat se mantienen sin cambios. El modelo incluye modo de razonamiento previo a la respuesta, controlable mediante `reasoning_effort` (por ejemplo, `"low"`).

## Capacidades

- Generación de texto con razonamiento previo a la respuesta (thinking mode), con esfuerzo de razonamiento configurable.
- Comprensión de imágenes y texto (pipeline image-text-to-text): descripción de imágenes, preguntas sobre contenido visual.
- Conversaciones multi-turno con memoria dentro de la ventana de contexto configurada.
- Razonamiento aritmético y de varios pasos: la model card demuestra una cadena de tres operaciones (recordar 7, sumar 5, duplicar) resuelta correctamente tanto en GPU Metal como en CPU.
- Generación de código y traducción: el autor usó como pruebas una función de Python y una traducción al francés.
- Tool calling / function calling: no probado con este archivo según la model card.
- Capacidades de agente: no documentadas específicamente; el razonamiento multi-paso está respaldado por el modo thinking.
- Multilingüe: limitado a inglés según los metadatos (la traducción al francés se usó como prueba puntual, pero el idioma declarado es solo `en`).

## Casos de uso

- Asistente local en Mac con Apple silicon: el modelo se ejecuta en la GPU vía Metal con `litert-lm-nightly` y un pico de memoria de 19,2 GB en un M4 Max, lo que permite tener un MoE de 35B con visión y razonamiento en un portátil o sobremesa sin GPU dedicada.
- Análisis de imágenes en local: el encoder de visión va incluido en el archivo y se invoca con `lm.Content.ImageFile(...)`, adecuado para describir fotos, diagramas o dibujos sin enviar datos a la nube (el autor lo probó con un dibujo de un cuadrado y cuatro círculos).
- Inferencia en servidores sin GPU: en una CPU Linux x86-64 con 4 hilos el modelo produce las mismas respuestas que en GPU, con 20,0 GB de RSS, útil para entornos donde no hay acelerador disponible.
- Prototipado de agentes con razonamiento: el parámetro `reasoning_effort` permite ajustar el coste de razonamiento por consulta, útil para experimentar con cadenas de decisión en un entorno controlado.
- Evaluación de cuantización int4 en MoE: el archivo permite comparar la fidelidad de la cuantización frente al original en bf16 (coincidencia de 125/128 y 108/128 tokens en texto, 31/32 y 21/32 en imagen en las pruebas del autor), un caso de uso para investigadores que estudian el impacto de la cuantización.
- Tareas de generación de código y matemáticas en local: las pruebas del autor incluyen una multiplicación y una función de Python, lo que lo hace apto para asistencia de programación básica sin conexión.
- Chat multi-turno con estado: el ejemplo de la model card mantiene el número 7 a lo largo de tres mensajes, demostrando gestión de conversación con `create_conversation`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una comparación de fidelidad de cuantización frente al original en PyTorch (bf16, CPU), midiendo los primeros 32 tokens greedy de cada respuesta:

| Comprobación | Texto (4 prompts) | Imagen (1 prompt) |
|---|---:|---:|
| Siguiente token idéntico, dado el texto del original hasta ese punto | 125 / 128 | 31 / 32 |
| Respuesta libre, tokens idénticos en la misma posición | 108 / 128 | 21 / 32 |

El autor advierte que 32 tokens suelen cubrir solo el inicio del thinking y que estas cifras no indican si las respuestas finales son correctas.

## Requisitos de hardware

- VRAM/memoria estimada: archivo de 29,40 GB; pico de memoria del proceso de 19,2 GB en Apple M4 Max (macOS 27.0) y 20,0 GB de RSS en Linux x86-64 con 4 hilos.
- GPU recomendadas: GPU de Apple silicon vía Metal (probado en M4 Max); en CPU de Linux x86-64 funciona con `lm.Backend.CPU(thread_count=4)`.
- Cabe en GPU de consumo: sí en Apple silicon de gama alta (M4 Max probado); no hay datos de ejecución en GPUs NVIDIA/AMD.
- Opciones de despliegue: LiteRT-LM (`litert-lm-nightly` 0.21.0.dev20261213 desde PyPI); en macOS con `litert-lm` 0.20.0 el backend GPU usa WebGPU en lugar de Metal. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que la velocidad «sigue ajustándose».
- Móviles: no probado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-LiteRT-LM (este) | 35B totales / 3B activos | 2.048 en pruebas (original mayor) | `.litertlm` int4/int8 | Apache-2.0 | Fine-tune con visión y thinking, empaquetado para LiteRT-LM |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors (original) | Apache-2.0 | Modelo base sin cuantizar; requiere PyTorch |
| litert-community/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | `.litertlm` | no disponible | Mismo grafo LiteRT-LM; sin el fine-tune ThinkingCap |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors | no disponible | Modelo original de Qwen; base de los anteriores |

## Limitaciones y advertencias

- Contexto práctico limitado a 2.048 tokens en las pruebas (conversación, respuesta y thinking incluidos); el modelo original soporta mucho más, pero esta build no lo ha verificado.
- Mensajes demasiado largos: según la model card, con LiteRT-LM 0.18.1, 0.19.1 y 0.19.2 y otros modelos, los mensajes posteriores de la misma conversación también fallaban tras un error de contexto; la nightly usada no se probó para este caso.
- Tool calls no probados con este archivo.
- No probado en teléfonos.
- Idiomas: solo inglés declarado; el rendimiento en otros idiomas no está evaluado.
- Riesgo de alucinación: no evaluado; la comparación de fidelidad solo cubre los primeros 32 tokens y no valida la corrección de las respuestas finales.
- Sesgos: no documentados en la información disponible.
- Licencia Apache-2.0 permite uso comercial; el archivo LICENSE del autor se incluye sin cambios.
- Dependencia de una versión nightly concreta de `litert-lm-nightly` (0.21.0.dev20261213); el comportamiento puede variar entre versiones y backends (Metal frente a WebGPU).
- El rendimiento está en ajuste según el autor; no hay cifras de latencia o throughput.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/ThinkingCap-Qwen4-35B-A3B-LiteRT-LM
- Archivo de pesos: https://huggingface.co/mlboydaisuke/ThinkingCap-Qwen4-35B-A3B-LiteRT-LM/blob/main/ThinkingCap-Qwen4-35B-A3B-Q4.litertlm
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Grafo LiteRT-LM de referencia: https://huggingface.co/litert-community/Qwen4-35B-A3B
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Licencia: https://huggingface.co/mlboydaisuke/ThinkingCap-Qwen4-35B-A3B-LiteRT-LM/blob/main/LICENSE
