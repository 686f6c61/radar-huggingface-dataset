# mlx-community/Qwen4-35B-A3B-oQ4h

## Resumen

Qwen4-35B-A3B-oQ4h es una cuantización de precisión mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje y visión de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. La versión aquí descrita la publica la comunidad mlx-community, especializada en adaptar modelos al ecosistema MLX de Apple Silicon. El modelo original combina 35.000 millones de parámetros totales con 3.000 millones activos por token, e incorpora además una tabla de embeddings n-gram de 20.000 millones de parámetros y un codificador visual de 0,447.000 millones.

El checkpoint emplea una cuantización mixta propietaria denominada oQh (formato oMLX), que almacena las capas lineales del decodificador como códigos uniformes rotados con Hadamard. El resultado es un peso efectivo medio de 4,956 bits por peso, lo que reduce el almacenamiento total a 32,291 GiB repartidos entre el modelo de lenguaje, la tabla n-gram y el codificador visual. Esta compresión permite ejecutar un modelo multimodal de 35.000 millones de parámetros en hardware de consumo con memoria unificada, algo inviable en BF16.

La relevancia actual radica en que demuestra que la cuantización de precisión mixta basada en matrices de importancia permite preservar el rendimiento de un MoE multimodal grande con apenas 4,9 bits por peso, manteniendo puntuaciones de benchmarks próximas e incluso superiores a cuantizaciones de mayor precisión en algunas tareas. No obstante, requiere el runtime oMLX v0.8.5 o superior y no es cargable con mlx-lm ni mlx-vlm estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal con codificador visual y tabla de embeddings n-gram |
| Parametros totales | 55.965B lógicos en el checkpoint (35.038B del modelo de lenguaje + 20.480B de la tabla n-gram + 0.447B de visión); 28.525.684.627 parámetros reales en safetensors |
| Parametros activos | 3B (modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh rotado 4-bit grupo 128, oQh rotado 5-bit grupo 128, afín 6-bit grupo 64, afín 8-bit grupos 128 y 64, BF16, n-gram afín 4-bit grupo 32; media efectiva 4,956 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, cuantización oQh cargable solo con runtime oMLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidades de visión y lenguaje (pipeline image-text-to-text). Activa 3.000 millones de parámetros por token sobre un total de 35.000 millones en el modelo de lenguaje, e incorpora un codificador visual de 0,447.000 millones de parámetros y una tabla de embeddings n-gram de 20.000 millones de parámetros que actúa como memoria asociativa de n-gramas. El checkpoint cuantizado no incluye la cabeza de predicción multi-token (MTP).

La cuantización oQh se realizó con oQ (oMLX v0.8.5) y aplica una matriz de importancia calibrada sobre 1024 muestras de 512 tokens (calibración oQe). Las capas lineales del decodificador se almacenan como códigos uniformes rotados con Hadamard y cuantizados contra su matriz de Gram de entrada, lo que distribuye el presupuesto de bits de forma no uniforme: 24.428B pesos a 4,25 bits, 7.785B a 5,25 bits, 0,509B a 6,50 bits, 2.294B a 8,25-8,50 bits y 0,469B en BF16. La tabla n-gram se cuantiza por separado a 4-bit afín con grupo 32 (5,00 bits efectivos). El repositorio incluye un tokenizador plano (tokenizer.json y plantilla Jinja) que reproduce los mismos ids y prompts de chat que la implementación de referencia, sin necesidad de código remoto de confianza.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y resolución de problemas matemáticos (GSM8K 95,6).
- Generación de código (HumanEval 90,9).
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text).
- Modo de razonamiento con etiquetas think, activable y desactivable en el prompt de chat.
- Soporte de plantilla de chat con herramientas (tools) y razonamiento pasado, según la model card.
- Memoria asociativa de n-gramas de 20.000 millones de parámetros integrada en el checkpoint.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente multimodal local en Apple Silicon: con 32,291 GiB de almacenamiento y cuantización de ~5 bits, puede desplegarse en equipos con memoria unificada de 48 GB o superior para tareas de descripción de imágenes, respuesta a preguntas visuales y conversación, sin depender de la nube.
- Generación de código en entornos de desarrollo: su HumanEval de 90,9 permite integrarlo como asistente de autocompletado y refactorización en IDE sobre hardware de consumo, con la ventaja de mantener los datos en local.
- Resolución de problemas matemáticos y razonamiento paso a paso: el modo think y su GSM8K de 95,6 lo hacen adecuado para tutores automáticos o verificación de cálculos en pipelines educativos.
- Atención al cliente automatizada: la plantilla de chat con soporte de herramientas permite conectar el modelo a APIs de pedidos o CRM y gestionar conversaciones multi-turno; la ventana de contexto exacta no está disponible, por lo que debe validarse antes de producción.
- Procesamiento de documentos con imágenes: al combinar codificador visual y modelo de lenguaje, puede extraer información de capturas, formularios o diagramas y resumirla en texto.
- Prototipado de agentes con tool calling: la compatibilidad con plantillas de herramientas y razonamiento multi-paso permite construir agentes que consulten servicios externos y encadenen acciones, siempre que se ejecute sobre oMLX v0.8.5 o superior.
- Evaluación comparativa de cuantizaciones: al publicar resultados frente a oQ8h y oQ6e-mtp con el mismo muestreo, sirve como referencia para decidir el equilibrio entre tamaño y precisión en despliegues MLX.

## Benchmarks y rendimiento

Evaluación realizada en oMLX v0.8.5 con decodificación greedy, modo thinking desactivado y la misma muestra sembrada por fila (MMLU 500, ARC-Challenge 300, GSM8K 250, HumanEval 164 preguntas).

| Modelo | MMLU | ARC-Challenge | GSM8K | HumanEval |
|---|---|---|---|---|
| mlx-community/Qwen4-35B-A3B-oQ8h | 69,2 | 90,7 | 96,4 | 92,1 |
| mlx-community/Qwen4-35B-A3B-oQ6e-mtp | 72,2 | 90,7 | 95,6 | 89,6 |
| Qwen4-35B-A3B-oQ4h (este modelo) | 72,0 | 94,0 | 95,6 | 90,9 |

Las diferencias pequeñas están dentro del ruido de muestreo según la model card. Destaca que esta cuantización de ~5 bits iguala o supera a la de 8 bits en MMLU y ARC-Challenge, y queda por debajo en GSM8K y HumanEval.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 32,291 GiB de almacenamiento de pesos; se recomienda un mínimo de 48 GB de memoria unificada para dejar margen a la caché KV y al contexto.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M2 Ultra, M3 Max/M4 Max de 48 GB o más); no es compatible con CUDA de forma nativa al ser un checkpoint MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de gama alta con 48 GB o más; no en GPUs NVIDIA de 24 GB.
- Opciones de despliegue: exclusivamente oMLX v0.8.5 o superior (https://github.com/jundot/omlx); mlx-lm y mlx-vlm estándar no pueden cargarlo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4h | 35B MoE (3B activos) + 20B n-gram | no disponible | 72,0 | 90,9 | Apache 2.0 | MLX (oMLX) |
| Qwen4-35B-A3B-oQ8h | 35B MoE (3B activos) + 20B n-gram | no disponible | 69,2 | 92,1 | Apache 2.0 | MLX (oMLX) |
| Qwen4-35B-A3B-oQ6e-mtp | 35B MoE (3B activos) + 20B n-gram, con MTP | no disponible | 72,2 | 89,6 | Apache 2.0 | MLX (oMLX) |

Las tres variantes pertenecen a la misma familia y comparten licencia y arquitectura; la diferencia principal es el presupuesto de bits y la presencia o no de cabeza MTP. No se dispone de datos de modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Requiere el runtime oMLX v0.8.5 o superior; mlx-lm y mlx-vlm estándar no pueden cargar los códigos oQh.
- Exclusivo para Apple Silicon; no es desplegable en GPUs NVIDIA ni en servidores x86 convencionales.
- La longitud de contexto y los idiomas soportados no están documentados en la información disponible, por lo que deben validarse antes de usarlo en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; los benchmarks de razonamiento no garantizan corrección factual.
- Sesgos conocidos: no disponibles en la información proporcionada; deben evaluarse con conjuntos propios.
- La cuantización de ~5 bits puede degradar tareas sensibles a la precisión numérica o a instrucciones largas, aunque los benchmarks publicados no muestran caídas severas.
- El checkpoint no incluye la cabeza MTP, por lo que no se beneficia de decodificación especulativa multi-token.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B y de los datos de calibración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4h
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime oMLX: https://github.com/jundot/omlx
- Cuantización oQ: https://github.com/jundot/omlx
- Variante oQ8h: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8h
- Variante oQ6e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
