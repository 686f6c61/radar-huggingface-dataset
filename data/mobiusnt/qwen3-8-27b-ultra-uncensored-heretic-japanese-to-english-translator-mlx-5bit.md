# mobiusNT/Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator-MLX-5bit

## Resumen

Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator-MLX-5bit es una conversión cuantizada en formato MLX a 5 bits (grupo de 64) del modelo llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator, un ajuste fino orientado a la traducción japonés-inglés derivado a su vez de Qwen/Qwen3.8-27B. El autor de la conversión es mobiusNT y el objetivo es ejecutar el modelo en hardware Apple Silicon mediante la librería mlx-vlm, manteniendo el codificador de visión en BF16.

Se trata de un modelo multimodal (pipeline image-text-to-text) que, según las etiquetas del repositorio, admite entrada de imagen y texto y conversación multi-turno. La cuantización a 5 bits reduce el tamaño del repositorio a 19,4 GB, lo que facilita su despliegue en equipos con memoria unificada de Apple. El modelo se publica bajo licencia Apache 2.0.

Su relevancia es acotada: no es un modelo generalista, sino una variante especializada en traducción JP-EN con el componente de censura aparentemente relajado ("Uncensored"/"Heretic") y empaquetada específicamente para el ecosistema MLX. La información publicada por el autor es mínima y no incluye datos de entrenamiento, benchmarks ni evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); arquitectura base Qwen3.8 con codificador de visión; detalles internos no disponibles |
| Parametros totales | No disponible (el nombre del modelo indica "27B", dato no verificado en la información proporcionada) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 5-bit con grupo de 64 (gs64) en formato MLX; codificador de visión en BF16 |
| Idiomas soportados | No disponible (orientado a japonés e inglés según el nombre y las etiquetas) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); tamaño del repositorio 19,4 GB |

## Arquitectura y entrenamiento

La información disponible indica que se trata de una conversión cuantizada, no de un entrenamiento nuevo. El modelo base es llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator, que a su vez deriva de Qwen/Qwen3.8-27B. La conversión se realizó mediante mlx-vlm, aplicando cuantización a 5 bits con tamaño de grupo 64 a los pesos del modelo y preservando el codificador de visión en BF16.

No se han publicado detalles sobre la arquitectura interna (número de capas, dimensiones de atención, tipo de atención), el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado en el modelo base o en el ajuste fino. Tampoco se documenta qué técnicas concretas producen el carácter "Uncensored" o "Heretic" del ajuste. La única innovación técnica documentada es el propio proceso de cuantización MLX 5-bit orientado a inferencia en Apple Silicon.

## Capacidades

- Generación de texto y conversación multi-turno (etiqueta "conversational").
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), con codificador de visión preservado en BF16.
- Traducción japonés-inglés, según el nombre del modelo y las etiquetas del repositorio.
- Ejecución en Apple Silicon mediante mlx-vlm.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible más allá de la orientación JP-EN indicada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Traducción de documentos japonés-inglés en local: el modelo está ajustado específicamente para esta dirección de traducción y puede ejecutarse en un Mac con memoria unificada suficiente, sin depender de APIs externas.
- Traducción de texto contenido en imágenes (OCR + traducción): al ser un modelo image-text-to-text con codificador de visión, puede recibir capturas, escaneos o fotografías con texto japonés y devolver la traducción al inglés en una sola pasada.
- Procesamiento por lotes de contenidos japoneses en Apple Silicon: la cuantización 5-bit reduce el tamaño a 19,4 GB, lo que permite ejecutar el modelo en equipos Apple con 32 GB o más de memoria unificada para tareas de traducción masiva.
- Localización de documentación técnica y manuales: el ajuste JP-EN y el componente "Uncensored" lo hacen adecuado para material con terminología sensible o contenido que otros modelos rechazarían traducir.
- Investigación sobre cuantización MLX: el repositorio sirve como referencia de conversión 5-bit gs64 con codificador de visión en BF16 mediante mlx-vlm, útil para reproducir el flujo en otros modelos.
- Prototipado de asistentes conversacionales bilingües JP-EN en local: la etiqueta "conversational" indica soporte de diálogo multi-turno, aplicable a asistentes de atención en japonés que respondan en inglés.
- Evaluación de sesgos y censura en modelos ajustados: el carácter "Heretic"/"Uncensored" lo convierte en objeto de estudio para analizar cómo el ajuste fino altera las tasas de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 19,4 GB en pesos MLX 5-bit; la memoria necesaria para inferencia será algo superior por el contexto y el codificador de visión en BF16. No se proporciona una cifra oficial.
- GPU recomendadas: hardware Apple Silicon exclusivamente, dado que el formato es MLX y la librería es mlx-vlm. No es compatible con CUDA (A100, H100, RTX 4090) sin reconversión.
- Cabe en consumer GPU: no aplica en el sentido habitual; cabe en equipos Apple con memoria unificada de 32 GB o superior, según el tamaño de 19,4 GB del repositorio.
- Opciones de despliegue: mlx-vlm (`python -m mlx_vlm.generate --model ... --temperature 0.3 --prompt "Translate: ..."`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobiusNT/Qwen3.8-27B-...-MLX-5bit (este) | No disponible (nombre indica 27B) | No disponible | MLX 5-bit | Apache 2.0 | Hugging Face, 0 descargas |
| llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator | No disponible | No disponible | No disponible | No disponible en la información proporcionada | Hugging Face (modelo base) |
| Qwen/Qwen3.8-27B | No disponible | No disponible | No disponible | No disponible en la información proporcionada | Hugging Face (modelo upstream) |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a la relación de dependencia entre los tres repositorios.

## Limitaciones y advertencias

- La información publicada es mínima: no hay datos de entrenamiento, benchmarks, contexto ni evaluación de calidad de traducción.
- El ajuste "Uncensored"/"Heretic" implica que el modelo puede generar contenido que otros modelos rechazarían; esto supone un riesgo en producción si no se aplican filtros adicionales.
- Riesgo de alucinación no cuantificado; en tareas de traducción de texto en imágenes, los errores de OCR pueden propagarse a la traducción.
- El modelo está orientado a japonés-inglés; el rendimiento en otros idiomas no está documentado.
- Compatibilidad restringida a MLX y Apple Silicon; no es desplegable directamente en infraestructura CUDA.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el ajuste fino intermedios deben verificarse por separado, ya que sus licencias no se detallan en la información proporcionada.
- El tamaño de parámetros "27B" proviene únicamente del nombre del modelo y no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/mobiusNT/Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator-MLX-5bit
- Modelo base: https://huggingface.co/llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.8-27B
- Librería mlx-vlm: no se proporciona enlace en la información disponible.
