# Chungulus/Qwen4-35B-A3B-MLX-oQ5

## Resumen

Qwen4-35B-A3B-MLX-oQ5 es una conversión cuantizada a 5 bits del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Chungulus. Se trata de una versión empaquetada en formato MLX, el framework de Apple para ejecutar modelos de aprendizaje automático de forma nativa en silicio de la serie M (M1, M2, M3, M4), lo que la hace apta para inferencia local en equipos Mac con memoria unificada. La cuantización se ha realizado con la herramienta oMLX (streaming quantizer) y conserva la cabeza MTP (multi-token prediction) nativa del modelo original.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidades multimodales de imagen a texto, según indica la etiqueta de pipeline `image-text-to-text`. El repositorio declara 56.823.261.843 parámetros totales en los tensores safetensors y un tamaño de 41,9 GB, coherente con una cuantización de 5 bits sobre un modelo de aproximadamente 35 000 millones de parámetros activos y alrededor de 56 800 millones totales (la nomenclatura "35B-A3B" sugiere 35 000 millones totales y 3 000 millones activos, aunque el recuento real de safetensors es superior; se detalla en la sección de especificaciones).

La relevancia de esta ficha es doble: por un lado, documenta una de las primeras conversiones MLX de la familia Qwen4; por otro, sirve de referencia práctica para quienes necesitan ejecutar un MoE multimodal de gran tamaño en hardware Apple. No obstante, la información publicada por el autor es mínima (la model card apenas ocupa cinco líneas), por lo que muchos datos técnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) multimodal, según etiqueta `image-text-to-text`; detalles internos no disponibles |
| Parametros totales | 56.823.261.843 (recuento real de tensores safetensors) |
| Parametros activos | No disponible (la nomenclatura A3B sugiere ~3 000 millones, sin confirmación oficial) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 5 bits (oQ5, oMLX streaming quantizer); precisión por tensor en la configuración del modelo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

La información disponible no permite detallar la arquitectura interna del modelo base Qwen/Qwen4-35B-A3B. Por las etiquetas y la nomenclatura se deduce que se trata de un transformer con mezcla de expertos (MoE) y capacidad multimodal de entrada de imagen y texto, pero no se especifican el número de expertos, la estrategia de enrutamiento, la dimensión oculta, el número de capas ni el mecanismo de atención. Tampoco se documentan los datos de entrenamiento (número de tokens, composición del corpus, fases de RLHF o DPO) ni innovaciones técnicas del modelo original.

Lo que sí documenta esta conversión concreta es el proceso de cuantización: se ha aplicado el cuantizador en streaming oMLX para producir pesos de 5 bits (oQ5), conservando la cabeza MTP (multi-token prediction) nativa del modelo base. La model card indica que la configuración del modelo, el inventario de tensores y las sumas de verificación de la subida fueron verificados, y que la precisión por tensor puede consultarse en la configuración del modelo. El modelo base de referencia es la revisión `849378c8db0d4537b7c6731738147378729d8920` del repositorio Qwen/Qwen4-35B-A3B.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` y el pipeline `image-text-to-text` indican uso en diálogo multi-turno.
- Comprensión de imágenes: el pipeline declarado es image-text-to-text, por lo que se espera capacidad de responder preguntas sobre imágenes de entrada.
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible, aunque es habitual en la familia Qwen; debe verificarse con el modelo base.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas no está relleno).
- Decodificación multi-token (MTP): la conversión conserva la cabeza MTP nativa, lo que permite decodificación especulativa si se usa con oMLX con soporte para Qwen4.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el formato MLX permite cargar el modelo en equipos Apple Silicon con suficiente RAM unificada (el repo ocupa 41,9 GB), útil para desarrolladores que quieren probar un MoE multimodal sin depender de la nube.
- Prototipado de asistentes multimodales: gracias al pipeline image-text-to-text, se puede construir un asistente que reciba capturas de pantalla o fotografías y responda en lenguaje natural, todo en local.
- Evaluación comparativa de cuantizaciones: al ser una conversión oQ5 de un modelo mayor, sirve para medir la pérdida de calidad frente a los pesos originales en tareas de razonamiento y visión.
- Desarrollo de aplicaciones de escritorio para macOS: la integración con MLX permite empaquetar el modelo en apps nativas que aprovechen la GPU integrada y la memoria unificada.
- Investigación sobre decodificación especulativa: la conservación de la cabeza MTP permite experimentar con decodificación multi-token en un modelo MoE grande, comparando latencia y calidad frente a decodificación autoregresiva estándar.
- Fine-tuning ligero o adaptación posterior: al estar en safetensors y con licencia Apache 2.0, se puede partir de esta cuantización para experimentos de adaptación (aunque la cuantización limita la precisión para entrenamiento).
- Pruebas de privacidad y cumplimiento: al ejecutarse en local, encaja en escenarios donde los datos (imágenes o texto) no pueden salir del dispositivo, como documentación médica o legal sensible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 41,9 GB en disco; en MLX los pesos se cargan en memoria unificada, por lo que se recomienda al menos 48 GB de memoria unificada para margen de trabajo, y 64 GB o más para contextos largos.
- GPU recomendadas: Apple Silicon de la serie M con memoria unificada amplia (M2 Ultra, M3 Max, M4 Max o superiores). No aplica a GPU NVIDIA o AMD, ya que el formato es MLX.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí en configuraciones de gama alta con 48 GB o más de memoria unificada. En GPU de consumo NVIDIA (RTX 4090 con 24 GB) no cabría sin una cuantización más agresiva.
- Opciones de despliegue: MLX y oMLX (con soporte para Qwen4 y la cabeza MTP). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que los pesos están en formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-oQ5 (este) | 56,8 B totales (recuento safetensors) | No disponible | Apache 2.0 | MLX safetensors 5 bits | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | ~35 B (según nomenclatura) | No disponible | Apache 2.0 | Safetensors originales | Hugging Face (modelo base) |
| Otras cuantizaciones MLX de la familia Qwen | No disponible | No disponible | Apache 2.0 | MLX | No disponible |

No se dispone de datos de rendimiento comparado con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La model card es extremadamente escasa: no documenta idiomas, contexto, composición del entrenamiento ni benchmarks, lo que dificulta evaluar su calidad real.
- Al ser una cuantización de 5 bits, es esperable una pérdida de precisión frente a los pesos originales, especialmente en tareas de razonamiento matemático y visión fina; no se han publicado mediciones de esa degradación.
- Riesgo de alucinación inherente a los modelos generativos; sin benchmarks ni evaluación independiente, no puede cuantificarse.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la conversión no ofrece garantías sobre la verificación de los pesos más allá de lo indicado en la model card.
- El formato MLX limita el despliegue a hardware Apple; no es portable a GPU NVIDIA/AMD sin reconversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación por la comunidad.
- No se especifican sesgos conocidos ni limitaciones idiomáticas por falta de información.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-MLX-oQ5
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión del modelo base referenciada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Framework MLX: https://github.com/ml-explore/mlx
- Herramienta oMLX (streaming quantizer): no disponible en la información proporcionada
