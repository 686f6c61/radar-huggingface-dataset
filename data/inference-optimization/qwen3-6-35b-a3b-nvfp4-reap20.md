# inference-optimization/Qwen3.6-35B-A3B-NVFP4-REAP20

## Resumen

Qwen3.6-35B-A3B-NVFP4-REAP20 es una variante podada del modelo Qwen3.6-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado originalmente por Alibaba Qwen. Esta versión concreta no la publica el equipo original, sino el usuario `inference-optimization`, que aplica la tecnica REAP (router-weighted expert importance pruning) para eliminar el 20 % de los expertos menos relevantes de cada capa MoE del backbone, manteniendo intacta la cuantizacion NVFP4 (W4A4) del checkpoint base.

El modelo parte de un checkpoint ya cuantizado a 4 bits en pesos y activaciones (NVFP4) y le aplica una poda estructural de expertos guiada por la importancia que el router les asigna sobre un corpus de calibracion propio (RazorCal, 2048 muestras). El resultado conserva 205 de los 256 expertos enrutados por capa en las 40 capas MoE del backbone, mientras que la capa MTP (multi-token prediction) se mantiene sin tocar.

Es relevante para quienes despliegan modelos MoE grandes en infraestructura limitada: combina dos tecnicas de compresion (cuantizacion de baja precision y poda de expertos) para reducir el coste de inferencia. El repo ocupa 21,5 GB y el checkpoint safetensors declara 28.685.718.896 parametros totales. La ficha se basa unicamente en la model card y los metadatos de Hugging Face; no hay informacion publica sobre benchmarks ni evaluacion de calidad tras la poda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5MoeForConditionalGeneration (transformer MoE con capa MTP) |
| Parametros totales | 28.685.718.896 (segun safetensors) |
| Parametros activos | 8 expertos por token de 256 enrutados por capa (no se declara el total activo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4), formato compressed-tensors; 8-bit en metadatos |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 40 capas de backbone, cada una con 256 expertos enrutados y 8 expertos activados por token. Incluye ademas una capa MTP (multi-token prediction) que se conserva intacta respecto al checkpoint base. Esta variante no se ha reentrenado: es el resultado de aplicar REAP sobre el checkpoint `Qwen3.6-35B-A3B-NVFP4`, que a su vez es una cuantizacion NVFP4 (pesos y activaciones a 4 bits) del Qwen3.6-35B-A3B original.

El proceso de poda consistio en acumular estadisticas de saliencia por experto con LLM Compressor sobre el corpus RazorCal (2048 muestras, longitud maxima de secuencia 2048) en una pasada de calibracion en modo solo informe, y despues eliminar estructuralmente los expertos de menor puntuacion de cada capa MoE con la herramienta `ExpertPruner`. Se eliminan 51 de 256 expertos por capa (20 % de esparsidad), reteniendo 205. La cuantizacion NVFP4 del modelo base se mantiene sin modificar. No hay informacion sobre datos de entrenamiento originales, RLHF/DPO ni innovaciones de decodificacion en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3.6-35B-A3B (no verificados tras la poda).
- Capacidad de mezcla de expertos con 8 expertos activos por token sobre 205 retenidos por capa.
- Capa MTP conservada, que habilita prediccion multi-token si el runtime la explota.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Despliegue de un MoE de gran tamano en GPUs con VRAM limitada: la combinacion de NVFP4 (W4A4) y poda del 20 % de expertos reduce el peso del checkpoint a 21,5 GB, lo que permite servir el modelo en una sola GPU de 24-48 GB segun el runtime y el overhead.
- Investigacion sobre poda de expertos: sirve como referencia reproducible para comparar la calidad de REAP frente al modelo base sin podar sobre tareas concretas.
- Evaluacion de cuantizacion NVFP4 en produccion: util para medir latencia y throughput de kernels FP4 en hardware Blackwell frente a FP8/FP16.
- Servicio de generacion de texto autoalojado: para equipos que necesitan un modelo grande sin depender de APIs externas y con control total del checkpoint.
- Experimentacion con decodificacion especulativa mediante la capa MTP conservada, si el runtime la soporta.
- Base para pipelines de compresion adicional: al estar en formato compressed-tensors, se puede integrar en flujos de LLM Compressor para seguir podando o cuantizando.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluacion de calidad tras la poda ni comparacion con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 21,5 GB en NVFP4; se necesita al menos esa cantidad mas overhead de activaciones y KV cache, por lo que una GPU de 24 GB es el minimo teorico y 48 GB da margen comodo.
- GPU recomendadas: hardware con soporte nativo de FP4 (familia Blackwell, p. ej. B200/RTX 50) para aprovechar los kernels NVFP4; en GPUs sin soporte FP4 el rendimiento puede degradarse o requerir de-cuantizacion.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB) o superiores con soporte FP4; en RTX 4090 (24 GB) es ajustado y depende del runtime.
- Opciones de despliegue: vLLM (soporte de compressed-tensors y NVFP4), LLM Compressor para manipulacion del checkpoint; llama.cpp/Ollama no soportan NVFP4 de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-NVFP4-REAP20 | 28,7 B (205/256 expertos) | no disponible | NVFP4 | no disponible | Hugging Face |
| Qwen3.6-35B-A3B-NVFP4 (base) | no disponible | no disponible | NVFP4 | no disponible | Hugging Face |
| Qwen3.6-35B-A3B (original) | no disponible | no disponible | BF16/FP16 | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La poda del 20 % de expertos puede degradar la calidad respecto al modelo base; no se publica evaluacion que lo cuantifique.
- El proceso de calibracion usa un corpus propio (RazorCal) de 2048 muestras; la saliencia de expertos puede no generalizar a todos los dominios.
- Sesgos conocidos: no disponibles; hereda los del modelo base Qwen3.6-35B-A3B, no documentados aqui.
- Riesgo de alucinacion: no evaluado tras la poda.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que verificar la licencia del checkpoint base Qwen3.6-35B-A3B antes de desplegar.
- Requiere hardware con soporte NVFP4 para rendimiento optimo; en otras GPUs el modelo puede no cargar o ser lento.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.
- Idiomas y contexto no declarados: no asumir capacidades multilingues ni ventanas largas sin verificar contra el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inference-optimization/Qwen3.6-35B-A3B-NVFP4-REAP20
- Modelo base: https://huggingface.co/inference-optimization/Qwen3.6-35B-A3B-NVFP4
- Paper REAP: https://arxiv.org/abs/2510.02761
- Dataset de calibracion RazorCal: https://huggingface.co/datasets/inference-optimization/RazorCal
- Documentacion de poda de expertos RAZOR en LLM Compressor: https://github.com/vllm-project/llm-compressor/tree/main/examples/razor_expert_pruning
- Repositorio LLM Compressor: https://github.com/vllm-project/llm-compressor
