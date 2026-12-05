# biltiqai/Qwen4-35B-A3B-NVFP4

## Resumen

BiltIQ Qwen4-35B-A3B-NVFP4 es una versión cuantizada en NVFP4 del checkpoint oficial Qwen/Qwen4-35B-A3B, publicada por BiltIQ AI. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE (mezcla de expertos): el nombre comercial indica 35B de parámetros totales y 3B activos, aunque el recuento real de tensores en safetensors asciende a 56.823.261.843 parámetros, una discrepancia que conviene tener en cuenta al planificar el despliegue. La conversión afecta únicamente a los expertos enrutados, que pasan a NVFP4 (formato de 4 bits con escalas de bloque), mientras que el codificador visual, las capas de atención, los expertos compartidos, las tablas de embeddings y los tensores MTP conservan la precisión original.

El interés de esta ficha reside en su orientación a hardware Blackwell de gama workstation, concretamente el NVIDIA GB10 (DGX Spark). Según las mediciones del autor, el checkpoint BF16 consume 66,27 GiB de memoria del modelo en vLLM frente a 23,18 GiB en NVFP4, lo que reduce el proceso en GPU de 70.397 MiB a 26.275 MiB. Esa reducción permite servir el modelo completo en un único dispositivo de memoria unificada de 128 GB sin offload de pesos, manteniendo el throughput de decodificación en torno a 27-28 tokens/s a concurrencia uno.

La relevancia es doble: por un lado, demuestra la viabilidad de cuantizar expertos MoE a 4 bits con pérdida mínima en pruebas cortas de razonamiento aritmético y visión; por otro, publica la receta completa de conversión, validación de tensores y evaluación, lo que facilita la reproducibilidad. La licencia Apache 2.0 del modelo base se mantiene en este derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text), transformer con expertos enrutados y compartidos; tensores MTP presentes |
| Parametros totales | 56.823.261.843 (recuento real en safetensors); el nombre comercial indica 35B |
| Parametros activos | 3B (según denominación del modelo base; no verificado en la información disponible) |
| Longitud de contexto | no disponible (la evaluación se ejecutó con límite de 4.096 tokens y caché KV FP8) |
| Tipos de cuantizacion | NVFP4 en los 40 expertos enrutados; visión, atención, expertos compartidos, embeddings y MTP en precisión original; etiquetado como 8-bit en los tags |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (67,34 GB de datos de tensor; repo de 67,4 GB), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con codificador visual y pipeline image-text-to-text. La arquitectura incluye expertos enrutados (40 capas según la receta de despliegue), expertos compartidos, tablas de embeddings y tensores MTP (multi-token prediction), lo que sugiere decodificación especulativa nativa o soporte para ella. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del checkpoint original.

La aportación de BiltIQ es exclusivamente de cuantización y evaluación, no de entrenamiento. La conversión a NVFP4 se aplicó solo a los expertos enrutados; el resto de componentes se mantiene en la precisión del checkpoint fuente (revisión 849378c8). Las escalas de activación se calibraron con 32 artículos de entrenamiento de CNN/DailyMail, un corpus pequeño y de dominio periodístico que puede no representar bien otros dominios. La validación de tensores cubre el índice completo y 12 reconstrucciones de pesos muestreadas. vLLM selecciona automáticamente FlashInferExperts con pesos y activaciones NVFP4 para las 40 capas de expertos enrutados.

## Capacidades

- Generación de texto y razonamiento aritmético de varios pasos, evaluado con 40 casos de GSM8K en modo greedy y thinking desactivado.
- Comprensión de imágenes: el pipeline image-text-to-text y la conservación del codificador visual permiten tareas como lectura de gráficos de barras (12 casos evaluados) y conteo de objetos en imágenes.
- Corrección de pedidos sobre plantillas repetidas (16 casos), orientada a tareas de extracción y normalización estructurada.
- Soporte de tool calling y function calling: no confirmado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado; la evaluación se hizo con thinking desactivado.
- Capacidades multilingües: no disponibles.
- Modo thinking: el modelo base lo contempla (la evaluación lo desactiva explícitamente), pero no hay detalles sobre su comportamiento.
- Tensores MTP presentes, lo que habilita potencialmente decodificación especulativa en el serving.

## Casos de uso

- Despliegue en DGX Spark o estaciones con GB10: el checkpoint NVFP4 ocupa 23,18 GiB de memoria del modelo en vLLM, por lo que cabe holgadamente en los 128 GB de memoria unificada del dispositivo y deja margen para caché KV y otros procesos, algo imposible con el BF16 de 66,27 GiB.
- Asistencia documental con imágenes: extracción de datos de gráficos, tablas escaneadas y capturas, aprovechando el codificador visual intacto y el pipeline image-text-to-text.
- Normalización de pedidos y registros: los 16 casos de corrección de pedidos con plantillas repetidas muestran un comportamiento estable, adecuado para pipelines de limpieza de datos estructurados.
- Razonamiento aritmético en producción de bajo volumen: con 37/40 aciertos en GSM8K y 27,79 tokens/s de decodificación a concurrencia uno, encaja en asistentes internos o validadores de cálculos, no en servicios de alta concurrencia.
- Prototipado e investigación en cuantización: la receta publicada (manifiesto de origen, captura de activaciones, conversor, código de scoring y configuración de lanzamiento) sirve como referencia para cuantizar otros MoE a NVFP4.
- Evaluación comparativa de precisión: útil para medir el impacto de NVFP4 frente a BF16 en tareas concretas con el mismo hardware y configuración de serving.
- Servicio local con vLLM: el comando de lanzamiento fijado y la imagen ARM64 con ejecución eager permiten reproducir el entorno exacto del autor.

## Benchmarks y rendimiento

Resultados de la suite de 68 prompts del autor (decodificación greedy, thinking desactivado):

| Conjunto de prompts | Casos | Qwen3.8-27B · RTX PRO 6000 | Qwen4 BF16 · GB10 | Qwen4 NVFP4 · GB10 |
|---|---:|---:|---:|---:|
| Aritmética GSM8K | 40 | 37 | 36 | 37 |
| Corrección de pedidos | 16 | 16 | 16 | 16 |
| Gráficos de barras | 12 | 12 | 12 | 12 |
| Total | 68 | 65 | 64 | 65 |

Métricas de inferencia en GB10 (concurrencia uno, nodo compartido durante parte de las pruebas):

| Métrica | Qwen4 BF16 | BiltIQ NVFP4 |
|---|---:|---:|
| Memoria del modelo en vLLM al cargar | 66,27 GiB | 23,18 GiB |
| Memoria del proceso en GPU (nvidia-smi) | 70.397 MiB | 26.275 MiB |
| Mediana de tiempo hasta el primer token | 0,226 s | 0,132 s |
| Mediana de throughput de decodificación | 27,01 tokens/s | 27,79 tokens/s |

El autor advierte que otro modelo se ejecutó en el mismo GB10 durante parte de las pruebas, por lo que las cifras de latencia no demuestran una ventaja aislada de NVFP4. La suite no mide contexto largo, código, tool use ni calidad clínica.

## Requisitos de hardware

- VRAM estimada: 23,18 GiB de memoria del modelo en vLLM con NVFP4; 26.275 MiB de proceso en GPU medidos con nvidia-smi. El BF16 equivalente requiere 66,27 GiB y 70.397 MiB respectivamente.
- GPU recomendadas: NVIDIA GB10 (DGX Spark) es el objetivo declarado y probado. No hay datos de otros aceleradores en la información disponible.
- Cabe en GPU de consumo: no confirmado; el formato NVFP4 requiere soporte de hardware Blackwell, por lo que no es desplegable en GPUs Ampere o Ada sin conversión adicional.
- Opciones de despliegue: vLLM con FlashInferExperts, imagen Qwen4 ARM64 con ejecución eager y el comando de lanzamiento fijado en recipe/launch-example.sh. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 0,132 s hasta el primer token y 27,79 tokens/s de decodificación a concurrencia uno en GB10 compartido.
- Configuración de referencia: caché KV FP8, límite de contexto de 4.096 tokens y offload a disco de los embeddings n-gram.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la suite | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiltIQ Qwen4-35B-A3B-NVFP4 | 56,8B totales (3B activos según nombre) | no disponible (evaluado a 4.096) | 65/68 | Apache 2.0 | Hugging Face, vLLM |
| Qwen4-35B-A3B BF16 (oficial) | 56,8B totales | no disponible | 64/68 | Apache 2.0 | Hugging Face |
| Qwen3.8-27B FP8 | no disponible | no disponible | 65/68 | no disponible | endpoint RTX PRO 6000 del autor |

La comparación con Qwen3.8-27B no es directa: se ejecutó en una RTX PRO 6000 con otra configuración de serving, por lo que las diferencias de un prompt no son concluyentes.

## Limitaciones y advertencias

- La calibración de escalas de activación usó solo 32 artículos de CNN/DailyMail; dominios alejados del periodístico (código, matemáticas avanzadas, texto técnico) pueden degradarse más de lo que refleja la suite.
- La suite de evaluación es pequeña (68 prompts) y de plantillas repetidas; una diferencia de un solo acierto no es estadísticamente significativa.
- No se midieron contexto largo, generación de código, tool use ni calidad clínica; no hay evidencia publicada en esas áreas.
- El recuento real de parámetros (56,8B) no coincide con la denominación comercial 35B-A3B; verificar el tamaño antes de dimensionar infraestructura.
- El modelo requiere hardware Blackwell para NVFP4; en GPUs anteriores habría que reconvertir o usar el checkpoint BF16.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; se heredan los del modelo base, sobre el que no hay datos de alineación publicados aquí.
- En una de las pruebas (conteo de zapatos) el modelo calculó correctamente 120 pero dejó vacío el campo final `####`, lo que sugiere fragilidad en el formato de salida estructurada.
- Las cifras de latencia se tomaron en un nodo compartido con otro modelo en ejecución; no deben usarse como referencia de rendimiento aislado.
- Licencia Apache 2.0 permite uso comercial, pero el derivado debe conservar el aviso de licencia upstream y las atribuciones correspondientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/biltiqai/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión fuente: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Receta de conversión y evaluación: recipe/README.md (en el repositorio del modelo)
- Comando de lanzamiento en vLLM: recipe/launch-example.sh (en el repositorio del modelo)
- Validación de tensores: recipe/weight-validation.json (en el repositorio del modelo)
- Comparación con respuestas de ejemplo: evaluation/prompt-comparison.md (en el repositorio del modelo)
- Salidas emparejadas de los 68 prompts: evaluation/paired-outputs.jsonl (en el repositorio del modelo)
- Licencia de los prompts GSM8K: recipe/GSM8K-LICENSE (en el repositorio del modelo)
