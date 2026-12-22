# litert-community/Ternary-Bonsai-2-2B

## Resumen

Ternary-Bonsai-2-2B es una conversión al formato LiteRT-LM del modelo Bonsai 2 de Prism ML, un modelo multimodal de 2.000 millones de parámetros con pesos ternarios (2 bits) destinado a ejecución en dispositivo. La conversión la mantiene la comunidad `litert-community` y se distribuye bajo licencia Apache 2.0 en dos ficheros: uno cuantizado a 2 bits (1,68 GB, solo GPU) y otro a 4 bits (2,15 GB, GPU y CPU).

El modelo resuelve la inferencia multimodal (imagen y texto de entrada, texto de salida) en entornos con recursos muy limitados: se ha verificado en la GPU de un Galaxy S26 y en un Mac M4 Max, y la variante int4 también en CPU x86-64 Linux. Su relevancia actual radica en que demuestra que un modelo de 2B con capacidades de visión puede ejecutarse íntegramente en un móvil con un peso de 1,68 GB, algo que abre la puerta a asistentes visuales offline sin conexión.

La arquitectura base es la de Qwen3.5 según las etiquetas del repositorio, con una ventana de contexto limitada a 2.048 tokens en estos ficheros. No se publican datos sobre el número de tokens de entrenamiento ni sobre el conjunto de datos utilizado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta `qwen3.5` en el repositorio; detalles internos no disponibles) |
| Parámetros totales | 2B (según el nombre del modelo; desglose no disponible) |
| Parámetros activos | No disponible |
| Longitud de contexto | 2.048 tokens (límite escrito en ambos ficheros) |
| Tipos de cuantización | Ternario (2 bits) e int4; el fichero int2 usa una escala por cada 32 pesos en la referencia de móvil |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo base está en formato MLX 2 bits |
| Tamaño de los ficheros | int2: 1.679.376.384 bytes (1,68 GB); int4: 2.149.400.576 bytes (2,15 GB) |
| Librería | `litert-lm` |
| Pipeline | `image-text-to-text` |
| Modelo base | `prism-ml/Ternary-Bonsai-2-2B-mlx-2bit` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta `qwen3.5` asociada al modelo base y de su naturaleza multimodal (`image-text-to-text`). El modelo original de Prism ML se distribuye en formato MLX con cuantización ternaria de 2 bits, y esta conversión lo empaqueta en ficheros LiteRT-LM para ejecución en dispositivo mediante el runtime de Google LiteRT-LM.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. La innovación técnica destacable de esta versión es la propia cuantización ternaria: reducir los pesos a 2 bits permite que un modelo de 2B con visión ocupe 1,68 GB y quepa en la memoria de un teléfono. La model card menciona que el chat template activa el modo de razonamiento (etiquetas think) solo cuando `enable_thinking` es verdadero, y que dicho modo puede consumir más de 3.000 tokens, por encima del contexto de 2.048 tokens de estos ficheros.

## Capacidades

- Generación de texto a partir de texto e imágenes (image-text-to-text).
- Descripción de imágenes y respuesta a preguntas visuales.
- Conversaciones multi-turno, verificadas con un chat de tres turnos que mantiene los hechos del primer turno.
- Modo de razonamiento opcional mediante etiquetas think, desactivado por defecto y no probado en estos ficheros.
- Ejecución en dispositivo: GPU de Android (Galaxy S26), GPU de Mac (M4 Max) y CPU x86-64 Linux (solo fichero int4).
- No se documenta soporte de tool calling, function calling, agentes ni capacidades de audio.

## Casos de uso

- Asistente visual offline en móvil: el fichero int2 (1,68 GB) se ejecuta en la GPU de un Galaxy S26 y responde a preguntas sobre fotos sin conexión, útil para aplicaciones de accesibilidad o identificación de objetos en campo.
- Descripción automática de imágenes en dispositivos de bajo consumo: el fichero int4 corre en CPU x86-64, lo que permite integrarlo en portátiles o mini-PC sin GPU para etiquetado de imágenes en lote.
- Chat multimodal de contexto corto en aplicaciones de escritorio: el ejemplo de la model card (Mac M4 Max, API de Python) sirve para prototipos de conversación con una imagen y una pregunta en menos de 2.048 tokens.
- Clasificación y extracción de información visual: preguntas del tipo "¿qué objetos hay en la imagen?" o "describe la escena en una frase" con respuestas deterministas (top-k 1, temperatura 0), adecuadas para pipelines de extracción estructurada.
- Evaluación de cuantización ternaria en investigación: el repositorio incluye comparativas detalladas frente a builds de referencia (int4 con una escala por 32 pesos en móvil, float32 en Mac), útil para estudiar la degradación de calidad de los pesos de 2 bits.
- Demostraciones de IA en dispositivo para Android: la model card documenta el uso del motor de línea de comandos `litert_lm_advanced_main` v0.20.2 en un Galaxy S26, base para integrar el modelo en una app nativa.
- Prototipado de asistentes de voz-a-texto con visión en entornos sin red: al no requerir servidor, encaja en escenarios de privacidad donde las imágenes no deben salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye una comparativa de fidelidad de salida frente a builds de referencia:

| Entorno | Runtime | Fichero int2 | Fichero int4 |
|---|---|---|---|
| Galaxy S26, GPU | LiteRT-LM v0.20.2 CLI | 11 de 11 salidas idénticas a la referencia | 10 de 11 idénticas; una descripción de foto difiere en la última palabra |
| Galaxy S26, CPU | LiteRT-LM v0.20.2 CLI | Sin respuesta ("Failed to allocate tensors") | 10 de 11 idénticas a la referencia GPU; una descripción difiere en dos palabras |
| Mac M4 Max, GPU | litert-lm 0.20.1, API Python | 8 de 8 respuestas iguales; fotos con los mismos objetos, algunas palabras distintas; chat de tres turnos conserva los hechos | Igual que int2 |
| x86-64 Linux, CPU | litert-lm 0.20.1 CLI | Falla al iniciar el motor ("An error occurred", código de salida 0) | Respuesta correcta, código de salida 0 |
| x86-64 Linux, CPU | litert-lm 0.21.0 CLI | Falla en el primer mensaje ("An error occurred", código de salida 0) | Respuesta correcta, código de salida 0; 1.174 líneas ERROR en stderr |
| x86-64 Linux, CPU | Build nightly de LiteRT-LM | No ejecutado | 8 de 8 respuestas coinciden con la referencia; mismos objetos en ambas fotos |

Las pruebas se hicieron con decodificación greedy (top-k 1) y razonamiento desactivado, con ocho preguntas cortas, dos fotos y un chat de tres turnos.

## Requisitos de hardware

- VRAM/RAM estimada: 1,68 GB para el fichero int2 y 2,15 GB para el int4, más el overhead del runtime LiteRT-LM.
- GPU verificadas: GPU del Galaxy S26 (SM-S942Q) y GPU del Mac M4 Max; ambas ejecutan int2 e int4.
- CPU verificadas: x86-64 Linux ejecuta solo el fichero int4 (litert-lm 0.20.1 y 0.21.0); el int2 falla en CPU.
- Cabe en GPU de consumo: no se documentan pruebas en RTX 4090 ni similares; el modelo está orientado a móvil y Mac.
- Opciones de despliegue: `litert-lm` (CLI desde PyPI) y `litert-lm-api` (API de Python para GPU); en Android, el motor de línea de comandos `litert_lm_advanced_main` v0.20.2.
- Latencia y throughput: no disponibles.
- Contexto máximo de ejecución: 2.048 tokens (`max_num_tokens=2048` en el ejemplo de la API).

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo, por lo que la comparación se limita a características estructurales frente a alternativas de tamaño similar para ejecución en dispositivo.

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-2B (LiteRT-LM) | 2B | 2.048 tokens | Ternaria (2 bits) e int4 | Apache 2.0 | Hugging Face, formato `.litertlm` |
| Gemma 3n (variantes de 2B efectivos) | No disponible en esta ficha | No disponible | No disponible | No disponible | No disponible |
| Qwen2.5-VL-3B | 3B | No disponible | No disponible | No disponible | No disponible |

Los datos de los modelos alternativos no están disponibles en la información proporcionada; la comparación cuantitativa no puede realizarse.

## Limitaciones y advertencias

- El fichero int2 solo funciona en GPU: en CPU x86-64 falla al iniciar el motor (litert-lm 0.20.1) o en el primer mensaje (0.21.0), y en la CPU del Galaxy S26 no imprime respuesta; en los tres casos aparece "Failed to allocate tensors" en stderr.
- En CPU x86-64 el fallo del int2 imprime "An error occurred" en stdout pero devuelve código de salida 0, por lo que scripts que solo comprueban el código de salida detectan un falso éxito.
- Con litert-lm 0.21.0 en CPU x86-64, el fichero int4 emite 1.174 líneas ERROR en stderr (la mayoría `allow_blockwise was not true.`), aunque la respuesta es correcta y el código de salida es 0.
- Contexto limitado a 2.048 tokens; no se probaron contextos mayores.
- El modo de razonamiento está desactivado por defecto y no se probó; el autor advierte de que puede consumir más de 3.000 tokens, por encima del contexto disponible.
- En conversaciones multi-turno con razonamiento desactivado, las respuestas pueden diferir del modelo original: el chat template de Transformers deja un bloque think vacío antes de cada respuesta pasada, mientras que LiteRT-LM lo conserva, lo que altera el historial.
- No hay datos publicados sobre sesgos, riesgo de alucinación ni idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan condiciones adicionales del modelo base de Prism ML.
- No se ha ejecutado código de app Android con estos ficheros; las pruebas en móvil se hicieron con el motor de línea de comandos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/Ternary-Bonsai-2-2B
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-mlx-2bit
- Paquete `litert-lm` en PyPI: https://pypi.org/project/litert-lm/
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
