# expedient-ai/CTRL-35B-A3B-MLX-8bit-Preview

## Resumen

CTRL-35B-A3B es un modelo de lenguaje y visión de tipo mixture of experts (MoE) desarrollado por expedient-ai, obtenido mediante post-entrenamiento de Qwen4-35B-A3B. El modelo está especializado en responder preguntas sobre historia documentada a partir de registros fechados, combinando capacidades de razonamiento multilingüe y comprensión de imágenes con una ventana de contexto de hasta 1 millón de tokens. La variante aquí descrita es la cuantización MLX de 8 bits del preview de la época 1, pensada para ejecutarse en Apple Silicon.

La arquitectura es `qwen4_moe`, con 35 mil millones de parámetros nominales y 3 mil millones activos por token, lo que permite un equilibrio entre capacidad y eficiencia computacional. Esta build concreta conserva la torre de visión en BF16 mientras aplica cuantización afín de 8 bits con tamaño de grupo 64 al resto de capas cuantizables, resultando en un total de 59,9 GB de pesos (8,56 bits por peso de media).

Es relevante ahora porque demuestra la viabilidad de ejecutar un MoE multimodal de 35B con contexto de 1M en hardware Apple Silicon, aunque sea en fase de preview y con soporte todavía en un pull request abierto de mlx-lm. La licencia Apache-2.0 facilita su uso comercial y su integración en flujos de trabajo de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (mixture of experts, transformer) |
| Parametros totales | 55.964.571.376 (según safetensors) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 8-bit affine, group size 64; torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `qwen4_moe` de Qwen4-35B-A3B, un transformer con mezcla de expertos que activa 3B parámetros por token sobre un total de 35B. Esta build concreta aplica cuantización afín de 8 bits con tamaño de grupo 64 a todas las capas cuantizables, manteniendo la torre de visión en BF16 para preservar la calidad de las representaciones visuales. El resultado son 59,9 GB de pesos con una media de 8,56 bits por peso.

El post-entrenamiento se orientó a preguntas sobre historia documentada a partir de registros fechados, e incluye datos de Arete y evaluación con Propaganda_Eval de Nous Research, según los agradecimientos del autor. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO. La model card menciona que el modelo base dispone de modo de razonamiento (thinking) configurable, con parámetros de muestreo distintos según esté activado o no.

## Capacidades

- Generación de texto y razonamiento general, con modo de razonamiento (thinking) activable y parámetros de muestreo específicos.
- Comprensión de imágenes y texto combinados (pipeline `image-text-to-text`), gracias a la torre de visión en BF16.
- Respuesta a preguntas sobre historia documentada a partir de registros fechados, el dominio principal del post-entrenamiento.
- Razonamiento matemático básico: la validación del autor muestra que el modelo inicia correctamente el desarrollo distributivo de 17 × 23.
- Capacidades multilingües: no se especifican los idiomas soportados en la información disponible.
- Ventana de contexto de 1M tokens, adecuada para documentos extensos y conversaciones de muchos turnos.
- Soporte de tool calling y comportamiento agéntico: no confirmado en la información disponible.

## Casos de uso

- Consulta de archivos históricos: el modelo puede procesar corpus documentales completos de hasta 1M tokens y responder preguntas concretas citando registros fechados, lo que lo hace adecuado para investigación histórica y humanidades digitales.
- Análisis de documentos escaneados con imágenes: al combinar visión y texto, puede extraer información de facsímiles, mapas o fotografías de archivo junto con su transcripción.
- Asistente de investigación académica: con contexto largo, permite cargar varios papers o libros y formular preguntas cruzadas sin perder el hilo entre fuentes.
- Verificación de afirmaciones históricas: el post-entrenamiento sobre registros fechados lo orienta a contrastar datos con fuentes documentadas, útil en herramientas de fact-checking.
- Procesamiento de expedientes legales o administrativos extensos: la ventana de 1M tokens permite analizar contratos, sumarios o expedientes completos en una sola pasada.
- Despliegue local en Apple Silicon: la cuantización MLX 8-bit permite ejecutar el modelo en equipos Mac con memoria unificada suficiente, útil para prototipado y demos sin infraestructura de GPU dedicada.
- Generación de resúmenes de material audiovisual o visual con texto asociado, aprovechando la entrada image-text-to-text.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada es cualitativa: el modelo cargó y generó texto en Linux con el backend CPU de MLX (MLX 0.32.5, mlx-lm desde el pull request #2141), con un pico de memoria de 60,0 GB, y comenzó un desarrollo correcto de 17 × 23 antes del límite de 48 tokens de la prueba. La velocidad en Apple Silicon y la precisión en contexto largo aún no se han medido para esta build.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 60 GB de pico de memoria en la validación del autor, consistente con los 59,9 GB de pesos.
- GPU recomendadas: no aplica GPU dedicada para esta build; está pensada para Apple Silicon con memoria unificada de al menos 64 GB (M1/M2/M3/M4 Max o Ultra).
- En consumer GPU: no cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB, por ejemplo); requeriría múltiples GPU o cuantizaciones más agresivas (la variante MLX 4-bit o GGUF de menor precisión).
- Opciones de despliegue: `mlx-lm` (requiere el pull request ml-explore/mlx-lm#2141 hasta que se fusione), con `mlx_lm.generate` como comando de referencia. Alternativas para otros formatos: llama.cpp u Ollama con la variante GGUF, y vLLM/TGI solo si se dispone de pesos en formato compatible.
- Latencia y throughput: no medidos para esta build; la model card indica explícitamente que la velocidad en Apple Silicon está pendiente de evaluación.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CTRL-35B-A3B (este) | 35B (55,96B en safetensors) | 3B | 1M | Apache-2.0 | MLX 8-bit, GGUF, NPU, BF16 |
| Qwen4-35B-A3B (base) | 35B | 3B | 1M | Apache-2.0 | BF16 y derivados |
| Variante MLX 4-bit de CTRL | 35B | 3B | 1M | Apache-2.0 | MLX 4-bit mix |
| Variante GGUF de CTRL | 35B | 3B | 1M | Apache-2.0 | GGUF de BF16 a 1-bit |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La comparación se limita a parámetros, contexto, licencia y formatos disponibles.

## Limitaciones y advertencias

- Es un preview de la época 1, conservado solo como referencia; el autor recomienda la versión de release `expedient-ai/CTRL-35B-A3B`.
- La arquitectura `qwen4_moe` no está en una versión publicada de mlx-lm; requiere instalar desde el pull request #2141, lo que implica riesgo de inestabilidad o cambios de API.
- La velocidad y la precisión en contexto largo no se han medido; no hay garantías de rendimiento en producción.
- El dominio de especialización es la historia documentada; fuera de ese ámbito el comportamiento puede degradarse respecto al modelo base.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en preguntas históricas donde el modelo podría inventar fechas o fuentes.
- Sesgos conocidos: no documentados en la información disponible; se heredan potencialmente los del modelo base Qwen4.
- Idiomas soportados no especificados; no se puede garantizar cobertura multilingüe más allá de lo que herede del base.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de post-entrenamiento (Arete, Propaganda_Eval).
- El consumo de memoria (~60 GB) limita el despliegue a equipos con memoria unificada amplia o a configuraciones multi-GPU.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-8bit-Preview
- Modelo base (BF16): https://huggingface.co/expedient-ai/CTRL-35B-A3B-Preview
- Versión de release: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- Variante GGUF: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF-Preview
- Variante MLX 4-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-Preview
- Variante NPU Q4_0: https://huggingface.co/expedient-ai/CTRL-35B-A3B-NPU-Preview
- Colección CTRL: https://huggingface.co/expedient-ai
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pull request mlx-lm #2141: https://github.com/ml-explore/mlx-lm/pull/2141
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
