# IteraCompute/InternVL3-8B-NVFP4

## Resumen

IteraCompute/InternVL3-8B-NVFP4 es una cuantización NVFP4 del modelo multimodal OpenGVLab/InternVL3-8B, publicada por IteraCompute el 2 de enero de 2027. InternVL3-8B es un modelo de visión-lenguaje de 8.000 millones de parámetros y arquitectura `InternVLChatModel` bajo licencia Apache-2.0. Esta variante aplica cuantización de pesos `NVFP4` (W4A16) con el formato `compressed-tensors`, reduciendo el artefacto de 14,80 GiB en BF16 a 6,06 GiB (−59,0 %) para su despliegue en una única GPU de consumo de 8-12 GB.

La cuantización se ha diseñado de forma consciente de la arquitectura: los 196 módulos lineales cuantificados ocupan 3,42 GiB empaquetados, mientras que 2,64 GiB de módulos sensibles (codificador visual InternViT, conector visión-lenguaje mlp1, embeddings, lm_head y normas) se preservan en BF16/FP32 nativo. Según las mediciones del autor, la reconstrucción de pesos alcanza un SQNR medio de 20,486 dB (mínimo 20,43 dB, RMSE equivalente del 9,46 %).

Es relevante ahora porque permite ejecutar un VLM de 8B con entrada de imagen y texto en hardware de consumo mediante vLLM, sin sacrificar la precisión de los módulos de codificación visual, con soporte de inglés y chino y una ventana de contexto de 8.192 tokens configurada en el quickstart.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | InternVLChatModel (transformer multimodal VLM: codificador visual InternViT + conector MLP + LLM) |
| Parámetros totales | 8B (según nombre y modelo base; el recuento no está verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | 8.192 tokens (según `--max-model-len 8192` del quickstart) |
| Tipos de cuantizacion | NVFP4 W4A16, `compressed-tensors` (196 matrices lineales en FP4; módulos sensibles en BF16/FP32) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (2 shards, 6,06 GiB / 6,51 GB) |

## Arquitectura y entrenamiento

El modelo base OpenGVLab/InternVL3-8B sigue la arquitectura `InternVLChatModel`: un codificador visual InternViT (`vision_model.*`), un conector visión-lenguaje (`mlp1.*`) que proyecta los tokens visuales al espacio del LLM, y un modelo de lenguaje backbone de 8B parámetros. Esta variante no reentrena el modelo: es una cuantización de solo pesos. El autor cuantiza 196 matrices lineales a NVFP4 (W4A16) y preserva explícitamente el codificador visual, el conector, los embeddings, la lm_head y las capas de normalización en BF16/FP32 nativo para no degradar la parte de percepción visual.

La revisión fijada del modelo upstream es `853e3a797a661694b1b8ece0cb72dc2b23e3dac9`. La integridad se verificó mediante comprobación de formas de los tensores de escala, ausencia de valores NaN/Inf y sumas SHA256 bit-exactas (`SHA256SUMS`). Los datos de entrenamiento del backbone (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto e image-text-to-text (conversación multimodal con entrada de imagen y texto).
- Feature extraction de representaciones multimodales.
- Conversación multiturno con contexto de hasta 8.192 tokens (configuración de despliegue en vLLM).
- Capacidades multilingües en inglés y chino.
- Soporte de cuantización NVFP4 compatible con vLLM y `compressed-tensors`.
- Tool calling, function calling, agentes, modo thinking, visión estructural adicional o audio: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente con imágenes: el modelo puede gestionar conversaciones multiturno con capturas, capturas de pantalla o fotos de productos, manteniendo hasta 8.192 tokens de contexto y respondiendo en inglés o chino.
- Análisis documental ligero: extracción de información de capturas y páginas escaneadas en un flujo image-text-to-text desplegado en una GPU de 12 GB, con coste de hardware reducido.
- Prototipado local de VLMs: desarrolladores que quieran probar InternVL3-8B en una RTX 4070/4090 sin necesidad de las 14,8 GiB del checkpoint BF16.
- Preprocesamiento de datos visuales con feature extraction: el pipeline `feature-extraction` permite obtener embeddings de imagen-texto para indexación o recuperación semántica en inglés y chino.
- Automatización de búsqueda visual en catálogos pequeños: preguntas en lenguaje natural sobre imágenes de inventario en un servicio interno con una sola GPU de consumo.
- Investigación en cuantización: banco de pruebas para comparar la pérdida de calidad de NVFP4 frente a BF16 en un VLM con módulos sensibles protegidos, usando el SQNR medido como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card declara únicamente métricas de reconstrucción de pesos (SQNR medio de 20,486 dB, mínimo de 20,43 dB, RMSE equivalente del 9,46 %) y no presenta resultados de tareas como MMLU o similares.

## Requisitos de hardware

- VRAM estimada: el artefacto de pesos ocupa 6,06 GiB; con overhead de runtime vLLM y caché KV para 8.192 tokens, se apunta a una única GPU de consumo de 8-12 GB.
- GPUs recomendadas: el autor indica como objetivo mínimo "1x 8-12 GB Consumer GPU"; GPU concretas (A100, H100, RTX 4090, RTX 4070) no están especificadas en la información proporcionada.
- Cabe en GPU de consumo: sí, según el objetivo declarado de 8-12 GB.
- Despliegue: vLLM, con `vllm serve IteraCompute/InternVL3-8B-NVFP4 --dtype auto --max-model-len 8192`. Otros frameworks (llama.cpp, Ollama, TGI) no aparecen confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/InternVL3-8B-NVFP4 | 8B | 8.192 tokens (según quickstart) | NVFP4 + BF16 (6,06 GiB) | Apache-2.0 | Hugging Face (0 descargas, 0 likes en la fecha de creación) |
| OpenGVLab/InternVL3-8B (upstream) | 8B | no disponible | BF16 (14,80 GiB) | Apache-2.0 | Hugging Face |
| IteraCompute/InternVL3-8B-MXFP4 | 8B | no disponible | MXFP4 | Apache-2.0 (heredada) | Hugging Face (enlazada desde la card) |

No se dispone de resultados de benchmarks del modelo cuantizado para comparar rendimiento frente a estas alternativas.

## Limitaciones y advertencias

- El autor indica explícitamente que no se afirma ninguna métrica de precisión a nivel de tarea más allá del modelo upstream; hay que evaluar en el hardware de destino antes de producción.
- La cuantización NVFP4 introduce pérdida de reconstrucción de pesos (SQNR medio 20,486 dB, RMSE del 9,46 %); el impacto real en calidad de respuesta multimodal no está medido en la información disponible.
- Los datos de entrenamiento y sesgos del backbone no están documentados en esta ficha.
- El soporte multilingüe declarado se limita a inglés y chino.
- La licencia Apache-2.0 permite uso comercial; las condiciones de licencia heredadas del backbone deben verificarse con el upstream.
- El repositorio registra 0 descargas y 0 likes en la fecha de creación; no hay evidencia de uso comunitario ni validación independiente todavía.
- Los canales de pago externos de la plataforma IteraCompute aplican un 8 % de servicio de pago no reembolsable, según su término 8.1.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/InternVL3-8B-NVFP4
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3-8B
- Variante MXFP4: https://huggingface.co/IteraCompute/InternVL3-8B-MXFP4
- Hub de IteraCompute: https://huggingface.co/IteraCompute
- Plataforma IteraCompute: https://iteracompute.com/
- Catálogo de modelos: https://iteracompute.com/models/
- IteraBot: https://iteracompute.com/harness/
- Formato compressed-tensors: https://github.com/vllm-project/compressed-tensors
