# IteraCompute/Ajax-9B-NVFP4

## Resumen

Ajax-9B-NVFP4 es una cuantización de solo pesos en formato NVFP4 (perfil W4A16 de `compressed-tensors`) del modelo multimodal `pewdsiepie/Ajax-9B`, publicada por IteraCompute. El modelo base es un ajuste fino de `Qwen/Qwen3.5-9B` orientado a búsqueda web y uso de herramientas en entornos agénticos, con torre de visión y cabeza especulativa MTP preservadas. Esta variante reduce el artefacto de 17,98 GiB (BF16) a 8,73 GiB, un 51,5 % menos, con el objetivo de caber en una única GPU de consumo de 8-12 GB.

La cuantización es selectiva por arquitectura: se cuantifican 200 matrices lineales (3,62 GiB empaquetados) mientras 5,11 GiB correspondientes a módulos sensibles (torre visual, cabeza MTP, puertas DeltaNet, embeddings, `lm_head` y normas) permanecen en BF16/FP32 nativo. La reconstrucción de pesos medida alcanza un SQNR medio de 20,470 dB (mínimo 20,44 dB, RMSE equivalente del 9,47 %).

Es relevante ahora porque permite desplegar un modelo multimodal de 9B con capacidades agénticas y de tool calling en hardware de consumo, usando el stack estándar de vLLM y `compressed-tensors`, sin renunciar a la precisión de los módulos críticos del modelo original. La licencia Apache-2.0 se hereda del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5-9B, con torre de visión, capas DeltaNet (puertas `in_proj_a/b`, `conv1d`, `A_log`, `dt_bias`) y cabeza especulativa MTP |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; la nomenclatura indica 9B) |
| Parametros activos | No disponible (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (`compressed-tensors`), con módulos sensibles en BF16/FP32; 200 matrices lineales cuantificadas, 5,11 GiB protegidos en precisión nativa |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (2 shards, 8,73 GiB / 9,37 GB), librería transformers, compatible con vLLM |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo, sino que cuantiza `pewdsiepie/Ajax-9B` (revisión fijada `9a1334a670f868d8015d774ce9f326c943dd561a`), un ajuste fino de `Qwen/Qwen3.5-9B` especializado en búsqueda web y tool use agéntico dentro del ecosistema Odysseus. La model card describe una protección consciente de la arquitectura: la torre de visión (`model.visual.*`), la cabeza especulativa MTP (`mtp.*`), las puertas DeltaNet, los embeddings, `lm_head` y las normas se mantienen en BF16/FP32, mientras que las matrices lineales restantes se empaquetan en NVFP4.

La transformación se validó mediante SQNR de reconstrucción por tensor, comprobaciones de integridad estructural y verificación de ausencia de valores NaN/Inf, además de ficheros `SHA256SUMS` con comprobación bit a bit. No se aportan datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) del modelo upstream en la información disponible.

## Capacidades

- Generación de texto multimodal (pipeline `image-text-to-text`), con torre de visión preservada en BF16.
- Uso de herramientas y function calling, orientado a agentes y razonamiento multi-paso.
- Búsqueda web integrada en flujos agénticos (modelo ajustado para Odysseus).
- Decodificación especulativa mediante cabeza MTP conservada en precisión nativa.
- Capacidad multilingüe limitada a inglés y chino.
- Conversación multi-turno en formato conversacional (tag `conversational`).
- Capacidades de audio no confirmadas: la model card menciona módulos de audio entre los sensibles, pero la información disponible no especifica soporte de entrada o salida de audio.

## Casos de uso

- Agentes de búsqueda web: el modelo está ajustado específicamente para búsqueda y tool use, por lo que puede orquestar consultas, interpretar resultados y sintetizar respuestas en ciclos agénticos multi-paso.
- Asistentes de escritorio locales: encaja en el harness IteraBot, un espacio de trabajo multi-agente local-first con aprobación humana en línea y soporte nativo de MCP, aprovechando su huella de 8,73 GiB para GPUs de consumo.
- Atención al cliente con entrada de imágenes: el pipeline image-text-to-text permite clasificar capturas o documentos adjuntos y responder en inglés o chino.
- Automatización de flujos con function calling: su tag `tool-use` permite integrarlo como planificador de llamadas a APIs en pipelines internos, con latencia reducida al ejecutarse en una sola GPU.
- Investigación en cuantización NVFP4: sirve como referencia reproducible de cuantización consciente de arquitectura, con SQNR medido (20,470 dB) y sumas SHA256 verificables, útil para comparar frente a la edición MXFP4 del mismo autor.
- Prototipado multimodal en estaciones de trabajo: con 8-12 GB de VRAM puede desplegarse un modelo de 9B con visión para demos y pruebas de concepto sin clústeres dedicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El `model-index` del repositorio incluye una entrada para Ajax-9B-NVFP4 con la lista de resultados vacía, y la propia model card indica que no se afirma ninguna métrica de precisión a nivel de tarea más allá del modelo upstream. El único dato de rendimiento declarado es la reconstrucción de pesos: SQNR medio de 20,470 dB, mínimo de 20,44 dB y RMSE equivalente del 9,47 %.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto de pesos ocupa 8,73 GiB; el autor apunta a una única GPU de consumo de 8-12 GB. La VRAM adicional para caché KV no está especificada.
- GPU objetivo: 1x GPU de consumo de 8-12 GB; el autor no detalla modelos concretos como RTX 4090, A100 o H100.
- Cabida en GPU de consumo: sí, según el diseño del repositorio (objetivo 8-12 GB).
- Opciones de despliegue: vLLM con soporte de `compressed-tensors` (NVFP4) es el backend señalado por los tags; transformers como librería declarada. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Huella de pesos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Ajax-9B-NVFP4 (este) | NVFP4 W4A16, `compressed-tensors` | 8,73 GiB (-51,5 % frente a BF16) | No disponible | Apache-2.0 | 200 matrices cuantificadas; 5,11 GiB en BF16/FP32; SQNR medio 20,470 dB |
| Ajax-9B-NVFP4 MXFP4 (IteraCompute) | OCP MXFP4 | No disponible | No disponible | Apache-2.0 | Edición alternativa del mismo autor; sin datos de tamaño en la información disponible |
| pewdsiepie/Ajax-9B (upstream) | BF16 nativo | 17,98 GiB (19,31 GB) | No disponible | Apache-2.0 | Modelo de referencia, con visión y MTP en BF16 |
| Qwen/Qwen3.5-9B | No disponible | No disponible | No disponible | No disponible | Base del ajuste fino; sin datos en la información disponible |

## Limitaciones y advertencias

- No hay evaluación de precisión a nivel de tarea: el repositorio solo verifica SQNR de reconstrucción, integridad estructural y ausencia de NaN/Inf; el autor recomienda evaluar en el hardware objetivo antes de producción.
- Riesgo de alucinación: no se han publicado métricas de fidelidad o tasas de alucinación para esta variante.
- Idiomas limitados a inglés y chino; el español no está declarado entre los idiomas soportados.
- Longitud de contexto no documentada en la información disponible.
- Licencia Apache-2.0 heredada del upstream: permisiva para uso comercial, pero conviene revisar los términos del modelo base `pewdsiepie/Ajax-9B` y de Qwen3.5-9B.
- Dependencia de backend: el formato NVFP4 de `compressed-tensors` requiere versiones de vLLM/transformers compatibles; el soporte en otros motores de inferencia no está confirmado.
- El repositorio es reciente y sin adopción registrada (0 descargas, 0 likes en el momento de la consulta), por lo que no hay evidencia comunitaria de estabilidad en producción.
- La mención de módulos de audio en la sección de protección de precisión no implica capacidad de audio verificada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/Ajax-9B-NVFP4
- Modelo base: https://huggingface.co/pewdsiepie/Ajax-9B
- Edición MXFP4: https://huggingface.co/IteraCompute/Ajax-9B-MXFP4
- Hub de IteraCompute: https://huggingface.co/IteraCompute
- Plataforma API de IteraCompute: https://iteracompute.com/models/
- Documentación de la API: https://iteracompute.com/docs.html
- Enrutado automático: https://iteracompute.com/auto/
- Precios: https://iteracompute.com/pricing/
- IteraBot (asistente de escritorio): https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
- Releases de IteraBot en GitHub: https://github.com/IteraCompute/IteraBot-Releases
- `compressed-tensors`: https://github.com/vllm-project/compressed-tensors
