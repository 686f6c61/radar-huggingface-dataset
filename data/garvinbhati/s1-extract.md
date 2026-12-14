# GarvinBhati/s1-extract

## Resumen

s1-extract es un ajuste fino del modelo Qwen3.5-9B (Qwen/Qwen3.5-9B) desarrollado por GarvinBhati, especializado en extracción de información estructurada. El modelo recibe un contexto (documento, correo electrónico o transcripción), una pregunta y un esquema JSON, y devuelve directamente un único objeto JSON que cumple con dicho esquema, sin texto de razonamiento intermedio. Está pensado para tareas de extracción de valores en documentos largos donde la salida debe ser parseable de forma fiable.

El modelo se construyó en un solo día para el reto Interfaze System One Extraction Challenge, organizado por Lossfunk (Bengaluru) el 13 de diciembre de 2026. No es un asistente de propósito general, sino una herramienta de extracción de dominio específico. Parte de la arquitectura Qwen3.5 de 8.953.803.264 parámetros en precisión bf16, con una longitud de contexto configurada de 262.144 tokens (probada hasta unos 127K).

Su relevancia radica en que demuestra cómo un ajuste fino LoRA pequeño (rango 32) sobre un modelo base de 9B puede lograr una precisión de valores del 63,2 % en un conjunto oculto de evaluación, con un formato de salida estrictamente JSON y sin modo de razonamiento, lo que reduce la latencia y facilita la integración en pipelines de extracción automatizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, clase `Qwen3_5ForCausalLM`), solo texto |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens configurados; probado hasta ~127K |
| Tipos de cuantizacion | bf16 (checkpoint publicado); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) mediante LoRA de rango 32 y alpha 64 sobre Qwen3.5-9B. El adaptador se fusionó con los pesos base y el checkpoint se exportó en modo solo texto: se eliminaron el codificador de visión y la cabeza de predicción multi-token del modelo original, quedando 8.953.803.264 parámetros. La arquitectura subyacente es un transformer decoder-only de la familia Qwen3.5, con la plantilla de chat que desactiva el modo de razonamiento (etiquetas think) salvo que la petición incluya `enable_thinking: true`.

El entrenamiento utilizó 2.500 ejemplos sintéticos de extracción: facturas, extractos bancarios, nóminas, correos electrónicos, pedidos, llamadas de soporte y transcripciones de reuniones. Las respuestas del conjunto de entrenamiento se calcularon por código (totales, recuentos, diferencias de fechas) y el modelo se entrenó para responder directamente con el objeto JSON, sin texto de razonamiento. Se aplicó pérdida solo sobre los tokens de respuesta, una época, tasa de aprendizaje 1e-4, batch efectivo de 16 y secuencias de hasta 24K tokens.

## Capacidades

- Extracción de valores estructurados desde documentos largos, correos y transcripciones hacia un esquema JSON proporcionado por el usuario.
- Salida directa en JSON sin razonamiento intermedio, lo que reduce latencia y facilita el parseo.
- Cálculo de valores derivados (totales, recuentos, diferencias de fechas) aprendido de las respuestas generadas por código en el conjunto de entrenamiento.
- Procesamiento de contexto largo, hasta ~127K tokens probados.
- Compatibilidad con endpoints estilo OpenAI a través de vLLM.
- Modo de razonamiento opcional mediante `enable_thinking: true` en la petición.
- No dispone de capacidades de visión ni audio (el codificador de visión fue eliminado en la exportación).
- No se documentan capacidades de tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Extracción de datos de facturas: el modelo recibe el texto de una factura y un esquema JSON con campos como importe total, fecha, emisor y líneas de detalle, y devuelve el objeto JSON relleno. Es adecuado por su entrenamiento específico en facturas y su capacidad de calcular totales.
- Procesamiento de extractos bancarios: se le pasa el texto del extracto y un esquema con saldo, movimientos y fechas; el modelo extrae los valores y calcula diferencias de fechas o sumas de movimientos según el esquema.
- Automatización de nóminas: extracción de salario bruto, retenciones y periodo de una nómina en formato texto hacia un JSON normalizado para su integración en sistemas de RR. HH.
- Triaje de correos electrónicos: dado el cuerpo de un correo y un esquema con remitente, asunto, fecha y acción solicitada, el modelo devuelve el JSON correspondiente para enrutamiento automático.
- Extracción de pedidos y llamadas de soporte: a partir de transcripciones, se extraen números de pedido, importes y estados; útil en pipelines de atención al cliente, aunque es el punto más débil del modelo según sus limitaciones.
- Procesamiento de transcripciones de reuniones: extracción de asistentes, decisiones y fechas de seguimiento hacia un esquema JSON para actas automatizadas, con la advertencia de que las transcripciones largas son el caso con peor rendimiento.
- Integración en pipelines de CI/CD o ETL: al devolver JSON estricto y ejecutarse con vLLM mediante una API compatible con OpenAI, puede insertarse como paso de extracción en flujos de datos automatizados con temperatura 0.

## Benchmarks y rendimiento

| Conjunto | Precisión de valores | Texto / Imagen / Audio | Overall | Tiempo por petición |
|---|---:|---|---:|---:|
| Práctica (130 casos, harness propio, H100) | 60,7 | 80,5 / 61,2 / 43,1 | 74,39 | 2,0 s |
| Conjunto oculto del reto (leaderboard oficial) | 63,2 | 81,9 / 66,4 / 33,3 | 74,33 | 13,1 s |

Puntuación oficial del reto (90 % Overall + 10 % velocidad): 72,55. Una petición de ~127K tokens tarda aproximadamente 11,0 s en una RTX PRO 6000. Las mediciones de práctica se realizaron con vLLM 0.35, temperatura 0, `max_tokens` 2048, razonamiento desactivado y una petición a la vez en una RTX PRO 6000 salvo que se indique lo contrario. El conjunto de práctica es más fácil que el oculto, especialmente en llamadas y reuniones.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18 GB solo para pesos (8.953.803.264 parámetros × 2 bytes), más overhead de contexto KV; con contexto largo la demanda crece de forma significativa.
- GPU recomendadas: H100, RTX PRO 6000 (usadas en las mediciones del autor), A100 80 GB para contextos largos.
- En GPU de consumo: cabe en tarjetas con 24 GB o más (por ejemplo RTX 4090) para contextos moderados en bf16; para contextos de ~127K se necesita más memoria o cuantización, que no está documentada por el autor.
- Opciones de despliegue: vLLM (recomendado por el autor, comando `vllm serve GarvinBhati/s1-extract --max-model-len 131072`), con API compatible con OpenAI; también es compatible con transformers.
- Latencia y throughput: 2,0 s por petición en el conjunto de práctica (H100) y 13,1 s en el conjunto oculto; ~11,0 s para una petición de ~127K tokens en RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| s1-extract (este modelo) | 8,95B | 262.144 configurados; ~127K probados | Extracción JSON especializada | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | No disponible | Asistente general | No disponible | Hugging Face |
| Alternativas de extracción estructurada de propósito general | No disponible | No disponible | Extracción genérica | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo construido en un día para un reto concreto; no es un asistente de propósito general y su uso fuera de la extracción estructurada no está validado.
- Rendimiento más débil en transcripciones largas de llamadas y reuniones (precisión de audio del 43,1 % en práctica y 33,3 % en el conjunto oculto).
- Riesgo de errores en valores calculados (totales, recuentos, diferencias de fechas) y en la completitud de arrays; el autor recomienda verificarlos antes de confiar en la salida.
- Contextos probados solo hasta ~127K tokens; entradas más largas no están validadas.
- No se documentan sesgos conocidos ni limitaciones idiomáticas; los idiomas soportados figuran como no disponibles.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantías del autor sobre el rendimiento en producción.
- Alucinación posible en campos del esquema no presentes en el contexto; usar temperatura 0 y validar el JSON contra el esquema en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GarvinBhati/s1-extract
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de práctica: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
- Evaluador SOB: https://github.com/InterfazeAI/sob
