# IteraCompute/o11y-1-flash-NVFP4

## Resumen

o11y-1-flash-NVFP4 es una cuantización en precisión mixta NVFP4 (W4A16) del modelo multimodal grafanalabs/o11y-1-flash, publicada por IteraCompute. El modelo base es un VLM de Grafana Labs orientado a observabilidad y SRE, con arquitectura híbrida Qwen3_5ForConditionalGeneration de 64 capas (48 Gated DeltaNet y 16 de atención completa), 333 tensores de visión y 15 tensores `mtp.*` de decodificación especulativa. La cuantización reduce el checkpoint de 51,75 GiB en BF16 a 19,18 GiB (-62,9 %), lo que permite desplegarlo en una única GPU de 24-32 GB (RTX 5090, RTX 4090 o L4).

La propuesta de IteraCompute es preservar en BF16 nativo todos los módulos sensibles (el encoder de visión completo, las compuertas de estado del Gated DeltaNet, los tensores de decodificación especulativa, embeddings, `lm_head` y todas las RMSNorm) y cuantizar únicamente las 400 proyecciones lineales elegibles con NVFP4 E2M1 (`group_size=16`) y escalas FP8-E4M3 por bloque. El resultado declarado es un SQNR medio de 20,461 dB (mínimo 20,43 dB) con un RMSE aproximado del 9,48 %.

Es relevante porque demuestra que un VLM de 27B orientado a dominios técnicos (paneles de Grafana, trazas, métricas) puede ejecutarse en hardware de consumo manteniendo la fidelidad del encoder visual, que es precisamente la parte crítica para leer gráficas y dashboards. La licencia es Apache-2.0 y el artefacto se distribuye en safetensors para vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3_5ForConditionalGeneration: 64 capas (48 Gated DeltaNet + 16 Full-Attention), multimodal (image-text-to-text) |
| Parametros totales | 27B (según la model card del modelo base); el recuento de parámetros del repo no está verificado |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 E2M1 W4A16 con escalas FP8-E4M3 por bloque (`group_size=16`) y `weight_global_scale` FP32; módulos sensibles en BF16/FP32 nativo; formato `compressed-tensors` |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (5 shards, 1.999 tensores; 400 proyecciones cuantizadas = 12,74 GiB + 6,43 GiB en BF16/FP32 nativo) |

## Arquitectura y entrenamiento

El modelo base combina capas Gated DeltaNet (un mecanismo de atención lineal con estado recurrente) con capas de atención completa en una proporción de 48 a 16, lo que reduce el coste de contexto largo frente a un transformer denso puro. Incluye un encoder de visión con 333 tensores para entrada image-text-to-text y 15 tensores `mtp.*` que habilitan decodificación especulativa multi-token. La cuantización de IteraCompute deja intactos en BF16/FP32 los módulos sensibles: todo `model.visual.*`, las compuertas de estado del Gated DeltaNet (`in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`), los tensores `mtp.*`, los 248K `embed_tokens`, `lm_head`, las QK-Norms y todas las RMSNorms. Solo se cuantizan las 400 proyecciones lineales elegibles.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. El proceso de cuantización se documenta como reproducible: se construyó desde el commit fijado `fa9d1604b16a9f6bbbca0604132d75925a3a186c` mediante cuantización en streaming, con preflight estructural (`scripts/validate_artifact.py`), `SHA256SUMS` y `quantization-run.json`.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text): el encoder de visión se conserva íntegro en BF16.
- Comprensión de dashboards de Grafana, trazas y gráficas de métricas (caso de uso declarado del modelo base).
- Razonamiento orientado a observabilidad, SRE y DevOps.
- Decodificación especulativa mediante los tensores `mtp.*` preservados.
- Soporte multilingüe declarado: inglés, chino y multilingüe.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Análisis de dashboards de Grafana: el modelo recibe una captura de un panel y responde preguntas sobre picos, caídas o anomalías en las series; el encoder visual en BF16 nativo preserva la legibilidad de las gráficas.
- Triaje de incidentes SRE: se le pasa una captura de trazas o métricas junto con el contexto del incidente para obtener una hipótesis de causa raíz y siguientes pasos de diagnóstico.
- Asistente de consultas de observabilidad: integrado en una herramienta interna que traduce preguntas en lenguaje natural a consultas de métricas o logs, aprovechando el dominio SRE del modelo base.
- Revisión de alertas en pipelines de guardia: el modelo resume el estado de un panel de alertas y prioriza las señales que requieren intervención humana.
- Generación de documentación operativa: a partir de capturas de paneles y trazas, redactar runbooks o notas post-incidente con las métricas relevantes.
- Despliegue en hardware de consumo para prototipado: con 19,18 GiB de pesos, cabe en una RTX 4090 o RTX 5090 para pruebas locales de un VLM de 27B sin recurrir a A100/H100.
- Evaluación comparativa de cuantizaciones: sirve como referencia NVFP4 frente a la variante MXFP4 del mismo autor para medir el impacto de la cuantización en tareas de visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| Tamano del checkpoint (NVFP4) | 19,18 GiB (20,59 GB) |
| Reduccion vs BF16 (51,75 GiB) | -62,9 % |
| SQNR medio (lineal) | 20,461 dB |
| SQNR minimo | 20,43 dB |
| RMSE aproximado | 9,48 % |
| Proyecciones cuantizadas | 400 |
| Tensores totales | 1.999 (5 shards) |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 19,18 GiB (20,59 GB); con caché KV y overhead de runtime, el objetivo declarado es una GPU de 24-32 GB.
- GPU recomendadas: 1× RTX 5090 (32 GB), 1× RTX 4090 (24 GB) o 1× L4 (24 GB). El modelo base en BF16 requiere 1× A100/H100 de 80 GB o 2× GPU de 32-48 GB.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 5090. NVFP4 está orientado a NVIDIA Blackwell (RTX 5090, PRO 6000, B200); para Hopper/Ampere con Marlin o AMD ROCm el autor recomienda la variante MXFP4.
- Opciones de despliegue: vLLM (librería declarada, formato `compressed-tensors`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano checkpoint | SQNR / rendimiento | Licencia | Hardware objetivo |
|---|---|---|---|---|---|---|
| IteraCompute/o11y-1-flash-NVFP4 | 27B (base) | No disponible | 19,18 GiB | SQNR 20,461 dB | Apache-2.0 | 1× 24-32 GB (Blackwell NVFP4) |
| IteraCompute/o11y-1-flash-MXFP4 | 27B (base) | No disponible | 18,47 GiB | SQNR 18,957 dB | Apache-2.0 | 1× 24 GB (Blackwell, Marlin, ROCm) |
| grafanalabs/o11y-1-flash (BF16) | 27B | No disponible | 51,75 GiB | Referencia | Apache-2.0 | 1× 80 GB o 2× 32-48 GB |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce pérdida de precisión en las proyecciones lineales (RMSE aproximado del 9,48 %); no hay benchmarks de tareas que cuantifiquen el impacto real en calidad.
- NVFP4 está optimizado para NVIDIA Blackwell; en Hopper/Ampere o AMD puede requerir kernels alternativos o no ser la mejor opción (el autor sugiere MXFP4 en esos casos).
- El recuento de parámetros del repo no está verificado; no debe inferirse el tamaño ni la VRAM a partir de él.
- No se documentan sesgos conocidos ni tasas de alucinación.
- La longitud de contexto no está especificada, lo que limita planificar casos de uso con ventanas largas.
- El soporte de tool calling, agentes y modo de razonamiento no está confirmado en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar los términos del modelo base grafanalabs/o11y-1-flash.
- El modelo está especializado en observabilidad/SRE; su rendimiento fuera de ese dominio no está documentado.
- Repo con 45 descargas y 0 likes: ecosistema y validación comunitaria muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/o11y-1-flash-NVFP4
- Modelo base: https://huggingface.co/grafanalabs/o11y-1-flash
- Variante MXFP4: https://huggingface.co/IteraCompute/o11y-1-flash-MXFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
