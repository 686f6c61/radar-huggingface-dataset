# mlx-community/Qwen4-35B-A3B-oQ4h

## Resumen

Qwen4-35B-A3B-oQ4h es una cuantización mixta en formato MLX del modelo Qwen4-35B-A3B, desarrollado por el equipo mlx-community a partir del modelo base de Qwen. Se trata de un modelo de lenguaje y visión de arquitectura mixture-of-experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos, al que se añade una tabla de embeddings n-gram de 20.480 millones de parámetros lógicos. El checkpoint incluye el modelo de lenguaje, el codificador de visión y el embedding n-gram, pero no dispone de cabeza de predicción multi-token (MTP).

La relevancia de esta variante radica en su formato de cuantización oQh (oMLX high-quality), que almacena las capas lineales del decodificador como códigos uniformes rotados mediante transformada de Hadamard, calibrados contra la matriz de Gram de entrada. El resultado es un checkpoint de 34,7 GB con un promedio efectivo de 4,956 bits por peso, lo que permite ejecutar un modelo MoE multimodal de 35B en hardware Apple Silicon con memoria unificada. El modelo está pensado para tareas de image-text-to-text y conversación, y hereda la licencia Apache 2.0 del modelo original.

Es importante señalar que este formato solo puede cargarse con el runtime oMLX (v0.8.5 o superior); las librerías estándar mlx-lm y mlx-vlm no son compatibles. Además, la model card del autor indica que, a igual tamaño, oQh v1 no es más preciso que los formatos oQe u oQ y decodifica aproximadamente un 15% más lento a 3 y 4 bits, por lo que la variante oQ4e-mtp se presenta como alternativa preferible si no se necesita específicamente el formato oQh.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) multimodal con codificador de visión y embedding n-gram |
| Parametros totales | 35,038B (modelo de lenguaje) + 20,480B (embedding n-gram) + 0,447B (visión) = 55,965B lógicos |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh rotado 4-bit (grupo 128), oQh rotado 5-bit (grupo 128), afín 6-bit (grupo 64), afín 8-bit (grupos 64 y 128), BF16, n-gram afín 4-bit (grupo 32); promedio efectivo 4,956 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX oQh v1, requiere oMLX ≥ 0.8.5) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un mixture-of-experts multimodal de 35B parámetros totales con 3B activos por token, orientado a tareas image-text-to-text. La variante oQ4h conserva la arquitectura del modelo original y añade una tabla de embedding n-gram de 20.480B parámetros lógicos almacenada en cuantización afín de 4 bits con grupo 32 (11,921 GiB). El codificador de visión ocupa 0,447B parámetros lógicos en 0,832 GiB.

La cuantización se realizó con oQ (oMLX v0.8.5) en precisión mixta. El método oQh mantiene la calibración de oQe (matriz de importancia obtenida de 1024 muestras × 512 tokens) y emplea los mismos bytes en códigos rotados con Hadamard para las capas lineales del decodificador, cuantizados contra su matriz de Gram de entrada. La distribución de bits combina 24,428B pesos en oQh 4-bit (43,6% del total), 7,785B en oQh 5-bit (13,9%), 2,168B en afín 8-bit grupo 64 (3,9%), 0,509B en afín 6-bit (0,9%), 0,126B en afín 8-bit grupo 128 (0,2%) y 0,469B en BF16 (0,8%). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el codificador de visión integrado.
- Razonamiento y matemáticas, con modo de pensamiento (thinking) activable y desactivable.
- Generación de código, con soporte de tool calling y function calling.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Plantilla de chat Jinja incluida en el repositorio, con tokenizer plano (tokenizer.json) que no requiere Trust Remote Code.
- Compatibilidad con conversaciones que incluyen herramientas, modo thinking activado/desactivado y razonamiento previo.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo puede gestionar diálogos multi-turno que combinan texto e imágenes gracias al codificador de visión integrado, ejecutándose en Apple Silicon con memoria unificada mediante oMLX.
- Generación de código en producción: el soporte de tool calling y function calling permite integrarlo en pipelines de CI/CD para autocompletar, revisar o generar pruebas, con la salvedad de que los argumentos de las llamadas a herramientas deben pasarse como objeto JSON ya parseado, no como cadena.
- Automatización de agentes: el modo thinking y el razonamiento multi-paso lo hacen adecuado para agentes que planifican y ejecutan tareas con herramientas externas, siempre que se controlen los prompts para evitar inyección de tokens especiales.
- Análisis de documentos con imágenes: extracción de información de capturas, diagramas o documentos escaneados combinando el codificador de visión con el modelo de lenguaje.
- Evaluación y benchmarking local: el checkpoint incluye resultados de MMLU, ARC-Challenge, GSM8K y HumanEval medidos en oMLX, lo que permite reproducir evaluaciones en hardware Apple sin depender de servicios en la nube.
- Prototipado de aplicaciones de visión-lenguaje en macOS: al requerir solo oMLX ≥ 0.8.5 y 34,7 GB de almacenamiento, es viable para desarrolladores que trabajan en entornos Apple y necesitan un MoE multimodal de gran tamaño sin GPU dedicada.
- Investigación sobre cuantización: el formato oQh v1 con códigos rotados de Hadamard y calibración por matriz de Gram sirve como caso de estudio para comparar técnicas de cuantización mixta en modelos MoE.

## Benchmarks y rendimiento

Evaluación realizada en oMLX v0.8.5 con sus conjuntos integrados, decodificación greedy, thinking desactivado y la misma muestra de preguntas con semilla para todas las filas (MMLU 500, ARC-Challenge 300, GSM8K 250, HumanEval 164 preguntas).

| Modelo | MMLU | ARC-Challenge | GSM8K | HumanEval |
|---|---|---|---|---|
| mlx-community/Qwen4-35B-A3B-oQ8h | 69,2 | 90,7 | 96,4 | 92,1 |
| mlx-community/Qwen4-35B-A3B-oQ6e-mtp | 72,2 | 90,7 | 95,6 | 89,6 |
| Qwen4-35B-A3B-oQ4h (este modelo) | 72,0 | 94,0 | 95,6 | 90,9 |

En pruebas comparativas del autor sobre 1.214 preguntas, la tasa de respuestas idénticas a la referencia oQ8h fue del 89,6% para oQ4h frente al 89,5% de oQ4 plano. Con MTP desactivado, oQ4h decodificó a 79,7 tok/s frente a 93,1 tok/s de oQ4, y oQ3h a 86 tok/s frente a 102 tok/s de oQ3e. A 2,5 bits ambos formatos rindieron a la misma velocidad. Las diferencias pequeñas están dentro del ruido de muestreo.

## Requisitos de hardware

- Almacenamiento: 34,7 GB (32,291 GiB) para el checkpoint completo en safetensors.
- VRAM/memoria unificada estimada: aproximadamente 32,3 GiB de pesos más overhead de activaciones y contexto; en Apple Silicon se recomienda al menos 48 GB de memoria unificada para margen operativo.
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente (M-series Pro/Max/Ultra); no es compatible con GPUs NVIDIA/AMD a través de oMLX.
- Cabe en GPU de consumo: sí, en equipos Apple con ≥48 GB de memoria unificada; no se ha verificado en GPUs de consumo convencionales.
- Opciones de despliegue: exclusivamente oMLX v0.8.5 o superior; stock mlx-lm y mlx-vlm no pueden cargar el formato oQh v1.
- Latencia y throughput: 79,7 tok/s con MTP desactivado en la prueba de un solo prompt del autor; a 3 bits, 86 tok/s para oQh frente a 102 tok/s para oQe.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | ARC-C | GSM8K | HumanEval | Licencia | Formato |
|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4h (este) | 35B (3B activos) + 20,48B n-gram | no disponible | 72,0 | 94,0 | 95,6 | 90,9 | Apache 2.0 | oQh v1 (oMLX) |
| Qwen4-35B-A3B-oQ8h | 35B (3B activos) + 20,48B n-gram | no disponible | 69,2 | 90,7 | 96,4 | 92,1 | Apache 2.0 | oQh v1 (oMLX) |
| Qwen4-35B-A3B-oQ6e-mtp | 35B (3B activos) + 20,48B n-gram + MTP | no disponible | 72,2 | 90,7 | 95,6 | 89,6 | Apache 2.0 | oQe con MTP (oMLX) |
| Qwen4-35B-A3B-oQ4e-mtp | 35B (3B activos) + 20,48B n-gram + MTP | no disponible | no disponible | no disponible | no disponible | no disponible | Apache 2.0 | oQe con MTP (oMLX), 35,2 GB |

## Limitaciones y advertencias

- El formato oQh v1 solo lo carga oMLX v0.8.5 o superior; stock mlx-lm y mlx-vlm no son compatibles, lo que restringe el despliegue a ese runtime.
- El tokenizer plano incluido convierte texto con tokens especiales dentro de un mensaje (por ejemplo, marcadores de turno) en tokens de control reales, lo que permite falsificar turnos de sistema o asistente si el prompt contiene texto no confiable. Para prompts con texto de terceros se recomienda usar Qwen4-35B-A3B-oQ4e-mtp (que incluye el tokenizer de Qwen y requiere Trust Remote Code) o eliminar previamente los tokens especiales del texto.
- La plantilla de chat falla si los argumentos de una llamada a herramienta se pasan como cadena JSON (formato OpenAI); deben pasarse como objeto ya parseado.
- Los mensajes que empiezan o terminan con espacios en blanco pueden tokenizarse de forma ligeramente distinta en los bordes.
- A igual tamaño, oQh v1 no es más preciso que oQe u oQ y decodifica aproximadamente un 15% más lento a 3 y 4 bits; el autor recomienda oQ4e-mtp (35,2 GB) como opción preferible si no se necesita el formato oQh.
- No se dispone de datos sobre sesgos conocidos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El modelo no incluye cabeza MTP, por lo que no se beneficia de decodificación especulativa multi-token en este checkpoint.
- La cuantización a 4 bits puede degradar tareas sensibles a precisión numérica; los benchmarks muestran diferencias dentro del ruido de muestreo en las tareas evaluadas, pero no se han probado otras.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4h
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Alternativa recomendada (oQ4e-mtp): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Referencia oQ8h: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8h
- Referencia oQ6e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Repositorio oMLX: https://github.com/jundot/omlx
- Colección oQh de Jundot: https://huggingface.co/collections/Jundot/omlx-oqh-high-quality-trellis-quants
