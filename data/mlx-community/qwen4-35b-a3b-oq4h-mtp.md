# mlx-community/Qwen4-35B-A3B-oQ4h-mtp

## Resumen

Qwen4-35B-A3B-oQ4h-mtp es una cuantización de precisión mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje y visión de arquitectura mixture-of-experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos, desarrollado por el equipo Qwen y empaquetado por la comunidad mlx-community para su ejecución en Apple Silicon. El checkpoint incluye el modelo de lenguaje, un codificador de visión, una tabla de embeddings n-gram de 20.480 millones de parámetros y una cabeza de predicción multi-token (MTP) que permite decodificación especulativa.

La relevancia de esta ficha radica en que el formato oQh (oMLX Quantization high quality) almacena las capas lineales del decodificador como códigos uniformes rotados mediante transformada de Hadamard, calibrados contra la matriz de Gram de entrada con 1.024 muestras de 512 tokens. El resultado es un peso efectivo medio de 4,953 bits por parámetro (4,927 excluyendo la tabla n-gram) y un tamaño de repositorio de 35,2 GB, lo que permite ejecutar un modelo multimodal MoE de 35B en equipos con memoria unificada de Apple Silicon.

Es importante señalar que esta cuantización solo es cargable con el runtime oMLX v0.8.5 o superior: ni mlx-lm ni mlx-vlm estándar pueden leerla. Además, la propia documentación del autor indica que, a igual tamaño, la variante oQ4e-mtp ofrece la misma precisión con una decodificación aproximadamente un 15 % más rápida a 4 bits, por lo que oQ4h-mtp solo resulta preferible si se necesita específicamente el formato oQh.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con codificador de visión, tabla de embeddings n-gram y cabeza MTP |
| Parámetros totales | 35,038B en el modelo de lenguaje; 56,823B lógicos contando n-gram (20,480B), visión (0,447B) y cabeza MTP (0,859B) |
| Parámetros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Precisión mixta oQh: 4-bit y 5-bit rotados (grupo 128), afín 4-bit (grupo 64), afín 6-bit (grupo 64), afín 8-bit (grupos 64 y 128), BF16; n-gram en afín 4-bit (grupo 32). Media efectiva: 4,953 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato oMLX oQh v1, `omlx_oqh` en config.json) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parámetros totales y 3B activos por token, lo que reduce el coste computacional de inferencia en aproximadamente un orden de magnitud respecto a un modelo denso del mismo tamaño. Incorpora tres componentes adicionales al decodificador: un codificador de visión que habilita la entrada de imágenes, una tabla de embeddings n-gram de 20,48B parámetros que actúa como memoria léxica de gran escala y una cabeza de predicción multi-token (MTP) que permite decodificación especulativa. Según el autor, la salida en decodificación greedy es idéntica con la MTP activada o desactivada.

Esta cuantización concreta se generó con oMLX v0.8.5 manteniendo la calibración de oQe: matriz de importancia obtenida de 1.024 muestras de 512 tokens, con las lineales del decodificador cuantizadas contra su matriz de Gram de entrada y almacenadas como códigos uniformes rotados por Hadamard (oQh v1, `omlx_oqh.version` 1). La distribución de bits reparte el presupuesto de forma no uniforme: el 43 % de los pesos lógicos usa 4-bit rotado (4,25 bits efectivos), el 13,7 % usa 5-bit rotado (5,25 bits efectivos), el 3,9 % usa afín 8-bit y solo un 0,83 % permanece en BF16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-turno en modo conversacional.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`): el checkpoint incluye codificador de visión de 0,447B parámetros.
- Generación de código: puntuación de 90,9 en HumanEval según la evaluación del autor.
- Razonamiento matemático: puntuación de 95,6 en GSM8K.
- Modo de razonamiento explícito (thinking): la plantilla de chat soporta razonamiento activado y desactivado, así como el historial de razonamiento previo.
- Soporte de tool calling / function calling mediante la plantilla Jinja incluida; los argumentos de las llamadas deben pasarse como objeto JSON ya parseado, no como cadena.
- Decodificación especulativa mediante la cabeza MTP, activable en oMLX.
- Capacidades multilingües: no hay información disponible sobre los idiomas concretos soportados.

## Casos de uso

- Asistente multimodal en local para Apple Silicon: con 35,2 GB de pesos en memoria unificada, el modelo se ejecuta íntegramente en un Mac con 64 GB o más (el autor lo probó en un M3 Max de 128 GB), lo que permite procesar imágenes y texto sin enviar datos a la nube.
- Generación de código en pipelines de desarrollo: con 90,9 en HumanEval y soporte de tool calling, puede integrarse en flujos de autocompletado, revisión de código o generación de tests dentro de herramientas locales de desarrollo.
- Resolución de problemas matemáticos y análisis cuantitativo: la puntuación de 95,6 en GSM8K lo hace adecuado para asistentes de cálculo paso a paso, verificación de derivaciones y explicación de resultados numéricos en entornos educativos o de análisis.
- Atención al cliente automatizada con entrada de imagen: el pipeline image-text-to-text permite gestionar conversaciones multi-turno en las que el usuario adjunta capturas, facturas o fotografías de producto; la longitud de contexto no está publicada, por lo que la ventana efectiva debe validarse antes de desplegar.
- Agentes con razonamiento multi-paso: la combinación de modo thinking, tool calling y cabeza MTP para acelerar la generación lo hace apto para agentes que encadenan llamadas a herramientas con latencia reducida.
- Procesamiento de documentos con imágenes en local: extracción y resumen de información de documentos escaneados o capturas, aprovechando el codificador de visión y el modo conversacional en un entorno sin conexión.
- Evaluación e investigación de cuantización: el checkpoint sirve como referencia para estudiar el impacto de la cuantización rotada por Hadamard en modelos MoE, dado que el autor publica comparativas detalladas frente a oQ4e, oQ6e y oQ8h.

## Benchmarks y rendimiento

Evaluación realizada en oMLX v0.8.5 con decodificación greedy, modo thinking desactivado y la misma muestra de preguntas con semilla fija para todas las filas (MMLU 500, ARC-Challenge 300, GSM8K 250, HumanEval 164). Según el autor, el modelo de lenguaje de este checkpoint es idéntico byte a byte al de Qwen4-35B-A3B-oQ4h, y la cabeza MTP no altera la salida greedy.

| Modelo | MMLU | ARC-Challenge | GSM8K | HumanEval |
|---|---|---|---|---|
| mlx-community/Qwen4-35B-A3B-oQ8h | 69,2 | 90,7 | 96,4 | 92,1 |
| mlx-community/Qwen4-35B-A3B-oQ6e-mtp | 72,2 | 90,7 | 95,6 | 89,6 |
| **Qwen4-35B-A3B-oQ4h-mtp** (este modelo) | 72,0 | 94,0 | 95,6 | 90,9 |

Velocidad de decodificación medida en oMLX v0.8.5 sobre un Apple M3 Max de 128 GB, greedy, thinking desactivado, promediada sobre tres prompts (relato, código y matemáticas de unos 600 tokens cada uno). El autor reporta 79,7 tok/s con MTP activado frente a 93,1 tok/s de oQ4 sin MTP en una comprobación de un solo prompt, y señala que a 3 y 4 bits oQh decodifica aproximadamente un 15 % más lento que oQe al mismo tamaño.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 35,2 GB de pesos en disco; en inferencia se necesita al menos esa cifra más el espacio de caché KV y buffers de activación, por lo que se recomienda un mínimo de 48 GB de memoria unificada y 64 GB para trabajar con comodidad.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M3 Max de 128 GB es la configuración en la que el autor midió velocidades). Al ser un formato oMLX, no hay soporte documentado para GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de gama alta; no está soportado en GPUs de consumo NVIDIA por la dependencia del runtime oMLX.
- Opciones de despliegue: exclusivamente oMLX v0.8.5 o superior (la versión 0.8.6rc2 añade oQh v2, un formato distinto con códigos trellis, pero sigue cargando los builds v1 como este). Stock mlx-lm y mlx-vlm no pueden cargarlo.
- Latencia y throughput: 79,7 tok/s con MTP activado en un M3 Max de 128 GB según la comprobación del autor; no hay datos de latencia publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4h-mtp (este) | 35B (3B activos) | no disponible | 72,0 | 90,9 | Apache 2.0 | MLX, solo oMLX v0.8.5+ |
| Qwen4-35B-A3B-oQ4e-mtp | 35B (3B activos) | no disponible | no disponible | no disponible | Apache 2.0 | MLX, mlx-lm estándar con Trust Remote Code |
| Qwen4-35B-A3B-oQ6e-mtp | 35B (3B activos) | no disponible | 72,2 | 89,6 | Apache 2.0 | MLX, mlx-lm estándar con Trust Remote Code |
| Qwen4-35B-A3B-oQ8h | 35B (3B activos) | no disponible | 69,2 | 92,1 | Apache 2.0 | MLX, formato oQh v1 |

El autor indica que, a igual tamaño, oQ4e-mtp (35,2 GB) es la opción preferible frente a oQ4h-mtp por ofrecer la misma precisión con mayor velocidad de decodificación (93,1 frente a 79,7 tok/s en su prueba), salvo que se requiera específicamente el formato oQh. En pruebas de 1.214 preguntas, oQ4h acertó el 89,6 % frente al 89,5 % de oQ4 plano, diferencia no significativa.

## Limitaciones y advertencias

- Dependencia de runtime: el formato oQh v1 solo se carga con oMLX v0.8.5 o superior; mlx-lm y mlx-vlm estándar fallan al cargarlo, lo que limita la portabilidad del checkpoint.
- Seguridad del tokenizador: la plantilla de chat incluida convierte texto con tokens especiales (por ejemplo, marcadores de turno como los de sistema o asistente, o etiquetas de tool call) en tokens de control reales. Si los prompts incorporan texto de usuarios o documentos no confiables, un atacante podría inyectar turnos falsos. El autor recomienda usar Qwen4-35B-A3B-oQ4e-mtp (con tokenizador Python de Qwen y Trust Remote Code) o eliminar esos marcadores del texto de entrada.
- Formato de argumentos en tool calling: la plantilla de chat devuelve error si los argumentos de una llamada a herramienta llegan como cadena JSON (formato OpenAI); deben pasarse como objeto ya parseado.
- Diferencias de tokenización en bordes: los mensajes que empiezan o terminan con espacios en blanco pueden dividirse en tokens de forma ligeramente distinta en sus extremos.
- Rendimiento: a 3 y 4 bits, oQh decodifica aproximadamente un 15 % más lento que oQe al mismo tamaño, sin ganancia de precisión medible en las pruebas del autor.
- Sesgos y alucinaciones: no hay información publicada sobre sesgos conocidos ni tasas de alucinación del modelo base.
- Cobertura lingüística: no se especifican los idiomas soportados, por lo que el rendimiento en castellano debe validarse empíricamente antes de producción.
- Longitud de contexto: no publicada; debe comprobarse en la ficha del modelo base Qwen/Qwen4-35B-A3B antes de diseñar aplicaciones que dependan de ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del runtime oMLX.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Alternativa recomendada por el autor (oQ4e-mtp): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Variante oQ6e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Variante oQ8h: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8h
- Runtime oMLX: https://github.com/jundot/omlx
- Colección de cuantizaciones oQh v2 (códigos trellis): https://huggingface.co/collections/Jundot/omlx-oqh-high-quality-trellis-quants
