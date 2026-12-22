# AEUPH/jinxai-qwen3-4b-nc5-unclamped-edge

## Resumen

JINXAI NEXUS NC5-UE es un derivado cuantizado y reconstruido del modelo Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario AEUPH en Hugging Face bajo licencia Apache 2.0. El autor lo presenta como una implementación de su arquitectura propietaria "NC5-UE Sparse Boundary Routing", que combina un núcleo nulo implícito (Null-Core) con fronteras exteriores sin recortar (Unclamped-Edge) en FP16, con el objetivo de reducir drásticamente el tamaño del modelo para despliegue en edge-AI.

Según la model card, el modelo pasa de 7,49 GB a 1,81 GB (una reducción de 4,14x) mediante la cuantización de 252 capas lineales a 2,562 bits efectivos por peso, manteniendo un 100 % de retención de los pesos atípicos (outlier super-weights) en las fronteras. El modelo está etiquetado para generación de texto conversacional y se distribuye en formato safetensors.

Es relevante para desarrolladores interesados en técnicas de cuantización extrema con preservación de valores atípicos y en despliegues de modelos de 4B parámetros en hardware de gama reducida, aunque la documentación disponible es escasa y proviene exclusivamente del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B-Instruct-2507) con cuantización NC5-UE Sparse Boundary Routing |
| Parametros totales | ~4B (heredados del modelo base; no se especifica recuento exacto tras la cuantización) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NC5-UE (2,562 bits efectivos por peso en 252 capas lineales; fronteras FP16 sin recortar) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 (un transformer de ~4B parámetros con ajuste por instrucciones) y aplica una reconstrucción denominada NC5-UE Sparse Boundary Routing Architecture. Según la model card, la técnica consiste en tres componentes: un núcleo nulo implícito "0/0/0/0/0" que representa el 92,0 % del interior y se colapsa en operaciones de salto (skip-ops) sin transmitirse; fronteras exteriores en FP16 sin recortar que ocupan el 8 % por fila y preservan los pesos atípicos y los picos de atención (con retención media de outlier_max del 1,0); y dos barreras de control: un gobernador de densidad de borde por fila (≤ 10 %, sin divergencia de warp) y un techo suave de valores atípicos solo por encima de |x| > 1e4 para evitar desbordamientos a Inf/NaN.

No se documenta el proceso de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) ni si hubo ajuste fino adicional más allá de la reconstrucción cuantizada. El autor indica que la reconstrucción se realizó en una GPU Vultr NVIDIA A16 y que la cuantización afecta a 252 tensores lineales. La similitud coseno media reportada frente al modelo base es de 0,637519 y el RMSE medio de 0,017691, lo que sugiere una degradación apreciable pero no catastrófica de los pesos.

## Capacidades

- Generación de texto conversacional en el pipeline text-generation.
- Razonamiento y generación de código heredados del modelo base Qwen3-4B-Instruct-2507 (no verificados tras la cuantización).
- Soporte de tool calling y function calling: no disponible de forma explícita en la documentación, aunque el autor menciona integración con MCP (Model Context Protocol) 2.0 con 72 herramientas activas.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma específica.
- Capacidades multilingües: no disponibles (el campo de idiomas está vacío).
- Capacidades especiales: el autor describe un modo de enrutamiento de deltas dispersos (sparse edge deltas) a través de JINXAI MCP, orientado a offload en ComfyUI y despliegue edge-AI. No se mencionan visión, audio ni modo thinking.

## Casos de uso

- Despliegue en edge-AI y dispositivos con VRAM limitada: el modelo ocupa 1,81 GB en disco, lo que permite cargarlo en GPUs de consumo de 4-8 GB o en equipos con memoria unificada, algo inviable con el modelo base de 7,49 GB.
- Prototipado de asistentes conversacionales en local: al derivar de Qwen3-4B-Instruct-2507, puede usarse para chat multi-turno en entornos de desarrollo sin depender de APIs externas.
- Integración en pipelines MCP: el autor proporciona un portal MCP 2.0 con 72 herramientas, lo que permite conectar el modelo a flujos de agentes y automatización mediante el protocolo.
- Estimación de offload en ComfyUI: el autor publica un estimador específico (comfy-estimator) para calcular el coste de descargar deltas dispersos a CPU o disco en flujos de generación de imagen.
- Investigación en cuantización extrema: útil como caso de estudio para evaluar técnicas de preservación de valores atípicos a 2,562 bits por peso y comparar la fidelidad frente al modelo base.
- Evaluación de robustez numérica: las barreras de control (gobernador de densidad y techo de outliers) permiten estudiar el equilibrio entre compresión y estabilidad numérica en inferencia FP16.
- Despliegue en entornos con ancho de banda restringido: al no transmitir el núcleo nulo por la red MCP, el modelo reduce el payload en escenarios de inferencia distribuida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de reconstrucción de pesos:

| Metrica | Valor |
|---|---|
| Tamano original | 7,49 GB |
| Tamano NC5-UE | 1,81 GB (4,14x menor) |
| Capas lineales cuantizadas | 252 tensores a 2,562 bits efectivos/peso |
| Retencion de outlier super-weights | 100,00 % |
| Similitud coseno media | 0,637519 |
| RMSE medio | 0,017691 |
| SHA-256 | ef81076d8e5736aa36b017505bff644373ed75991e44635b74542314d8fd652f |

No hay datos de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB en FP16 para los pesos cuantizados (1,81 GB) más overhead de activaciones y contexto; no se especifica oficialmente.
- GPU recomendadas: el autor realizó la reconstrucción en una NVIDIA A16; para inferencia se puede usar cualquier GPU con ≥ 4 GB de VRAM.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3050/4060 (8 GB), GTX 1660 (6 GB) y similares; no se confirma oficialmente.
- Opciones de despliegue: no se documentan explícitamente; al ser safetensors y derivar de Qwen3, es compatible con frameworks estándar (transformers, vLLM, llama.cpp si se convierte a GGUF), pero no hay confirmación del autor.
- Latencia y throughput estimados: no disponibles.
- Nota: el modelo depende del ecosistema MCP del autor para el enrutamiento de deltas dispersos; no se aclara si la inferencia estándar funciona sin ese componente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tamano en disco | Notas |
|---|---|---|---|---|---|
| JINXAI NEXUS NC5-UE (este) | ~4B | No disponible | Apache 2.0 | 1,81 GB | Cuantización propietaria NC5-UE a 2,562 bits/peso |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | No disponible en la informacion | Apache 2.0 | 7,49 GB | Modelo base original |
| Qwen3-4B en GGUF Q4_K_M | ~4B | Igual que el base | Apache 2.0 | ~2,5 GB | Cuantización estándar de la comunidad |

La comparativa se limita al modelo base y a cuantizaciones GGUF estándar, ya que no se dispone de datos de rendimiento del modelo NC5-UE frente a alternativas. La principal diferencia es el tamaño reducido y la retención de outliers, pero sin benchmarks no se puede afirmar superioridad en calidad.

## Limitaciones y advertencias

- La similitud coseno media de 0,637519 frente al modelo base indica una divergencia significativa de pesos; el impacto real en calidad de generación no está medido.
- No hay benchmarks publicados (MMLU, HumanEval, GSM8K), por lo que no se puede evaluar el rendimiento downstream.
- La documentación proviene exclusivamente del autor y describe una arquitectura propietaria ("NC5-UE Sparse Boundary Routing") sin paper ni revisión externa.
- El modelo depende del ecosistema MCP del autor (portal mcp.dubwarz.live, 72 herramientas) para el enrutamiento de deltas; no se aclara si la inferencia estándar funciona sin ese componente.
- El campo de idiomas está vacío; se desconoce el soporte multilingüe tras la cuantización.
- No se documenta la longitud de contexto efectiva; la cuantización podría afectar a la atención de contexto largo.
- Riesgo de alucinación: no evaluado; el modelo base Qwen3-4B-Instruct-2507 tiene limitaciones conocidas de tamaño, agravadas potencialmente por la cuantización.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo cuantizado.
- El repositorio tiene 103 descargas y 0 likes, lo que sugiere adopción muy limitada y poca validación comunitaria.
- Las fechas de creación y actualización (diciembre de 2026) son posteriores a la fecha actual; conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/AEUPH/jinxai-qwen3-4b-nc5-unclamped-edge
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Portal MCP 2.0: https://mcp.dubwarz.live/
- Estimador ComfyUI: https://mcp.dubwarz.live/comfy-estimator
- Wiki tecnica: https://github.com/aeuphoraex/jinxai-nexus-mcp/wiki
- Repositorio MCP: https://github.com/aeuphoraex/jinxai-nexus-mcp
- Comunidad Reddit: https://www.reddit.com/r/dubwarz/
- Registro MCP: io.github.aeuphoraex/jinxai-nexus-mcp
