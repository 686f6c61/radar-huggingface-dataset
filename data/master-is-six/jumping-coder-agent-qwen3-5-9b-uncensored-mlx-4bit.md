# master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-4bit

## Resumen

Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-4bit es una conversión a formato MLX de 4 bits del modelo Jumping-Coder-Agent-Qwen3.5-9B-Uncensored, publicado por el usuario master-is-six en Hugging Face. Se trata de una cuantización orientada a Apple Silicon que permite ejecutar un modelo de aproximadamente 9.400 millones de parámetros en equipos Mac con memoria unificada, empleando el backend MLX de Apple. El repositorio ocupa 6,0 GB y el autor declara un tamaño de pesos de 5,56 GiB.

El modelo deriva de una variante "uncensored" (sin los filtros de alineamiento habituales) afinada para tareas de programación y uso como agente, según se deduce de su nombre. La conversión emplea cuantización afín de 4 bits con `group_size=64`, un esquema típico de MLX que reduce el peso del modelo a algo más de la mitad del que tendría en precisión completa (fp16). El autor indica que verificó la carga y decodificación con `mlx` antes de subir los pesos.

La relevancia de esta ficha es acotada: se trata de una cuantización comunitaria de un modelo derivado, sin model card detallada, sin licencia declarada, sin idiomas especificados y sin benchmarks publicados. Resulta útil para quien quiera probar el modelo base en un Mac con Apple Silicon a través de LM Studio, `mlx-lm` o `mlx-vlm`, pero no debe considerarse una fuente autorizada sobre las capacidades reales del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun el identificador `qwen3_5`); detalles no disponibles |
| Parametros totales | 9.409.813.744 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afín (affine), `group_size=64` (formato MLX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (cuantizado 4-bit); repositorio de 6,0 GB, pesos declarados de 5,56 GiB |

## Arquitectura y entrenamiento

El identificador del modelo incluye la etiqueta `qwen3_5`, lo que sugiere que la arquitectura subyacente pertenece a la familia Qwen3.5 de Alibaba. No obstante, la información proporcionada no detalla la arquitectura interna (número de capas, dimensión oculta, mecanismo de atención, uso de atención lineal o híbrida, etc.), ni los datos de entrenamiento (número de tokens, composición del dataset, fases de RLHF o DPO). Tampoco se especifica si el modelo base incorpora innovaciones como decodificación especulativa o modos de razonamiento explícito.

Lo único verificable es el proceso de cuantización: conversión a MLX con cuantización afín de 4 bits y `group_size=64`, un esquema que agrupa los pesos en bloques de 64 elementos para compartir parámetros de escala y sesgo, reduciendo el error de cuantización respecto a una cuantización por tensor. El autor afirma haber validado la carga y la decodificación con el runtime `mlx` antes de publicar los pesos, pero no aporta métricas de perplejidad ni comparaciones con el modelo en fp16.

## Capacidades

- Generación de texto y código: el nombre del modelo ("Coder") y su orientación a agentes sugieren especialización en programación, aunque no hay documentación que lo confirme con detalle.
- Uso como agente: la etiqueta "Agent" en el nombre apunta a un ajuste orientado a flujos multi-paso, pero no se documenta soporte explícito de tool calling ni de function calling.
- Modo "uncensored": el modelo base se presenta sin los filtros de alineamiento habituales, lo que implica menor rechazo de peticiones, a costa de mayores riesgos de contenido inapropiado.
- Compatibilidad de ejecución: funciona con LM Studio (backend MLX), `mlx-lm`, `mlx-vlm`, Open WebUI y servidores locales compatibles con la API de OpenAI (Claude Code, OpenCode, SillyTavern).
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades de visión o audio: no disponibles; aunque se menciona `mlx-vlm`, no hay confirmación de que el modelo sea multimodal.

## Casos de uso

- Asistencia de programación en local en un Mac: el modelo puede ejecutarse con `mlx-lm` o LM Studio en Apple Silicon y usarse como asistente de código en el editor, aprovechando su orientación a tareas de programación y su reducido tamaño (5,56 GiB) para caber en memoria unificada de 16 GB o más.
- Servidor local compatible con OpenAI: mediante `python -m mlx_lm.server` se expone una API compatible con OpenAI en el puerto 8080, lo que permite conectarlo a herramientas como SillyTavern, Open WebUI o clientes de agentes sin depender de la nube.
- Experimentación con modelos sin censura: útil para investigadores que estudian el comportamiento de modelos sin alineamiento, con la advertencia de que el contenido generado puede ser inapropiado y requiere supervisión.
- Prototipado de agentes de código: la etiqueta "Agent" sugiere su uso en pipelines de agentes que generan y revisan código, aunque la ausencia de documentación sobre tool calling obliga a validar el comportamiento antes de usarlo en producción.
- Desarrollo offline en entornos sin conectividad: al ser un modelo local de ~9.400 millones de parámetros cuantizado, permite trabajar sin conexión en portátiles Mac, útil en entornos con restricciones de red o de privacidad.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la pérdida de calidad de una cuantización MLX de 4 bits frente al modelo base, aunque el autor no publica dichas métricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 5,56 GiB; con overhead de runtime y caché KV, se recomienda al menos 8-10 GB de memoria unificada, siendo 16 GB el mínimo cómodo para contexto moderado.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), ya que el formato MLX solo se ejecuta de forma nativa en estos chips.
- ¿Cabe en GPU de consumo? Sí, en Mac con Apple Silicon; no es compatible con GPU NVIDIA o AMD mediante MLX (para esas plataformas habría que buscar una conversión GGUF equivalente, no disponible en este repositorio).
- Opciones de despliegue: `mlx-lm` (servidor compatible con OpenAI), `mlx-vlm`, LM Studio con backend MLX, Open WebUI y clientes compatibles con la API de OpenAI.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-4bit | 9,4 B | no disponible | 4-bit MLX | no disponible | Apple Silicon |
| Modelo base (Jumping-Coder-Agent-Qwen3.5-9B-Uncensored) | 9,4 B (presumible) | no disponible | fp16/bf16 (presumible) | no disponible | Multiplataforma |
| Qwen3.5-9B (familia original) | ~9 B | no disponible | múltiples | no disponible | Multiplataforma |

No se dispone de datos de rendimiento ni de contexto para establecer una comparación cuantitativa con alternativas de la misma categoría. La comparación se limita a parámetros y formato.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifica la licencia del modelo ni del modelo base, lo que impide determinar si el uso comercial está permitido. No debe usarse en producción sin aclarar este punto.
- Modelo "uncensored": al carecer de los filtros de alineamiento habituales, puede generar contenido ofensivo, ilegal o peligroso; requiere moderación externa y supervisión humana.
- Riesgo de alucinación: no hay documentación sobre la fiabilidad factual del modelo base ni sobre su comportamiento en tareas de razonamiento; se debe validar cualquier salida crítica.
- Sin benchmarks ni métricas de calidad: no se publica perplejidad, MMLU, HumanEval ni comparaciones con fp16, por lo que se desconoce la degradación introducida por la cuantización de 4 bits.
- Idiomas y contexto no documentados: se desconoce la ventana de contexto real y el soporte multilingüe, lo que limita su uso en aplicaciones que dependan de contexto largo o de idiomas distintos del inglés.
- Dependencia de plataforma: el formato MLX solo funciona en Apple Silicon; no es portable a GPU NVIDIA/AMD sin reconversión.
- Repositorio comunitario con 0 descargas y 0 likes: no hay evidencia de uso ni de validación por parte de la comunidad; la verificación del autor se limita a una prueba de carga y decodificación.
- Fecha de creación futura (2026-12-08): el repositorio presenta una marca temporal anómala, lo que conviene tener en cuenta al evaluar su procedencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored
- Documentación de MLX: no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
