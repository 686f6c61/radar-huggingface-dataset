# mchen04/Qwen4-35B-A3B-BF16-MLX

## Resumen

Qwen4-35B-A3B-BF16-MLX es un checkpoint en formato MLX del modelo Qwen4-35B-A3B, publicado por el usuario mchen04 para su ejecución en Apple Silicon mediante la librería mlx-vlm. Se trata de una conversión "lossless" a BF16 (16 bits) que preserva los pesos originales de forma bit-exacta, sin cuantización ni poda de expertos, y que mantiene tanto la comprensión de texto como la de imágenes. El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen, con capacidades de visión-lenguaje.

La relevancia de esta edición concreta radica en su estrategia de almacenamiento: la tabla de embeddings n-gram PLE se mantiene en un almacén externo mapeado en memoria (`ple-store.json`), de modo que no consume memoria de GPU cableada. Esto permite ejecutar un modelo de gran tamaño en hardware de memoria unificada limitada, incluyendo un Mac mini M4 de 24 GiB mediante streaming acotado, aunque el tamaño real de los pesos residentes es de 105,84 GiB. El repositorio ocupa 113,7 GB y declara 56.823.261.843 parámetros totales en safetensors.

La ficha se centra en esta edición BF16-MLX, pero conviene tener presente que forma parte de una familia de releases (4, 6, 8 y 16 bits, con y sin poda REAP) construida sobre la misma revisión upstream del modelo base. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capacidades de visión-lenguaje; formato MLX |
| Parametros totales | 56.823.261.843 (dato real de safetensors) |
| Parametros activos | no disponible (el nombre "A3B" sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Esta edicion: BF16 (16 bits, sin cuantizacion). Familia: 1, 2, 4, 6, 8 y 16 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con almacen externo `ple-store.json` para la tabla PLE |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con módulo de visión, según indican las etiquetas `qwen4_moe`, `vision-language` y el pipeline `image-text-to-text`. Esta edición MLX conserva los 1.466 tensores lógicos upstream de forma bit-exacta: 1.435 tensores base en layout MLX se almacenan como 1.475 tensores, más 31 tensores especulativos `mtp.*` guardados también bit-exactos, sumando 1.506 tensores almacenados. No se aplica poda de expertos: todos los expertos base se retienen.

La innovación técnica destacable de esta conversión es la gestión de la tabla de embeddings n-gram PLE, que se mantiene en un almacén externo mapeado en memoria (`ple-store.json`) referenciado desde `text_config.ple_storage`, evitando que ocupe memoria de GPU cableada. Además, el checkpoint incluye tensores de decodificación especulativa (`mtp.*`), aunque mlx-vlm 0.8.2 los elimina en tiempo de ejecución. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento general.
- Comprensión de imágenes (pipeline image-text-to-text): la model card menciona que preserva la comprensión de texto e imagen, y las pruebas con fixtures identifican formas y colores en imágenes.
- Capacidades de visión-lenguaje verificadas en pruebas deterministas (identificación de "red square" y "blue circle" en ediciones sin poda).
- Decodificación especulativa: los tensores `mtp.*` están presentes, aunque el runtime mlx-vlm 0.8.2 los descarta.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible en la información.
- Modo thinking: no disponible en la información.

## Casos de uso

- Inferencia local en Apple Silicon de gama alta: en máquinas con 128 GiB o más de memoria unificada, el checkpoint BF16 puede ejecutarse con mlx-vlm mediante el comando de generación estándar, aprovechando la preservación bit-exacta de los pesos para tareas que requieren máxima fidelidad numérica.
- Streaming acotado en Mac mini M4 de 24 GiB: mediante el recetario `qwen4_mlx.lossless_remote` con `--cache-gib 8`, se puede ejecutar el modelo en hardware de memoria limitada haciendo streaming de los pesos desde disco, útil para prototipado y pruebas puntuales.
- Análisis de imágenes en local: al ser un modelo vision-language, puede describir o identificar contenido visual (formas, colores, objetos) en flujos de trabajo que requieren privacidad y no pueden enviar imágenes a la nube.
- Evaluación comparativa de cuantizaciones: al formar parte de una familia con ediciones de 4, 6, 8 y 16 bits, sirve como referencia "lossless" para medir la degradación introducida por cuantización en tareas de texto y visión.
- Investigación sobre poda de expertos: las ediciones REAP192 y REAP128 permiten estudiar el impacto de la poda en la calidad, usando esta edición sin poda como línea base (las ediciones REAP fallan en identificar "blue circle" y devuelven "blue oval").
- Reproducibilidad de experimentos: la fijación de la revisión upstream (`849378c8db0d4537b7c6731738147378729d8920`) y del SHA del repositorio permite reproducir resultados de forma determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de memoria y tamaño:

| Edicion | Bits | Poda | Tamano en disco | Pesos residentes | Pico de memoria MLX |
|---|---|---|---|---|---|
| Lossless BF16 | 16 | Sin poda | 105,84 GiB | 105,84 GiB | 13,80 GiB |
| Sin poda 4-bit | 4 | Sin poda | 31,15 GiB | 19,19 GiB | 9,70 GiB |
| Sin poda 6-bit | 6 | Sin poda | 44,07 GiB | 27,34 GiB | 8,96 GiB |
| Sin poda 8-bit | 8 | Sin poda | 56,99 GiB | 35,48 GiB | 9,36 GiB |
| REAP192 4-bit | 4 | REAP192 | 26,92 GiB | 14,96 GiB | 17,32 GiB |
| REAP192 6-bit | 6 | REAP192 | 37,97 GiB | 21,24 GiB | 8,96 GiB |
| REAP192 8-bit | 8 | REAP192 | 49,02 GiB | 27,51 GiB | 9,35 GiB |
| REAP128 4-bit | 4 | REAP128 | 22,70 GiB | 10,74 GiB | 13,13 GiB |
| REAP128 6-bit | 6 | REAP128 | 31,87 GiB | 15,14 GiB | 17,14 GiB |

## Requisitos de hardware

- VRAM/memoria: el checkpoint BF16 ocupa 105,84 GiB de pesos residentes y 113,7 GB de repositorio. El pico de memoria MLX reportado es de 13,80 GiB (gracias al almacén PLE externo mapeado).
- Apple Silicon de gama alta: se recomienda una máquina con 128 GiB o más de memoria unificada para ejecución estándar con mlx-vlm.
- Mac mini M4 de 24 GiB: soportado mediante streaming acotado con `--cache-gib 8` y el recetario `qwen4_mlx.lossless_remote`.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; este checkpoint está empaquetado para MLX y Apple Silicon, no para CUDA.
- Opciones de despliegue: mlx-vlm (versión 0.8.2 o superior para el recorte de tensores `mtp.*`) y el recetario `qwen4_mlx`.
- Latencia y throughput: no disponible.
- Para hardware más limitado, la familia ofrece ediciones de 4, 6 y 8 bits con pesos residentes de 10,74 a 35,48 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma | Notas |
|---|---|---|---|---|---|
| mchen04/Qwen4-35B-A3B-BF16-MLX (esta edicion) | 56,8B totales | no disponible | Apache 2.0 | MLX / Apple Silicon | BF16 lossless, PLE externo, pico 13,80 GiB |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales | no disponible | Apache 2.0 | safetensors (upstream) | Modelo original de Alibaba Qwen |
| mchen04/Qwen4-35B-A3B-4bit-MLX | 56,8B totales | no disponible | Apache 2.0 | MLX / Apple Silicon | 4 bits sin poda, 19,19 GiB residentes |
| mchen04/Qwen4-35B-A3B-REAP192-4bit-MLX | 56,8B totales (podado) | no disponible | Apache 2.0 | MLX / Apple Silicon | REAP192 4 bits, 14,96 GiB residentes, pierde precision en visión |

No se dispone de datos de rendimiento (benchmarks) para establecer comparaciones cuantitativas con modelos de otras familias.

## Limitaciones y advertencias

- Las ediciones con poda REAP192 y REAP128 degradan la precisión en visión: en la prueba determinista identifican "blue oval" en lugar de "blue circle".
- Las ediciones REAP128 4-bit y REAP128 6-bit están marcadas como experimentales y no verificadas; fallaron en una prueba de texto sobre el planeta más grande sin cerrar en 256 tokens.
- Las ediciones de 1 bit están marcadas como no soportadas.
- El runtime mlx-vlm 0.8.2 elimina los tensores especulativos `mtp.*`, por lo que la decodificación especulativa no está disponible en esa versión.
- Es imprescindible fijar la revisión exacta (`--revision <pinned_sha>`) para garantizar la reproducibilidad.
- El modelo está empaquetado exclusivamente para MLX y Apple Silicon; no es directamente utilizable en CUDA ni en otros backends sin conversión.
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones de contexto o idioma del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base upstream para confirmar obligaciones adicionales.
- El tamaño de pesos residentes (105,84 GiB) excede la memoria de la mayoría de equipos de consumo; solo es viable en Apple Silicon de 128 GiB o mediante streaming acotado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mchen04/Qwen4-35B-A3B-BF16-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edición 4 bits sin poda: https://huggingface.co/mchen04/Qwen4-35B-A3B-4bit-MLX
- Edición 6 bits sin poda: https://huggingface.co/mchen04/Qwen4-35B-A3B-6bit-MLX
- Edición 8 bits sin poda: https://huggingface.co/mchen04/Qwen4-35B-A3B-8bit-MLX
- Edición REAP192 4 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-4bit-MLX
- Edición REAP192 6 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-6bit-MLX
- Edición REAP192 8 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-8bit-MLX
- Edición REAP128 4 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-4bit-MLX
- Edición REAP128 6 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-6bit-MLX
