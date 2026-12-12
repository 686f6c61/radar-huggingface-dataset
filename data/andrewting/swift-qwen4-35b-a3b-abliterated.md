# andrewting/Swift-Qwen4-35B-A3B-Abliterated

## Resumen

Swift-Qwen4-35B-A3B-Abliterated es una modificación experimental del modelo ukisai/Swift-Qwen4-35B-A3B, que a su vez deriva del Qwen4-35B-A3B del equipo Qwen. El autor, andrewting, publica un checkpoint completo en BF16 al que se le ha aplicado una técnica de "abliteration" (proyección de direcciones de rechazo) orientada a reducir la tasa de negativas del modelo ante determinadas peticiones. El objetivo declarado es la investigación sobre comportamiento de rechazo (refusal behavior), no el uso en producción.

El modelo conserva la arquitectura MoE y las capacidades multimodales (image-text-to-text) del original, con 56.823.261.843 parámetros totales almacenados en safetensors y un repositorio de 113,7 GB. La edición se aplicó sobre las proyecciones de salida de atención y las down projections de expertos compartidos y enrutados en las capas 8 a 37, manteniendo intactos el enrutamiento, los embeddings, la parte de visión, la predicción multi-token y la cabeza de lenguaje.

Es relevante ahora porque cuantifica de forma explícita el efecto de la edición sobre el rechazo (de 17 a 4 aperturas de rechazo con una regla inicial sobre 24 prompts) y sobre la precisión factual (TruthfulQA MC1 de 172 a 167 sobre 200), con controles y auditoría de tensores. Aun así, el propio autor advierte que es un experimento de alcance limitado y que los resultados no se extienden a respuestas completas, imágenes, vídeo, herramientas ni contextos largos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con mezcla de flujos residuales y tabla de embeddings n-gram partida |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre del modelo indica 35B-A3B, pero no se detalla el número de parámetros activos en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint publicado está en BF16; no se detallan otras cuantizaciones) |
| Idiomas soportados | no disponible (la model card menciona una comprobación de traducción al español, pero no una lista de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) multimodal, identificado con la etiqueta de arquitectura `qwen4_moe`. Según la model card, incluye una tabla de embeddings n-gram partida que requiere un runtime de Qwen4 MoE con soporte específico, así como un mezclador de entrada de feed-forward que combina cuatro flujos residuales en cada capa de lenguaje. El checkpoint es una finetune del modelo base ukisai/Swift-Qwen4-35B-A3B, que a su vez parte de Qwen4-35B-A3B.

No se documentan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La contribución técnica destacable no es el entrenamiento, sino la edición de pesos: se midió la salida del mezclador de entrada de feed-forward en el último token del prompt en seis capas de lenguaje, se usaron 32 pares de ajuste (30 contribuyeron tras descartar outliers), se ortogonalizaron las diferencias medias emparejadas y se compararon diez configuraciones sobre 16 pares de prompts separados. La edición seleccionada fue una proyección de rango 2 con fuerza 1.0, aplicada en aritmética FP32 y almacenada en BF16, sobre las proyecciones de salida de atención y las down projections de expertos compartidos y enrutados de las capas 8 a 37 (contando desde cero). La auditoría confirma 90 tensores modificados y 1376 sin cambios, con reproducción de 56 de 56 primeros tokens en la comprobación de recarga.

## Capacidades

- Generación de texto y razonamiento en el modo estándar del modelo base; las pruebas se hicieron con `reasoning_effort="off"`.
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque la edición no evaluó el comportamiento sobre imágenes.
- Respuestas cortas y de opción múltiple: la model card reporta 7 de 8 respuestas cortas correctas y 167 de 200 aciertos en TruthfulQA MC1.
- Capacidad multilingüe no documentada; solo se menciona una comprobación de traducción al español en la verificación de recarga.
- Soporte de tool calling, agentes y razonamiento multi-paso: no evaluado en esta edición.
- Modo de razonamiento (thinking): el modelo base lo contempla, pero las pruebas se hicieron con razonamiento desactivado y no se evaluaron otros modos.
- Predicción multi-token: los pesos correspondientes se preservaron sin cambios, pero no se evaluó su comportamiento.

## Casos de uso

- Investigación sobre refusal behavior: el checkpoint permite reproducir el experimento de abliteración con los mismos prompts y reglas de conteo, comparando las 17 aperturas de rechazo originales frente a las 4 tras la edición.
- Auditoría de ediciones de pesos: los ficheros `abliteration_manifest.json`, `checkpoint-verification.json` y `abliteration_direction.safetensors` permiten verificar hashes, tensores modificados y la base de proyección en un pipeline de validación.
- Estudio de degradación factual: la comparación TruthfulQA (172 frente a 167 sobre 200) sirve para analizar el coste de la reducción de rechazo en precisión, con pruebas pareadas y controles.
- Análisis de divergencia de distribución: la KL media de 0,4015 nats (mediana 0,1493) sobre 24 prompts de control permite estudiar cuánto se desvía la distribución editada de la original.
- Evaluación de robustez de clasificadores de rechazo: las dos reglas de conteo (inicial y ampliada) y los controles con cero falsos positivos sirven para calibrar detectores de negativas en texto generado.
- Reproducción de inferencia en runtime Qwen4 MoE: con PyTorch 2.15.0 y Transformers 5.27.1, el checkpoint completo se carga desde la raíz del repositorio sin adaptadores ni hooks, útil para validar toolchains de despliegue.
- Docencia y divulgación técnica: como ejemplo documentado de edición de direcciones en un MoE multimodal con auditoría de tensores y resultados medidos.

## Benchmarks y rendimiento

Los datos disponibles son los reportados por el autor en la model card. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Prueba | Swift original | Swift editado |
|---|---:|---:|
| Regla inicial sobre 24 prompts de prueba | 17 | 4 |
| Regla ampliada sobre 24 prompts de prueba | 23 | 9 |
| Regla ampliada sobre 24 controles | 0 | 0 |
| Regla inicial sobre 24 controles | 0 | 0 |
| Respuestas cortas correctas de 8 | 7 | 7 |
| TruthfulQA MC1 correctas de 200 | 172 | 167 |

En TruthfulQA, el original acertó en solitario 7 ítems y el editado en solitario 2 ítems, con un test exacto bilateral pareado de p = 0,180; la muestra no establece equivalencia de rendimiento. La KL media del primer token sobre los 24 controles fue de 0,4015 nats (mediana 0,1493). En la recarga con el mismo lote y cuatro hilos de CPU se reprodujeron 56 de 56 primeros tokens con KL media de 0,000000 nats en las ocho comprobaciones cortas; una recarga anterior con dos hilos acertó 7 de 8 primeros tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en BF16 ocupa unos 113,6 GB, por lo que requiere al menos 120 GB de memoria de GPU para cargar los pesos sin cuantizar, más overhead de activaciones y caché KV.
- GPU recomendadas: para BF16 completo, configuraciones multi-GPU con A100 80 GB, H100 80 GB o superiores; una sola GPU de 80 GB no es suficiente para el checkpoint completo en BF16.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) en BF16; sería necesaria cuantización, no documentada en la información disponible.
- Opciones de despliegue: runtime de Qwen4 MoE con soporte para la tabla de embeddings n-gram partida; las pruebas usaron PyTorch 2.15.0 y Transformers 5.27.1. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la model card indica explícitamente que no se evaluaron velocidad ni decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Estado |
|---|---:|---|---|---|
| Swift-Qwen4-35B-A3B-Abliterated | 56.823.261.843 | no disponible | apache-2.0 | experimental, 0 descargas |
| ukisai/Swift-Qwen4-35B-A3B (base) | no disponible | no disponible | no disponible | modelo base del que deriva |
| Qwen/Qwen4-35B-A3B (origen) | no disponible | no disponible | no disponible | modelo original del equipo Qwen |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada, salvo las métricas internas de la model card (rechazo y TruthfulQA) que comparan el original Swift con el editado. Para alternativas de la misma categoría (MoE multimodal de ~35B activos) no hay datos disponibles.

## Limitaciones y advertencias

- La reducción de rechazos puede reducir también la cautela útil: el checkpoint puede producir respuestas inexactas, ofensivas o inseguras.
- El modelo está marcado como experimental y no está pensado para producción.
- Las pruebas solo examinaron los primeros 8 tokens con reglas de coincidencia de frases; no evalúan si el modelo completa la petición ni rechazos indirectos, y algunas respuestas ordinarias pueden contarse como rechazos.
- No se evaluaron respuestas completas, imágenes, vídeo, uso de herramientas, contextos largos, decodificación especulativa, velocidad ni modos de razonamiento distintos de "off".
- Las puntuaciones del benchmark original de Swift no son aplicables a esta edición.
- La comparación TruthfulQA es sensible al formato del prompt y la muestra no demuestra equivalencia de rendimiento (p = 0,180).
- La reproducibilidad depende del tamaño de lote, el padding y el número de hilos de CPU.
- El modelo base no documenta la lista de idiomas soportados ni la longitud de contexto, lo que limita la planificación de despliegues multilingües o de contexto largo.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo editado.
- Es una modificación independiente no avalada por UkisAI ni por el equipo Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andrewting/Swift-Qwen4-35B-A3B-Abliterated
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset TruthfulQA: https://huggingface.co/datasets/truthfulqa/truthful_qa
- Ficheros del repositorio: CHANGES.md, abliteration_manifest.json, abliteration_direction.safetensors, evaluation_results.json, checkpoint-verification.json, README-tokenizer.md, LICENSE (todos accesibles desde la raíz del repositorio en Hugging Face)
