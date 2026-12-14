# alvaroir/ark-qwen3.5-0.8b

## Resumen

Ark-qwen3.5-0.8b es un complemento de compresión de caché KV para el modelo Qwen3.5-0.8B-Base, desarrollado por el usuario alvaroir. No se trata de un modelo de lenguaje nuevo, sino de un conjunto de routers lineales entrenados (unos 7 MB) que se acoplan a las 6 capas de atención completa del modelo base congelado. En cada una de esas capas, un router puntúa cada token al entrar en la caché y solo se conservan los tokens con mayor puntuación, más los 64 más recientes y 4 tokens de atención de sumidero (attention sinks). La idea proviene del artículo Ark (arXiv 2612.06276, "Not Every Token Deserves Softmax").

El problema que resuelve es el coste de memoria de la caché KV en contextos largos. Según la model card, con 64K tokens de contexto y conservando el 30% de los tokens, la caché KV se reduce 3,1 veces, la memoria pico de inferencia con batch 8 baja 4,1 veces y la decodificación mantiene el 94% de la velocidad original. La recuperación tipo needle-in-a-haystack promedia 93,8 frente a 96,5 del modelo original.

Es relevante porque demuestra que un añadido de entrenamiento muy pequeño sobre un modelo congelado puede reducir drásticamente los requisitos de memoria en contextos largos, manteniendo la precisión en tareas de aguja simple y perdiendo solo unos puntos en tareas multi-clave a 32K o más. La arquitectura del modelo base combina 6 capas de atención completa con 18 capas Gated DeltaNet, y el método solo comprime las primeras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (6 capas de atención completa + 18 capas Gated DeltaNet) con routers de selección de tokens en la caché KV |
| Parametros totales | no disponible (el modelo base Qwen3.5-0.8B-Base; los routers añaden ~7 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 64K tokens evaluados en la model card |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en bf16; el router se entrena en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ark.pt (state dict de PyTorch) más el paquete Python ark_qwen; el modelo base se carga desde Qwen/Qwen3.5-0.8B-Base |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B-Base es un transformer híbrido con 6 capas de atención completa y 18 capas Gated DeltaNet. El complemento Ark añade, en cada una de las capas de atención completa (capas 3, 7, 11, 15, 19 y 23), un router lineal de la forma σ(W·x + b) que asigna una puntuación por token y por grupo KV. La selección no depende de la consulta: la puntuación de un token se fija al entrar en la caché. Cada capa y grupo KV mantiene 4 tokens de sumidero, los tokens conservados y los últimos 64 tokens; el presupuesto de tokens conservados es max(keep × longitud_del_prompt, min_budget). El prefill se hace por trozos (chunks) de 2048 tokens y la decodificación inserta cada token nuevo en una ranura preasignada, sin copiar la caché.

El entrenamiento se divide en tres etapas. Las etapas 1 y 2 siguen el artículo: transferencia de atención capa por capa y luego destilación extremo a extremo desde el modelo original, sobre FineWeb-Edu más documentos sintéticos de recuperación clave-valor; en esta fase se entrena el router junto con la rama lineal de Ark (LoRA en q/k, decay). La etapa 3 se describe en la model card pero el texto proporcionado se corta, por lo que no se detalla su contenido completo. Los pesos de Qwen no se modifican: solo se entrenan los routers. La atención se ejecuta con PyTorch SDPA (GQA) sin kernels personalizados, y para la ruta rápida de DeltaNet en GPU se recomienda instalar flash-linear-attention.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.5-0.8B-Base (el complemento no altera los pesos).
- Compresión de caché KV en contexto largo: conserva solo los tokens con mayor puntuación del router más una ventana reciente y tokens de sumidero.
- Recuperación de información en contextos largos (needle-in-a-haystack) con precisión cercana a la del modelo original en aguja simple y UUID.
- Prefill por trozos (chunked prefill) para limitar la memoria pico.
- Decodificación en batch con caché actualizada in situ, sin copias.
- Integración con transformers mediante DynamicCache: las capas de atención completa usan una capa de caché personalizada y las DeltaNet se dejan intactas.
- Soporte de tool calling, function calling, agentes o capacidades multilingües: no disponible en la información proporcionada (dependen del modelo base, no documentadas aquí).

## Casos de uso

- Procesamiento de documentos largos en GPU de consumo: con 64K tokens de contexto y el 30% de tokens conservados, la caché baja de 787 MB a 251 MB en batch 1, lo que permite cargar prompts largos en una RTX 4090 sin agotar la VRAM.
- Servicio de inferencia con batch alto: con batch 8 la memoria pico sobre los pesos baja de 13.019 MB a 3.156 MB, lo que permite atender más peticiones concurrentes en la misma GPU manteniendo el 94% del throughput de decodificación (259 frente a 276 tok/s).
- Búsqueda y recuperación sobre corpus extensos: la precisión de aguja simple es del 100% en 8K, 16K, 32K y 64K, adecuada para tareas de extracción de datos concretos dentro de textos largos.
- Análisis de contratos o informes con preguntas puntuales: el modelo conserva los tokens relevantes mediante el router y mantiene los 64 tokens más recientes, útil para preguntas sobre el final del documento.
- Reducción de costes de prefill en pipelines por lotes: el prefill en batch 8 con trozos de 2048 pasa de 24,3 s a 14,8 s (1,6 veces más rápido), lo que abarata el procesamiento de grandes volúmenes de prompts largos.
- Prototipado de investigación en compresión de caché: el paquete ark_qwen permite convertir un modelo Qwen3.5-0.8B-Base con convert_to_ark y cargar el state dict de los routers para experimentar con distintos valores de keep y min_budget.
- Evaluación de calidad en tareas multi-clave: útil para medir el compromiso entre memoria y precisión antes de desplegar en producción, ya que la model card documenta la degradación en multi-key a 32K y 64K.

## Benchmarks y rendimiento

Memoria y velocidad con prompt de 64K tokens, en RTX 4090 con bf16 y caché comprimida real (30% conservado, ventana 64, 4 sinks):

| Métrica | Original (DynamicCache) | Ark 30% | Ratio |
|---|---|---|---|
| Caché, batch 1 | 787 MB | 251 MB | 3,1× menos |
| Memoria pico sobre pesos, batch 1 | 1.739 MB | 545 MB | 3,2× menos |
| Caché, batch 8 | 6.295 MB | 2.006 MB | 3,1× menos |
| Memoria pico sobre pesos, batch 8 | 13.019 MB | 3.156 MB | 4,1× menos |
| Decodificación, batch 8 | 276 tok/s | 259 tok/s | 94% |
| Decodificación, batch 1 | 34,9 tok/s | 33,4 tok/s | 96% |
| Prefill, batch 8 (trozos de 2.048) | 24,3 s | 14,8 s | 1,6× más rápido |

Needle in a haystack (16 prompts por celda, original / Ark 30%):

| Tarea | 8K | 16K | 32K | 64K |
|---|---|---|---|---|
| Aguja simple en ensayo | 100 / 100 | 100 / 100 | 100 / 100 | 100 / 100 |
| Aguja simple en relleno repetido | 100 / 100 | 100 / 100 | 100 / 100 | 100 / 100 |
| Aguja UUID | 94 / 100 | 100 / 100 | 94 / 81 | 100 / 100 |
| Multi-clave (4 agujas, preguntar una) | 88 / 81 | 100 / 94 | 88 / 75 | 81 / 69 |
| Promedio | 95,3 / 95,3 | 100 / 98,5 | 95,3 / 89,0 | 95,3 / 92,2 |

Promedio global: original 96,5, Ark 30% 93,8, Ark 20% 88,7. De los 256 prompts, el original resuelve 8 que Ark 30% falla, casi todos multi-clave a 32K-64K; Ark 30% resuelve 1 que el original falla. Con 16 prompts por celda, cada celda tiene aproximadamente ±10 puntos de ruido. Con 20% conservado la caché es 4,5× menor (5,1× menos pico en batch 8) pero con menor precisión de aguja.

## Requisitos de hardware

- VRAM estimada: con prompt de 64K y 30% conservado, la caché ocupa 251 MB en batch 1 y 2.006 MB en batch 8; la memoria pico sobre los pesos es de 545 MB y 3.156 MB respectivamente. Hay que sumar el tamaño de los pesos del modelo base de 0,8B en bf16.
- GPU recomendadas: los datos de la model card se obtuvieron en una RTX 4090; no se documentan pruebas en A100, H100 u otras GPU.
- Cabe en GPU de consumo: sí, la RTX 4090 es la referencia de las mediciones; no se detallan otras GPU de consumo.
- Opciones de despliegue: transformers 5.27 y torch 2.15 (versiones fijadas en requirements.txt), con PyTorch SDPA para la atención; para la ruta rápida de DeltaNet en GPU se recomienda flash-linear-attention. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 259 tok/s en decodificación con batch 8 y 33,4 tok/s con batch 1; prefill de 64K en batch 8 en 14,8 s con trozos de 2.048.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Caché KV a 64K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ark-qwen3.5-0.8b (Ark 30%) | 0,8B + routers de ~7 MB | 64K evaluados | 251 MB (batch 1), 2.006 MB (batch 8) | apache-2.0 | Hugging Face |
| Qwen3.5-0.8B-Base original | 0,8B | 64K evaluados | 787 MB (batch 1), 6.295 MB (batch 8) | no disponible en la información | Hugging Face |

No se dispone de datos de otros métodos de compresión de caché KV comparables en la información proporcionada.

## Limitaciones y advertencias

- La selección de tokens no depende de la consulta: la puntuación se fija al entrar el token en la caché, por lo que una pregunta cuya respuesta esté en un token descartado no se podrá recuperar.
- Pérdida de precisión en tareas multi-clave a 32K y 64K: 75 frente a 88 a 32K y 69 frente a 81 a 64K; el promedio global baja de 96,5 a 93,8.
- Con 20% de tokens conservados la caché es más pequeña pero la precisión cae a 88,7 de promedio.
- Las 18 capas Gated DeltaNet no se comprimen, por lo que su estado fijo de tamaño limita la reducción total de memoria.
- Las celdas de needle-in-a-haystack tienen 16 prompts y un ruido aproximado de ±10 puntos, por lo que las diferencias pequeñas entre configuraciones no son concluyentes.
- El prefill debe hacerse por trozos (chunked) para no superar la memoria pico; no se documenta el comportamiento con trozos mayores.
- Depende de versiones concretas de transformers (5.27) y torch (2.15); otras versiones pueden no ser compatibles.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos en la información proporcionada; estos dependen del modelo base Qwen3.5-0.8B-Base.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-0.8B-Base antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay validación externa de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alvaroir/ark-qwen3.5-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Artículo Ark: https://arxiv.org/abs/2612.06276
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
