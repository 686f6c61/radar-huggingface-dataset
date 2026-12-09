# expedient-ai/CTRL-35B-A3B-MLX-Preview

## Resumen

CTRL-35B-A3B es un modelo de lenguaje y visión de tipo mezcla de expertos (MoE) desarrollado por expedient-ai, obtenido mediante post-entrenamiento de Qwen4-35B-A3B. Su propósito declarado es responder preguntas sobre historia documentada a partir del registro fechado, es decir, un modelo orientado a la recuperación y razonamiento sobre conocimiento histórico con soporte de imágenes. Cuenta con 35B parámetros totales, 3B activos por token y una ventana de contexto de 1M tokens.

La versión aquí descrita, CTRL-35B-A3B-MLX-Preview, es una cuantización de 4 bits mixta para Apple Silicon generada con la librería MLX. Es una preview de la época 1 (epoch 1), conservada como referencia; la versión de publicación se distribuye por separado. Los pesos ocupan 33,6 GB, con una media de 4,79 bits por peso, y la torre de visión permanece en BF16.

La relevancia de esta ficha radica en que combina tres elementos poco habituales en un mismo paquete: arquitectura MoE con muy pocos parámetros activos, contexto extremo de un millón de tokens y despliegue nativo en Apple Silicon mediante MLX. La licencia Apache-2.0 y el pipeline image-text-to-text la sitúan como candidata para prototipos locales de análisis documental e histórico multimodal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención lineal y torre de visión |
| Parámetros totales | 55.964.571.376 (según safetensors); 35B según la model card |
| Parámetros activos | 3B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | 4-bit affine (expertos enrutados y tabla n-gram de 20B), 8-bit affine (atención, atención lineal, experto compartido, router, embeddings y cabeza de salida), grupo de tamaño 64; torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 33,6 GB, 4,79 bits por peso de media |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B y emplea su arquitectura MoE `qwen4_moe`, que combina atención estándar con atención lineal y una torre de visión, lo que permite el procesamiento conjunto de texto e imagen. Incluye expertos enrutados, un experto compartido y un router, además de una tabla n-gram de 20B parámetros denominada engram. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset.

El post-entrenamiento se orientó a preguntas sobre historia documentada desde el registro fechado. La model card cita como datos y evaluaciones de apoyo Arete y Propaganda_Eval de Nous Research, sin especificar si se emplearon RLHF, DPO u otras técnicas de alineamiento. Esta build MLX se convirtió con la pull request ml-explore/mlx-lm#2141, necesaria porque la arquitectura `qwen4_moe` aún no está en una versión publicada de mlx-lm.

## Capacidades

- Generación de texto y razonamiento sobre conocimiento histórico documentado.
- Procesamiento image-text-to-text: acepta imágenes junto con texto.
- Razonamiento multi-paso con modo thinking, con parámetros de muestreo propios (temperatura 1.0, top-p 0.95, top-k 20 con thinking activado; 0.7 / 0.8 / 20 con thinking desactivado).
- Contexto largo de hasta 1M tokens para documentos extensos o series de imágenes.
- Capacidades matemáticas básicas verificadas en la validación (multiplicación con propiedad distributiva).
- Soporte multilingüe: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.

## Casos de uso

- Análisis de archivos históricos digitalizados: el modelo puede recibir imágenes de documentos junto con preguntas y aprovechar el contexto de 1M tokens para procesar colecciones completas en una sola sesión.
- Investigación académica asistida: consultas sobre hechos fechados y su contexto, con capacidad de razonar sobre fuentes extensas sin truncar el material.
- Prototipado local en Mac: al distribuirse en formato MLX 4-bit, permite ejecutar un MoE de 35B en equipos Apple Silicon con memoria unificada suficiente, sin depender de GPUs dedicadas.
- Verificación de datación de documentos: combinar la torre de visión con el razonamiento textual para extraer y contrastar fechas en imágenes de manuscritos o publicaciones.
- Educación y divulgación histórica: generación de explicaciones contextualizadas a partir de material visual y textual aportado por el usuario.
- Evaluación de sesgos en narrativas históricas: uso de la variante Propaganda_Eval citada por el autor para analizar cómo se presentan hechos documentados.
- Procesamiento de corpus multimodales largos: análisis de series de imágenes con texto asociado donde la ventana de 1M tokens evita la fragmentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación documentada es cualitativa: los pesos cargaron y generaron texto en Linux con el backend CPU de MLX (MLX 0.32.5, mlx-lm desde la PR #2141); ante la pregunta «What is 17 times 23?» el modelo inició un desarrollo correcto por propiedad distributiva antes del límite de 48 tokens, con un pico de memoria de 33,7 GB. La velocidad en Apple Silicon y la precisión en contexto largo aún no se han medido para esta build.

## Requisitos de hardware

- VRAM/memoria estimada: 33,6 GB de pesos; pico medido de 33,7 GB en la validación con backend CPU.
- GPU recomendadas: no disponible para GPUs dedicadas; el formato está pensado para Apple Silicon con memoria unificada.
- Cabe en consumer GPU: no disponible; en Apple Silicon requiere equipos con memoria unificada superior a ~34 GB (por ejemplo, configuraciones de 48 GB o más).
- Opciones de despliegue: mlx-lm (requiere la PR #2141 hasta que se publique), `mlx_lm.generate`. Existen variantes GGUF (de BF16 a 1-bit) y NPU Q4_0 en repositorios separados.
- Latencia y throughput: no disponibles; la model card indica que la velocidad en Apple Silicon está pendiente de medición.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CTRL-35B-A3B (esta ficha) | 35B (55,96B en safetensors) | 3B | 1M | Apache-2.0 | MLX 4-bit, GGUF, NPU, BF16 |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | no disponible | BF16 |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre CTRL-35B-A3B y otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una preview de la época 1; el autor recomienda la versión de publicación para uso real.
- Requiere una versión de mlx-lm aún no publicada (PR #2141); la instalación estándar no basta todavía.
- La precisión en contexto largo y la velocidad en Apple Silicon no se han medido.
- No hay datos publicados de benchmarks, sesgos ni tasas de alucinación.
- Idiomas soportados no especificados; el alcance multilingüe es incierto.
- El enfoque en historia documentada puede implicar un sesgo hacia el registro fechado y menor cobertura de conocimiento no documentado.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- El pico de memoria de 33,7 GB limita el despliegue a equipos con memoria unificada amplia.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-Preview
- Modelo base BF16: https://huggingface.co/expedient-ai/CTRL-35B-A3B-Preview
- Versión de publicación: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- Colección CTRL: https://huggingface.co/expedient-ai
- GGUF (BF16 a 1-bit): https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF-Preview
- MLX 8-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-8bit-Preview
- NPU Q4_0: https://huggingface.co/expedient-ai/CTRL-35B-A3B-NPU-Preview
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pull request mlx-lm #2141: https://github.com/ml-explore/mlx-lm/pull/2141
- Digests de pesos: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-Preview/blob/main/SHA256SUMS
