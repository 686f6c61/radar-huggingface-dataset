# expedient-ai/CTRL-35B-A3B-MLX

## Resumen

CTRL-35B-A3B es un modelo de lenguaje y visión de tipo mezcla de expertos (MoE) desarrollado por expedient-ai, obtenido mediante post-entrenamiento de Qwen4-35B-A3B para responder preguntas sobre historia documentada a partir del registro fechado. El modelo cuenta con 35B parámetros totales, 3B activos por token y una ventana de contexto de 1 millón de tokens, lo que lo sitúa en la categoría de modelos de contexto largo con capacidades multimodales (image-text-to-text).

La versión aquí descrita, CTRL-35B-A3B-MLX, es una cuantización de 4 bits mixta optimizada para Apple Silicon mediante la librería MLX. Los expertos enrutados y la tabla de n-gramas de 20B parámetros (el "engram") usan cuantización afín de 4 bits, mientras que la atención, la atención lineal, el experto compartido, el router, los embeddings y la cabeza de salida usan cuantización afín de 8 bits, ambos con tamaño de grupo 64. La torre de visión permanece en BF16. El resultado son 33,6 GB de pesos con una media de 4,79 bits por peso.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de contexto millonario en hardware Apple Silicon, algo poco habitual en el ecosistema open source. No obstante, conviene señalar que la arquitectura Qwen4 MoE (`qwen4_moe`) todavía no está en una versión publicada de mlx-lm, sino en un pull request abierto, y que el rendimiento en Apple Silicon y la precisión en contexto largo aún no se han medido para esta build.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (`qwen4_moe`), transformer con mezcla de expertos, atención y atención lineal, torre de visión |
| Parametros totales | 55.964.571.376 (según safetensors); la model card indica 35B nominales |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 4-bit afín (expertos enrutados y engram de 20B), 8-bit afín (atención, atención lineal, experto compartido, router, embeddings, cabeza de salida), grupo 64; torre de visión en BF16; media 4,79 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 33,6 GB de repo |

## Arquitectura y entrenamiento

CTRL-35B-A3B se basa en la arquitectura Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token. Incorpora mecanismos de atención estándar y atención lineal, un experto compartido, un router de enrutamiento y una torre de visión que lo habilita para tareas image-text-to-text. Una innovación destacable es la presencia de una tabla de n-gramas de 20B parámetros denominada "engram", que forma parte del cómputo del modelo y se cuantiza a 4 bits en esta versión MLX.

El post-entrenamiento se orientó a responder preguntas sobre historia documentada a partir del registro fechado, según indica la model card. Los detalles completos de resultados, datos de entrenamiento y método se remiten a la model card del modelo base (expedient-ai/CTRL-35B-A3B). No se dispone en la información proporcionada de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO. La model card cita como agradecimientos a Qwen (modelo base), Nous Research (datos Arete y Propaganda_Eval), al equipo de MLX y a los autores del pull request mlx-lm#2141.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento (thinking) configurable mediante parámetros de muestreo distintos.
- Comprensión de imágenes y texto (pipeline image-text-to-text) gracias a la torre de visión en BF16.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Razonamiento matemático básico: en la validación respondió a "¿Cuánto es 17 por 23?" iniciando un desarrollo correcto por propiedad distributiva.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Análisis de archivos históricos y documentación fechada: el modelo fue post-entrenado específicamente para responder preguntas sobre historia documentada, por lo que puede usarse para consultar corpus cronológicos extensos aprovechando su ventana de 1M tokens.
- Procesamiento de documentos largos en Apple Silicon: con 33,6 GB de pesos y cuantización de 4 bits mixta, permite ejecutar un MoE de contexto millonario en equipos con memoria unificada amplia, útil para resumir o extraer información de libros completos sin dividir en fragmentos.
- Asistencia multimodal en local: al aceptar image-text-to-text, puede emplearse para describir o interpretar imágenes junto con texto en flujos de trabajo offline sobre macOS.
- Investigación en humanidades digitales: su orientación al registro fechado lo hace adecuado para tareas de cronología, verificación de fechas y correlación de eventos históricos documentados.
- Prototipado de asistentes con razonamiento visible: el modo thinking permite separar el razonamiento interno de la respuesta final, útil en entornos de depuración y evaluación de cadenas de razonamiento.
- Experimentación con cuantización MLX: sirve como banco de pruebas para estudiar el impacto de la cuantización mixta 4/8 bits en un MoE multimodal con engram de 20B, comparando con las variantes BF16, GGUF y NPU del mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada es cualitativa: los pesos cargaron y generaron texto en Linux con el backend CPU de MLX (MLX 0.32.5, mlx-lm desde el pull request #2141), con un pico de memoria de 33,7 GB. La velocidad en Apple Silicon y la precisión en contexto largo aún no se han medido para esta build.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 33,7 GB de pico de memoria medidos en la validación con backend CPU de MLX.
- GPU recomendadas: el modelo está diseñado para Apple Silicon con memoria unificada; no se dispone de datos de rendimiento para GPU NVIDIA (A100, H100, RTX 4090) en esta build MLX.
- Cabe en consumer GPU: no disponible para GPU de consumo; en Apple Silicon requiere un equipo con memoria unificada superior a ~34 GB (por ejemplo, configuraciones de 48 GB o más).
- Opciones de despliegue: mlx-lm (requiere el pull request ml-explore/mlx-lm#2141 hasta que se fusione), con `mlx_lm.generate`. Existen variantes GGUF (BF16 a 1-bit) y NPU Q4_0 para otros entornos.
- Latencia y throughput: no disponibles; la model card indica que la velocidad en Apple Silicon aún no se ha medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| CTRL-35B-A3B-MLX (este) | 35B (55,96B en safetensors) | 3B | 1M | Apache-2.0 | safetensors MLX 4-bit mixto | Multimodal, orientado a historia documentada |
| CTRL-35B-A3B (BF16) | 35B | 3B | 1M | Apache-2.0 | safetensors BF16 | Mismo modelo sin cuantizar |
| CTRL-35B-A3B-GGUF | 35B | 3B | 1M | Apache-2.0 | GGUF (BF16 a 1-bit) | Para llama.cpp y entornos GGUF |
| CTRL-35B-A3B-MLX-8bit | 35B | 3B | 1M | Apache-2.0 | safetensors MLX 8-bit | Mayor precisión, mayor tamaño |

No se dispone en la información proporcionada de comparativas con modelos de otros autores (por ejemplo, otros MoE de 30-40B con contexto largo) ni de datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- La arquitectura `qwen4_moe` no está en una versión publicada de mlx-lm; requiere instalar desde el pull request ml-explore/mlx-lm#2141, lo que implica riesgo de cambios incompatibles.
- El rendimiento en Apple Silicon y la precisión en contexto largo no se han medido para esta build; no hay garantías de calidad en ventanas de 1M tokens.
- La validación se realizó con backend CPU de MLX en Linux, no en Apple Silicon, por lo que el comportamiento en el hardware objetivo es incierto.
- La cuantización mixta 4/8 bits puede degradar la precisión frente a la versión BF16, especialmente en tareas sensibles al detalle numérico o factual.
- Riesgo de alucinación inherente a los modelos de lenguaje; el enfoque en historia documentada no elimina la posibilidad de fabricar fechas o hechos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingüe.
- Licencia Apache-2.0, que permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen4-35B-A3B y de los datos de terceros citados (Nous Research).
- El modelo tiene 44 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face (esta versión): https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX
- Modelo base: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- Pesos BF16 completos: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- GGUF (BF16 a 1-bit): https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF
- MLX 8-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-8bit
- NPU Q4_0: https://huggingface.co/expedient-ai/CTRL-35B-A3B-NPU
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pull request mlx-lm#2141: https://github.com/ml-explore/mlx-lm/pull/2141
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
