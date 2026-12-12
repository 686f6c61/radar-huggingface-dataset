# lihaoxin2020/qwen3.5-9b-pse-sft-fullft-262k-step24

## Resumen

qwen3.5-9b-pse-sft-fullft-262k-step24 es un checkpoint de investigación publicado por el usuario lihaoxin2020 en Hugging Face. Consiste en un ajuste fino supervisado (SFT) de parámetros completos sobre el modelo base Qwen/Qwen3.5-9B, un transformer multimodal de aproximadamente 8.950 millones de parámetros que acepta entradas de imagen y texto. El modelo está pensado para tareas científicas derivadas de artículos y trayectorias de agente, no como un modelo listo para producción.

El entrenamiento emplea la plantilla de chat TMax sobre trayectorias de agente, con filas de hasta 262.144 tokens, tasa de aprendizaje de 2e-5 con un 10 % de warmup y 16 filas por paso. El checkpoint publicado corresponde a un reinicio del entrenamiento en el paso 24, lo que lo convierte en un artefacto intermedio y no en un modelo final convergido. Su relevancia es acotada: sirve como referencia para reproducir o inspeccionar experimentos de SFT a contexto muy largo en tareas de ciencia asistida por agente.

El autor indica que el modelo se sirve con SGLang usando el archivo `chat_template.jinja` incluido en el repositorio, con el modo de razonamiento activado por defecto (etiquetas think). La licencia es Apache 2.0 y el repositorio ocupa 17,9 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5 |
| Parametros totales | 8.953.803.264 (aprox. 8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 262.144 tokens en entrenamiento; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (repo solo en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal de la familia Qwen3.5 que procesa entradas conjuntas de imagen y texto. Sobre esa base se aplica un ajuste fino supervisado de parámetros completos (full-parameter SFT), es decir, se actualizan todos los pesos y no solo adaptadores. El entrenamiento usa la plantilla de chat TMax y se organiza en trayectorias de agente orientadas a tareas científicas derivadas de artículos, con filas de hasta 262.144 tokens, lo que exige un régimen de contexto muy largo durante el ajuste.

Los hiperparámetros declarados son tasa de aprendizaje 2e-5, warmup del 10 % y 16 filas por paso. El checkpoint publicado es un reinicio en el paso 24, por lo que representa una fase temprana del entrenamiento. No se documentan en la información disponible la composición exacta del dataset, el número total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO posteriores. Tampoco se detallan innovaciones arquitectónicas propias más allá de las heredadas del modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta entradas de imagen y texto (pipeline image-text-to-text).
- Modo de razonamiento con etiquetas think, activado por defecto según el autor (enable_thinking=true).
- Entrenamiento orientado a trayectorias de agente, lo que sugiere soporte para razonamiento multi-paso en tareas científicas.
- Procesamiento de contexto muy largo, con filas de entrenamiento de hasta 262.144 tokens.
- Conversación multi-turno mediante plantilla de chat propia (`chat_template.jinja`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre SFT a contexto largo: el checkpoint permite estudiar cómo se comporta un ajuste de parámetros completos con filas de hasta 262.144 tokens, útil para quienes investigan degradación de atención y coste computacional en ventanas extensas.
- Reproducción de experimentos de agentes científicos: sirve como punto de partida para replicar el pipeline de trayectorias de agente sobre tareas derivadas de artículos, comparando el paso 24 con checkpoints posteriores.
- Extracción de información de figuras y tablas científicas: al ser un modelo image-text-to-text, puede emplearse para probar la lectura conjunta de texto y gráficos en documentos de investigación.
- Evaluación de plantillas de chat: el uso de la plantilla TMax y del `chat_template.jinja` incluido permite comparar formatos de prompt en tareas de razonamiento con etiquetas think.
- Servido con SGLang en entornos de laboratorio: el autor documenta el despliegue con SGLang, lo que facilita montar un endpoint interno para pruebas de inferencia a contexto largo.
- Estudio de reinicios de entrenamiento: al tratarse de un checkpoint de reinicio en el paso 24, es útil para analizar el efecto de reanudar el entrenamiento sobre la estabilidad y la calidad de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): aproximadamente 18 GB solo para pesos, más memoria para caché KV; con contexto de 262.144 tokens la caché KV crece de forma muy significativa y exige GPUs de gran capacidad o técnicas de atención eficiente.
- GPU recomendadas: A100 80 GB o H100 80 GB para aprovechar contextos largos; en configuraciones de menor contexto, una RTX 4090 de 24 GB podría alojar los pesos en bf16, pero con margen muy ajustado.
- Cabe en GPU de consumo: parcialmente; los pesos en bf16 rondan los 18 GB, por lo que una RTX 4090 de 24 GB puede cargarlos, aunque el contexto práctico quedará limitado por la memoria restante. La cuantización a 8 o 4 bits reduciría el requisito, pero no se ofrecen pesos cuantizados en el repositorio.
- Opciones de despliegue: el autor indica SGLang con el `chat_template.jinja` incluido. Al ser un modelo de transformers con safetensors, también podría cargarse con vLLM o TGI, aunque no se documenta compatibilidad explícita.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen3.5-9b-pse-sft-fullft-262k-step24 | 8,95 mil millones | hasta 262.144 en entrenamiento | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B (base) | 9 mil millones (aprox.) | no disponible | no disponible en la informacion | Hugging Face (modelo base) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con otras alternativas, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un checkpoint de investigación en el paso 24 de un reinicio de entrenamiento; no debe tratarse como un modelo final ni validado para producción.
- No se han publicado evaluaciones de benchmarks, por lo que se desconoce su calidad real frente al modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje; el ajuste sobre trayectorias de agente puede ampliar este riesgo en tareas científicas si no se valida la salida.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del modelo base Qwen3.5-9B.
- Idiomas soportados no declarados; el comportamiento multilingüe es incierto.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen/Qwen3.5-9B antes de un uso comercial.
- El contexto de 262.144 tokens es una cifra de entrenamiento; el contexto efectivo en inferencia y su calidad no están documentados.
- El repositorio no incluye pesos cuantizados, lo que complica el despliegue en hardware de consumo.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lihaoxin2020/qwen3.5-9b-pse-sft-fullft-262k-step24
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
