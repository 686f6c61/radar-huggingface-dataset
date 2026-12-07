# mchen04/Qwen4-35B-A3B-REAP192-4bit-MLX

## Resumen

Este repositorio contiene un checkpoint en formato MLX del modelo Qwen4-35B-A3B, preparado específicamente para inferencia en Apple Silicon mediante la librería mlx-vlm. Lo desarrolla el usuario mchen04 como una edición derivada (no oficial) del modelo base Qwen/Qwen4-35B-A3B de Alibaba Qwen, sobre el que aplica una cuantización de 4 bits con tamaño de grupo 64 y una poda de expertos REAP que reduce el número de expertos retenidos a 192. El resultado es un modelo vision-language de arquitectura Mixture of Experts que conserva la comprensión de texto e imagen y mantiene la tabla de embeddings n-gram PLE en un almacén externo mmap para no consumir memoria de GPU cableada.

La relevancia de esta edición radica en que consigue reducir el peso residente a 14,96 GiB con un pico de memoria MLX de 17,32 GiB, lo que permite ejecutar un modelo MoE de gran tamaño en hardware de consumo Apple Silicon, en concreto un M4 Mac Mini según las etiquetas del repositorio. El modelo base declara 35B de parámetros totales con 3B activos, aunque el checkpoint cuantizado y podado reporta 27.425.871.763 parámetros reales en safetensors. La licencia es Apache 2.0.

El interés práctico está en la combinación de cuantización agresiva, poda de expertos con manifiesto reproducible y gestión externa de la tabla PLE, una receta poco habitual que prioriza la huella de memoria sobre la fidelidad absoluta al modelo original, con las contrapartidas que se detallan en las limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con torre de visión; familia qwen4_moe |
| Parametros totales | 27.425.871.763 (safetensors del checkpoint); modelo base declarado como 35B |
| Parametros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group size 64 (esta edición); la familia incluye 4, 6, 8 y 16 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX; tabla PLE en almacén externo mmap (ple-store.json) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 35B de parámetros totales y 3B activos, con capacidad vision-language (pipeline image-text-to-text). Esta edición no reentrena el modelo: parte de la revisión upstream 849378c8db0d4537b7c6731738147378729d8920 y aplica un pipeline de compresión en dos etapas. Primero ejecuta una poda de expertos REAP con poda por saliencia, usando como criterio la norma de activación de experto ponderada por el router con renormalización de pesos del router. El conjunto de calibración son 96 muestras de gsm8k_train, wikitext2_train y mbpp_train con semilla 42, y el resultado queda registrado en un manifiesto reproducible (reap_manifest.json) que retiene 192 expertos. Después cuantiza los pesos a 4 bits con tamaño de grupo 64.

La innovación técnica destacable es la gestión de la tabla de embeddings n-gram PLE: se mantiene en un almacén externo mmap referenciado desde text_config.ple_storage en ple-store.json, de modo que no ocupa memoria de GPU cableada y reduce el peso residente. El repositorio registra 14,96 GiB de pesos residentes y un pico de memoria MLX de 17,32 GiB, frente a los 19,19 GiB residentes y 9,70 GiB de pico de la edición 4 bits sin podar.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen4-35B-A3B, conservado tras la cuantización y la poda.
- Comprensión de imagen (image-text-to-text) mediante la torre de visión del modelo base, con la salvedad de la degradación descrita en limitaciones.
- Capacidad de código y matemáticas implícita en el modelo base; el conjunto de calibración de la poda incluye gsm8k y mbpp, lo que sugiere sensibilidad a esas tareas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking y otras capacidades especiales: no disponible en la información proporcionada.
- Inferencia nativa en Apple Silicon mediante mlx-vlm.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo está empaquetado para mlx-vlm y cabe en un M4 Mac Mini con un pico de memoria MLX de 17,32 GiB, lo que permite ejecutar un MoE de 35B totales y 3B activos en un equipo de sobremesa de consumo.
- Prototipado de asistentes multimodales en local: al conservar la torre de visión, sirve para experimentar con pipelines image-text-to-text sin depender de APIs externas, aceptando la degradación documentada en la identificación fina de formas.
- Evaluación de recetas de compresión: el manifiesto REAP reproducible (semilla 42, 96 muestras, fórmula de puntuación documentada) permite reproducir y auditar el efecto de la poda de expertos sobre calidad, útil para investigación en compresión de MoE.
- Despliegue en entornos con memoria limitada: la tabla PLE en mmap externo evita cargarla en memoria cableada, lo que facilita servir el modelo en máquinas con RAM unificada ajustada.
- Tareas de generación de texto y razonamiento general en local: el modelo base cubre generación y razonamiento; esta edición es adecuada cuando prima la huella de memoria sobre la fidelidad máxima al original.
- Pruebas comparativas de cuantización: la familia publica ediciones de 4, 6, 8 y 16 bits con y sin poda, lo que permite medir el compromiso entre tamaño en disco, memoria residente y calidad para elegir la variante adecuada.
- Investigación sobre poda de expertos en visión: los resultados documentados sobre el fixture determinista (cuadrado rojo y círculo azul) ofrecen un caso concreto para estudiar cómo afecta la poda REAP a la percepción visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio solo documenta métricas de memoria y tamaño en disco, además de un test cualitativo con un fixture visual determinista cuyos resultados se recogen en la tabla siguiente.

| Edición | Bits | Poda | Tamano en disco | Pesos residentes | Pico de memoria MLX |
|---|---|---|---|---|---|
| Lossless BF16 | 16 | Sin podar | 105,84 GiB | 105,84 GiB | 14,03 GiB |
| Unpruned 4-bit | 4 | Sin podar | 31,15 GiB | 19,19 GiB | 9,70 GiB |
| Unpruned 6-bit | 6 | Sin podar | 44,07 GiB | 27,34 GiB | 8,96 GiB |
| Unpruned 8-bit | 8 | Sin podar | 56,99 GiB | 35,48 GiB | 9,36 GiB |
| REAP192 4-bit | 4 | REAP192 | 26,92 GiB | 14,96 GiB | 17,32 GiB |
| REAP192 6-bit | 6 | REAP192 | 37,97 GiB | 21,24 GiB | 8,96 GiB |
| REAP192 8-bit | 8 | REAP192 | 49,02 GiB | 27,51 GiB | 9,35 GiB |
| REAP128 4-bit | 4 | REAP128 | 22,70 GiB | 10,74 GiB | 13,13 GiB |
| REAP128 6-bit | 6 | REAP128 | 31,87 GiB | 15,14 GiB | 17,14 GiB |

## Requisitos de hardware

- VRAM o memoria unificada estimada: 17,32 GiB de pico MLX para esta edición REAP192 4-bit; 14,96 GiB de pesos residentes.
- Hardware objetivo: Apple Silicon, con mención explícita a M4 Mac Mini en las etiquetas del repositorio.
- GPU NVIDIA (A100, H100, RTX 4090): no aplicable de forma nativa, ya que el formato es MLX y la librería es mlx-vlm; no hay pesos GGUF ni safetensors estándar en este repositorio.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente para el pico de 17,32 GiB; no se documenta compatibilidad con GPU de consumo NVIDIA.
- Opciones de despliegue: mlx-vlm sobre MLX; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

La comparación más directa es con las otras ediciones de la misma familia, todas derivadas de Qwen/Qwen4-35B-A3B en la misma revisión upstream.

| Edición | Bits | Poda | Pesos residentes | Pico MLX | Estado |
|---|---|---|---|---|---|
| REAP192 4-bit (esta) | 4 | REAP192 | 14,96 GiB | 17,32 GiB | verified (resident) |
| Unpruned 4-bit | 4 | Sin podar | 19,19 GiB | 9,70 GiB | verified (bounded) |
| REAP192 6-bit | 6 | REAP192 | 21,24 GiB | 8,96 GiB | verified (bounded) |
| REAP128 4-bit | 4 | REAP128 | 10,74 GiB | 13,13 GiB | experimental (resident) |
| Lossless BF16 | 16 | Sin podar | 105,84 GiB | 14,03 GiB | verified (bounded) |

Frente a alternativas de otros autores de la misma categoría (MoE vision-language de ~35B totales y ~3B activos), no se dispone de datos de rendimiento en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Degradación visual documentada: con un fixture determinista que dibuja un cuadrado rojo de 128x128 y un círculo azul de 128x128, las cinco ediciones podadas con REAP (REAP192 4/6/8 bits y REAP128 4/6 bits) responden "blue oval" en lugar de "blue circle", mientras que las ediciones sin podar identifican correctamente ambas formas.
- Repetición en decodificación greedy: la edición Lossless BF16 pasa la identificación de formas pero repite hasta alcanzar el límite de 256 tokens.
- Ediciones experimentales: REAP128 4-bit y REAP128 6-bit no están verificadas; fallaron un prompt de texto no visto sobre el planeta más grande y no cerraron la respuesta en 256 tokens.
- La poda de expertos reduce la capacidad del modelo; el compromiso entre memoria y calidad no está cuantificado con benchmarks en la información disponible.
- La tabla PLE depende de un almacén externo mmap (ple-store.json); su gestión incorrecta puede romper la carga del modelo o el rendimiento.
- El formato es específico de MLX y Apple Silicon; no hay pesos GGUF ni safetensors estándar en este repositorio, lo que limita el despliegue en otras plataformas.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones específicas de fidelidad factual.
- Sesgos conocidos: no disponible en la información proporcionada.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo base y esta edición derivada deben conservar los avisos de licencia correspondientes.
- Repositorio con pocas descargas (312) y likes (2), lo que sugiere validación comunitaria limitada.

## Enlaces

- Repositorio principal: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-4bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edición Lossless BF16: https://huggingface.co/mchen04/Qwen4-35B-A3B-BF16-MLX
- Edición Unpruned 4-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-4bit-MLX
- Edición Unpruned 6-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-6bit-MLX
- Edición Unpruned 8-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-8bit-MLX
- Edición REAP192 6-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-6bit-MLX
- Edición REAP192 8-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-8bit-MLX
- Edición REAP128 4-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-4bit-MLX
- Edición REAP128 6-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-6bit-MLX
