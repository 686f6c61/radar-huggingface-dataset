# jasine/LLaVA-OneVision-2.5-4B-Instruct-MLX-Q4

## Resumen

LLaVA-OneVision-2.5-4B-Instruct-MLX-Q4 es una conversión a formato MLX con cuantización de 4 bits del modelo multimodal LLaVA-OneVision-2.5-4B-Instruct, desarrollado originalmente por el equipo LMMS-Lab. Esta versión concreta la publica el usuario jasine y está orientada específicamente a la aplicación MediaMeta, una herramienta de comprensión de vídeo para Apple Silicon. El modelo resuelve tareas de image-text-to-text y comprensión de vídeo, ejecutándose localmente en la GPU de Apple mediante MLX/Metal.

La relevancia de esta ficha radica en que se trata de un artefacto de despliegue muy específico: no es un paquete genérico cargable por cualquier aplicación `mlx-vlm`, sino una conversión con un layout de parámetros propio de MediaMeta. El repositorio ocupa aproximadamente 3,6 GB y contiene cinco shards de safetensors, configuraciones y tokenizadores originales, además de un manifiesto `mediameta-mlx.json`.

El modelo base tiene 4B parámetros, soporta inglés y chino, y se distribuye bajo licencia Apache-2.0. La conversión cuantiza a Q4 afín con grupo de 64 los módulos lineales/embedding del lenguaje y el `lm_head`, mientras que los parámetros de visión permanecen en BF16 sin cuantizar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), base LLaVA-OneVision-2.5 |
| Parámetros totales | 4B (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MLX affine Q4, group size 64 (lenguaje y lm_head); visión en BF16 sin cuantizar |
| Idiomas soportados | inglés, chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 5 shards; identificador de formato `mediameta-onevision25-mlx-q4-v1` |

## Arquitectura y entrenamiento

El modelo base LLaVA-OneVision-2.5-4B-Instruct es un transformer multimodal que combina un codificador visual con un modelo de lenguaje de 4B parámetros, siguiendo la línea LLaVA-OneVision para comprensión de imagen y vídeo. La model card de esta conversión no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no se reproducen aquí.

La innovación técnica de esta publicación es la conversión nativa a MLX para Apple Silicon: la inferencia se ejecuta en la GPU de Apple vía MLX/Metal, no en Python, ANE ni Core ML. La cuantización Q4 afín se aplica solo a los módulos lineales/embedding del lenguaje y al `lm_head`, dejando la torre de visión en BF16. El repositorio incluye verificación de integridad mediante digests SHA-256 por archivo y ficheros de procedencia de la conversión (`conversion-provenance.json`, `source-verification.json`).

## Capacidades

- Comprensión de vídeo: análisis de ventanas temporales cortas con salida de texto en streaming.
- Comprensión de imagen y texto (pipeline image-text-to-text).
- Generación de descripciones de contenido visual en inglés y chino.
- Integración con la app MediaMeta para análisis de fragmentos de vídeo ("analizar fragmento actual" o "analizar mientras se reproduce").
- Ejecución local en Apple Silicon mediante MLX/Metal.
- No incluye comprensión ni transcripción de audio.
- No implementa el protocolo upstream de KV en streaming continuo; usa ventanas cortas muestreadas de forma rolling.

## Casos de uso

- Descripción de fragmentos de vídeo en local: la app MediaMeta permite seleccionar un fragmento y obtener una descripción textual en chino o inglés, útil para previsualizar contenido sin subir el vídeo a la nube.
- Anotación asistida de material audiovisual: generación de descripciones para catalogar clips cortos en flujos de trabajo de archivo o edición.
- Accesibilidad y previsualización: producir texto descriptivo de escenas para revisión rápida por parte de editores o usuarios con discapacidad visual, siempre con revisión humana por el riesgo de alucinación.
- Prototipado de pipelines de visión-lenguaje en Apple Silicon: sirve como artefacto de prueba para desarrolladores que quieran validar inferencia MLX local con un modelo de 4B.
- Investigación sobre cuantización MLX: el repositorio documenta digests y procedencia, lo que facilita reproducir y auditar el proceso de conversión Q4.
- Integración en herramientas de escritorio macOS: al ejecutarse vía MLX/Metal, encaja en apps nativas que necesiten inferencia local sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta una prueba de humo acotada: en un **M4 Pro con 24 GiB de memoria unificada**, el artefacto completó una ventana de 8 fotogramas (22–30 segundos) del tráiler de Sintel con salida en chino en streaming. El autor indica explícitamente que no es una medición de precisión, ni un benchmark de M4 base, ni una garantía de memoria para cualquier entrada.

## Requisitos de hardware

- Memoria: el autor validó en un M4 Pro con 24 GiB de memoria unificada; resoluciones y ventanas mayores requieren más memoria y tiempo.
- GPU: orientado a Apple Silicon (GPU de Apple vía MLX/Metal). No está pensado para GPUs NVIDIA ni para ejecución en Python estándar.
- Cabe en equipos consumer Apple Silicon con memoria unificada suficiente (validado en 24 GiB).
- Despliegue: aplicación MediaMeta con soporte nativo de gestión de modelos MLX, o el worker nativo `media-meta-understanding-worker` con su `mlx.metallib`. El repositorio no incluye el ejecutable del worker ni la librería Metal.
- Descarga: aproximadamente 3,57 GB / 3,32 GiB; dejar espacio adicional para descargas temporales y verificación.
- Latencia y throughput: no disponibles más allá de la prueba de humo cualitativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LLaVA-OneVision-2.5-4B-Instruct-MLX-Q4 (esta ficha) | 4B | no disponible | Apache-2.0 | MLX, específico de MediaMeta |
| LLaVA-OneVision-2.5-4B-Instruct (base) | 4B | no disponible | Apache-2.0 | Pesos originales en Hugging Face |
| Otros modelos MLX de visión-lenguaje | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte de que la descripción observada incluye detalles inventados y cruzados entre planos: es esperable alucinación y pérdida de eventos rápidos.
- No debe usarse como sistema de decisión en seguridad, identidad o forense.
- No promete igualdad de salida completa con BF16.
- No es un paquete genérico `mlx-vlm`: requiere el layout de parámetros específico de MediaMeta y una build compatible actualizada.
- No incluye comprensión ni transcripción de audio.
- No implementa el protocolo upstream de KV en streaming continuo; el modo de reproducción usa ventanas cortas muestreadas.
- La licencia Apache-2.0 corresponde al modelo base; la dependencia de código MediaMeta tiene licencia separada.
- El conversor usado es un árbol de trabajo local, no una release inmutable publicada.
- Idiomas limitados a inglés y chino.

## Enlaces

- Hugging Face: https://huggingface.co/jasine/LLaVA-OneVision-2.5-4B-Instruct-MLX-Q4
- Modelo base: https://huggingface.co/lmms-lab-encoder/LLaVA-OneVision-2.5-4B-Instruct
- Repositorio MediaMeta: https://github.com/jasine/media-meta
