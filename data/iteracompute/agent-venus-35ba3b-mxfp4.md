# IteraCompute/Agent-Venus-35BA3B-MXFP4

## Resumen
Agent-Venus-35BA3B-MXFP4 es una cuantización de precisión mixta del modelo multimodal y agéntico inclusionAI/Agent-Venus-35BA3B, publicada por IteraCompute. Empaqueta los expertos enrutados del bloque FusedMoE en formato OCP MXFP4 (grupo de 32, búsqueda de exponentes E8M0 por bloques) y comprime la tabla PLE de 20B a FP8-E4M3, manteniendo enteramente en BF16 las capas de atención, los mezcladores Hyper-Connection, los expertos compartidos, los routers, el codificador visual y la cabecera de salida. El resultado es un checkpoint de 42,70 GiB en disco con 23,63 GiB de pesos residentes en GPU, frente a los 105,84 GiB y aproximadamente 67,69 GiB del original en BF16 (reducción del 59,6 % en disco).

El modelo base está orientado a agentes: uso de herramientas, control de escritorio y navegador (computer-use y GUI), razonamiento multi-paso y seguridad de comportamiento. La variante MXFP4 conserva las capacidades del modelo original mientras reduce los requisitos de memoria hasta el punto de poder ejecutarse en una única GPU de 32 GB como la RTX 5090 (vía kernels Blackwell/ROCm nativos o Marlin W4A16 en Hopper y Ampere). Su licencia Apache 2.0 y la disponibilidad de pesos safetensors compatibles con vLLM lo convierten en una opción desplegable en infraestructura propia sin dependencias propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con hibridación de Gated DeltaNet y QSA (atención dispersa), más Hyper-Connection y tabla PLE; formato cuantizado OCP MXFP4 + FP8 PLE |
| Parametros totales | 35B total (nomenclatura del modelo, 35BA3B); recuento sin verificar, no inferir tamaño de pesos a partir de él |
| Parametros activos | Aproximadamente 3B (denominación A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | OCP MXFP4 (FusedMoE, group_size=32, E8M0 MSE), FP8-E4M3 (tabla PLE), BF16 nativo para el resto; W4A16 Marlin |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors; librería vllm |

## Arquitectura y entrenamiento
El modelo base integra un bloque MoE con expertos compartidos y enrutados (30 capas Gated DeltaNet más 10 capas QSA de atención dispersa), mezcladores Hyper-Connection y una tabla PLE de 20B organizada en 128 shards. La cuantización de IteraCompute sustituye los pesos de los 20.480 slices de expertos enrutados por bloques OCP MXFP4 de 32 elementos, aplicando una búsqueda E8M0 de tres candidatos por bloque (`{E_base - 1, E_base, E_base + 1}`) para minimizar el error de reconstrucción; la tabla PLE se comprime a FP8-E4M3 (19,07 GiB). Todo lo demás permanece en BF16 (capas de atención, mixers, expertos compartidos, routers, codificador visual de 27 bloques, `embed_tokens`, `lm_head` y tensores MTP).

La model card no detalla el proceso de entrenamiento del modelo base (número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO); esa información no está disponible en la documentación proporcionada. La calidad de la cuantización se reporta mediante una métrica de fidelidad de pesos (SQNR medio de 18,907 dB, mínimo de 17,76 dB, equivalente a un RMSE de aproximadamente 11,34 %). El artefacto se construyó a partir del commit f24ab44072b4ab86b52c4c4ea2d2571aaf64b403 con validación estructural y checksums SHA256.

## Capacidades
- Generación de texto multimodal (pipeline image-text-to-text) con acceso al codificador visual de 27 bloques.
- Uso de herramientas y function calling, orientado a ecosistemas MCP.
- Computer-use y GUI: interacción con escritorio y navegador (reportado 83,1 % en OSWorld-Verified).
- Razonamiento multi-paso y ejecución de tareas agenticas de largo horizonte.
- Ejecución en terminal y entornos técnicos (Terminal-Bench 2.1: 86,7 %).
- Evaluación de seguridad de comportamiento (81,6 de media en 10 benchmarks de seguridad).
- Multilingüismo limitado a inglés y chino.

## Casos de uso
- Automatización de escritorio y GUI: el modelo puede operar aplicaciones nativas mediante computer-use, obteniendo 83,1 % en OSWorld-Verified, lo que lo hace apto para tareas de RPA complejas en entornos controlados.
- Agentes de navegador y web: la combinación de razonamiento multi-paso y control visual permite ejecutar flujos de compra o extracción de datos en webs dinámicas, con la ventaja de una ventana de memoria reducida en GPU.
- Orquestación de herramientas MCP: su rendimiento de 85,7 % en MCP-Atlas sugiere que puede usarse como planificador de llamadas a herramientas en arquitecturas multi-servidor.
- Asistentes de ingeniería en terminal: su puntuación de 86,7 % en Terminal-Bench 2.1 permite integrarlo en pipelines de CI/CD como agente que ejecuta comandos y corrige errores.
- Seguridad y moderación de agentes: el modelo base está evaluado en 10 benchmarks de comportamiento (81,6 de media) y puede emplearse como modelo de control para detectar acciones peligrosas de otros agentes.
- Despliegue en estaciones de trabajo de desarrollador: con 23,63 GiB de pesos residentes en GPU, es viable en una RTX 5090 de 32 GB, lo que facilita demos locales de computer-use sin servidores dedicados.
- Evaluación e investigación de cuantización: el checkpoint incluye SQNR detallado por bloque y scripts de validación, sirviendo como referencia reproducible para estudiar pérdida de calidad en formatos MXFP4.

## Benchmarks y rendimiento
La model card reporta los siguientes resultados del modelo base en benchmarks agenticos y de seguridad:

| Benchmark | Agent-Venus-35BA3B | Qwen4-35B-A3B |
|---|---|---|
| Media de 20 benchmarks agenticos | 64,3 | 57,3 |
| OSWorld-Verified | 83,1 % (+21,9 pp) | 61,2 % (derivado) |
| WeaveBench | 79,0 % | No disponible |
| MCP-Atlas | 85,7 % | No disponible |
| Terminal-Bench 2.1 | 86,7 % | No disponible |
| Media de 10 benchmarks de seguridad | 81,6 | No disponible |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible. Tampoco se reportan benchmarks específicos del checkpoint MXFP4 frente al BF16 original (solo métricas de fidelidad de pesos: SQNR medio 18,907 dB, mínimo 17,76 dB).

## Requisitos de hardware
- VRAM de pesos en GPU: 23,63 GiB con offload de PLE a RAM/NVMe; 42,70 GiB de disco total.
- Tarjetas con soporte nativo MXFP4: NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200) y AMD ROCm (MI350X/MI355X).
- Tarjetas vía Marlin W4A16: Hopper (H100) y Ampere (A100, RTX 3090, RTX 4090).
- Viabilidad en GPU de consumo: sí, en RTX 5090 (32 GB) usando kernels Blackwell; en RTX 4090 (24 GB) solo con Marlin W4A16 y el offload de PLE a memoria host.
- Opciones de despliegue: vLLM con `--engram-config '{"disk_offload":true}'`; el modelo no está preparado para llama.cpp u Ollama según los formatos declarados.
- Latencia y throughput: no disponibles en la documentación.

## Comparativa con modelos similares

| Modelo | Parametros | Formato/Pesos GPU | Contexto | Rendimiento agentico | Licencia |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B (BF16) | 35B total / ~3B activos | BF16, ~67,69 GiB GPU | No disponible | Media 64,3 (20 benchmarks) | Apache 2.0 |
| Agent-Venus-35BA3B-MXFP4 (este) | 35B total / ~3B activos | MXFP4 + FP8 PLE, 23,63 GiB GPU | No disponible | SQNR 18,907 dB (benchmark sin publicar) | Apache 2.0 |
| Agent-Venus-35BA3B-NVFP4 | 35B total / ~3B activos | NVFP4, no disponible | No disponible | No disponible | Apache 2.0 |
| Qwen4-35B-A3B | 35B total / ~3B activos | BF16 | No disponible | Media 57,3 | No disponible |

La diferencia entre la variante MXFP4 y la NVFP4 radica en el kernel objetivo: MXFP4 para Blackwell y ROCm con E8M0 por bloques, NVFP4 orientado a plataformas NVIDIA NVFP4. El modelo base supera a Qwen4-35B-A3B en 19 de 20 benchmarks agenticos según la model card.

## Limitaciones y advertencias
- La cuantización introduce pérdida de fidelidad de pesos (SQNR mínimo 17,76 dB, RMSE ~11,34 %); los resultados de benchmarks del checkpoint cuantizado no están publicados y pueden diferir del BF16.
- Solo se declaran inglés y chino; no hay soporte multilingüe verificado para otros idiomas.
- La longitud de contexto no está documentada, lo que impide garantizar ventanas largas en producción.
- Los sesgos específicos del modelo base no están documentados en la información disponible; al tratarse de un modelo agentico con computer-use, existe riesgo de acciones erróneas o alucinadas sobre el entorno, y se recomienda supervisión humana en tareas críticas.
- El recuento de parámetros de la etiqueta no está verificado por el autor; no debe usarse para estimar requisitos de VRAM.
- La licencia Apache 2.0 permite uso comercial, pero las restricciones concretas del modelo base y de los kernels (Marlin, ROCm) deberían revisarse en sus respectivos repositorios.
- El despliegue en RTX 4090 u otras GPU de 24 GB requiere Marlin W4A16 y offload de PLE, lo que añade latencia y complejidad operativa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Agent-Venus-35BA3B-MXFP4
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Variante NVFP4: https://huggingface.co/IteraCompute/Agent-Venus-35BA3B-NVFP4
- Colección de cuantizaciones IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Sitio de IteraCompute: https://iteracompute.com/models/
- Harness IteraBot: https://iteracompute.com/harness/
