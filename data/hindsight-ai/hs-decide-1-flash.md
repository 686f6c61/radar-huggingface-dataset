# hindsight-ai/hs-decide-1-flash

## Resumen

hs-decide-1-flash es un modelo de decisión de 0,8B parámetros desarrollado por hindsight-ai sobre el modelo base Qwen/Qwen3.5-0.8B. A diferencia de un modelo generativo convencional, no produce texto: recibe un estado (en texto e imágenes) junto con una o varias preguntas tipadas sobre ese estado y devuelve, en un único forward pass, una probabilidad para cada opción de respuesta junto con una medida de confianza. Está diseñado específicamente para el sistema Hindsight, una infraestructura de memoria para agentes.

El modelo cubre tres tipos de pregunta: `choice` (elegir entre 2 y 255 opciones), `score` (puntuar en 2 a 10 niveles ordenados) y `noul` (sí o no). Admite múltiples preguntas por petición, todas respondidas en la misma pasada, y acepta imágenes (fotos, capturas de pantalla, páginas) tanto en el estado como en las instrucciones o las opciones. Está entrenado para peticiones de hasta 131.072 tokens y soporta ocho idiomas: inglés, español, francés, alemán, portugués, japonés, coreano y chino.

Su relevancia radica en que sustituye la generación de texto por clasificación probabilística directa en tareas de decisión dentro de pipelines de agentes (selección de documentos, reranking, verificación de hechos, enrutamiento), lo que reduce latencia y coste frente a invocar un LLM generativo para cada decisión. Se distribuye con licencia Apache 2.0 y con un paquete de servicio propio que soporta vLLM, MLX y Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-0.8B), modelo de decisión con cabeza de clasificación probabilística |
| Parametros totales | 852.985.920 (0,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens por petición (entrenado) |
| Tipos de cuantizacion | bfloat16 nativo; fp8 en vLLM (aproximadamente 20% más de peticiones por segundo); 8 bits en MLX (`--bits 8`) |
| Idiomas soportados | en, es, fr, de, pt, ja, ko, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); el paquete de servicio soporta vLLM, MLX y Transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de 0,8B parámetros, y se ajusta como modelo de decisión con pipeline `text-classification`. La salida no es texto generado: en una sola pasada hacia adelante calcula la distribución de probabilidad sobre las opciones de cada pregunta tipada (`choice`, `score`, `noul`) y una confianza asociada. El modelo es multimodal de entrada (image-text-to-text): acepta imágenes en el estado, en las instrucciones y en las opciones, referenciadas por nombre dentro de la petición.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se indica que está entrenado para peticiones de hasta 131.072 tokens y para los ocho idiomas listados. La model card menciona una evaluación comparativa frente al checkpoint anterior (hs-decide-1-flash-1103) y frente a otros modelos de decisión de 0,8B, pero los resultados se presentan únicamente como imágenes (`assets/results.png` y `assets/other-decision-models.png`), sin cifras en texto.

## Capacidades

- Decisión tipada con probabilidades: responde preguntas `choice` (2 a 255 opciones), `score` (2 a 10 niveles ordenados) y `noul` (sí/no), devolviendo probabilidad por opción y confianza.
- Múltiples preguntas por petición: todas las preguntas sobre un mismo estado se resuelven en un único forward pass.
- Entrada multimodal: procesa fotos, capturas de pantalla e imágenes de páginas en el estado, las instrucciones o las opciones.
- Contexto largo: peticiones de hasta 131.072 tokens; las peticiones que lo exceden devuelven un error 400 con `error_type: max_tokens_exceeded`.
- Multilingüe: inglés, español, francés, alemán, portugués, japonés, coreano y chino.
- Sin generación de texto: `output_tokens` es 0 en las respuestas, lo que elimina el coste de decodificación autoregresiva.
- Servicio con API HTTP: endpoint `POST /v1/systemone` mediante el comando `hindsight-decision serve`, con motores vLLM, MLX y Transformers.
- Integración con agentes: pensado para memoria de agentes (etiqueta `agent-memory`) y reranking dentro del sistema Hindsight.

## Casos de uso

- Reranking de documentos recuperados: dado un query y un conjunto de documentos, se formula una pregunta `score` por documento con criterios ordenados ("sobre otra cosa", "mismo tema sin ayuda", "ayuda", "responde") y se ordenan por la puntuación esperada. El ejemplo de la model card muestra exactamente este patrón.
- Selección de la versión vigente de un dato: ante documentos contradictorios (por ejemplo, una fecha de evento actualizada), una pregunta `choice` entre los identificadores de documento devuelve la distribución de probabilidad y permite elegir la fuente más reciente.
- Enrutamiento de tickets de soporte: una pregunta `noul` o `choice` sobre el texto del ticket clasifica el problema (facturación, técnico, cuenta) sin generar texto, con latencia mínima y coste bajo por petición.
- Verificación de hechos en pipelines de agentes: preguntas `noul` del tipo "¿cambió la fecha?" o "¿el documento contradice la afirmación?" permiten validar estados intermedios antes de que el agente actúe.
- Extracción de decisiones sobre capturas de pantalla: al aceptar imágenes en el estado y en las opciones, puede evaluar interfaces, páginas escaneadas o screenshots para decidir qué elemento o documento es relevante.
- Memoria de agentes a largo plazo: con 131.072 tokens de contexto, puede evaluar un historial extenso de conversación o un bloque grande de documentos en una sola petición para decidir qué recuerdos son pertinentes.
- Moderación y clasificación por niveles: las preguntas `score` con hasta 10 niveles permiten graduar severidad o relevancia en lugar de usar umbrales binarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye comparaciones frente al checkpoint 11/03 y frente a otros modelos de decisión de 0,8B, pero únicamente como imágenes sin cifras textuales.

## Requisitos de hardware

- VRAM estimada: con 852.985.920 parámetros en bfloat16, los pesos ocupan aproximadamente 1,7 GB; el repositorio completo ocupa 3,2 GB. La VRAM total depende de la longitud de la petición (hasta 131.072 tokens de contexto) y del motor.
- GPU recomendadas: cualquier GPU CUDA compatible con vLLM (el autor cita vLLM 0.34.0); por el tamaño del modelo, cabe holgadamente en A100, H100 y GPUs de consumo con suficiente memoria para el contexto usado.
- GPU de consumo: sí, es viable en GPUs consumer; el modelo es de 0,8B y en bfloat16 ocupa menos de 2 GB de pesos, aunque el contexto largo incrementa el uso de memoria KV.
- Apple silicon: soporte nativo vía MLX (macOS 14 o posterior, Python 3.12 arm64), con opción `--bits 8` para capas lineales a 8 bits.
- CPU: soportado mediante Transformers con PyTorch; el servidor Transformers atiende una petición a la vez.
- Opciones de despliegue: vLLM (con `--quantization fp8` para aproximadamente un 20% más de peticiones por segundo), MLX y Transformers, todos mediante `hindsight-decision serve`; flags adicionales como `--api-key`, `--gpu-memory-utilization` o `--max-request-tokens`.
- Latencia y throughput: no disponible en cifras concretas; el autor solo indica la mejora relativa de aproximadamente 20% en peticiones por segundo con fp8 en vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hs-decide-1-flash | 0,8B | 131.072 tokens | Modelo de decisión multimodal con probabilidades | Apache 2.0 | Hugging Face, vLLM, MLX, Transformers |
| hs-decide-1-flash-1103 (checkpoint anterior) | 0,8B | no disponible | Modelo de decisión | Apache 2.0 | Hugging Face (revisión `1103`) |
| Qwen/Qwen3.5-0.8B (modelo base) | 0,8B | no disponible | LLM generativo multimodal | no disponible | Hugging Face |
| Otros modelos de decisión de 0,8B | 0,8B | no disponible | Modelo de decisión | no disponible | citados en la model card sin identificar |

La model card menciona una comparación frente a "otros modelos de decisión de 0,8B", pero no los identifica por nombre ni ofrece cifras en texto, por lo que no es posible detallar sus especificaciones.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre; solo responde a preguntas tipadas con opciones predefinidas. No sirve para tareas de generación, resumen o diálogo abierto.
- Límite estricto de contexto: las peticiones de más de 131.072 tokens se rechazan con error 400 (`max_tokens_exceeded`); el servidor Transformers y MLX atienden una petición a la vez, y el autor recomienda bajar `--max-request-tokens` si hay timeouts.
- Riesgo de calibración: las probabilidades y la confianza son estimaciones del modelo; en el ejemplo de la model card, la respuesta `choice` devuelve confianza 0,19 con probabilidades 0,59/0,41, lo que indica que la confianza no debe interpretarse como certeza.
- Sesgos: no se documentan sesgos específicos en la información disponible; al derivar de Qwen3.5-0.8B, puede heredar los sesgos del modelo base y de sus datos de entrenamiento.
- Idiomas: solo se garantizan los ocho idiomas listados; el rendimiento en otros idiomas no está documentado.
- Licencia: Apache 2.0 permite uso comercial, pero la información disponible no detalla obligaciones adicionales ni condiciones del modelo base más allá de la licencia declarada.
- Dependencia del ecosistema Hindsight: el flujo de uso está diseñado en torno al sistema Hindsight y a su paquete `serving/`; la integración con otros stacks requiere adaptar el endpoint `POST /v1/systemone`.
- Versión: la model card describe el checkpoint hs-decide-1-flash-1127; resultados y comportamiento pueden diferir del checkpoint anterior `1103`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hindsight-ai/hs-decide-1-flash
- Repositorio de Hindsight: https://github.com/vectorize-io/hindsight
- PyTorch (instalación): https://pytorch.org/get-started/locally/
- Checkpoint anterior: https://huggingface.co/hindsight-ai/hs-decide-1-flash (revisión `1103`)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
