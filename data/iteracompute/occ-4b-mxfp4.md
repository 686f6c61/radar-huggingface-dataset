# IteraCompute/OCC-4B-MXFP4

## Resumen

OCC-4B-MXFP4 es una cuantización en formato OCP MXFP4 del modelo multimodal OCC-4B, desarrollado por occ-ai sobre la base de Qwen/Qwen3.5-4B y cuantizado por IteraCompute. Se trata de la primera cuantización publicada en formato estándar MXFP4 (E2M1 con escalas E8M0 por grupo de 32 elementos, esquema W4A16) de este modelo, con el objetivo de reducir el peso en disco y en VRAM manteniendo intactas las partes críticas en BF16 nativo.

El modelo base es una arquitectura híbrida multimodal Qwen3.5 (capas DeltaNet recurrentes combinadas con atención completa) orientada a razonamiento, con una ventana de contexto configurada para 32.768 tokens en el ejemplo de despliegue con vLLM. La cuantización reduce los pesos de 8,68 GiB a 3,80 GiB (-56,2%), lo que permite desplegarlo en GPU de 6-8 GB de VRAM, incluidas soluciones de NVIDIA, AMD ROCm y aceleradores compatibles con microscaling abierto.

Es relevante ahora para desarrolladores que quieren ejecutar un modelo multimodal con capacidades de razonamiento y decodificación especulativa en hardware consumer o de gama media, sin perder las partes sensibles del modelo: el codificador de visión, los 15 tensores MTP de decodificación especulativa, las puertas de estado DeltaNet, los embeddings, `lm_head` y todas las normas permanecen en BF16 nativo (2,04 GiB protegidos frente a 1,76 GiB de matrices lineales cuantizadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido multimodal (DeltaNet + atención completa, base Qwen3.5), con cabeza MTP de decodificación especulativa |
| Parametros totales | No disponible (el identificador indica 4B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens (valor del ejemplo de despliegue con vLLM; no se indica máximo teórico) |
| Tipos de cuantizacion | OCP MXFP4 (E2M1 + E8M0, grupo 32, W4A16); 200 matrices decodificadoras cuantizadas, resto en BF16 |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (1 shard, 3,80 GiB / 4,08 GB; repo de 4,1 GB), compatible con `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo base es OCC-4B (occ-ai/OCC-4B), derivado de Qwen/Qwen3.5-4B, con 32 capas híbridas que combinan DeltaNet (atención recurrente lineal con puertas de estado) y atención completa, más un codificador de visión con fusionador para entrada imagen-texto. La cabeza MTP aporta 15 tensores dedicados a decodificación especulativa. La cuantización MXFP4 afecta a 200 matrices lineales del decodificador (1,76 GiB empaquetados), con escalas compartidas de potencia de dos E8M0 por grupo de 32, mientras que 2,04 GiB se mantienen en BF16: codificador de visión, fusionador, `mtp.*`, puertas de estado DeltaNet, `embed_tokens`, `lm_head` y todas las normas.

La reconstrucción de pesos medida alcanza un SQNR medio de 18,974 dB (mínimo 18,64 dB, o RMSE equivalente del 11,25%) frente al modelo BF16 upstream (revisión `4dcad63aff62cb87d86f5c7c7899cd438f95db53`). El proceso se verificó con SHA256SUMS y comprobaciones de cero valores NaN/Inf y divisibilidad por grupo 32. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación (RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto y entrada imagen-texto (pipeline `image-text-to-text`).
- Razonamiento explícito, coherente con la etiqueta `reasoning` del modelo base OCC.
- Capacidades multimodales con codificador de visión conservado en BF16.
- Decodificación especulativa mediante cabeza MTP (15 tensores protegidos en BF16).
- Soporte multilingüe declarado (en, zh, multilingüe).
- Contexto largo habilitado hasta 32.768 tokens en el ejemplo oficial con vLLM.
- Diseñado para ser compatible con endpoints y con el runtime `compressed-tensors` de vLLM.

## Casos de uso

- Atención al cliente multimodal: conversaciones multi-turno en inglés o chino con contexto de hasta 32.768 tokens y entradas con imagen, usando la ventana larga y el codificador de visión.
- Análisis de documentos con imagen: extracción y razonamiento sobre capturas, diagramas o tablas escaneadas en flujos de oficina, aprovechando que el codificador de visión permanece en BF16.
- Asistente de escritorio local: integración en apliaciones como IteraBot o agentes local-first sobre una única GPU de 6-8 GB, reduciendo el coste de memoria a 3,80 GiB de pesos.
- Despliegue económico en producción con vLLM: servidor multimodal con `--max-model-len 32768` sobre GPU de gama media o aceleradores AMD ROCm, gracias al soporte de MXFP4 en `compressed-tensors`.
- Prototipado e investigación multimodal en equipos pequeños: permite ejecutar un modelo de ~4B con visión y razonamiento en RTX consumer sin depender de cuantizaciones propietarias.
- Evaluación de cuantización microscaling: referencia reproducible (SHA256SUMS, SQNR medido) para estudios sobre el impacto de MXFP4 en modelos híbridos DeltaNet con decodificación especulativa.
- Aplicaciones de razonamiento con imagen y contexto largo: por ejemplo, revisión de documentos complejos o soporte técnico con historial extenso, gracias a la combinación de contexto de 32K y capa MTP para acelerar generación.

## Benchmarks y rendimiento

La model card declara un `model-index` sin resultados de evaluación (`results: []`). No se han publicado resultados de benchmarks en la información disponible. Como telemetría de cuantización sí se reporta un SQNR medio de 18,974 dB (mínimo 18,64 dB, RMSE equivalente 11,25%) medido sobre 938 tensores de salida frente al modelo BF16 upstream.

## Requisitos de hardware

- VRAM estimada: alrededor de 3,80 GiB de pesos en MXFP4; con caché KV y overhead del runtime, el autor indica un objetivo mínimo de 1 GPU de 6-8 GB (frente a 1 GPU de 12 GB para el BF16).
- GPU recomendadas: NVIDIA Blackwell y GPUs con soporte de aceleración FP4; AMD CDNA 3/4 (ROCm); aceleradores Open Compute compatibles con microscaling; en la práctica también GPUs consumer de 8 GB con soporte de `compressed-tensors` en vLLM.
- Cabe en GPU consumer: sí, en GPUs con 6-8 GB de VRAM compatibles con el runtime (la lista exacta de modelos no se detalla en la información disponible).
- Opciones de despliegue: vLLM >= 0.8.5 con `transformers>=4.51.0` y `compressed-tensors` (comando de ejemplo en la model card con `--dtype bfloat16 --max-model-len 32768 --gpu-memory-utilization 0.90`); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; la cabeza MTP incluida está pensada para decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCC-4B-MXFP4 (este) | ~4B (no disponible exacto) | 32.768 tokens | OCP MXFP4 (E2M1+E8M0, grupo 32), 3,80 GiB | Apache-2.0 | Hugging Face, vLLM |
| occ-ai/OCC-4B (BF16) | ~4B (no disponible exacto) | no disponible | BF16, 8,68 GiB | Apache-2.0 | Hugging Face |
| IteraCompute/OCC-4B-NVFP4 | ~4B (no disponible exacto) | no disponible | NVFP4, NVIDIA Blackwell | Apache-2.0 (heredada) | Hugging Face |
| Qwen/Qwen3.5-4B | ~4B (no disponible exacto) | no disponible | BF16 | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre variantes en la información proporcionada; la única métrica comparable es el peso en disco (8,68 GiB BF16 frente a 3,80 GiB MXFP4 y la variante NVFP4 para Blackwell).

## Limitaciones y advertencias

- La cuantización introduce pérdida de precisión: SQNR de 18,974 dB y RMSE equivalente del 11,25% en la reconstrucción de pesos; puede degradar tareas sensibles a precisión numérica (matemáticas, código de baja frecuencia).
- El formato MXFP4 requiere runtimes con soporte de `compressed-tensors` y microscaling; no funciona en inferencia estándar en BF16 ni en backends sin soporte FP4.
- Los datos de entrenamiento, sesgos y alineación del modelo base no se detallan en la información disponible; el riesgo de alucinación es el propio de un modelo de ~4B sin evaluación publicada.
- Idiomas principalemente en y zh; el rendimiento en otros idiomas no está verificado.
- No hay resultados de benchmarks publicados que permitan validar la calidad frente al modelo BF16 original.
- La licencia Apache-2.0 se hereda del upstream, lo que permite uso comercial, pero se recomienda verificar los términos de occ-ai/OCC-4B y Qwen/Qwen3.5-4B antes de desplegar en producción.
- El modelo se publicó el 2026-12-31 sin descargas ni valoraciones registradas; no existe evidencia comunitaria de estabilidad en producción.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/IteraCompute/OCC-4B-MXFP4
- Modelo base (OCC-4B): https://huggingface.co/occ-ai/OCC-4B
- Modelo base original (Qwen3.5-4B): https://huggingface.co/Qwen/Qwen3.5-4B
- Edición NVFP4: https://huggingface.co/IteraCompute/OCC-4B-NVFP4
- Nota de reproducción en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/55_colab_occ_4b_nvfp4_mxfp4.ipynb
- Colección de cuantizaciones FP4/FP8 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-174-models-6b17b7402d966c3919ccd775
- Perfil de IteraCompute en Hugging Face: https://huggingface.co/IteraCompute
- Plataforma y API de IteraCompute: https://iteracompute.com/ y https://iteracompute.com/models/
- IteraBot (escritorio): https://iteracompute.com/harness/ y https://apps.microsoft.com/detail/9MT45W3LQC6N
- Especificación OCP Microscaling v1.0: https://www.opencompute.org/documents/ocp-microscaling-formats-mx-v1-0-spec-final-pdf
