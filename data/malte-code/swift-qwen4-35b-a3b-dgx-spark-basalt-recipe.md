# Malte-Code/Swift-Qwen4-35B-A3B-DGX-Spark-Basalt-recipe

## Resumen

Swift-Qwen4-35B-A3B-DGX-Spark-Basalt-recipe es una receta de despliegue (no un modelo con pesos propios) publicada por el usuario Malte-Code para la pila de software ai-stack, que configura el modelo base ukisai/Swift-Qwen4-35B-A3B-Basalt sobre hardware NVIDIA DGX Spark (GB10, 128 GB). El repositorio contiene únicamente configuración, scripts de instalación y mediciones de rendimiento; los pesos se referencian desde el repositorio del modelo base con revisión fijada.

El objetivo de la receta es ofrecer un agente de programación rápido con entrada de imágenes, hasta 15 peticiones en paralelo y una caché de conversación en RAM, mediante cuantización NVFP4, caché KV en INT8 y decodificación especulativa. La relevancia actual radica en que documenta con detalle el rendimiento real de un modelo MoE de 35B parámetros totales (A3B, es decir, aproximadamente 3B activos) en un nodo GB10, incluyendo más de 16.000 peticiones medidas durante casi siete días de uso continuado.

La ficha describe la receta, sus requisitos y los datos publicados por el autor. Los detalles de arquitectura interna, datos de entrenamiento y benchmarks académicos del modelo base no se incluyen en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre indica MoE con ~3B parámetros activos; no se detalla en la model card) |
| Parametros totales | 35B (según el nombre del modelo) |
| Parametros activos | ~3B (A3B, según el nombre del modelo) |
| Longitud de contexto | Hasta 256k tokens documentados en las mediciones |
| Tipos de cuantizacion | NVFP4 para pesos, KV cache en INT8 (según el identificador de la receta) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (tanto para la receta como para los pesos referenciados) |
| Formato de pesos | No disponible (la receta no aloja pesos; se referencian desde el modelo base) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base (tipo de transformer, mecanismos de atención, composición del dataset ni si hubo RLHF o DPO). El identificador del modelo (Qwen4-35B-A3B) sugiere una arquitectura Mixture of Experts con 35B parámetros totales y aproximadamente 3B activos, pero esto no se confirma en la documentación proporcionada.

La contribución técnica de esta receta se centra en la optimización del despliegue: cuantización NVFP4 de los pesos, caché KV en INT8, decodificación especulativa (con una tasa de aceptación del 71 % de los tokens redactados), y una caché de conversación en RAM de 32 GiB que permite reutilizar hasta el 87 % de los tokens de prompt en uso general y el 94 % en sesiones de agente. Las mediciones se realizaron con el motor Basalt sobre una imagen basalt-local:v0.7.3-fc721dec en un nodo GB10 con 128 GB de memoria.

## Capacidades

- Generación de texto y razonamiento en el contexto de tareas de programación y agentes.
- Entrada de imágenes (el autor lo describe como "coding agent with image input").
- Soporte de herramientas (tools) para tareas de agente, con sesiones multi-turno.
- Hasta 15 peticiones en paralelo con rendimiento agregado documentado.
- Caché de conversación en RAM que acelera los turnos de seguimiento en sesiones de agente.
- Contexto largo: hasta 256k tokens con velocidad de decodificación de 72,8 tok/s.
- Modo de razonamiento configurable (el autor menciona "thinking effort" como parámetro del servidor).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agente de programación interactivo: el modelo ejecuta tareas de codificación con herramientas en un flujo multi-turno, con un tiempo medio hasta la solución de 32,7 segundos en tareas pequeñas y un tiempo hasta el primer token de 0,49 segundos en turnos de seguimiento gracias a la caché.
- Asistente de código en IDE: con 94,6 tok/s en un flujo individual y arranque de 0,36 s para prompts nuevos de menos de 1k tokens, es adecuado para autocompletado y refactorización interactiva.
- Procesamiento de repositorios grandes: el contexto de hasta 256k tokens permite analizar bases de código extensas y mantener conversaciones sobre ellas sin truncar.
- Servicio concurrente para equipos pequeños: con 8 peticiones simultáneas mantiene 222–295 tok/s totales, suficiente para un grupo de desarrolladores compartiendo un único nodo GB10.
- Análisis de capturas y diagramas: la entrada de imágenes permite incorporar pantallazos de errores, esquemas de arquitectura o interfaces en el flujo de trabajo del agente.
- Tareas de fondo y trabajos programados: el autor documenta uso en agentes y trabajos en segundo plano durante casi siete días con 16.000 peticiones completadas.
- Evaluación de modelos en contexto largo: útil para investigadores que necesitan medir comportamiento con prompts de 128k–256k tokens en hardware local.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en DGX Spark (GB10, 128 GB), 2026-12-21/22, con la configuración exacta de la receta:

| Métrica | Valor |
|---|---|
| Tokens/s, 1 petición (prompt 8k) | 86,5 |
| Tokens/s, 8 peticiones (total, prompt 8k) | 295 |
| Time to first token, prompt frío 8k | 1,14 s |
| Tarea de agente, tiempo hasta la solución | 32,7 s |
| Prompt 32k, 1 petición | 79,9 tok/s |
| Prompt 32k, 8 peticiones (total) | 178 tok/s |
| Prompt 32k, 15 peticiones (total) | 256 tok/s |
| TTFT, prompt 32k sin caché | 4,6 s |
| TTFT, prompt 128k / 256k sin caché | 20,1 s / 43,2 s |
| Decodificación con 256k de contexto | 72,8 tok/s |
| Fidelidad a los pesos de referencia | KL media 0,0 |

Rendimiento agregado por número de flujos (monitorización de 16.061 peticiones reales, 13–20 de diciembre de 2026):

| Flujos paralelos | Por flujo, mediana (p25–p75) | Total, mediana |
|---:|---:|---:|
| 1 | 94,6 tok/s (78,6–115,8) | 95 tok/s |
| 2 | 80,6 tok/s (66,1–111,7) | 161 tok/s |
| 3 | 75,2 tok/s (60,0–94,4) | 226 tok/s |
| 4 | 63,3 tok/s (50,5–75,0) | 253 tok/s |
| 8 | 27,7 tok/s (22,0–33,9) | 222 tok/s |

Latencia en uso real: TTFT p50 de 0,50 s y p90 de 2,5 s en todas las peticiones; 0,63 s y 4,4 s en peticiones de agente. El 87 % de los tokens de prompt se sirvieron desde caché (94 % en agente). No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NVIDIA DGX Spark con GB10, arquitectura aarch64, 1 nodo, al menos 115 GiB de memoria de sistema (128 GB en la máquina de referencia).
- Disco: 45 GiB.
- Software: ai-stack 0.1.0 o superior e imagen basalt-local:v0.7.3-fc721dec.
- No cabe en GPU de consumo convencionales: el despliegue está diseñado para GB10 con memoria unificada de 115+ GiB.
- Opciones de despliegue: motor Basalt mediante ai-stack (scripts recipe.sh y serve.sh). No se documentan otros motores como vLLM, llama.cpp u Ollama para esta receta.
- Consumo y térmicas bajo carga: GPU 56 °C de mediana (máx. 72 °C), reloj SM 2522 MHz, 42 W de mediana (p99 71 W), sin throttling térmico.
- Memoria libre bajo carga: mediana de 36,7 GiB, mínimo 23,1 GiB.
- Latencia y throughput: ver la sección de benchmarks (86,5 tok/s con 1 petición, 295 tok/s con 8).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B (esta receta) | 35B totales / ~3B activos | Hasta 256k | 94,6 tok/s (1 flujo), 253 tok/s (4 flujos) en GB10 | Apache-2.0 | Receta pública; pesos en ukisai/Swift-Qwen4-35B-A3B-Basalt |
| Swift 1.5 Qwen3.8 Flash Next (receta vLLM del mismo autor) | No disponible | No disponible | 42,8 tok/s (1 flujo), 60,6 tok/s (2 flujos) en la misma máquina | No disponible | Receta pública en Hugging Face |
| Qwen4-35B-A3B (modelo base sin receta) | 35B totales / ~3B activos | No disponible | No disponible | Apache-2.0 (según la receta) | Pesos en ukisai/Swift-Qwen4-35B-A3B-Basalt |

La comparación con el modelo base sin receta no es posible en términos de rendimiento porque no se han publicado mediciones propias. El autor indica que la comparación con Swift 1.5 es solo de velocidad y con cargas de trabajo distintas.

## Limitaciones y advertencias

- La receta no contiene pesos: requiere descargar el modelo base ukisai/Swift-Qwen4-35B-A3B-Basalt en la revisión 6426489350c36128bae5bba7da23fa0eded3aaa9.
- ai-stack no es público todavía; hasta su publicación, el archivo config.toml sirve solo como referencia y la instalación no es reproducible por terceros.
- El despliegue está restringido a hardware GB10 (aarch64) con al menos 115 GiB de memoria; no es portable a GPUs convencionales sin adaptación.
- Las mediciones de rendimiento con más de 4 flujos paralelos tienen poco tiempo de observación y deben interpretarse como indicativas.
- El contexto máximo documentado (256k) se midió con una caché de conversación de 16 GiB en lugar de 32 GiB; el comportamiento con la configuración completa puede diferir.
- No hay información sobre sesgos, tasas de alucinación ni evaluación de calidad en tareas académicas del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero se aplica a los pesos y a los archivos de la receta por separado; conviene verificar la licencia exacta del modelo base antes de producción.
- El modelo está orientado a programación y agentes; su rendimiento en otros dominios no está documentado.

## Enlaces

- Repositorio de la receta: https://huggingface.co/Malte-Code/Swift-Qwen4-35B-A3B-DGX-Spark-Basalt-recipe
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-Basalt
- Receta Swift 1.5 (comparativa de velocidad): https://huggingface.co/Malte-Code/Swift-1.5-Qwen3.8-Flash-Next-DGX-Spark-vLLM-recipe
