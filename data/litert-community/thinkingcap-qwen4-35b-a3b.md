# litert-community/ThinkingCap-Qwen4-35B-A3B

## Resumen

ThinkingCap-Qwen4-35B-A3B es una conversión al formato LiteRT-LM del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, un fine-tune de Qwen/Qwen4-35B-A3B con arquitectura MoE (35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, según la nomenclatura A3B). El modelo original está orientado a razonamiento explícito antes de responder (etiquetas think) y a entrada multimodal de texto e imagen. La versión publicada por litert-community empaqueta tokenizador, codificador de visión y pesos cuantizados en un único archivo `.litertlm` de 29,40 GB, pensado para ejecución local en GPU Metal de Apple Silicon o en CPU x86-64.

Su relevancia radica en que permite desplegar un modelo MoE multimodal de 35B con cuantización int4 en hardware de consumo (se ha verificado en un Apple M4 Max y en una máquina Linux x86-64), sin necesidad de servidores GPU dedicados. La cuantización mantiene los expertos enrutados, los pesos de atención principales y los embeddings en int4, algunos pesos densos (incluida la cabeza de salida) en int8, y deja sin cuantizar algunos tensores pequeños.

La ficha describe la conversión LiteRT-LM; los detalles de arquitectura y entrenamiento del modelo base provienen de la información disponible en la model card y de la relación de herencia con Qwen4-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), fine-tune de Qwen/Qwen4-35B-A3B con la misma arquitectura y configuración |
| Parametros totales | 35B (según nomenclatura del modelo; cifra exacta no disponible) |
| Parametros activos | ~3B (según nomenclatura A3B; cifra exacta no disponible) |
| Longitud de contexto | No disponible en la model card para el modelo original; la verificación de LiteRT-LM usó 2.048 tokens (conversación y respuesta juntas, incluyendo el razonamiento) |
| Tipos de cuantizacion | int4 (expertos enrutados, pesos de atención principales, embeddings), int8 (algunos pesos densos, incluida la cabeza de salida), tensores pequeños sin cuantizar |
| Idiomas soportados | Inglés (en); el prompt de verificación incluyó una traducción al francés |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (archivo único LiteRT-LM con tokenizador y codificador de visión incluidos); tamaño del repo 29,4 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Qwen/Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) de 35B parámetros totales y aproximadamente 3B activos por token. ThinkingCap es un fine-tune de ese modelo base con la misma arquitectura y configuración, orientado a razonamiento previo a la respuesta (etiquetas think) y a entrada multimodal texto-imagen. El codificador de visión es el del checkpoint original: los 333 tensores de visión son idénticos a los de Qwen.

La conversión LiteRT-LM se realizó a partir de los pesos del autor en la revisión `e13234b05e4466749db31a4e994583f8634bdba3`, cuantizados en el mismo grafo que `qwen4-35b-a3b.litertlm` de litert-community/Qwen4-35B-A3B (revisión `ea07e48a981f3ae0cc70a1e9117094fe9583276a`). El tokenizador y la plantilla de chat son los de ese grafo, sin cambios. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto con razonamiento explícito antes de responder (etiquetas think); el parámetro `reasoning_effort` permite ajustar el esfuerzo de razonamiento (se probó con valor `low`).
- Conversación multi-turno con memoria de contexto dentro de la ventana configurada (verificado con una secuencia de tres turnos aritméticos encadenados).
- Entrada multimodal de texto e imagen: el archivo incluye el codificador de visión y acepta imágenes junto con texto en el mismo mensaje.
- Generación de código y resolución de problemas matemáticos (verificado con una multiplicación y una función de Python en las pruebas de precisión).
- Capacidad multilingüe limitada: el modelo está etiquetado solo en inglés, aunque se verificó una traducción al francés.
- Soporte de tool calling: no probado con este archivo según la model card.
- Capacidades de agente y razonamiento multi-paso: no verificadas de forma específica; el razonamiento encadenado entre turnos sí se comprobó.

## Casos de uso

- Asistente local en Mac con Apple Silicon: el archivo `.litertlm` se ejecuta en GPU Metal con `litert-lm-nightly` 0.21.0.dev20261213 y un pico de memoria de 19,2 GB en un M4 Max, lo que permite un asistente privado sin conexión para consultas de texto y análisis de imágenes.
- Inferencia en servidores Linux sin GPU: con `backend = lm.Backend.CPU(thread_count=4)` se obtienen las mismas respuestas que en GPU, con un pico de RSS de 20,0 GB, adecuado para máquinas x86-64 con 32 GB de RAM o más.
- Descripción y análisis de imágenes: el codificador de visión integrado permite pasar una imagen y una pregunta en un mismo mensaje (`lm.Content.ImageFile` + `lm.Content.Text`), útil para tareas de accesibilidad, catalogación o revisión visual básica.
- Prototipado de razonamiento en local: el modo de razonamiento con `reasoning_effort` configurable permite experimentar con cadenas de pensamiento en hardware de consumo antes de escalar a despliegues en servidor.
- Generación de código asistida en entornos aislados: las pruebas de precisión incluyeron una función de Python, por lo que el modelo es utilizable para autocompletado y explicación de código en flujos locales sin enviar datos a la nube.
- Resolución de problemas matemáticos encadenados: la verificación multi-turno (recordar 7, sumar 5, duplicar) demuestra la capacidad de mantener estado numérico entre mensajes dentro de la ventana de 2.048 tokens.
- Evaluación de conversiones cuantizadas: el archivo sirve como referencia para medir la fidelidad de la cuantización int4/int8 frente al modelo original en bf16, con métricas de coincidencia token a token publicadas.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí incluye una comparación de fidelidad de la cuantización frente al modelo original en PyTorch (bf16, CPU), midiendo los primeros 32 tokens greedy de cada respuesta:

| Comprobación | Texto (4 prompts) | Imagen (1 prompt) |
|---|---:|---:|
| Siguiente token idéntico, dado el texto original hasta el momento | 125 / 128 | 31 / 32 |
| Respuesta libre, tokens idénticos en la misma posición | 108 / 128 | 21 / 32 |

Los prompts de texto fueron una multiplicación, una función de Python, una pregunta de ciencia y una traducción al francés. En respuesta libre, la pregunta de ciencia divergió a partir del token 14 y las otras tres coincidieron durante al menos 31 tokens. En la GPU de un Apple M4 Max se obtuvieron los mismos recuentos para el prompt de imagen. La model card advierte de que los 32 tokens suelen cubrir solo el inicio del razonamiento, por lo que estos datos no indican si las respuestas finales son correctas.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo pesa 29,40 GB; el pico de memoria del proceso fue de 19,2 GB en un Apple M4 Max (macOS 27.0) y de 20,0 GB de RSS en Linux x86-64 con 4 hilos de CPU, sobre prompts de texto e imagen.
- GPU recomendadas: GPU Metal de Apple Silicon (verificado en M4 Max). No hay datos de GPU NVIDIA o AMD.
- CPU: Linux x86-64 con 4 hilos funciona y produce las mismas respuestas que la GPU en la prueba multi-turno.
- GPU de consumo: cabe en un Mac con Apple Silicon de gama alta (M4 Max con al menos 32 GB de memoria unificada); no hay datos para GPU de consumo NVIDIA.
- Opciones de despliegue: LiteRT-LM (`litert-lm-nightly==0.21.0.dev20261213`, Python 3.11 o superior, verificado con 3.12), backend GPU Metal o CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que la velocidad sigue en ajuste.
- Móviles: no probado según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B (LiteRT-LM) | 35B totales / ~3B activos | 2.048 tokens verificados en LiteRT-LM; original no disponible | `.litertlm` int4/int8 | Apache-2.0 | Fine-tune de Qwen4-35B-A3B con razonamiento y visión |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | 35B totales / ~3B activos | No disponible | Pesos originales (no disponible el formato exacto) | Apache-2.0 | Modelo base del que deriva esta conversión |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | No disponible | No disponible | No disponible en la información proporcionada | Modelo original; misma arquitectura y configuración |
| litert-community/Qwen4-35B-A3B | 35B totales / ~3B activos | No disponible | `.litertlm` | No disponible en la información proporcionada | Conversión LiteRT-LM del modelo Qwen; mismo grafo de cuantización |

## Limitaciones y advertencias

- Contexto corto en esta conversión: las verificaciones usaron 2.048 tokens para conversación y respuesta juntas, incluyendo el razonamiento; el modelo original admite una ventana mucho mayor, pero no está cuantificada en la model card.
- Fallo de conversación tras mensaje demasiado largo: según la model card, con LiteRT-LM 0.18.1, 0.19.1 y 0.19.2 y otros modelos, los mensajes posteriores en la misma conversación fallaban tras un mensaje que no cabía en el contexto; la versión nightly usada no se probó para este caso. La recomendación es abrir una conversación nueva y acortar el mensaje.
- Tool calling no probado con este archivo.
- No probado en teléfonos.
- Precisión de cuantización: en respuesta libre solo 108/128 tokens de texto y 21/32 de imagen coinciden con el modelo original en bf16; una divergencia temprana puede alterar el resto de la respuesta.
- Idiomas: etiquetado solo en inglés; el soporte multilingüe no está garantizado.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad; el razonamiento previo no garantiza respuestas correctas.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Compatibilidad de versiones: en macOS, `litert-lm run --backend gpu` de la versión 0.20.0 de PyPI usa WebGPU, mientras que la nightly usada emplea el acelerador Metal; el comportamiento puede variar entre versiones.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; el archivo LICENSE del autor se incluye sin cambios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/ThinkingCap-Qwen4-35B-A3B
- Archivo de pesos: https://huggingface.co/litert-community/ThinkingCap-Qwen4-35B-A3B/blob/main/ThinkingCap-Qwen4-35B-A3B-Q4.litertlm
- Modelo base (autor): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conversión LiteRT-LM de referencia: https://huggingface.co/litert-community/Qwen4-35B-A3B
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Licencia: https://huggingface.co/litert-community/ThinkingCap-Qwen4-35B-A3B/blob/main/LICENSE
