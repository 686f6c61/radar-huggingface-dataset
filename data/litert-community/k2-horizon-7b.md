# litert-community/K2-Horizon-7B

## Resumen

K2-Horizon-7B LiteRT-LM es una distribución cuantizada del modelo base IFM/K2-Horizon-7B, empaquetada en un único archivo `.litertlm` por la comunidad litert-community para su uso con LiteRT-LM, el runtime de inferencia de Google AI Edge. El modelo original es un transformer de 7.000 millones de parámetros con un contexto de 524.288 tokens y un modo de razonamiento explícito ("thinking") previo a la respuesta. Esta versión reduce el contexto a 4.096 tokens y aplica cuantización int4/int8 para permitir la ejecución en GPU de Apple Silicon (vía WebGPU/Metal) o en CPU x86-64 bajo Linux.

La relevancia de esta ficha radica en que LiteRT-LM es una alternativa ligera a runtimes como llama.cpp o vLLM, orientada a despliegue en dispositivos Apple y entornos de escritorio sin GPU dedicada. El archivo pesa 6,66 GB y no está pensado para móviles, según las pruebas del autor. La licencia Apache 2.0 facilita su integración comercial, aunque con las limitaciones técnicas que se detallan más abajo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base IFM/K2-Horizon-7B) |
| Parámetros totales | 7.000 millones (7B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens en este archivo (el checkpoint original soporta 524.288) |
| Tipos de cuantización | int4 e int8 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (archivo único LiteRT-LM; el base usa safetensors) |

## Arquitectura y entrenamiento

El modelo base IFM/K2-Horizon-7B es un transformer de 7B parámetros con un mecanismo de razonamiento explícito: antes de emitir la respuesta, genera un bloque de "pensamiento" en un canal separado (etiquetas think). El checkpoint original soporta un contexto de 524.288 tokens y recomienda al menos 32.768 tokens de salida para no truncar el razonamiento. No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO.

La versión LiteRT-LM aplica cuantización int4/int8 y empaqueta los pesos en un único archivo `.litertlm` de 6.659.506.176 bytes (SHA-256 `5f3d424d79a2f8f7107a1646aa6f911ab530d3f1aba4e42733765b4548e46d6a`). El runtime LiteRT-LM 0.21.0 ejecuta la GPU de Apple Silicon a través de WebGPU sobre Metal. En conversaciones multi-turno, la opción `filter_channel_content_from_kv_cache` elimina el bloque de pensamiento del KV cache tras cada respuesta, rebobinando la caché y rehaciendo el prefill sin el pensamiento (por defecto en segundo plano).

## Capacidades

- Generación de texto en inglés con razonamiento previo (modo thinking) en un canal separado.
- Razonamiento aritmético y resolución de problemas de varios pasos (verificado en GSM8K).
- Conversaciones multi-turno con memoria del contexto dentro de la ventana de 4.096 tokens.
- Capacidad de cálculo con pasos intermedios explícitos (el ejemplo de la model card muestra el cálculo de una duración de viaje).
- No soporta tool calling ni function calling: la plantilla de chat del archivo rechaza herramientas.
- No dispone de capacidades de visión, audio ni multimodalidad.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Asistente de razonamiento en escritorio Linux: ejecutar el modelo en CPU x86-64 con LiteRT-LM para resolver problemas matemáticos y de lógica en local, sin GPU dedicada, aprovechando el modo thinking para trazar los pasos.
- Inferencia local en Mac con Apple Silicon: usar la GPU vía WebGPU/Metal para obtener respuestas razonadas en aplicaciones de escritorio, con 4.096 tokens de contexto suficientes para preguntas y respuestas de longitud media.
- Prototipado de agentes de razonamiento: integrar el modelo en un pipeline Python con `litert_lm.Engine` para experimentar con cadenas de pensamiento, teniendo en cuenta que no hay soporte de herramientas.
- Evaluación de cuantización: comparar el rendimiento de esta versión int4/int8 frente al checkpoint original en float32 usando GSM8K o WikiText-2, como hace la propia model card.
- Educación y demostraciones: mostrar en local cómo un modelo de 7B razona antes de responder, con la opción `--show-thought` para inspeccionar el pensamiento.
- Procesamiento de documentos cortos en inglés: resúmenes o extracción de información de textos que quepan en 4.096 tokens, con verificación manual de hechos dada la tasa de errores observada en respuestas largas.
- Chat multi-turno de alcance limitado: conversaciones de tres turnos o menos donde el modelo recuerde preguntas anteriores, siempre que el total no supere los 4.096 tokens.

## Benchmarks y rendimiento

Resultados publicados en la model card (GSM8K, primeras 100 preguntas del test, razonamiento de bajo esfuerzo, decodificación greedy):

| Ejecución | Aciertos |
|---|---|
| Este archivo, GPU Apple M4 Max, LiteRT-LM 0.20.1 y 0.21.0 | 96 / 100 |
| Este archivo, CPU Linux x86-64, LiteRT-LM 0.20.1 | 93 / 100 |
| Checkpoint original en float32, Transformers en CPU | 93 / 100 |

Perplejidad en WikiText-2 (32 ventanas de 512 tokens, Transformers float32 en CPU con pesos de este archivo desquantizados): 14,734, frente a 13,854 con los pesos originales.

El autor indica que ninguna de las tres ejecuciones difiere significativamente del checkpoint original (test de signos exacto bilateral: p = 0,25 para las ejecuciones en GPU, p = 1 para la de CPU), aunque 100 preguntas no permiten descartar una pérdida pequeña.

## Requisitos de hardware

- VRAM/RAM: el archivo ocupa 6,66 GB; con LiteRT-LM 0.20.1 el proceso consumió más memoria que el tamaño del archivo en ambas máquinas probadas. No se probó en equipos con 16 GB de memoria o menos.
- GPU recomendadas: GPU de Apple M4 Max con macOS 27.0 (probado con LiteRT-LM 0.20.1 y 0.21.0). No se probó en GPU bajo Linux.
- CPU: Linux x86-64 (probado con LiteRT-LM 0.20.1 y 0.21.0). No se probó en CPU de Mac ni en Windows.
- Móviles: no probado; el archivo (6,66 GB) supera el mayor archivo ejecutado en los teléfonos Android de prueba. Tampoco se probó en iPhone.
- Despliegue: LiteRT-LM 0.21.0 (requiere Python 3.11 o superior; probado con Python 3.14 en Mac y 3.12 en Linux) mediante `pip install litert-lm==0.21.0 huggingface_hub` y descarga con `hf download`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia de categoría, el checkpoint original IFM/K2-Horizon-7B ofrece 524.288 tokens de contexto frente a los 4.096 de esta versión, y el archivo LiteRT-LM añade cuantización int4/int8 y compatibilidad con el runtime de Google AI Edge a costa de reducir el contexto.

## Limitaciones y advertencias

- Contexto reducido: el archivo limita la entrada y la respuesta a 4.096 tokens compartidos; una entrada de 7.514 tokens provoca el error `RESOURCE_EXHAUSTED`. Tras ese error hay que iniciar una conversación nueva y mantener la entrada muy por debajo de 4.096 tokens.
- Pensamiento truncado: el bloque de pensamiento cuenta dentro de `max_output_tokens` (2.048 en el script de ejemplo), mientras que la model card original pide al menos 32.768 tokens de salida para no cortar el razonamiento.
- Alucinaciones en respuestas largas: una respuesta de 3.207 caracteres sobre puentes colgantes contenía hechos incorrectos, algunos presentes también en el checkpoint original. Conviene verificar los hechos en respuestas extensas.
- Sin tool calling: la plantilla de chat del archivo rechaza herramientas, lo que impide su uso en pipelines de agentes con function calling.
- Solo inglés: el modelo está etiquetado únicamente para inglés.
- Memoria: el proceso puede superar los 6,66 GB del archivo; no se recomienda en equipos de 16 GB o menos.
- Plataformas no verificadas: no se probó en CPU de Mac, Windows, GPU bajo Linux ni teléfonos.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones técnicas anteriores deben tenerse en cuenta en producción.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/K2-Horizon-7B
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
