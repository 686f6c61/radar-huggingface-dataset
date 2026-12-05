# masahiroid/VisionPsy2-850M-8bit-mlx

## Resumen

VisionPsy2-850M-8bit-mlx es una conversión no oficial del modelo multimodal `qvac/VisionPsy2-850M` al formato MLX con cuantización de 8 bits, realizada por el usuario masahiroid para su ejecución en Macs con Apple Silicon. No se trata de un modelo nuevo ni de un fine-tuning: los pesos son idénticos al original salvo por la conversión de formato y la cuantización, y todo el crédito de autoría corresponde a los desarrolladores originales de qvac. El modelo resuelve tareas de image-text-to-text, es decir, generar texto a partir de una imagen y un prompt, en un rango de tamaño muy contenido.

Con 852.985.920 parámetros (aproximadamente 853M) y un peso en disco de 1,021 GB, está diseñado para caber y ejecutarse en hardware de consumo, en concreto en equipos Apple con memoria unificada. La conversión se realizó con mlx-vlm 0.7.3 sobre mlx 0.32.4 y se validó con una prueba de carga y generación en macOS 27.2.1 con un pico de memoria de 1,43 GB. Su relevancia actual es la de ofrecer una vía práctica de ejecutar un modelo visión-lenguaje pequeño y con licencia Apache 2.0 en el ecosistema MLX, aunque se trata de un artefacto de conversión con escasa tracción pública (0 descargas y 0 likes en el momento de la consulta).

La información disponible es limitada: la model card del conversor remite explícitamente al modelo base para usos previstos, limitaciones y evaluación, y no aporta datos sobre arquitectura interna, dataset de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen3_5` en Hugging Face; detalles internos no disponibles) |
| Parametros totales | 852.985.920 (aproximadamente 853M) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el modelo base puede tener otros formatos, no disponibles |
| Idiomas soportados | no disponible (la model card muestra ejemplos en inglés y japonés, pero no declara lista oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, cuantización 8-bit) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en la documentación proporcionada. La etiqueta `qwen3_5` en Hugging Face sugiere una familia derivada de Qwen 3.5, pero no se confirma ni el tipo de bloque (transformer denso, MoE o híbrido), ni la composición del dataset, ni el número de tokens de entrenamiento, ni si hubo etapas de RLHF o DPO. La model card del conversor no incluye ninguno de estos datos y remite al modelo original.

Lo único verificable es el proceso de conversión: se partió de la revisión `b7281d837ca9cc9e76c956cdb37ee050ad0fffe8` del repositorio `qvac/VisionPsy2-850M` y se aplicó cuantización de 8 bits con mlx-vlm 0.7.3 sobre mlx 0.32.4, sin fine-tuning ni modificación de los pesos más allá del cambio de formato. La validación consistió en una prueba de humo de carga y generación en Apple Silicon con macOS 27.2.1 y un pico de memoria de 1,43 GB, que el propio autor advierte que no constituye un benchmark ni una medida de paridad frente al modelo original.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text): descripción de imágenes, respuesta a preguntas sobre el contenido visual y lectura de texto presente en la imagen (OCR básico).
- Conversación multimodal de un solo turno o multi-turno, según el pipeline declarado (`conversational`).
- Comprensión de texto en imágenes: en la validación se identificó correctamente el texto "MLX 2026" en una imagen.
- Descripción de elementos visuales básicos (formas, colores, disposición) en inglés y en japonés, según los ejemplos de la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no declaradas oficialmente; los ejemplos disponibles son en inglés y japonés.
- Capacidades especiales (modo thinking, audio, vídeo): no disponibles.

## Casos de uso

- Descripción automática de imágenes en local: el modelo puede generar descripciones de fotografías o capturas en un Mac con Apple Silicon, con un pico de memoria de aproximadamente 1,43 GB, lo que permite integrarlo en aplicaciones de escritorio sin depender de la nube.
- Extracción de texto de capturas y documentos escaneados: la validación muestra que responde a la pregunta "¿qué texto aparece en esta imagen?" devolviendo solo el texto, un patrón útil para pipelines ligeros de OCR asistido.
- Accesibilidad: generación de descripciones alternativas para imágenes en sitios web o aplicaciones, ejecutándose en el propio dispositivo del usuario y evitando enviar contenido sensible a servidores externos.
- Asistencia en catalogación de imágenes: clasificación y etiquetado semiautomático de lotes de imágenes pequeñas (productos, capturas, material docente) mediante prompts específicos sobre forma, color y contenido.
- Prototipado e investigación en el ecosistema MLX: servir de base para experimentos de visión-lenguaje en Apple Silicon con un modelo de 853M parámetros y licencia Apache 2.0, sin necesidad de GPU dedicada.
- Educación y demos interactivas: ejemplos de conversación sobre imágenes en notebooks o aplicaciones didácticas, con requisitos de memoria moderados y despliegue sencillo mediante `mlx_vlm.generate`.
- Preprocesamiento en pipelines multimodales: uso como primer paso para generar descripciones o metadatos de imágenes que después alimenten modelos mayores o sistemas de búsqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente una prueba de humo de carga y generación en Apple Silicon (macOS 27.2.1) con un pico de memoria de 1,43 GB, que el autor describe explícitamente como una comprobación de sanidad y no como un benchmark ni una medida de paridad con el modelo original.

| Prueba | Entrada | Salida (truncada) |
|---|---|---|
| Lectura de texto en imagen | "What text is written in this image? Answer with the text only." | "MLX 2026" |
| Descripción de formas y colores (japonés) | "この画像に描かれている図形と色を日本語で説明してください。" | Descripción de un rectángulo con marco rojo y un círculo azul debajo, con el texto "MLX 2026" |

## Requisitos de hardware

- VRAM/memoria estimada: el peso en disco es de 1,021 GB y el pico de memoria medido en la validación fue de 1,43 GB, por lo que se puede ejecutar con comodidad en equipos con 8 GB de memoria unificada o más.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y posteriores) mediante MLX; la model card no menciona soporte para GPU NVIDIA ni AMD.
- GPU de consumo: no aplica en el sentido habitual; el formato MLX está pensado para memoria unificada de Mac. Para GPUs NVIDIA habría que recurrir a otras conversiones del modelo base, no disponibles en esta ficha.
- Opciones de despliegue: `mlx-vlm` (versión 0.7.3 o superior, con mlx 0.32.4 o superior), tanto por línea de comandos (`mlx_vlm.generate`) como por API de Python (`load`, `generate`, `apply_chat_template`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este artefacto.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo de contexto estructural:

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| VisionPsy2-850M-8bit-mlx (este) | 853M | no disponible | Apache 2.0 | safetensors MLX 8-bit | solo prueba de humo |
| qvac/VisionPsy2-850M (base) | 853M | no disponible | Apache 2.0 | no disponible | no disponible en esta ficha |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una conversión no oficial: el autor no es el desarrollador original y no hay garantía de paridad de calidad con el modelo base; la cuantización de 8 bits puede degradar ligeramente los resultados.
- La validación es una prueba de humo, no un benchmark: no hay evidencia publicada de rendimiento en tareas estándar (MMLU, HumanEval, GSM8K, benchmarks multimodales, etc.).
- Sesgos conocidos: no disponibles; al no documentarse el dataset de entrenamiento, no se pueden evaluar sesgos de género, raza, idioma o cultura.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo de 853M parámetros, es esperable que invente detalles en imágenes ambiguas o con texto poco legible, aunque no hay estudios al respecto en la información disponible.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada y los idiomas soportados no están declarados oficialmente; los únicos ejemplos disponibles son en inglés y japonés.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero se recomienda conservar la atribución al modelo base y revisar la model card original para condiciones adicionales.
- Dependencia de plataforma: el formato MLX limita su uso a Apple Silicon; no es directamente desplegable en GPUs NVIDIA o AMD sin otra conversión.
- Madurez: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo día (5 de diciembre de 2026), sin historial de uso ni incidencias reportadas.
- Para producción, conviene evaluar el modelo base original y realizar una validación propia en el dominio de aplicación antes de adoptar esta conversión.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/masahiroid/VisionPsy2-850M-8bit-mlx
- Modelo base: https://huggingface.co/qvac/VisionPsy2-850M/tree/b7281d837ca9cc9e76c956cdb37ee050ad0fffe8
- README en japonés de la conversión: https://huggingface.co/masahiroid/VisionPsy2-850M-8bit-mlx/blob/main/README.ja.md
- Informe de auditoría de la conversión: https://huggingface.co/masahiroid/VisionPsy2-850M-8bit-mlx/blob/main/audit/summary.json
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Proyecto MLX de Apple: https://github.com/ml-explore/mlx
