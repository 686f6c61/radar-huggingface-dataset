# IteraCompute/DR-Tulu2-4B-MXFP4

## Resumen

DR-Tulu2-4B-MXFP4 es una cuantización en formato OCP MXFP4 del modelo allenai/DR-Tulu2-4B, un agente de deep research de 4B parámetros entrenado con RL por el Allen Institute for AI (Ai2) sobre la base Qwen3.5-4B. El modelo original está diseñado para ejecutar hasta 150 llamadas a herramientas por rollout en dominios de web general, ciencia y finanzas. Esta versión, publicada por IteraCompute, reduce el peso del checkpoint de 8,46 GiB en BF16 a 3,58 GiB (-57,7%) mediante cuantización de bloques de 32 elementos con escalas E8M0.

La relevancia de esta build radica en que habilita la inferencia de un agente de búsqueda de contexto largo (hasta 128K tokens según la model card) en GPUs consumer de 8-12 GB, manteniendo kernels nativos W4A4 FP4 en Blackwell (SM100+), W4A16 Marlin en Ampere/Ada/Hopper y soporte ROCm en AMD Instinct. La cuantización preserva en BF16 nativo las 24 compuertas de estado recurrente Gated DeltaNet, los embeddings ligados de 248.320 tokens, las RMSNorms y los 297 tensores de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas Gated DeltaNet (atención lineal recurrente) y atención estándar, más torre visual; base Qwen3.5-4B |
| Parametros totales | 4B (según nombre del modelo base; recuento no verificado en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 128K tokens (mencionado en la model card para rollouts de deep research) |
| Tipos de cuantizacion | MXFP4 (W4A4 nativo en Blackwell, W4A16 Marlin en Ampere/Ada/Hopper), group_size=32, escalas E8M0 uint8; esquema compressed-tensors `mxfp4-pack-quantized` |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compressed-tensors), librería vllm |

## Arquitectura y entrenamiento

El modelo base allenai/DR-Tulu2-4B se construye sobre Qwen3.5-4B, una arquitectura híbrida que combina capas de atención estándar con capas Gated DeltaNet, un mecanismo de atención lineal con estado recurrente. La model card de esta cuantización menciona explícitamente 24 compuertas de estado recurrente Gated DeltaNet (`in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`, `norm`), un vocabulario ligado de 248.320 tokens y 297 tensores visuales, lo que confirma que el modelo incorpora capacidad multimodal de visión además del backbone de lenguaje.

El entrenamiento del modelo base consistió en RL sobre Qwen3.5-4B para convertirlo en un agente de deep research capaz de ejecutar hasta 150 llamadas a herramientas por rollout en dominios de web general, ciencia y finanzas. La cuantización MXFP4 aplicada por IteraCompute cubre 200 matrices del backbone de lenguaje con una búsqueda de 3 candidatos de exponente E8M0 por bloque de 32 elementos para minimizar el error cuadrático de reconstrucción, logrando un SQNR medio de 18,974 dB (mínimo 18,64 dB, RMSE ≈ 11,25%). Se preservan en BF16 nativo los embeddings, las normas, las compuertas recurrente y todos los tensores de visión.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso orientado a investigación.
- Tool calling y function calling nativo, con soporte para hasta 150 llamadas a herramientas por rollout.
- Comportamiento de agente de búsqueda (search agent): planificación, consulta a herramientas externas, síntesis de resultados.
- Deep research en dominios de web general, ciencia y finanzas.
- Capacidad multimodal de visión (297 tensores visuales preservados en BF16).
- Contexto largo de hasta 128K tokens para trayectorias de búsqueda multi-turno.
- Multilingüe limitado a inglés y chino.
- Modo de razonamiento con etiquetas think (heredado del modelo base Qwen3.5).

## Casos de uso

- Agente de investigación web automatizada: el modelo puede orquestar búsquedas, leer páginas y sintetizar informes con hasta 150 llamadas a herramientas por rollout y 128K tokens de contexto, lo que permite tareas de research multi-fuente sin truncar evidencia.
- Asistente de análisis financiero: con soporte para tool calling y entrenamiento específico en dominio finance, puede consultar APIs de datos de mercado, calcular métricas y redactar resúmenes estructurados.
- Búsqueda científica asistida: el entrenamiento en dominio science y el contexto largo permiten resumir literatura, cruzar referencias y generar hipótesis con trazabilidad de fuentes.
- Despliegue en estaciones de trabajo con GPU consumer: al ocupar 3,58 GiB de pesos, cabe en RTX 4090, RTX 5090 y GPUs de 8-12 GB, habilitando agentes de búsqueda locales sin depender de la nube.
- Integración en pipelines RAG con vLLM: el formato compressed-tensors es nativo de vLLM, por lo que se puede servir con kernels Marlin W4A16 en Ampere/Hopper o W4A4 en Blackwell sin conversión adicional.
- Atención al cliente con acceso a herramientas: el soporte de function calling y contexto de 128K permite gestionar conversaciones multi-turno con consulta a bases de conocimiento y APIs internas.
- Evaluación comparativa de cuantizaciones: al ser una build verificable con SHA256SUMS y `quantization-run.json`, sirve como referencia para medir el impacto de MXFP4 frente a NVFP4 y BF16 en tareas de agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| Mean Linear SQNR | 18,974 dB |
| Min Linear SQNR | 18,64 dB |
| RMSE de reconstrucción | ≈ 11,25% |
| Tamaño de pesos (safetensors) | 3,58 GiB (3,84 GB) |
| Reducción vs BF16 | -57,7% |
| Bloques cuantizados | 200 matrices del backbone de lenguaje, group_size=32 |

## Requisitos de hardware

- VRAM para pesos: 3,58 GiB en MXFP4 (frente a 8,46 GiB en BF16). El repo ocupa 3,9 GB en disco.
- GPU con soporte W4A4 nativo FP4: NVIDIA Blackwell (SM100+, RTX 50-series, B200).
- GPU con soporte W4A16 Marlin: Ampere, Ada y Hopper (RTX 3090, RTX 4090, A100, L40S, H100).
- GPU AMD: soporte ROCm en Instinct.
- Cabe en GPU consumer de 8-12 GB para los pesos; para contexto de 128K hay que añadir la KV cache, por lo que 16-24 GB es el rango recomendado para trayectorias largas concurrentes.
- Despliegue: vLLM (librería declarada en el repo, formato compressed-tensors nativo). No se menciona soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| allenai/DR-Tulu2-4B (BF16) | 4B | 128K | Safetensors BF16 | Apache 2.0 | Referencia; 8,46 GiB de pesos |
| IteraCompute/DR-Tulu2-4B-NVFP4 | 4B | 128K | NVFP4 (compressed-tensors) | Apache 2.0 | 3,68 GiB; SQNR 20,455 dB; solo Blackwell |
| IteraCompute/DR-Tulu2-4B-MXFP4 (este) | 4B | 128K | MXFP4 (compressed-tensors) | Apache 2.0 | 3,58 GiB; SQNR 18,974 dB; Blackwell + Marlin + ROCm |

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La cuantización MXFP4 introduce un RMSE de reconstrucción de pesos de aproximadamente el 11,25%, con un SQNR medio de 18,974 dB; el impacto en tareas de agente (tool calling multi-paso) no está medido en benchmarks publicados.
- Los tensores protegidos en BF16 (embeddings, normas, compuertas DeltaNet, visión) no se cuantizan, pero el backbone de lenguaje sí, lo que puede degradar el razonamiento en dominios sensibles a precisión.
- Riesgo de alucinación inherente a modelos de 4B y a agentes de búsqueda que sintetizan fuentes externas; se recomienda verificación de citas en producción.
- El contexto de 128K requiere KV cache considerable; en GPUs de 8-12 GB el contexto efectivo será mucho menor que el máximo nominal.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de Ai2 y la build de cuantización es de IteraCompute; conviene revisar las condiciones de ambos repositorios.
- El soporte de kernels depende del backend: W4A4 solo en Blackwell, W4A16 Marlin en Ampere/Ada/Hopper, ROCm en AMD Instinct; no hay soporte documentado para CPU ni para llama.cpp.
- El recuento de parámetros de 4B proviene del nombre del modelo base y no está verificado en el repo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/DR-Tulu2-4B-MXFP4
- Modelo base: https://huggingface.co/allenai/DR-Tulu2-4B
- Build hermana NVFP4: https://huggingface.co/IteraCompute/DR-Tulu2-4B-NVFP4
- Colección NVFP4 y MXFP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio de herramientas de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
