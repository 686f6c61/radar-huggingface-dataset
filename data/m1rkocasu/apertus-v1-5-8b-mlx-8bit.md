# m1rkocasu/Apertus-v1.5-8B-MLX-8bit

## Resumen

Apertus v1.5 8B MLX 8-bit es una conversión cuantizada a 8 bits en formato MLX del modelo multimodal Apertus v1.5 8B, desarrollado por la Swiss AI Initiative (EPFL, ETH Zurich y el Centro Nacional Suizo de Supercomputación) sobre datos abiertos. La conversión la ha realizado el usuario independiente m1rkocasu y empaqueta el modelo completo: decodificador de texto, torre de visión y torre de audio.

El modelo resuelve tareas de comprensión y generación multimodal (texto, imagen y audio) con soporte de razonamiento deliberativo y llamadas a herramientas, todo ejecutable en Apple Silicon mediante MLX. Su relevancia radica en que ofrece un modelo completamente abierto (licencia Apache 2.0) con arquitectura multimodal y pesos cuantizados de 9,40 GiB, lo que permite desplegarlo en equipos con memoria unificada moderada sin depender de GPUs dedicadas.

Esta ficha describe la variante cuantizada MLX; el modelo base es `swiss-ai/Apertus-v1.5-8B`, y existe además una rama solo-texto del mismo decodificador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador transformer con torres de visión y audio (multimodal) |
| Parámetros totales | No disponible (el recuento de parámetros no está verificado en la información proporcionada) |
| Parámetros activos | No disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens (valor configurado en oMLX; no confirmado como máximo oficial) |
| Tipos de cuantización | 8-bit (MLX) |
| Idiomas soportados | Multilingüe (lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX, safetensors (tamaño de pesos: 9,40 GiB; tamaño del repo: 10,1 GB) |

## Arquitectura y entrenamiento

La información disponible indica que Apertus v1.5 es un modelo multimodal compuesto por un decodificador de texto más dos torres: una de visión y otra de audio. La conversión MLX reutiliza el decodificador Apertus de `mlx-lm` y añade la arquitectura `apertus1p5` para `mlx-vlm`, lo que permite procesar entradas de imagen y audio junto con texto. El pipeline declarado es `image-text-to-text`.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo se presenta como "fully open" y entrenado sobre datos abiertos por la Swiss AI Initiative. Como innovación destacable, el chat template incluye un modo de deliberación (etiquetas think) activado por defecto en esta conversión, y las llamadas a herramientas se emiten en el formato que espera el host. Existe un informe técnico en arXiv (2610.15542) que no se ha podido consultar en detalle.

## Capacidades

- Generación de texto y razonamiento deliberativo (modo thinking activado por defecto, desactivable por petición).
- Comprensión de imágenes: descripción, respuesta a preguntas visuales y tareas image-text-to-text.
- Procesamiento de audio: transcripción y comprensión de clips de audio.
- Soporte de tool calling / function calling con salida en el formato esperado por el host.
- Capacidades multilingües (idiomas concretos no disponibles).
- Integración con API compatible con OpenAI en oMLX, con streaming y campo `reasoning_content` separado del contenido.
- Uso como agente con razonamiento multi-paso (el modo deliberativo se desactiva automáticamente al pasar herramientas, según la recomendación del proveedor).

## Casos de uso

- Asistente multimodal local en Mac: ejecutar un chatbot que responde sobre imágenes y audio sin conexión a la nube, aprovechando la cuantización 8-bit (9,40 GiB) para caber en memoria unificada de Apple Silicon.
- Transcripción y análisis de audio: usar la torre de audio para transcribir clips (`--audio clip.wav`) y resumir su contenido en un pipeline de actas o notas de reunión.
- Atención al cliente con soporte visual: gestionar conversaciones multi-turno donde el usuario adjunta capturas o fotos, con contexto de hasta 32.768 tokens y razonamiento deliberativo para respuestas complejas.
- Generación de código asistida por herramientas: integrar el modelo en un host compatible con OpenAI para que invoque funciones (búsqueda, ejecución, APIs) dentro de flujos de desarrollo.
- Análisis documental con imágenes: extraer información de documentos escaneados o gráficos mediante la torre de visión en un flujo de back-office.
- Agentes de razonamiento multi-paso: desplegar el modelo en oMLX con tool calling para tareas que requieren planificación y llamadas encadenadas, aprovechando el modo deliberativo.
- Prototipado de investigación en IA abierta: evaluar un modelo completamente abierto (Apache 2.0) en entornos académicos con hardware Apple, sin costes de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: pesos de 9,40 GiB en 8-bit; el consumo real de inferencia será superior por la caché KV y el preprocesado de imagen/audio.
- GPU recomendadas: hardware Apple Silicon con memoria unificada (el formato MLX está orientado a Apple Silicon); no se especifican modelos concretos de GPU NVIDIA.
- Cabe en consumer GPU: sí, en equipos Apple Silicon con memoria unificada suficiente (no se indica el mínimo exacto); en GPUs NVIDIA no aplica este formato sin conversión.
- Opciones de despliegue: `mlx-vlm` (línea de comandos y librería), `oMLX` (host de alto nivel con API compatible con OpenAI). Requiere instalar también `mlx-lm` y ejecutar `install.py` para registrar la arquitectura `apertus1p5`.
- Latencia y throughput: no disponibles. Se advierte que en imágenes grandes el prefill puede acercarse a los límites de memoria de oMLX, que puede limitar o rechazar la petición; en tal caso se recomienda aumentar `iogpu.wired_limit_mb` o reducir el contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apertus v1.5 8B MLX 8-bit (esta ficha) | No disponible (8B nominal) | 32.768 (config. oMLX) | Texto, imagen, audio | Apache 2.0 | Hugging Face (MLX, 8-bit) |
| Apertus v1.5 8B (base, swiss-ai) | No disponible (8B nominal) | No disponible | Texto, imagen, audio | Apache 2.0 | Hugging Face |
| Apertus v1.5 8B text MLX 8-bit | No disponible (8B nominal) | No disponible | Texto | Apache 2.0 | Hugging Face (4,28 GB) |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- La conversión MLX es independiente del lanzamiento oficial de Apertus; puede haber diferencias respecto al modelo base.
- Requiere un paso de instalación (`install.py`) que registra la arquitectura `apertus1p5` dentro de `mlx-vlm`; debe repetirse tras cada actualización de `mlx-vlm` u oMLX hasta que la arquitectura se integre upstream.
- Es necesario instalar `mlx-lm` además de `mlx-vlm`; de lo contrario falla la carga con `ModuleNotFoundError: No module named 'mlx_lm'`.
- En imágenes grandes, el prefill puede agotar la memoria y provocar limitación o rechazo en oMLX.
- El modo deliberativo (etiquetas think) está activado por defecto en esta conversión, a diferencia del valor por defecto upstream; puede aumentar la latencia y el consumo de tokens si no se desactiva.
- Riesgo de alucinación y sesgos: no se dispone de información específica sobre sesgos conocidos ni tasas de alucinación.
- Idiomas soportados: se declara multilingüe, pero no se detalla la lista ni la calidad por idioma.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos correspondientes; no se identifican restricciones adicionales en la información disponible.
- El recuento de parámetros no está verificado; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-MLX-8bit
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Rama solo-texto MLX: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-text-MLX-8bit
- Informe técnico (arXiv): https://arxiv.org/abs/2610.15542
- Sitio de Apertus: https://apertus-ai.org/
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Repositorio oMLX: https://github.com/jundot/omlx
