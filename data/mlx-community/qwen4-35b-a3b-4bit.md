# mlx-community/Qwen4-35B-A3B-4bit

## Resumen

Qwen4-35B-A3B-4bit es la versión cuantizada a 4 bits en formato MLX del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba. Se trata de un modelo de mezcla de expertos (MoE) con capacidades multimodales de entrada (texto e imagen), convertido por la comunidad mlx-community para su ejecución eficiente en hardware Apple Silicon mediante el framework MLX. El modelo resuelve la necesidad de desplegar un modelo de gran capacidad en equipos de sobremesa con memoria unificada, manteniendo una huella de memoria moderada gracias a la cuantización.

La conversión cuantiza los pesos en bf16 a 4 bits afines con tamaño de grupo 64, lo que resulta en aproximadamente 4,6 bits por peso. El router y el codificador visual permanecen en bf16, lo que preserva la calidad en la selección de expertos y en el procesamiento de imágenes. El repositorio ocupa 32,2 GB y el modelo cuenta con 55.964.571.376 parámetros totales, aunque al ser MoE solo una fracción de ellos se activa por token (el sufijo A3B indica aproximadamente 3 mil millones de parámetros activos).

Este modelo es relevante para desarrolladores e investigadores que trabajan en entornos macOS con chips M-series y necesitan un modelo multimodal con razonamiento de alta calidad, sin depender de GPUs dedicadas ni de infraestructura en la nube. La licencia Apache 2.0 facilita su uso comercial y su integración en productos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con codificador visual, transformer |
| Parámetros totales | 55.964.571.376 |
| Parámetros activos | aproximadamente 3 mil millones (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits afín, tamaño de grupo 64 (4,6 bits por peso); router y encoder visual en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con un codificador visual que permite la entrada de imágenes junto con texto. La arquitectura MoE activa solo una fracción de los parámetros totales por token, lo que reduce el coste computacional en inferencia a pesar del tamaño total de casi 56 mil millones de parámetros. El sufijo A3B indica que alrededor de 3 mil millones de parámetros están activos en cada paso, lo que explica que un modelo de este tamaño pueda ejecutarse en hardware de consumo con memoria unificada.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a MLX fue realizada con mlx-lm mediante la pull request ml-explore/mlx-lm#2141 y se probó con MLX 0.32.5. La cuantización mantiene el router y el codificador visual en bf16 para preservar la precisión en la selección de expertos y en la codificación de imágenes, mientras que el resto de pesos se cuantizan a 4 bits. La cabecera MTP (multi-token prediction) no está incluida en esta conversión, y la entrada de vídeo no está soportada. El tokenizador es el estándar de Hugging Face con la plantilla de chat Jinja de `tokenizer-compat`, por lo que no requiere `trust_remote_code`.

## Capacidades

- Generación de texto y razonamiento con modo de razonamiento configurable (por defecto en nivel alto, ajustable a bajo o desactivable mediante la plantilla de chat).
- Procesamiento de imágenes junto con texto (pipeline image-text-to-text), con soporte para múltiples imágenes en el prompt mediante tokens de visión.
- Razonamiento multi-paso y capacidad de agentes gracias al modo de razonamiento integrado.
- Capacidades multilingües: no se especifican los idiomas concretos en la información disponible.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- No soporta entrada de vídeo en esta conversión.
- No incluye la cabecera MTP (multi-token prediction).

## Casos de uso

- Análisis de documentos e imágenes en local: el modelo puede recibir una imagen y texto en el mismo prompt, lo que permite extraer información de capturas, diagramas o fotografías sin enviar datos a la nube, aprovechando la ejecución local en Apple Silicon.
- Asistente de razonamiento en escritorio: con el modo de razonamiento activado por defecto en nivel alto, es adecuado para tareas de análisis complejo, planificación y resolución de problemas que requieren cadenas de pensamiento largas.
- Prototipado de aplicaciones multimodales en macOS: desarrolladores que trabajan con MLX pueden integrar el modelo mediante `mlx_lm.server` y consumir imágenes como partes `image_url` de los mensajes de chat, facilitando el desarrollo de interfaces conversacionales con visión.
- Investigación en eficiencia de modelos MoE: el modelo permite estudiar el comportamiento de un MoE de 56 mil millones de parámetros con solo 3 mil millones activos en hardware de consumo, útil para experimentos de cuantización y análisis de activación de expertos.
- Generación de descripciones y etiquetado de imágenes a escala moderada: gracias a su codificador visual en bf16 y a la cuantización del resto, puede procesar lotes de imágenes en un M3 Ultra con un pico de memoria de aproximadamente 33 GB.
- Evaluación comparativa de cuantizaciones: al existir una variante solo texto (`Qwen4-35B-A3B-4bit-text`), investigadores pueden comparar el rendimiento multimodal frente al texto puro en las mismas condiciones de hardware.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con licencia Apache 2.0, es apto para organizaciones que no pueden utilizar servicios en la nube por motivos regulatorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 32,2 GB y el pico de memoria medido fue de aproximadamente 33 GB en una prueba corta con imagen en un M3 Ultra.
- Hardware recomendado: Apple Silicon con memoria unificada suficiente, como M3 Ultra; se requiere al menos 32 GB de memoria unificada, aunque se recomienda 64 GB o más para margen en contextos largos.
- No está pensado para GPUs consumer convencionales (RTX 4090, etc.) porque el formato es MLX, específico de Apple Silicon.
- Opciones de despliegue: `mlx_lm.generate` para CLI, `mlx_lm.server` para servidor con soporte de imágenes como `image_url`; requiere la rama de la pull request ml-explore/mlx-lm#2141 y MLX 0.32.5.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-4bit (este) | 55.964.571.376 | ~3B | no disponible | Apache 2.0 | MLX safetensors 4-bit |
| Qwen4-35B-A3B (base) | no disponible | ~3B | no disponible | Apache 2.0 | safetensors bf16 |
| Qwen4-35B-A3B-4bit-text | no disponible | ~3B | no disponible | Apache 2.0 | MLX safetensors 4-bit (solo texto) |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No soporta entrada de vídeo; solo texto e imagen.
- La cabecera MTP no está incluida, lo que puede afectar al rendimiento en decodificación especulativa si el modelo base la aprovecha.
- El modo de razonamiento está activado por defecto en nivel alto, lo que incrementa el consumo de tokens y la latencia; debe configurarse explícitamente para reducirlo o desactivarlo.
- Requiere una versión específica de mlx-lm (rama de la pull request #2141) y MLX 0.32.5; no funciona con versiones estándar sin esa rama.
- Formato MLX exclusivo para Apple Silicon; no es portable a GPUs NVIDIA ni a otros frameworks sin reconversión.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de sesgo o fidelidad en la información disponible.
- Idiomas soportados no especificados; el rendimiento en castellano no está verificado.
- Aunque la licencia es Apache 2.0, conviene revisar la licencia del modelo base Qwen4-35B-A3B para confirmar compatibilidad en uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante solo texto: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
- Pull request de conversión: https://github.com/ml-explore/mlx-lm/pull/2141
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
