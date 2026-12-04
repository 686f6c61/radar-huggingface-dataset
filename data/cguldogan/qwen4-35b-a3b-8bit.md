# cguldogan/Qwen4-35B-A3B-8bit

## Resumen

Qwen4-35B-A3B-8bit es una conversión a formato MLX del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, cuantizada a 8 bits por el usuario cguldogan. El modelo original es un transformer de tipo mezcla de expertos (MoE) con capacidades de visión y lenguaje, diseñado para tareas de razonamiento, generación de código y comprensión de imágenes. Esta versión concreta permite ejecutar el modelo en hardware Apple Silicon mediante la librería mlx-vlm, algo que no es posible con los pesos originales en safetensors de PyTorch sin una conversión previa.

La relevancia de esta ficha radica en que es una de las primeras cuantizaciones MLX publicadas para la familia Qwen4, lo que facilita la inferencia local en Macs con memoria unificada. El repositorio ocupa 59,9 GB y los pesos reales suman 55.964.637.075 parámetros, aunque el nombre comercial "35B-A3B" indica que se activan aproximadamente 3.000 millones de parámetros por token gracias a la arquitectura MoE. La cuantización es afín de 8 bits con tamaño de grupo 64 (8,56 bits por peso de media) y mantiene el codificador de visión en bf16.

El modelo conserva el modo de razonamiento (thinking) activado por defecto y admite entrada image-text-to-text, lo que lo convierte en una opción interesante para prototipado local de asistentes multimodales. La licencia Apache 2.0 del modelo base se mantiene en esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con codificador de visión |
| Parametros totales | 55.964.637.075 (según safetensors) |
| Parametros activos | Aproximadamente 3.000 millones por token (denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit afín, group size 64 (8,56 bits/peso); visión, norms y tensores pequeños en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con un router que selecciona un subconjunto de expertos por token, de ahí que solo se activen unos 3.000 millones de parámetros en cada paso. La conversión MLX cuantiza todas las capas lineales del modelo de lenguaje, las pilas de expertos, el router MoE, los embeddings, el `lm_head` y la tabla PLE de n-gramas, mientras que el codificador de visión, las normas y otros tensores pequeños permanecen en bf16. El cabezal MTP (multi-token prediction) no se incluye, ya que es un artefacto separado de decodificación especulativa que mlx-vlm descarta.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card de esta conversión remite a la model card original para benchmarks y detalles de prompting. La innovación técnica destacable de esta versión es la tabla PLE de n-gramas (aproximadamente 22 GB de los 60 GB totales), de la que solo se leen unas pocas filas por token; mlx-vlm ofrece una opción experimental `ple_storage` que lee esas filas desde disco en lugar de mantener la tabla en memoria, permitiendo ejecutar el modelo en equipos de 64 GB.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto (`reasoning_effort="high"`), desactivable mediante `enable_thinking=False`.
- Comprensión de imágenes y texto (pipeline image-text-to-text), incluyendo descripción de imágenes y razonamiento sobre contenido visual.
- Razonamiento matemático y aritmético (el smoke test resuelve 17×23 = 391).
- Conversación multi-turno con plantilla de chat Jinja incluida en el tokenizer.
- Muestreo recomendado para modo thinking: temperature=1.0, top_p=0.95, top_k=20, min_p=0.0.
- Soporte de decodificación especulativa mediante el cabezal MTP del modelo original (no incluido en esta conversión).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: con 96 GB o más de memoria unificada, el modelo puede gestionar conversaciones con imágenes y texto sin conexión a servicios en la nube, aprovechando la cuantización 8-bit para reducir el uso de memoria.
- Descripción y análisis de imágenes técnicas: el codificador de visión en bf16 permite tareas como describir diagramas, dibujos lineales o capturas, útil en documentación técnica o accesibilidad.
- Razonamiento matemático asistido: el modo thinking por defecto y el muestreo recomendado lo hacen adecuado para resolver problemas aritméticos paso a paso en entornos de investigación.
- Prototipado de agentes multimodales: la plantilla de chat Jinja y la API de mlx-vlm permiten integrar el modelo en bucles de agente que alternan texto e imágenes.
- Evaluación de modelos MoE en Apple Silicon: sirve como banco de pruebas para medir throughput y latencia de un MoE de ~56B parámetros totales en hardware de consumo.
- Generación de texto con contexto largo: aunque la longitud de contexto no está documentada, el modelo base está pensado para conversaciones extensas; conviene verificar el límite antes de usarlo en producción.
- Investigación sobre cuantización: la combinación de 8-bit afín con group size 64 y la tabla PLE en disco permite estudiar el impacto de la cuantización en calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta conversión solo incluye un smoke test ejecutado en un Mac Apple M-series con 64 GB de RAM y decodificación greedy:

| Prompt | Salida (resumida) | Velocidad |
|---|---|---|
| "What is the capital of Australia? Then compute 17*23." | Canberra; 17 × 23 = 391 | 37,6 tok/s |
| Imagen mathv-1327.jpg + "Describe this image in two sentences." | Descripción de un dibujo lineal con un cuadrado central y cuatro círculos | 34,9 tok/s |

La prueba se ejecutó con la tabla PLE leída desde disco (`ple_storage`), con un pico de memoria de 39,6 GB.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan unos 60 GB; se recomienda un Mac con 96 GB o más de memoria unificada. Con la opción `ple_storage` (tabla PLE desde disco) el modelo cabe en 64 GB con un pico de 39,6 GB.
- GPU recomendadas: Apple Silicon M-series con memoria unificada suficiente; no aplica a GPU NVIDIA en esta conversión MLX.
- Cabe en GPU de consumo: sí, en Macs de gama alta (M-series con 64-96 GB); no en GPUs de consumo con 24 GB o menos.
- Opciones de despliegue: mlx-vlm instalado desde `main` (la versión 0.8.2 de PyPI no incluye soporte Qwen4) más torchvision; API de Python (`mlx_vlm.load`, `generate`) y CLI `mlx_vlm.generate`.
- Latencia y throughput: 37,6 tok/s en texto y 34,9 tok/s en multimodal sobre un M-series de 64 GB con decodificación greedy; el modo thinking añade tokens de razonamiento antes de la respuesta final.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, esta conversión se puede comparar con otras cuantizaciones MLX del mismo modelo base (por ejemplo, versiones 4-bit) y con los pesos originales en PyTorch de Qwen/Qwen4-35B-A3B, que requieren hardware distinto. Los datos de parámetros, contexto y rendimiento de esas alternativas no están disponibles.

## Limitaciones y advertencias

- El cabezal MTP no está incluido, por lo que no se puede usar decodificación especulativa con esta conversión.
- Requiere instalar mlx-vlm desde `main`; la versión de PyPI no soporta Qwen4, lo que implica riesgo de cambios incompatibles en el repositorio.
- La tabla PLE de n-gramas ocupa unos 22 GB; sin `ple_storage` el modelo no cabe en equipos de 64 GB.
- Solo funciona en hardware Apple Silicon con MLX; no es desplegable en GPU NVIDIA ni en entornos CUDA.
- El modo thinking está activado por defecto y consume tokens adicionales antes de la respuesta, lo que afecta a latencia y coste.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas específicas en la documentación disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento en distintas configuraciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cguldogan/Qwen4-35B-A3B-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Librería mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Pull request de soporte Qwen4-MoE: https://github.com/Neywa-Labs/mlx-vlm/pull/2897
- Imagen de ejemplo del smoke test: https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3.5/demo/CI_Demo/mathv-1327.jpg
