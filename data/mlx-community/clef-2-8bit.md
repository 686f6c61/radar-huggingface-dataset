# mlx-community/clef-2-8bit

## Resumen

Clef-2 es un modelo de decisión estructurada desarrollado originalmente por Cloudflare y convertido a formato MLX en 8 bits por la comunidad mlx-community para su ejecución en Apple Silicon. A diferencia de los modelos de chat convencionales, Clef-2 recibe un estado (texto, JSON, imágenes o vídeo) junto con un esquema de preguntas tipadas y devuelve, en un único forward pass, una probabilidad para cada opción permitida. Está construido sobre el backbone Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token.

El modelo resuelve tareas de clasificación zero-shot, extracción estructurada y evaluación de decisiones sin necesidad de generar texto libre, lo que reduce la latencia y evita la deriva típica de los modelos generativos en tareas de etiquetado. Su relevancia actual radica en que ofrece una alternativa determinista y tipada a los pipelines de prompt engineering para clasificación y enrutamiento, con soporte multimodal (imagen y vídeo) y una API unificada denominada SystemOne que devuelve respuestas JSON estructuradas.

Esta variante concreta (8 bits) ocupa 60,1 GB en disco y está pensada para equipos Apple con al menos 96 GB de RAM unificada, con una latencia medida de 0,38 s para prompts de 1.000 tokens y 8,04 s para 16.000 tokens en un Apple M5 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Qwen4-35B-A3B, con cabeza conjunta de esquema (joint schema head) |
| Parametros totales | Aproximadamente 35.000 millones (según el backbone Qwen4-35B-A3B) |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | 16.384 tokens (límite de truncado por defecto del cargador) |
| Tipos de cuantizacion | 8 bits (MLX); existe variante de 4 bits en el mismo repositorio de la comunidad |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX) |
| Libreria | mlx (mlx-vlm >= 0.8.4, < 0.9) |
| Pipeline | zero-shot-classification |
| Tamano del repositorio | 60,1 GB |
| Modelo base | Cloudflare/clef-2 |

## Arquitectura y entrenamiento

Clef-2 se construye sobre el backbone Qwen4-35B-A3B, un transformer de mezcla de expertos con unos 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Sobre ese backbone, Cloudflare añade una cabeza conjunta de esquema que, en un único forward pass, produce una distribución de probabilidad sobre las opciones permitidas para cada pregunta definida en el esquema de entrada. El modelo no genera texto libre: procesa el estado y el esquema de preguntas y devuelve directamente las respuestas estructuradas.

La model card de esta conversión no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal. La información disponible se limita a la arquitectura del backbone y al comportamiento de la cabeza de decisión. La conversión a MLX en 8 bits ha sido realizada por mlx-community y mantiene la relación con el modelo original Cloudflare/clef-2 como modelo base cuantizado.

## Capacidades

- Clasificación zero-shot con esquemas tipados: preguntas de tipo `choice`, `score` y `noul` (booleano) definidas en JSON.
- Salida estructurada en un único forward pass: devuelve probabilidades por opción en lugar de texto generado.
- Procesamiento multimodal: acepta texto, JSON, imágenes (PIL) y vídeos (arrays de frames) como estado de entrada.
- Evaluación de decisiones y enrutamiento: asignación de departamentos, urgencia, detección de incidencias, etc.
- Soporte de múltiples imágenes o múltiples vídeos en un mismo registro (no ambos simultáneamente).
- API SystemOne compatible con el formato de petición/respuesta de Cloudflare, con servidor local incluido (`/v1/systemone`, `/health`, `/v1/models`).
- Ejecución en Apple Silicon mediante MLX, sin dependencia de PyTorch.
- No es un modelo de chat: no genera texto conversacional ni admite tool calling ni razonamiento multi-paso en el sentido habitual.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y un esquema con preguntas de tipo `choice` (departamento) y `score` (urgencia), y devuelve la probabilidad de cada opción en una sola pasada, lo que permite clasificar y priorizar incidencias sin generar texto.
- Moderación y clasificación de contenido: con preguntas booleanas (`noul`) sobre si un mensaje contiene contenido dañino o fuera de política, el modelo evalúa el estado en milisegundos y devuelve probabilidades calibradas por opción.
- Revisión documental con imágenes: el modelo acepta una imagen (por ejemplo, un recibo o una factura) y preguntas como si el total es legible o si el documento está firmado, devolviendo la probabilidad de cada respuesta.
- Análisis de vídeo para control de calidad: con arrays de frames como entrada, se pueden plantear preguntas de tipo `choice` sobre estado de producto o presencia de defectos en una línea de producción.
- Extracción de campos estructurados desde JSON: dado un estado en JSON y un esquema de preguntas, el modelo asigna probabilidades a cada campo, útil para validación de formularios o pipelines ETL.
- Servidor local de decisiones para prototipado: mediante `clef_mlx.py serve`, se expone un endpoint compatible con SystemOne en `127.0.0.1:8000` para integrar el modelo en aplicaciones existentes sin reescribir clientes.
- Evaluación de incidencias en tiempo real: con latencias de 0,38 s para 1.000 tokens en Apple M5 Max, el modelo es apto para clasificar eventos de monitorización o alertas en flujos casi interactivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversión remite a la model card original de Cloudflare/clef-2 para los resultados de benchmark de Cloudflare, pero no incluye cifras propias.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (variante 8 bits): 61,2 GB de pico para prompts de 1.000 tokens, 61,7 GB para 4.000 tokens y 65,1 GB para 16.000 tokens.
- RAM mínima recomendada: 96 GB en Apple Silicon (macOS limita el uso de GPU a aproximadamente el 70-75 % de la RAM).
- GPU recomendadas: Apple M5 Max con 128 GB de RAM unificada (mediciones oficiales). No se documentan requisitos para GPUs NVIDIA.
- Cabe en GPU consumer: no en GPUs de consumo convencionales; sí en equipos Apple Silicon de gama alta con 96 GB o más. Para equipos con menos memoria, la model card sugiere `clef-2-4bit` (32,4 GB, mínimo 64 GB de RAM) o `clef-flash-4bit` (16 GB).
- Opciones de despliegue: `clef_mlx.py` (cargador propio con cabeza de decisión), servidor local SystemOne (`clef_mlx.py serve`), integración en Python mediante `snapshot_download` y `clef_mlx.load`. No es compatible con `mlx_vlm.generate`, `mlx_lm.generate`, LM Studio ni Ollama para generar texto útil.
- Latencia medida en Apple M5 Max: 0,38 s (1.000 tokens), 1,93 s (4.000 tokens) y 8,04 s (16.000 tokens) con entrada de texto.
- Throughput: una petición a la vez; el servidor procesa las solicitudes de forma secuencial y no admite batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mlx-community/clef-2-8bit | ~35B totales, ~3B activos (MoE) | 16.384 tokens | Apache 2.0 | MLX, Apple Silicon | Variante 8 bits, 60,1 GB, mínimo 96 GB RAM |
| mlx-community/clef-2-4bit | ~35B totales, ~3B activos (MoE) | 16.384 tokens | Apache 2.0 | MLX, Apple Silicon | Variante 4 bits, 32,4 GB, mínimo 64 GB RAM |
| mlx-community/clef-flash-4bit | No disponible | No disponible | Apache 2.0 | MLX, Apple Silicon | Basado en la primera release de Clef, 16 GB |
| Cloudflare/clef-2 | ~35B totales, ~3B activos (MoE) | No disponible | Apache 2.0 | Formato original (no MLX) | Modelo base sin cuantizar |

No se dispone de comparativas con modelos de clasificación zero-shot de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat: `mlx_vlm.generate`, `mlx_lm.generate`, LM Studio y Ollama cargan el backbone pero producen texto sin sentido. Solo `clef_mlx.py` ejecuta la cabeza de decisión.
- Las entradas largas se truncan por defecto: el cargador recorta el estado para que el prompt quepa en 16.384 tokens. Para obtener un error `ContextTooLong` en lugar de truncado, hay que pasar `truncate=False` o aumentar `max_length`.
- Una sola petición por llamada: no hay batching y las solicitudes se procesan secuencialmente.
- No se pueden combinar imágenes y vídeos en un mismo registro; sí varias imágenes o varios vídeos por separado.
- La latencia depende del chip: las cifras publicadas corresponden a un Apple M5 Max; en chips M-series base los prompts largos son varias veces más lentos.
- El servidor local no tiene autenticación y escucha por defecto en `127.0.0.1`; se recomienda no exponerlo sin un proxy delante.
- El servidor no acepta vídeos, solo imágenes (data URLs, base64 o http(s)).
- Los idiomas soportados no están documentados en la información disponible.
- No se documentan sesgos conocidos ni tasas de alucinación; al tratarse de un modelo de decisión con salida probabilística, el riesgo de alucinación en el sentido generativo es bajo, pero la calibración de las probabilidades no está verificada en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base Cloudflare/clef-2 para condiciones adicionales.
- La versión de `mlx-vlm` debe estar en el rango `>=0.8.4,<0.9`; el cargador avisa si se usa una versión menor no probada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/clef-2-8bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Variante 4 bits: https://huggingface.co/mlx-community/clef-2-4bit
- Variante flash 4 bits: https://huggingface.co/mlx-community/clef-flash-4bit
