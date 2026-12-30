# IteraCompute/Arete-27B-MXFP4

## Resumen

Arete-27B-MXFP4 es una cuantización en formato OCP MXFP4 (W4A16) del modelo multimodal NousResearch/Arete-27B, un modelo de 27.000 millones de parámetros basado en la arquitectura Qwen3.5 con soporte de entrada de imagen y texto. La cuantización ha sido desarrollada por IteraCompute y publicada bajo licencia Apache 2.0, heredada del modelo upstream.

El principal problema que resuelve es el elevado coste de memoria del modelo original: los pesos en BF16 ocupan 50,96 GiB, lo que exige configuraciones multi-GPU (dos GPUs de 32 GB o una de 80 GB). La versión MXFP4 reduce el artefacto a 17,68 GiB (un 65,3 % menos), permitiendo su carga en una única GPU de consumo como la RTX 4090 (24 GB) o la RTX 5090 (32 GB).

Es relevante porque aplica una cuantización de precisión de 4 bits con escalado compartido de tipo UE8M0 y grupo de tamaño 32 sobre 400 matrices lineales del LLM, manteniendo en BF16 nativo el codificador visual, las puertas recurrentes de DeltaNet, los embeddings, el `lm_head` y las capas de normalización. No se han publicado resultados de benchmarks de calidad end-to-end en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen3.5, con capas recurrentes DeltaNet (no disponible el detalle completo de la arquitectura) |
| Parametros totales | 27.000 millones (según la denominación del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE, según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | OCP MXFP4 (E2M1, grupo de 32, exponente compartido UE8M0, esquema W4A16) mediante `compressed-tensors` |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (5 shards, 17,68 GiB; `compressed-tensors`) |

## Arquitectura y entrenamiento

La arquitectura subyacente pertenece a la familia Qwen3.5, según las etiquetas del repositorio, e incorpora módulos DeltaNet con puertas recurrentes. El modelo es multimodal de tipo image-text-to-text, con un codificador visual identificado por el prefijo `visual.*`. La cuantización de IteraCompute actúa únicamente sobre 400 matrices lineales del LLM (12,04 GiB empaquetados), dejando en BF16 nativo 5,64 GiB correspondientes al codificador visual, las puertas de estado de DeltaNet, `embed_tokens`, `lm_head` y las capas de normalización.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones de entrenamiento o inferencia más allá del esquema de cuantización. La fidelidad de reconstrucción de pesos medida es de 18,956 dB de SQNR media (mínimo 18,25 dB, equivalente a un RMSE del 11,28 %), calculada sobre 1.584 tensores de salida frente a la revisión fijada `108f0afb` del modelo upstream. La verificación incluyó comprobación de divisibilidad por grupo 32, formas de las escalas UE8M0, ausencia de valores NaN/Inf y un archivo `SHA256SUMS`.

## Capacidades

- Generación de texto y razonamiento (etiqueta `reasoning` en el repositorio).
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Conversación multi-turno (etiqueta `conversational`).
- Capacidades multilingües limitadas a inglés y chino.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de inferencia mediante `vLLM` y `transformers`.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Despliegue multimodal en una única GPU de consumo: el modelo cabe en 17,68 GiB de pesos, lo que permite ejecutar tareas de descripción de imágenes, respuesta a preguntas visuales y generación de texto en una RTX 4090 o RTX 5090 sin necesidad de clúster multi-GPU.
- Atención al cliente con entrada de imagen: el modelo puede procesar capturas de pantalla o fotografías junto con texto para resolver consultas sobre documentos o productos, manteniendo el codificador visual en BF16 para preservar la calidad de percepción.
- Asistente de escritorio local: el tamaño reducido permite integrarlo en aplicaciones de escritorio con ejecución local, reduciendo costes de API y manteniendo los datos en el dispositivo.
- Procesamiento de documentos en inglés y chino: el soporte bilingüe permite extraer información de imágenes con texto en ambos idiomas, como etiquetas, formularios o capturas.
- Razonamiento textual en pipelines de servidor: la compatibilidad con vLLM permite servir el modelo con throughput alto en entornos de producción para tareas de generación y razonamiento.
- Evaluación y prototipado de modelos multimodales: investigadores pueden validar el impacto de la cuantización MXFP4 comparando las salidas frente al modelo upstream en BF16 con una única GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El `model-index` del autor contiene una entrada vacía. El único dato de rendimiento publicado es la fidelidad de reconstrucción de pesos: SQNR media de 18,956 dB (mínimo 18,25 dB, RMSE equivalente del 11,28 %) medida sobre 1.584 tensores frente al modelo BF16 upstream.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos cuantizados ocupan 17,68 GiB; el KV cache y las activaciones añaden memoria no cuantificada (no disponible el cálculo exacto).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 5090 (32 GB) como mínimo para una única GPU; GPUs de 80 GB (A100, H100) para mayor margen y contexto.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 5090 según la model card.
- Opciones de despliegue: vLLM (soporte de `compressed-tensors`) y `transformers`.
- Latencia y throughput: no disponibles.
- El modelo upstream en BF16 requiere dos GPUs de 32 GB o una de 80 GB; la cuantización MXFP4 reduce ese requisito a una sola GPU de 24 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano en disco | Licencia | Contexto | Notas |
|---|---|---|---|---|---|---|
| NousResearch/Arete-27B (BF16) | 27B | Ninguna (BF16) | 50,96 GiB | Apache 2.0 | No disponible | Modelo upstream de referencia |
| IteraCompute/Arete-27B-MXFP4 | 27B | OCP MXFP4 W4A16 | 17,68 GiB | Apache 2.0 | No disponible | Esta ficha; SQNR 18,956 dB |
| IteraCompute/Arete-27B-NVFP4 | 27B | NVFP4 | No disponible | Apache 2.0 | No disponible | Edición alternativa del mismo autor |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad en los pesos (SQNR media de 18,956 dB, RMSE del 11,28 %); la calidad de razonamiento y multimodal debe validarse en el runtime de destino.
- Los benchmarks publicados son inexistentes; no hay evidencia de rendimiento end-to-end en tareas de razonamiento o visión.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas limitados a inglés y chino; no se garantiza el rendimiento en castellano.
- Longitud de contexto no especificada, lo que impide planificar tareas de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo upstream debe verificarse por separado.
- La model card incluye contenido promocional de la plataforma de pago de IteraCompute (con una comisión de servicio del 8 %); no afecta a la licencia de los pesos.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Arete-27B-MXFP4
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Edición NVFP4: https://huggingface.co/IteraCompute/Arete-27B-NVFP4
- Plataforma de IteraCompute: https://iteracompute.com/ y https://iteracompute.com/models/
- Documentación de la API: https://iteracompute.com/docs.html
- Repositorio `compressed-tensors`: https://github.com/vllm-project/compressed-tensors
- IteraBot (releases): https://github.com/IteraCompute/IteraBot-Releases
- Microsoft Store (IteraBot): https://apps.microsoft.com/detail/9MT45W3LQC6N
