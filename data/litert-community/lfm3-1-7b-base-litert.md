# litert-community/LFM3-1.7B-Base-LiteRT

## Resumen

LFM3-1.7B-Base-LiteRT es una conversión al formato LiteRT-LM del checkpoint preentrenado LiquidAI/LFM3-1.7B-Base, publicada por la comunidad litert-community. El modelo original lo desarrolla Liquid AI y emplea una arquitectura híbrida de 1,73 mil millones de parámetros distribuidos en 24 capas: 13 convoluciones cortas con compuerta, 5 capas de atención de ventana deslizante y 6 capas de atención global. El vocabulario es de 128.000 tokens y cubre 16 idiomas. Esta conversión empaqueta los pesos en archivos `.litertlm` (TFLite con pesos externos) para ejecución en dispositivo, con variantes en int8 e int4 mixto y cachés KV de 2.048 o 4.096 tokens.

El propósito de esta ficha es evaluar el modelo como pieza de inferencia en el borde (edge). Liquid AI desaconseja el checkpoint base para chat, tool calling o agentes y lo orienta a fine-tuning intensivo (asistentes de dominio, datos propietarios, nuevos métodos de post-entrenamiento). Los archivos de esta conversión ejecutan el modelo base en dispositivo para continuación de texto y prompts few-shot.

La relevancia actual radica en la disponibilidad de un modelo de 1,7B con contexto de 2.048-4.096 tokens y pesos de 1,44-1,80 GB que corre en un Galaxy S26 a 32,4-32,6 tokens/s en GPU y 31-35 tokens/s en CPU. Es una opción concreta para prototipado de modelos pequeños en móvil, no para producción conversacional sin post-entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas (13 convoluciones cortas con compuerta, 5 atención de ventana deslizante, 6 atención global) |
| Parametros totales | 1,73 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 o 4.096 tokens según archivo (caché KV `ekv2048` / `ekv4096`) |
| Tipos de cuantizacion | int8 por canal (todos los pesos); int4 mixto (proyecciones gate y up del MLP en int4 por bloques de 32 pesos, resto en int8 por canal) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16) |
| Licencia | lfm1.0 (denominada "other" en Hugging Face) |
| Formato de pesos | `.litertlm` (TFLite con sección TFLiteWeights externa) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido de 24 capas que combina 13 convoluciones cortas con compuerta, 5 capas de atención de ventana deslizante y 6 capas de atención global. Esta mezcla reduce el coste computacional de la atención en secuencias largas y está pensada para despliegue en dispositivo. El vocabulario de 128.000 tokens y la cobertura de 16 idiomas proceden del modelo original de Liquid AI. La model card de esta conversión no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no se incluyen en la información disponible.

La innovación de esta publicación no está en el entrenamiento sino en el empaquetado: conversión con litert-torch (commit f61d0b7) y litert-lm-builder 0.18.1, y reempaquetado con litert-lm-builder 0.18.0 para colocar los pesos en una sección TFLiteWeights. Cada archivo incluye firmas de prefill de 1.024, 256, 64, 16, 4 y 1 tokens, el `tokenizer.json` del repositorio fuente byte a byte, la plantilla de chat de LFM3-1.7B con las ediciones descritas en las notas de conversión y un canal de pensamiento con etiquetas think. Los archivos no declaran sampler ni tipo de activación: LiteRT-LM elige el token más probable en cada paso y, en GPU, ejecuta activaciones fp16.

## Capacidades

- Continuación de texto: es la función principal del checkpoint base; escribe hasta agotar el contexto configurado con `--max-num-tokens`.
- Prompts few-shot: admite ejemplos resueltos y una pregunta nueva en un mismo texto, con corte de la respuesta en el siguiente delimitador (por ejemplo `\nQuestion:`).
- Generación multilingüe en 16 idiomas: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl.
- Canal de pensamiento con etiquetas think, activado por defecto en la plantilla de chat; se desactiva con `ThinkingConfig(enable_thinking=False)`.
- Plantilla de chat compatible con `engine.create_conversation()`, aunque el modelo base no está recomendado para chat.
- Soporte de tool calling / function calling: no disponible en este checkpoint base; Liquid AI remite a LFM3-1.7B para esa función.
- Soporte de agentes y razonamiento multi-paso: no disponible en este checkpoint base.
- Visión y audio: no disponibles.

## Casos de uso

- Prototipado de continuación de texto en móvil: cargar el archivo `mixed_int4_ekv2048` (1,44 GB) en un dispositivo Android con LiteRT-LM y generar hasta 256 tokens con `--no-template`, útil para validar la latencia real antes de invertir en un modelo mayor.
- Evaluación de arquitecturas híbridas en el borde: usar el modelo para medir el equilibrio entre convoluciones cortas y atención en hardware móvil, comparando los perfiles CPU y GPU del Galaxy S26 (752,2 frente a 329,6 tokens/s de prefill en int8 y mixed int4 respectivamente).
- Base para fine-tuning de dominio: partir de los pesos originales de LiquidAI/LFM3-1.7B-Base para adaptar el modelo a un vocabulario o dominio propietario, y después reconvertir a LiteRT-LM con litert-torch.
- Clasificación y extracción con few-shot: construir prompts con pares `Question: …\nAnswer: …` para tareas de etiquetado o extracción de entidades en los 16 idiomas soportados, cortando la salida en el siguiente delimitador.
- Investigación sobre cuantización: comparar int8 (98 % de acuerdo en el token superior, 72,3/100 en GSM8K) con int4 mixto (93 % y 69,0/100) para estudiar la degradación de precisión en modelos pequeños.
- Demostraciones educativas de LLM en dispositivo: ejecutar el modelo desde Python con `litert_lm.Engine` y `Backend.CPU(thread_count=4)` en portátiles o placas sin GPU dedicada, con un consumo de memoria de 1,44-1,80 GB.
- Pruebas de generación de texto en entornos sin conectividad: desplegar el archivo `ekv2048` en un dispositivo con LiteRT-LM 0.19.1 y backend CPU para tareas de autocompletado o redacción asistida offline.

## Benchmarks y rendimiento

Los datos disponibles son de precisión y velocidad, no de benchmarks estándar de conocimiento.

| Metrica | int8 | int4 mixto | Fuente / nota |
|---|---|---|---|
| Acuerdo en el token superior con el modelo fuente | 98 % | 93 % | Archivos anteriores de la conversión |
| GSM8K (aciertos sobre 100) | 72,3 | 69,0 | Modelo fuente en bfloat16: 69 |
| Decodificación en GPU Galaxy S26 (tokens/s) | 28,61 | 32,48 (32,40-32,63 en cuatro ejecuciones) | LiteRT-LM 0.19.1, prefill de 1.024 tokens |
| Prefill en CPU Galaxy S26 (tokens/s) | 752,2 | 329,6 | Archivos anteriores |
| Primer token tras prefill de 1.024 en CPU | 1,39 s | 3,16 s | Archivos anteriores |
| Decodificación en CPU Galaxy S26 (tokens/s) | 31,13 | 35,11 | Archivos anteriores |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 1,44 GB para los archivos mixed int4 y 1,80 GB para los int8, más el espacio de la caché KV (2.048 o 4.096 tokens).
- GPU recomendadas: no se especifican modelos de escritorio; la referencia medida es la GPU de un Galaxy S26.
- Cabe en GPU de consumo: sí, por tamaño, aunque no hay mediciones publicadas en RTX 4090, A100 o H100.
- Despliegue: LiteRT-LM 0.19.1 (CLI `litert-lm run` y API Python `litert_lm.Engine`), con backend GPU o CPU (`Backend.CPU(thread_count=4)`).
- Latencia y throughput: 32,40-32,63 tokens/s en GPU de Galaxy S26 tras prefill de 1.024 tokens; 35,11 tokens/s en CPU con mixed int4 y 31,13 con int8; prefill de 752,2 tokens/s (int8) y 329,6 (mixed int4) en CPU.
- El archivo `ekv4096` decodifica más lento que `ekv2048` en el Galaxy S26; conviene elegir `ekv2048` si 2.048 tokens bastan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Base-LiteRT (esta ficha) | 1,73B | 2.048 / 4.096 | lfm1.0 | LiteRT-LM, 787 descargas | Base, solo continuación y few-shot |
| LFM3-1.7B-LiteRT | 1,73B | no disponible | lfm1.0 | LiteRT-LM (litert-community) | Versión post-entrenada para chat, tool calling y agentes |
| LiquidAI/LFM3-1.7B-Base | 1,73B | no disponible | lfm1.0 | Pesos originales (safetensors) | Checkpoint fuente en bfloat16, GSM8K 69/100 |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint base no está recomendado por Liquid AI para chat, tool calling ni agentes; para esas funciones remite a LFM3-1.7B.
- Un modelo base rara vez termina un texto por sí mismo: escribe hasta llenar el contexto de `--max-num-tokens`, lo que puede generar salidas largas no deseadas.
- Riesgo de alucinación y de contenido no verificado inherente a un modelo preentrenado sin post-entrenamiento.
- Contexto limitado a 2.048 o 4.096 tokens según archivo; no hay ventana mayor disponible en esta conversión.
- Degradación de precisión en int4 mixto frente a int8 (93 % frente a 98 % de acuerdo en el token superior; 69,0 frente a 72,3 en GSM8K).
- Licencia lfm1.0: es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial; la model card no detalla las restricciones.
- Los archivos no declaran sampler ni tipo de activación; el comportamiento de muestreo queda fijado por LiteRT-LM (token más probable en cada paso).
- Una instancia de `Engine` por texto: la API advierte de esta limitación en el código de ejemplo.
- El rendimiento medido corresponde a un Galaxy S26 con LiteRT-LM 0.19.1; no hay datos de otros dispositivos y la velocidad sigue en ajuste según el autor.
- El repositorio ocupa 21,4 GB aunque cada archivo individual pesa 1,44-1,80 GB; conviene descargar solo el archivo necesario con `hf download`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM3-1.7B-Base-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Versión post-entrenada para chat: https://huggingface.co/LiquidAI/LFM3-1.7B
- Archivos LiteRT-LM de la versión post-entrenada: https://huggingface.co/litert-community/LFM3-1.7B-LiteRT
- Licencia: https://huggingface.co/litert-community/LFM3-1.7B-Base-LiteRT/blob/main/LICENSE
