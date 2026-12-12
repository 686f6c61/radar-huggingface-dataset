# inference-optimization/Qwen3.6-35B-A3B-NVFP4-HOPE10

## Resumen

Qwen3.6-35B-A3B-NVFP4-HOPE10 es una variante podada del modelo Qwen3.6-35B-A3B en su version cuantizada NVFP4 (W4A4), publicada por el usuario inference-optimization en Hugging Face. El modelo aplica una poda estructural del 10% de los expertos en cada capa MoE del backbone, eliminando los expertos con menor puntuacion de saliencia segun el algoritmo HOPE (Higher-Order Pruning of Experts), que tiene en cuenta la interaccion por pares entre expertos. El checkpoint base es un Qwen3.6-35B-A3B cuantizado en NVFP4, y la poda se realiza directamente sobre los safetensors sin tocar la cuantizacion original.

La arquitectura es Qwen3_5MoeForConditionalGeneration, con 40 capas MoE de backbone, 256 expertos enrutados por capa (8 activos por token) y una capa MTP (multi-token prediction) que se conserva intacta del checkpoint base. El modelo conserva 230 de los 256 expertos por capa tras la poda. El repositorio pesa 23,2 GB y contiene 31.833.494.896 parametros totales segun los safetensors.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de poda de expertos orientada a la eficiencia en inferencia sobre modelos MoE cuantizados en FP4; por otro lado, advierte de que se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card completa ni datos de rendimiento publicados. No debe confundirse con un modelo oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5MoeForConditionalGeneration (transformer MoE con capa MTP) |
| Parametros totales | 31.833.494.896 (segun safetensors) |
| Parametros activos | 8 expertos enrutados por token sobre 256 por capa (valor exacto de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4) en el checkpoint base; el repo se etiqueta como 8-bit y compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (compressed-tensors), con `model_mtp.safetensors` separado |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 40 capas de backbone, cada una con 256 expertos enrutados y 8 expertos activos por token. Sobre el checkpoint base cuantizado en NVFP4 (W4A4) se aplica una poda estructural del 10% de los expertos: se eliminan 26 de los 256 expertos de cada capa de backbone, conservando 230. La capa MTP se mantiene sin modificar respecto al checkpoint base.

El algoritmo HOPE (Higher-Order Pruning of Experts, arXiv:2609.18916) puntua cada experto considerando la interaccion por pares entre expertos, no solo la saliencia individual. Las estadisticas de saliencia por experto se acumulan con LLM Compressor sobre el corpus de calibracion RazorCal (2048 muestras, longitud maxima de secuencia 2048) en una pasada de calibracion de solo reporte. Posteriormente, los expertos de menor saliencia se podan directamente del checkpoint safetensors con la herramienta `ExpertPruner`, manteniendo intacta la cuantizacion NVFP4 del modelo base. No se dispone de informacion sobre el entrenamiento original de Qwen3.6-35B-A3B (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3.6-35B-A3B, si bien la poda puede degradar capacidades no evaluadas.
- Soporte de decodificacion multi-token a traves de la capa MTP conservada del checkpoint base.
- Capacidades de codigo y matematicas: no verificadas tras la poda; no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre poda de expertos en MoE: el modelo sirve como artefacto de referencia para reproducir y comparar el algoritmo HOPE frente a poda por saliencia individual, usando RazorCal como corpus de calibracion.
- Evaluacion de degradacion por poda: permite medir la perdida de calidad al eliminar el 10% de expertos en un MoE cuantizado en NVFP4, comparando contra el checkpoint base sin podar.
- Despliegue en entornos con restricciones de memoria: al reducir el numero de expertos por capa, el checkpoint ocupa menos que el base, lo que puede facilitar su carga en GPUs con VRAM limitada, siempre que se valide la calidad.
- Pipeline de compresion con LLM Compressor: sirve como ejemplo practico de integracion de `ExpertPruner` y de calibracion de solo reporte en un flujo de cuantizacion y poda.
- Experimentos de inferencia en FP4: al conservar la cuantizacion NVFP4 W4A4, es util para estudiar el rendimiento de kernels FP4 en vLLM u otros motores compatibles con compressed-tensors.
- Base para podas adicionales: puede emplearse como punto de partida para explorar niveles de sparsity superiores (20%, 30%) y analizar el compromiso entre tamano y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 23,2 GB en safetensors; en FP4 se necesita al menos esa cantidad mas overhead de activaciones y cache KV, por lo que se recomienda 24 GB o mas para carga en precision nativa.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, GPUs con 24 GB o mas (por ejemplo, RTX 4090, L40S, A100) podrian alojar el checkpoint, pero no hay validacion publicada.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) por el tamano del repo, aunque no confirmado.
- Opciones de despliegue: vLLM con soporte de compressed-tensors y LLM Compressor; llama.cpp, Ollama o TGI no estan confirmados para esta arquitectura y cuantizacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.6-35B-A3B-NVFP4-HOPE10 | 31.833.494.896 | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen3.6-35B-A3B-NVFP4 (base) | no disponible | no disponible | no disponible | Hugging Face (referenciado en la model card) |
| Qwen3.6-35B-A3B (original) | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Artefacto de investigacion: cero descargas y cero likes en el momento de la consulta, sin validacion externa conocida.
- Licencia no especificada: no se puede confirmar el uso comercial; debe verificarse la licencia del modelo base Qwen3.6-35B-A3B antes de cualquier despliegue.
- La poda del 10% de expertos puede degradar capacidades no evaluadas; no hay benchmarks publicados que cuantifiquen la perdida.
- El checkpoint esta cuantizado en NVFP4 (W4A4) y etiquetado como 8-bit/compressed-tensors, lo que limita los motores de inferencia compatibles.
- La capa MTP se conserva intacta del base, pero no se documenta si su comportamiento sigue siendo valido tras la poda del backbone.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; heredados potencialmente del modelo base.
- Idiomas y contexto: no disponibles; no se puede garantizar soporte multilingue ni ventanas largas.
- No es un modelo oficial de Qwen: el autor es inference-optimization, no el equipo de Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inference-optimization/Qwen3.6-35B-A3B-NVFP4-HOPE10
- Modelo base: https://huggingface.co/inference-optimization/Qwen3.6-35B-A3B-NVFP4
- Paper HOPE: https://arxiv.org/abs/2609.18916
- Dataset de calibracion RazorCal: https://huggingface.co/datasets/inference-optimization/RazorCal
- Documentacion de poda de expertos RAZOR en LLM Compressor: https://github.com/vllm-project/llm-compressor/tree/main/examples/razor_expert_pruning
- Repositorio LLM Compressor: https://github.com/vllm-project/llm-compressor
