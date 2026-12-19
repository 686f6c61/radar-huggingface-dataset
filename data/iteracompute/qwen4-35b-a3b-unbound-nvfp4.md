# IteraCompute/Qwen4-35B-A3B-Unbound-NVFP4

## Resumen

Qwen4-35B-A3B-Unbound-NVFP4 es una cuantización mixta de precisión del modelo base nokeepai/Qwen4-35B-A3B-Unbound, publicada por IteraCompute. Se trata de un modelo MoE multimodal de la familia Qwen4 con 35.000 millones de parámetros totales y 3.000 millones activos por token, orientado a generación de texto, razonamiento, tool calling y despliegue en una única GPU de 32 GB.

La contribución principal de esta variante es la compresión de los pesos: los 80 stacks de expertos enrutados (`FusedMoE`, 40 capas × 256 expertos) se cuantizan a NVFP4 E2M1 con `group_size=16` y escalas FP8-E4M3, mientras que la tabla Per-Layer Embedding (PLE) de 128 shards pasa de 38,19 GiB en BF16 a 19,07 GiB en FP8. El resultado son 24,57 GiB de pesos residentes en GPU y 43,64 GiB en disco, frente a los 105,84 GiB del checkpoint BF16 original (una reducción del 58,8 %).

Es relevante porque permite ejecutar un modelo MoE multimodal de 35B con contexto largo y decodificación especulativa en hardware consumer Blackwell (RTX 5090 de 32 GB), manteniendo en BF16 nativo todos los subsistemas sensibles: capas de atención lineal Gated DeltaNet, atención dispersa QSA, routers, expertos compartidos, encoder de visión, embeddings y cabezas de decodificación especulativa MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida Qwen4 (`Qwen4MoeForConditionalGeneration`): 30 capas Gated DeltaNet (atención lineal) + 10 capas QSA (atención dispersa con indexer), más encoder de visión |
| Parametros totales | 35B (según nomenclatura del modelo; recuento no verificado) |
| Parametros activos | 3B (según nomenclatura A3B; recuento no verificado) |
| Longitud de contexto | No disponible explícitamente; se menciona recuperación RULER a 32K con 40/40 |
| Tipos de cuantizacion | NVFP4 E2M1 (`group_size=16`) para expertos enrutados FusedMoE; FP8-E4M3 para la tabla PLE; BF16 nativo para el resto de subsistemas; esquema W4A16 con `compressed-tensors` |
| Idiomas soportados | Inglés, chino y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE híbrida con 40 capas: 30 capas de Gated DeltaNet (`linear_attn.*`), un mecanismo de atención lineal con estado recurrente, y 10 capas de QSA (`self_attn.*`) con atención dispersa e indexer. Cada capa MoE dispone de 256 expertos enrutados más un experto compartido, con routers `mlp.gate` y `shared_expert_gate`, además de hyper-connection mixers. El modelo incluye un encoder de visión con 333 tensores (`model.visual.*`) y 31 tensores de decodificación especulativa MTP (`mtp.*`).

La cuantización de IteraCompute actúa únicamente sobre los expertos enrutados (`targets: ["FusedMoE"]`, `ignore: ["re:^(?!.*experts).*$", "lm_head"]`), preservando byte a byte en BF16 las capas de atención, routers, expertos compartidos, visión, embeddings y MTP. La fidelidad de la cuantización se reporta con un SQNR medio de 20,476 dB (mínimo 20,42 dB) y un RMSE aproximado del 9,47 %. El build se generó desde el commit fijado `51d1db697eb4613ba5aa478d485f0df0feb06190` con verificación estructural y sumas SHA256 publicadas. No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO).

## Capacidades

- Generación de texto y razonamiento en inglés, chino y otros idiomas.
- Tool calling y function calling: el modelo base reporta un 94 % de llamadas exactas en BFCL.
- Capacidades multimodales mediante el encoder de visión preservado en BF16.
- Razonamiento multi-paso y uso en agentes, con menor tasa de rechazos (0,2 % en unboundBench frente al 37,0 % del modelo sin ajustar).
- Recuperación en contexto largo: 40/40 en RULER a 32K.
- Decodificación especulativa mediante los tensores MTP incluidos.
- Reducción del 87 % en deriva de escritura multilingüe (18 respuestas marcadas frente a 136 de 408).

## Casos de uso

- Asistente de código en estación de trabajo: con 24,57 GiB de pesos residentes cabe en una RTX 5090 de 32 GB, permitiendo autocompletado, generación de funciones y refactorización local sin depender de la nube.
- Agentes con tool calling en producción: el 94 % de llamadas exactas en BFCL y el bajo índice de rechazos lo hacen adecuado para pipelines que invocan APIs externas, con moderación y aprobación humana añadidas.
- Análisis de documentos largos: la recuperación 40/40 en RULER a 32K permite resumir contratos, informes o expedientes de decenas de miles de tokens en una sola pasada.
- Atención al cliente multilingüe: el soporte de inglés, chino y multilingüe con baja deriva de escritura reduce la necesidad de modelos separados por idioma.
- Procesamiento de documentos con imágenes: el encoder de visión en BF16 permite extraer información de capturas, formularios o gráficos combinados con texto.
- Despliegue en edge o servidor pequeño: el offload de la tabla PLE a RAM o SSD con `--engram-config '{"disk_offload":true}'` permite servir el modelo en equipos con 32 GB de VRAM y almacenamiento NVMe.
- Evaluación e investigación de cuantización: el repositorio incluye `quantization-run.json`, sumas SHA256 y un notebook de Colab para reproducir el proceso.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base `nokeepai/Qwen4-35B-A3B-Unbound` comparado con su versión BF16 previa, según la model card:

| Benchmark | BF16 previo | Unbound (base de esta cuantización) |
|---|---|---|
| MMLU | 72,0 % | 81,3 % |
| BFCL tool calling (exacto) | 88 % | 94 % |
| RULER 32K retrieval | no disponible | 40/40 |
| Deriva de escritura multilingüe | 136/408 marcadas | 18/408 marcadas (-87 %) |
| unboundBench refusals | 37,0 % | 0,2 % |

No se han publicado resultados de benchmarks específicos para la versión cuantizada NVFP4 más allá de las métricas de fidelidad de cuantización (SQNR medio 20,476 dB, RMSE ≈ 9,47 %).

## Requisitos de hardware

- VRAM para inferencia: 24,57 GiB de pesos residentes en GPU con el offload de PLE activado (`--engram-config '{"disk_offload":true}'`); la tabla PLE de 19,07 GiB reside en RAM o SSD.
- GPU recomendadas: RTX 5090 de 32 GB (objetivo declarado del build, arquitectura Blackwell para NVFP4); GPUs Blackwell de centro de datos (B100/B200) por soporte nativo de NVFP4.
- Compatibilidad consumer: sí, en RTX 5090; no cabe en GPUs de 24 GB sin cuantización adicional o descarga parcial.
- Opciones de despliegue: vLLM (librería declarada, con soporte de `compressed-tensors` y offload de PLE); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| IteraCompute/Qwen4-35B-A3B-Unbound-NVFP4 | 35B totales / 3B activos | 32K (RULER) | Apache-2.0 | Hugging Face, vLLM |
| nokeepai/Qwen4-35B-A3B-Unbound (BF16) | 35B / 3B | 32K (RULER) | Apache-2.0 | Hugging Face, 105,84 GiB en disco |
| IteraCompute/Qwen4-35B-A3B-Unbound-MXFP4 | 35B / 3B | 32K (RULER) | Apache-2.0 | Hugging Face, variante gemela para hardware no Blackwell |

La comparativa con modelos de otras familias (por ejemplo, otros MoE de 30-40B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 requiere hardware Blackwell para aprovechar la aceleración nativa; en GPUs anteriores el rendimiento puede degradarse o no ser compatible.
- El modelo base reduce drásticamente los rechazos (0,2 % en unboundBench), por lo que es imprescindible añadir moderación, filtros de política y aprobación humana antes de conectarlo a herramientas externas o flujos automatizados.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad para esta variante.
- El SQNR de 20,476 dB indica una cuantización agresiva en los expertos; tareas que dependan de matices finos en las rutas expertas pueden verse afectadas.
- Los datos de parámetros (35B/3B) provienen de la nomenclatura del modelo y no de un recuento verificado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y sus derivados deben conservar los avisos correspondientes.
- No hay información sobre sesgos conocidos ni sobre el proceso de entrenamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Qwen4-35B-A3B-Unbound-NVFP4
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Variante MXFP4: https://huggingface.co/IteraCompute/Qwen4-35B-A3B-Unbound-MXFP4
- Colección de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
