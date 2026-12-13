# IteraCompute/VisionPsy2-850M-NVFP4

## Resumen

VisionPsy2-850M-NVFP4 es una cuantización de precisión mixta del modelo multimodal VisionPsy2-850M, desarrollado originalmente por Tether AI Research (QVAC). Se trata de un VLM (modelo de lenguaje y visión) de aproximadamente 852 millones de parámetros construido sobre la arquitectura Qwen3_5ForConditionalGeneration, que combina un encoder visual de 12 bloques con un backbone de lenguaje que alterna bloques densos y capas Gated DeltaNet (estado recurrente) con atención completa. El modelo original está orientado a despliegue en el borde (edge AI) y tareas de OCR, percepción visual y seguimiento de instrucciones, y según la model card del autor se sitúa como el mejor modelo por debajo de 4B parámetros en 26 benchmarks con una media normalizada de 69,30.

Esta versión concreta, publicada por IteraCompute, aplica cuantización NVFP4 (W4A16) mediante `compressed-tensors` para vLLM, comprimiendo los pesos de 1,59 GiB en BF16 a 0,92 GiB, una reducción del 41,9 % en memoria de pesos. La motivación es habilitar el despliegue de alta concurrencia y múltiples réplicas en GPUs de borde de 4–8 GB, incluidas las arquitecturas Blackwell (RTX 5090, RTX 5080), o la co-hospedación junto a otros modelos en portátiles y estaciones de trabajo.

La relevancia actual reside en que demuestra que es posible cuantizar agresivamente a 4 bits un VLM sub-1B sin degradar el encoder visual ni los estados recurrentes, manteniendo estos componentes en BF16 nativo mientras se cuantizan únicamente las matrices lineales del backbone de lenguaje. El resultado es un checkpoint verificable, con licencia Apache 2.0 y pensado para servir con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (VLM: encoder visual de 12 bloques + backbone de lenguaje con bloques densos, Gated DeltaNet y atención completa) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16), E2M1 con group_size=16, escalas por bloque FP8-E4M3; vision encoder, compuertas de estado recurrente y embeddings atados en BF16 nativo |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, librería vLLM) |

## Arquitectura y entrenamiento

El modelo base es un VLM de tipo Qwen3_5ForConditionalGeneration con unos 850M parámetros. La arquitectura combina un encoder visual de 12 bloques con un merger que proyecta las características visuales al espacio del lenguaje, y un backbone de lenguaje híbrido: 24 bloques densos con MLP (gate/up/down), 18 bloques con Gated DeltaNet (proyecciones `in_proj_qkv`, `in_proj_z`, `out_proj` y compuertas de estado recurrente) y 6 bloques de atención completa (q/k/v/o). El vocabulario está atado (`tie_word_embeddings`) con 248.320 entradas.

Esta versión cuantizada no reentrena el modelo: parte del commit fijado `f394118eec4441c9a3f3e282402778f550ca8241` de `qvac/VisionPsy2-850M` y aplica cuantización post-entrenamiento. Se cuantizan a NVFP4 las 150 matrices lineales 2D elegibles del backbone de lenguaje (72 del MLP denso, 54 del Gated DeltaNet y 24 de atención completa), con escalas compartidas alineadas con vLLM para los grupos fusionados `(gate_proj, up_proj)`, `(q_proj, k_proj, v_proj)` e `(in_proj_qkv, in_proj_z)`. Se mantienen en BF16 nativo el encoder visual completo (153 tensores), las 18 compuertas de estado recurrente (`in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`, `norm`), los RMSNorms y los embeddings atados, para preservar el detalle visual fino y la dinámica de estado en contexto largo. No se dispone de información sobre el dataset de entrenamiento original (número de tokens, composición, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto e imagen-a-texto (pipeline `image-text-to-text`), con foco en OCR y comprensión de documentos.
- Percepción visual: lectura de caracteres, diagramas y detalles visuales finos, gracias al encoder visual mantenido en BF16.
- Razonamiento y conocimiento general, y seguimiento de instrucciones (categorías evaluadas en el modelo base).
- Conversación multi-turno (`conversational`).
- Capacidades multilingües limitadas a inglés y chino.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- OCR en el borde: el modelo puede procesar imágenes de documentos y extraer texto en dispositivos con GPU de 4–8 GB, ya que sus pesos ocupan menos de 1 GiB y el encoder visual se conserva en BF16 para no perder precisión en caracteres.
- Digitalización de facturas y formularios: integrado en un pipeline de captura, el modelo convierte imágenes de documentos en texto estructurado; su ventana de contexto (no especificada) y su naturaleza conversacional permiten encadenar correcciones multi-turno.
- Asistente de accesibilidad en portátiles: descripción de imágenes y lectura de pantalla en tiempo real en equipos con RTX 5080 o 5090, aprovechando el formato NVFP4 y la baja huella de memoria.
- Servicio de alta concurrencia en el borde: al ocupar 0,92 GiB de pesos, permite desplegar varias réplicas del modelo en una sola GPU de 8 GB con vLLM, útil para atender picos de peticiones de clasificación o descripción de imágenes.
- Co-hospedación con otros modelos: en una estación de trabajo se puede servir junto a un LLM mayor, ya que deja libre la mayor parte de la VRAM para el modelo principal.
- Procesamiento de documentos en chino e inglés: adecuado para flujos de trabajo bilingües de extracción de información, dado que esos son los dos idiomas soportados.
- Prototipado e investigación de VLMs en hardware de consumo: sirve como banco de pruebas para evaluar técnicas de cuantización NVFP4 en arquitecturas híbridas con estado recurrente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del checkpoint cuantizado en la información disponible. La model card del autor cita que el modelo base `qvac/VisionPsy2-850M` ocupa el primer puesto por debajo de 4B parámetros en 26 benchmarks, con una media normalizada de 69,30 en las categorías de Documento y OCR, Percepción Visual, Razonamiento y Conocimiento, y Seguimiento de Instrucciones, pero no se detallan los resultados individuales.

Como métrica de fidelidad de la cuantización, el autor reporta un SQNR medio de 20,475 dB (mínimo 20,44 dB) sobre las 150 matrices lineales cuantizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos de 0,92 GiB (0,99 GB); con activaciones visuales y caché KV, el autor recomienda GPUs de 4 GB o más.
- GPUs recomendadas: arquitecturas Blackwell (RTX 5090, RTX 5080) por el soporte nativo de NVFP4; el autor menciona GPUs de borde de 4–8 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 4 GB o más con soporte NVFP4; en GPUs sin soporte de NVFP4 la viabilidad no está confirmada en la información disponible.
- Opciones de despliegue: vLLM (librería declarada del repo, con instrucciones de servicio en la model card); otros motores (llama.cpp, Ollama, TGI) no están confirmados para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VisionPsy2-850M-NVFP4 (este) | 852.985.920 | no disponible | NVFP4 W4A16, 0,92 GiB | Apache 2.0 | Hugging Face, vLLM |
| qvac/VisionPsy2-850M (base) | ~850M | no disponible | BF16, 1,59 GiB | Apache 2.0 | Hugging Face |
| IteraCompute/VisionPsy2-850M-MXFP4 | ~850M | no disponible | MXFP4, tamaño no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la única diferencia cuantificada es la memoria de pesos (0,92 GiB frente a 1,59 GiB, -41,9 %) y el SQNR medio de 20,475 dB del checkpoint NVFP4.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado y no se ha evaluado.
- Riesgo de alucinación inherente a los modelos de lenguaje; en tareas de OCR y extracción de documentos conviene validar la salida contra la imagen original.
- La cuantización introduce pérdida de fidelidad (SQNR medio de 20,475 dB); aunque el encoder visual y los estados recurrentes se mantienen en BF16, las matrices lineales del backbone de lenguaje sí están cuantizadas.
- El soporte NVFP4 depende de la GPU y del motor de inferencia; en hardware sin soporte nativo el despliegue puede no ser viable.
- No se dispone de información sobre sesgos del modelo base ni sobre evaluaciones de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base y de los componentes de terceros.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una publicación reciente sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/VisionPsy2-850M-NVFP4
- Modelo base: https://huggingface.co/qvac/VisionPsy2-850M
- Variante MXFP4: https://huggingface.co/IteraCompute/VisionPsy2-850M-MXFP4
- Colección de cuantizaciones NVFP4 y MXFP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio de herramientas de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
