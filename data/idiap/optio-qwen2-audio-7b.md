# Idiap/Optio-Qwen2-Audio-7B

## Resumen

Optio-Qwen2-Audio-7B es un modelo de decisión sobre audio desarrollado por Idiap, construido como ajuste fino de Qwen/Qwen2-Audio-7B-Instruct. A diferencia de un modelo generativo al uso, está disenado para responder preguntas de decisión sobre una grabación (elección entre opciones, sí/no o una puntuación en una escala) devolviendo una probabilidad calibrada para cada opción en un único forward pass, sin generar texto.

El modelo combina dos modalidades: decisión y generación de texto. Cada opción se codifica mediante el estado oculto de un token especial `[OPT]`, y la decisión se representa como otro estado oculto; el modelo aprende a alinear ambos de modo que la opción correcta quede más cerca de la decisión. La cabeza del modelo de lenguaje permanece intacta, por lo que puede seguir generando transcripciones, descripciones u otras respuestas abiertas como su modelo base.

Es relevante porque propone un mecanismo único y abierto (Apache-2.0) para tareas de clasificación y puntuación sobre audio con un número arbitrario de opciones definidas por el usuario, evitando cabezas de clasificación fijas y permitiendo servir decisiones calibradas vía HTTP con la System One API de TypeSafe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de audio (Qwen2-Audio) con mecanismo de decisión basado en estados ocultos `[OPT]` |
| Parametros totales | 8.397.094.912 (~8,4 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo se distribuye en safetensors; el autor menciona ejecución en bf16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 16,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2-Audio-7B-Instruct, un transformer multimodal que procesa audio y texto. Sobre esa base, Idiap anade el mecanismo Optio: cada opción candidata se marca con un token `[OPT]` y se codifica como el estado oculto de ese token; la decisión se codifica como un estado oculto adicional. El entrenamiento alinea estos estados para que la opción correcta tenga la distancia mínima a la decisión, lo que produce una probabilidad calibrada por opción sin necesidad de generar tokens.

El mismo mecanismo cubre los tres tipos de decisión soportados: `choice` (elección entre opciones), `noul` (sí/no) y `score` (puntuación en una escala). La cabeza de generación de texto no se modifica, de modo que el modelo conserva la capacidad generativa de su base. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Clasificación de audio con opciones arbitrarias definidas por el usuario en lenguaje natural, incluyendo opciones no vistas durante el entrenamiento.
- Decisión binaria (sí/no) mediante el tipo `noul`.
- Puntuación ordinal (por ejemplo, calidad de audio de 1 a 5) mediante el tipo `score`, devolviendo nivel esperado y probabilidades por nivel.
- Procesamiento de múltiples clips en una misma pregunta (por ejemplo, comparación de hablantes entre dos grabaciones).
- Generación de texto conservada: transcripciones, descripciones y respuestas abiertas como el modelo base.
- Entrada de audio en varios formatos: ruta a fichero, array con frecuencia de muestreo (remuestreado a 16 kHz) o asset en base64.
- Soporte del pipeline `decision` de Hugging Face transformers (con `trust_remote_code=True`) y de la System One API sobre HTTP.
- Capacidad multilingüe: limitada al inglés según los metadatos del modelo.

## Casos de uso

- Moderación y etiquetado de audio a escala: clasificar grabaciones en categorías definidas por el equipo (escena, presencia de voz, tipo de sonido) con probabilidades calibradas, útil para pipelines de anotación automática donde las etiquetas cambian con frecuencia.
- Control de calidad en producción de audio: usar el tipo `score` para puntuar calidad de grabaciones (bad a excellent) y priorizar revisiones humanas según la probabilidad asignada a los niveles bajos.
- Verificación de hablante: plantear una pregunta `noul` comparando dos clips (enrolamiento y prueba) para obtener P(mismo hablante) en un único forward pass, adecuado para sistemas de autenticación o control de acceso.
- Enrutamiento de llamadas y atención al cliente: decidir entre opciones como "consulta de facturación", "soporte técnico" o "ventas" a partir del audio entrante, sin necesidad de transcripción previa.
- Detección de eventos acústicos: preguntas sí/no del tipo "¿contiene la grabación una alarma?" o "¿hay música de fondo?" para sistemas de vigilancia o monitoreo ambiental.
- Evaluación de datasets de audio: calcular puntuaciones calibradas de naturalidad o ruido sobre grandes lotes para filtrar datos de entrenamiento antes de usarlos en otros modelos.
- Asistente híbrido: combinar decisiones estructuradas con generación de texto del mismo modelo (por ejemplo, decidir si el audio contiene una incidencia y, en caso afirmativo, generar una descripción) sin desplegar un segundo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18 GB en bf16, según indica el autor en la model card.
- GPU recomendadas: el autor cita explícitamente RTX 3090 y RTX 4090 como ejemplos válidos; para despliegue en servidor, GPUs con 24 GB o más de VRAM (A10G, L40S, A100, H100) permitirían mayor margen y concurrencia.
- Compatibilidad con GPU de consumo: sí, cabe en tarjetas de 24 GB en bf16 (RTX 3090/4090). No se indica soporte de cuantización a 8 o 4 bits en la información disponible.
- Opciones de despliegue: pipeline `decision` de transformers con `trust_remote_code=True`; librería `optio` instalada desde `git+https://github.com/idiap/optio-audio-jev`; servicio HTTP mediante la System One API de TypeSafe (`POST /v1/systemone`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Optio-Qwen2-Audio-7B (Idiap) | ~8,4 B | no disponible | Decisión y clasificación de audio con opciones arbitrarias + generación | Apache-2.0 | Hugging Face, librería optio, System One API |
| Qwen2-Audio-7B-Instruct (modelo base) | ~8,4 B | no disponible | Comprensión y generación de audio, asistente multimodal | Apache-2.0 | Hugging Face |
| CLAP / clasificadores de audio con cabezas fijas | variable | no disponible | Clasificación con conjunto cerrado de etiquetas | variable | variable |

El diferencial de Optio frente a su base es la decisión calibrada sin generación de texto y con opciones definidas en lenguaje natural; frente a clasificadores de audio tradicionales, destaca que no requiere una cabeza de clasificación fija por tarea. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Idiomas: el modelo está etiquetado únicamente para inglés; el comportamiento en otros idiomas no está garantizado.
- Riesgo de alucinación: aunque el modo decisión devuelve probabilidades calibradas, el modo generativo hereda los riesgos del modelo base Qwen2-Audio.
- La calibración de probabilidades depende del uso correcto del mecanismo `[OPT]` y de la librería `optio`; no hay clase nativa en transformers, por lo que es necesario `trust_remote_code=True` y el pipeline `decision` no admite audio de forma nativa.
- La longitud de contexto no está documentada en la información disponible, lo que limita la planificación de entradas de audio largas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones derivadas del modelo base Qwen2-Audio-7B-Instruct.
- No se documentan sesgos específicos ni evaluaciones de robustez; se recomienda validar en el dominio objetivo antes de producción.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy temprana y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Idiap/Optio-Qwen2-Audio-7B
- Modelo base: https://huggingface.co/Qwen/Qwen2-Audio-7B-Instruct
- Repositorio de la librería optio: https://github.com/idiap/optio-audio-jev
- Documentación de uso (tipos de decisión): https://github.com/idiap/optio-audio-jev/blob/main/docs/usage.md#asking-questions
- Blog de Hugging Face sobre el pipeline decision: https://huggingface.co/blog/decision
- System One API (TypeSafe): https://docs.typesafe.ai/api/system-one
- Referencia arXiv citada en metadatos: arxiv:2612.04027
