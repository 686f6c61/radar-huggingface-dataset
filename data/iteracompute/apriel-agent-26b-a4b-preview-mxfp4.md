# IteraCompute/Apriel-Agent-26B-A4B-Preview-MXFP4

## Resumen

Apriel-Agent-26B-A4B-Preview-MXFP4 es una cuantización en formato OCP MXFP4 del modelo multimodal ServiceNow-AI/Apriel-Agent-26B-A4B-Preview, publicada por IteraCompute. El modelo base es un agente empresarial multimodal con arquitectura MoE dispersa de 30 capas y 128 expertos (26 000 millones de parámetros totales, 4000 millones activos) más una torre de visión SigLIP, pensado para flujos de trabajo agénticos con uso de herramientas.

La cuantización reduce el checkpoint de 48,07 GiB en BF16 a 16,10 GiB (-66,5 %), lo que permite desplegar el modelo en una sola GPU de 24 GB (Blackwell, Marlin o AMD ROCm). Se cuantizan 7770 proyecciones con MXFP4 (group_size=32, escalas E8M0 seleccionadas por búsqueda MSE de tres candidatos por bloque), manteniendo en BF16 nativo todas las capas de autoatención, los routers MoE, la torre de visión completa, los embeddings y las normalizaciones.

La relevancia actual radica en que combina un modelo agéntico multimodal de gama empresarial con un formato FP4 abierto y verificable (licencia MIT), con fidelidad media de 18,961 dB de SQNR, lo que facilita su evaluación y despliegue en infraestructura de una sola GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa (Gemma4ForConditionalGeneration): 30 capas, 128 expertos, más torre de visión SigLIP |
| Parametros totales | 26 000 millones (26B) |
| Parametros activos | 4000 millones (4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (group_size=32, escalas E8M0, MSE de 3 candidatos por bloque); módulos sensibles en BF16 nativo |
| Idiomas soportados | inglés, chino, multilingüe |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), 4 shards, 1163 tensores; librería vllm |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE dispersa de 30 capas con 128 expertos, 26B parámetros totales y 4B activos por token, combinada con una torre de visión SigLIP (`model.vision_tower.*` y `embed_vision`) para entrada image-text-to-text. La cuantización MXFP4 actúa sobre 7770 proyecciones lineales elegibles (11,56 GiB), con escalas de potencia de dos E8M0 seleccionadas mediante búsqueda MSE de tres candidatos por bloque de 32 elementos, logrando un RMSE aproximado del 11,27 %. Se preservan en BF16 nativo las 30 capas de autoatención, los routers MoE, la torre de visión completa, `layer_scalar`, los embeddings atados de 262K y todas las normalizaciones de capa, para mantener estables los logits de enrutamiento y la atención en contexto largo.

La build se generó a partir del commit fijado `744fa2d243bc242d217e595352ecb8040f4f8838` mediante cuantización en streaming reproducible, con preflight estructural (`scripts/validate_artifact.py`), `SHA256SUMS` y `quantization-run.json`. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text) con torre de visión SigLIP.
- Soporte de tool calling y function calling, orientado a flujos agénticos.
- Razonamiento multi-paso y uso de agentes en entornos empresariales.
- Capacidades multilingües (inglés, chino y otros idiomas).
- Enrutamiento MoE con 128 expertos y 4B parámetros activos por token.
- Compatible con decodificación en vLLM con kernels Marlin, Blackwell y ROCm.
- Sin datos disponibles sobre modo thinking explícito, audio u otras modalidades.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multiturno con contexto multimodal (capturas, documentos) gracias a la torre de visión y al soporte de tool calling para consultar sistemas internos.
- Automatización de flujos empresariales con agentes: puede encadenar llamadas a herramientas en pipelines de back-office (gestión de tickets, extracción de datos de formularios) con 4B parámetros activos por token, lo que reduce coste de inferencia.
- Análisis de documentos e interfaces: la torre de visión en BF16 nativo permite leer capturas de UI y documentos escaneados para tareas de grounding y extracción estructurada.
- Asistente de código con herramientas: el soporte de function calling permite integrarlo en IDE o CI/CD para invocar comandos, ejecutar tests y consultar repositorios.
- Despliegue en una sola GPU de 24 GB: adecuado para prototipos y entornos de producción con presupuesto de VRAM limitado (RTX 4090, RTX 5090, L4, AMD ROCm).
- Evaluación de cuantización FP4: útil como referencia para comparar fidelidad MXFP4 frente a NVFP4 en cargas agénticas multimodales.
- Sistemas multilingües inglés-chino: atención y generación en ambos idiomas para soporte regional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento reportados son de fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| Tamano safetensors BF16 (referencia) | 48,07 GiB (51,61 GB) |
| Tamano safetensors MXFP4 (esta build) | 16,10 GiB (17,28 GB) |
| Reduccion vs BF16 | -66,5 % |
| SQNR medio lineal | 18,961 dB |
| SQNR minimo | 18,39 dB |
| RMSE aproximado | 11,27 % |
| Proyecciones cuantizadas | 7770 (11,56 GiB) |
| Modulos preservados en BF16/FP32 | 4,53 GiB |

## Requisitos de hardware

- VRAM estimada: 16,10 GiB de pesos en MXFP4; con overhead de KV cache y activaciones, encaja en una GPU de 24 GB.
- GPU recomendadas: 1× 24 GB en Blackwell (RTX 5090, PRO 6000), Marlin (Ampere/Hopper) o AMD ROCm; alternativa NVFP4 para 24-32 GB (RTX 4090, L4).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 5090 (24-32 GB).
- Opciones de despliegue: vLLM (librería declarada), con kernels Marlin, Blackwell y ROCm; no se indica soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano checkpoint | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apriel-Agent-26B-A4B-Preview (BF16) | 26B totales / 4B activos | no disponible | 48,07 GiB | MIT | Hugging Face |
| Apriel-Agent-26B-A4B-Preview-NVFP4 | 26B totales / 4B activos | no disponible | 16,78 GiB | MIT | Hugging Face |
| Apriel-Agent-26B-A4B-Preview-MXFP4 (esta build) | 26B totales / 4B activos | no disponible | 16,10 GiB | MIT | Hugging Face |

La build NVFP4 ofrece mayor fidelidad (20,461 dB de SQNR medio) con group_size=16 y escalas FP8-E4M3, orientada a Blackwell; la MXFP4 prioriza compatibilidad entre proveedores (Blackwell, Marlin, ROCm) con un checkpoint ligeramente menor. No se dispone de comparativas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización MXFP4 introduce pérdida de fidelidad (SQNR medio 18,961 dB, RMSE ≈ 11,27 %); puede degradar tareas sensibles a precisión numérica.
- Riesgo de alucinación inherente a modelos generativos; no se documentan evaluaciones de seguridad ni de sesgo.
- Longitud de contexto no especificada; no se garantiza comportamiento en ventanas muy largas pese a preservar atención en BF16.
- Idiomas soportados limitados a inglés, chino y multilingüe sin detalle de cobertura.
- Licencia MIT permite uso comercial, pero el modelo base es un preview y no se documentan garantías de producción.
- Despliegue dependiente de vLLM y kernels específicos (Marlin, Blackwell, ROCm); no hay soporte declarado para llama.cpp u Ollama.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/IteraCompute/Apriel-Agent-26B-A4B-Preview-MXFP4
- Modelo base: https://huggingface.co/ServiceNow-AI/Apriel-Agent-26B-A4B-Preview
- Build NVFP4 hermana: https://huggingface.co/IteraCompute/Apriel-Agent-26B-A4B-Preview-NVFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Sitio de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
