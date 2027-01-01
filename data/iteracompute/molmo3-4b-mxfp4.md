# IteraCompute/Molmo3-4B-MXFP4

## Resumen

Molmo3-4B-MXFP4 es una cuantización de pesos en formato MXFP4 (OCP, E2M1 con grupo de 32 y escalas de exponente E8M0) del modelo multimodal allenai/Molmo3-4B, publicada por IteraCompute mediante la librería compressed-tensors. El modelo resuelve la tarea image-text-to-text: recibe imagen y texto y genera respuestas en lenguaje natural, con capacidades de grounding espacial (localización de puntos y máscaras en la imagen). El original lo desarrolla el Allen Institute for AI (Ai2) sobre la arquitectura Molmo3ForConditionalGeneration.

La relevancia de esta variante es de despliegue: reduce el peso del checkpoint de 18,16 GiB en BF16 a 6,43 GiB en MXFP4 (una reducción del 64,6%), lo que permite ejecutarlo en una única GPU de consumo de 8-12 GB manteniendo en BF16/FP32 los módulos sensibles (torre de visión, embeddings, conectores multimodales, cabezas de localización y máscara, y todas las LayerNorm/RMSNorm).

La cuantización afecta únicamente a 144 matrices lineales (1,80 GiB empaquetados), mientras que 4,63 GiB permanecen en precisión nativa. El repositorio está bajo licencia Apache-2.0, heredada del modelo base, y soporta inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Molmo3ForConditionalGeneration (transformer multimodal con torre de visión, convoluciones subpatch, conectores multimodales y cabezas de grounding) |
| Parámetros totales | no disponible (el autor no declara el recuento; el nombre comercial indica 4B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la ficha; el ejemplo de despliegue usa --max-model-len 16384 |
| Tipos de cuantización | MXFP4 (OCP E2M1, grupo 32, escala E8M0, búsqueda MSE de 3 candidatos); W4A4 en Blackwell, W4A16 Marlin en Ampere/Hopper, ROCm en AMD; módulos sensibles en BF16/FP32 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors (2 shards, 6,90 GB en disco) |

## Arquitectura y entrenamiento

El modelo base es allenai/Molmo3-4B, un VLM de la familia Molmo3 de Ai2 con arquitectura Molmo3ForConditionalGeneration. Incluye una torre de visión, convoluciones subpatch, un conector multimodal (model.connector.*), cabezas de localización y máscara para grounding, y capas de normalización LayerNorm/RMSNorm. Esta variante concreta no reentrena el modelo: es una cuantización weight-only del checkpoint fijado en la revisión 5df8da1a719944671ebdae201991efdde512662c.

El proceso de cuantización aplica MXFP4 solo a 144 matrices lineales y protege byte a byte los módulos sensibles en BF16/FP32: conector multimodal, convoluciones subpatch, cabezas de localización y máscara, torre de visión, embeddings y todas las normalizaciones. El autor reporta una SQNR media de reconstrucción de pesos de 18,949 dB (mínima de 18,15 dB, equivalente a un RMSE del 11,29%), medida sobre 877 tensores de salida. La verificación incluyó divisibilidad de grupos, formas de los tensores de escala, ausencia de NaN/Inf y sumas SHA256. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto condicionada a imagen (pipeline image-text-to-text).
- Grounding espacial: localización de puntos y máscaras sobre la imagen mediante cabezas dedicadas mantenidas en BF16.
- Comprensión de imagen y texto combinados en conversaciones multi-turno (etiqueta conversational).
- Capacidad multilingüe limitada a inglés y chino.
- Compatibilidad con el servidor vLLM y compressed-tensors para despliegue en producción.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think), visión adicional o audio: no disponible en la información proporcionada.

## Casos de uso

- Análisis documental con localización: extraer puntos y regiones de documentos escaneados o capturas mediante las cabezas de grounding, útiles en flujos de digitalización que necesitan coordenadas además de texto.
- Asistencia visual en escritorio: integrar el modelo en un asistente local (por ejemplo, el IteraBot Desktop del propio autor) que responda preguntas sobre pantallas o imágenes sin depender de la nube, gracias a que cabe en una GPU de 8-12 GB.
- Moderación y etiquetado de imágenes a escala: procesar lotes de imágenes en una GPU de consumo con vLLM para generar descripciones y etiquetas en inglés o chino, reduciendo coste frente a checkpoints BF16 de 18 GiB.
- Automatización de control de calidad industrial: inspección visual con preguntas en lenguaje natural y señalamiento de defectos mediante coordenadas, desplegable en hardware de borde con GPU de gama media.
- Prototipado de investigación en VLMs: evaluar el comportamiento de un modelo multimodal de 4B cuantizado a MXFP4 en tareas de grounding antes de escalar a modelos mayores.
- Accesibilidad: describir imágenes o localizar elementos en capturas para usuarios con discapacidad visual, ejecutándose en equipos locales con una sola GPU consumer.
- Integración en pipelines de inferencia con vLLM: servir la variante MXFP4 con --max-model-len 16384 y --gpu-memory-utilization 0.90 para aplicaciones conversacionales con imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El model-index del autor contiene una entrada sin resultados, y la model card indica explícitamente que no se declara ninguna cifra de precisión a nivel de tarea más allá del modelo base allenai/Molmo3-4B. El único dato cuantitativo publicado es la SQNR de reconstrucción de pesos: 18,949 dB de media y 18,15 dB mínima (RMSE equivalente del 11,29%) sobre 877 tensores.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 6,43 GiB (6,90 GB en disco); con overhead de activaciones y caché KV se apunta a una GPU de 8-12 GB. El ejemplo de vLLM usa --gpu-memory-utilization 0.90 y --max-model-len 16384.
- GPU recomendadas: Blackwell para W4A4 nativo; Ampere y Hopper mediante kernels Marlin W4A16; AMD con ROCm.
- GPU consumer: el objetivo declarado es una única GPU de consumo de 8-12 GB; el modelo cabe en tarjetas de esa gama.
- Opciones de despliegue: vLLM (>= 0.8.5) con transformers >= 4.53.0 y compressed-tensors; no se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; el autor recomienda medir en el hardware y la carga de destino antes de producción.

## Comparativa con modelos similares

| Modelo | Formato / cuantización | Tamaño en disco | Licencia | Idiomas | Grounding |
|---|---|---|---|---|---|
| Molmo3-4B-MXFP4 (IteraCompute) | MXFP4 compressed-tensors, safetensors | 6,43 GiB (6,90 GB) | Apache-2.0 | en, zh | Sí (cabezas en BF16) |
| allenai/Molmo3-4B (BF16) | BF16 nativo | 18,16 GiB | Apache-2.0 | no disponible | Sí |
| IteraCompute/Molmo3-4B-NVFP4 | NVFP4 | no disponible | Apache-2.0 | en, zh (según esta ficha) | Sí (cabezas en BF16) |
| Molmo3-4B-FP8 | FP8 | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de otros VLMs de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- La cuantización es weight-only y no se ha validado con benchmarks de tarea: la precisión en grounding y OCR puede degradarse respecto al BF16 original. El autor recomienda evaluar en el hardware y la carga de destino.
- La SQNR media de 18,949 dB (mínima 18,15 dB) implica una pérdida de reconstrucción medible de los pesos; no se cuantifica su impacto en exactitud.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; son heredados del modelo base allenai/Molmo3-4B.
- Idioma: solo inglés y chino; el castellano no está declarado como soportado.
- Longitud de contexto: no declarada en la ficha; el ejemplo de despliegue limita a 16384 tokens.
- Licencia Apache-2.0: permite uso comercial con atribución, pero no se ofrece garantía ni soporte del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 1 de enero de 2027: es una publicación reciente sin validación comunitaria.
- La model card menciona servicios externos de pago con comisiones (8% no reembolsable por pagos) que no forman parte del modelo; no son necesarios para su uso.
- Se recomienda verificar el SHA256SUMS y la compatibilidad de compressed-tensors antes de desplegar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/Molmo3-4B-MXFP4
- Modelo base: https://huggingface.co/allenai/Molmo3-4B
- Variante NVFP4: https://huggingface.co/IteraCompute/Molmo3-4B-NVFP4
- Colección de IteraCompute en Hugging Face: https://huggingface.co/IteraCompute
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Plataforma IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Microsoft Store de IteraBot: https://apps.microsoft.com/detail/9MT45W3LQC6N
