# GlobalCybersecurityAlliance/Qwen3.8-27B-Abliterated-MLX

## Resumen

Qwen3.8-27B-Abliterated-MLX es un derivado comunitario no oficial de Qwen/Qwen3.8-27B, publicado por GlobalCybersecurityAlliance (GCSA-AiLab). Se trata de un modelo denso multimodal (visión-lenguaje) convertido al formato MLX de Apple para ejecución en hardware Apple Silicon, con cuantizaciones de 4, 6 y 8 bits y soporte opcional de MTP (multi-token prediction) para decodificación especulativa. El pipeline declarado es image-text-to-text, por lo que acepta imágenes y texto como entrada y genera texto.

La característica diferencial frente al modelo base es la aplicación de una técnica de "abliteration" (etiqueta `abliterix` en los tags), un procedimiento experimental que modifica los pesos para alterar el comportamiento de rechazo del modelo. El autor advierte explícitamente de que estos cambios pueden degradar o eliminar las salvaguardas de seguridad originales, por lo que no es un modelo recomendado para despliegues en producción sin validación adicional.

El modelo se distribuye bajo licencia Apache-2.0, heredada del modelo base, y el repositorio ocupa 69,4 GB, lo que refleja la inclusión de múltiples cuantizaciones en el mismo espacio. No hay datos públicos de descargas ni de likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision-language), con soporte opcional de MTP para decodificacion especulativa |
| Parametros totales | 27B (segun el nombre del modelo; no se detalla en la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits, 6 bits y 8 bits (formato MLX) |
| Idiomas soportados | Multilingue (etiqueta generica; no se enumeran idiomas concretos) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (repositorio de 69,4 GB con carpetas 4bit, 6bit y 8bit) |

## Arquitectura y entrenamiento

El modelo es un derivado denso de Qwen3.8-27B con capacidades multimodales (entrada de imagen y texto), convertido a MLX para su ejecución en Apple Silicon mediante la librería `mlx-vlm`. Incluye soporte opcional de MTP (multi-token prediction), una técnica de decodificación especulativa que permite predecir varios tokens por paso para acelerar la inferencia. La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base.

La modificación principal respecto al modelo original es la "abliteration", un procedimiento que ajusta los pesos para reducir o eliminar los mecanismos de rechazo del modelo. El autor lo describe como un cambio experimental en el comportamiento de rechazo y advierte de que puede alterar las salvaguardas. No se documentan los detalles técnicos del procedimiento de abliteration en la información disponible.

## Capacidades

- Generación de texto y razonamiento en modo conversacional.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Soporte multilingüe genérico (sin lista de idiomas confirmada).
- Decodificación especulativa opcional mediante MTP para reducir latencia.
- Ejecución optimizada en Apple Silicon mediante MLX y mlx-vlm.
- Comportamiento de rechazo alterado experimentalmente (abliteration), lo que modifica la respuesta ante solicitudes que el modelo base rechazaría.
- No se documenta soporte explícito de tool calling, function calling ni modo agente en la información disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y las cuantizaciones de 4, 6 y 8 bits permiten ejecutar un modelo de 27B en equipos Apple con memoria unificada, sin necesidad de GPU dedicada.
- Análisis de imágenes en local: el pipeline image-text-to-text permite describir, resumir o extraer información de imágenes sin enviar datos a servicios externos.
- Prototipado de asistentes multimodales: útil para desarrolladores que quieran experimentar con un VLM de 27B en un entorno local antes de decidir un despliegue en servidor.
- Investigación sobre seguridad y alineación: el modelo sirve como caso de estudio para evaluar el impacto de la abliteration en las salvaguardas y en la calidad de las respuestas.
- Evaluación de decodificación especulativa: el soporte MTP permite medir ganancias de throughput en hardware Apple frente a decodificación estándar.
- Procesamiento de documentos con imágenes en entornos con requisitos de privacidad: al ejecutarse localmente, evita la exposición de datos sensibles a APIs de terceros.
- No se recomienda su uso en atención al cliente ni en aplicaciones orientadas al público sin revisión previa de seguridad, dado que las salvaguardas han sido modificadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: alrededor de 16-18 GB para la cuantización de 4 bits, 22-24 GB para 6 bits y 28-30 GB para 8 bits (estimación basada en 27B parámetros; no confirmada por el autor).
- Hardware objetivo: Apple Silicon (series M1/M2/M3/M4 con memoria unificada suficiente); el formato MLX no está pensado para GPU NVIDIA.
- Cabe en Mac con 32 GB de memoria unificada en cuantización 4 bits; 64 GB o más para 6 y 8 bits con margen para el contexto.
- Opciones de despliegue: MLX y mlx-vlm en macOS; no aplica vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; el soporte MTP está orientado a mejorar el throughput mediante decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MLX | 27B (denso) | No disponible | Si (imagen-texto) | Apache-2.0 | MLX (Apple Silicon) |
| Qwen/Qwen3.8-27B (base) | 27B (denso) | No disponible | Si (imagen-texto) | Apache-2.0 | Formatos originales del autor |
| Qwen3.8-27B-Abliterated-MTP-MLX (4/6/8 bits) | 27B (denso) | No disponible | Si (imagen-texto) | Apache-2.0 | Repositorios separados por cuantizacion |

El modelo base conserva las salvaguardas originales y es la referencia adecuada para producción. Las variantes cuantizadas separadas (4bit, 6bit, 8bit) facilitan descargas individuales frente al repositorio único de 69,4 GB.

## Limitaciones y advertencias

- La abliteration modifica el comportamiento de rechazo de forma experimental; las salvaguardas pueden estar degradadas o ausentes. No usar en producción sin validación de seguridad.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados que permitan estimar la degradación respecto al modelo base.
- La cuantización a 4 bits puede reducir la calidad de las respuestas y de la comprensión de imágenes; se recomienda 6 u 8 bits para tareas sensibles.
- No se enumeran los idiomas soportados; el soporte multilingüe es una etiqueta genérica sin garantías por idioma.
- Longitud de contexto no documentada; no se puede planificar el uso en tareas de contexto largo sin verificarla en el modelo base.
- Restricción de plataforma: el formato MLX solo se ejecuta en Apple Silicon; no es portable a CUDA.
- Es un derivado comunitario no oficial; el autor no garantiza mantenimiento, actualizaciones ni soporte.
- El uso comercial está permitido por Apache-2.0, pero la responsabilidad sobre el comportamiento alterado del modelo recae en el usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GlobalCybersecurityAlliance/Qwen3.8-27B-Abliterated-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante 4 bits: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-4bit
- Variante 6 bits: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-6bit
- Variante 8 bits: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-8bit
- Documentación técnica (ingles): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX/blob/main/docs/technical-en.md
- Licencia Apache-2.0 del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
