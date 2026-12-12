# inference-optimization/Qwen3.6-35B-A3B-NVFP4-HOPE20

## Resumen

Qwen3.6-35B-A3B-NVFP4-HOPE20 es una variante podada del modelo Qwen3.6-35B-A3B en su version cuantizada NVFP4 (W4A4), publicada por el usuario inference-optimization. El modelo parte de una arquitectura Mixture of Experts (MoE) de tipo Qwen3_5MoeForConditionalGeneration con 40 capas MoE en el backbone, 256 expertos enrutados por capa y 8 expertos activos por token, y aplica una poda estructural del 20 % de los expertos en cada capa del backbone, eliminando los 51 expertos de menor relevancia por capa (205 retenidos de 256).

La poda se realiza mediante el algoritmo HOPE (Higher-Order Pruning of Experts), descrito en el paper arXiv:2609.18916, que tiene en cuenta las interacciones por pares entre expertos en lugar de puntuar cada experto de forma aislada. La puntuacion de saliencia se acumula con LLM Compressor sobre el corpus de calibracion RazorCal (2048 muestras, longitud maxima de 2048 tokens) y los expertos se eliminan directamente del checkpoint en safetensors, preservando la cuantizacion NVFP4 original del modelo base.

El modelo resultante tiene 28.685.718.896 parametros segun los pesos en safetensors y ocupa 21,5 GB en el repositorio. Es relevante porque combina dos tecnicas de compresion complementarias (cuantizacion NVFP4 y poda de expertos guiada por interacciones) para reducir el coste de inferencia de un MoE de gran tamano, manteniendo la capa MTP (Multi-Token Prediction) intacta para no degradar la decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3_5MoeForConditionalGeneration), 40 capas MoE en backbone + 1 capa MTP |
| Parametros totales | 28.685.718.896 (segun safetensors) |
| Parametros activos | 8 expertos de 205 retenidos por capa (antes 8 de 256); total activo no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4), formato compressed-tensors de 8 bits en el repo |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (compressed-tensors, NVFP4) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE derivado de Qwen3.6-35B-A3B. La arquitectura base tiene 40 capas MoE en el backbone, cada una con 256 expertos enrutados y 8 expertos activos por token, mas una capa MTP (Multi-Token Prediction) que se conserva sin modificar respecto al checkpoint base. Sobre esa base se aplica primero una cuantizacion NVFP4 en formato W4A4 (pesos y activaciones a 4 bits) y despues una poda estructural de expertos.

La poda HOPE (Higher-Order Pruning of Experts) puntua cada experto considerando no solo su saliencia individual sino tambien las interacciones por pares con otros expertos, y elimina el 20 % de menor puntuacion en cada capa del backbone (51 de 256, quedando 205 retenidos). La calibracion se realiza con LLM Compressor sobre el corpus RazorCal (2048 muestras, secuencias de hasta 2048 tokens) en una pasada de solo reporte; posteriormente la herramienta ExpertPruner elimina los expertos del checkpoint de safetensors sin tocar la cuantizacion NVFP4. No se indica en la informacion disponible si hubo reentrenamiento, destilacion o ajuste fino posterior a la poda.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen3.6-35B-A3B, aunque la informacion disponible no detalla cuales se conservan tras la poda.
- Codigo y matematicas: no confirmado explicitamente en la informacion disponible; depende del modelo base.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Decodificacion especulativa: la capa MTP se mantiene intacta, lo que permite conservar el mecanismo de prediccion multi-token del modelo base.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Despliegue de un MoE de gran tamano en hardware con VRAM limitada: la combinacion de cuantizacion NVFP4 (W4A4) y poda del 20 % reduce el peso del checkpoint a 21,5 GB, lo que permite servir el modelo en GPUs de 24-48 GB con tecnicas de offloading o sharding, alli donde el modelo base sin podar no cabria.
- Inferencia de baja latencia en produccion: al retener 205 expertos por capa en lugar de 256, se reduce el numero de expertos candidatos en el enrutamiento y el coste de memoria asociado, lo que puede mejorar el throughput en servidores de inferencia que usan vLLM con soporte de compressed-tensors.
- Investigacion sobre poda de expertos: el checkpoint sirve como referencia reproducible del algoritmo HOPE aplicado sobre un MoE cuantizado, util para comparar con otras estrategias de poda (magnitud, saliencia individual) sobre el mismo corpus RazorCal.
- Evaluacion de degradacion tras compresion agresiva: util para medir cuanto rendimiento se pierde al combinar W4A4 con poda del 20 % de expertos, comparando contra el modelo base Qwen3.6-35B-A3B-NVFP4 en tareas de razonamiento y generacion.
- Fine-tuning sobre dominio especifico: al conservar la estructura MoE y la capa MTP, el modelo puede servir de punto de partida para ajuste supervisado o LoRA en dominios concretos, con menor huella de memoria que el modelo base.
- Prototipado de asistentes conversacionales: si el modelo base conserva capacidades de dialogo multi-turno, este checkpoint permite desplegar un asistente con requisitos de VRAM reducidos en entornos de desarrollo o pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 21,5 GB en NVFP4 (W4A4); a esa cifra hay que sumar la memoria para KV cache, activaciones y overhead del runtime, por lo que se recomienda un minimo de 24-32 GB de VRAM para secuencias cortas y bastante mas para contextos largos.
- GPU recomendadas: no disponibles de forma explicita; por tamano, encaja en GPUs profesionales como A100 40/80 GB, H100, L40S o RTX 6000 Ada, y en consumer de gama alta como RTX 4090 (24 GB) con cuantizacion y contexto ajustados.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con margen limitado; en GPUs de 16 GB requeriria offloading o reduccion adicional.
- Opciones de despliegue: vLLM con soporte de compressed-tensors y NVFP4; LLM Compressor para recalibracion o poda adicional; llama.cpp/Ollama no estan confirmados para NVFP4 en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-NVFP4-HOPE20 (este) | 28,7 B (205 expertos/capa) | no disponible | NVFP4 W4A4 | no disponible | Hugging Face |
| Qwen3.6-35B-A3B-NVFP4 (base) | no disponible (256 expertos/capa) | no disponible | NVFP4 W4A4 | no disponible | Hugging Face |
| Qwen3.6-35B-A3B (original) | no disponible | no disponible | BF16/FP16 | no disponible | no disponible |

La comparativa se limita al linaje directo del modelo porque la informacion proporcionada no incluye datos de rendimiento ni especificaciones de alternativas de otros autores.

## Limitaciones y advertencias

- La poda elimina el 20 % de los expertos de cada capa del backbone; no se han publicado evaluaciones que cuantifiquen la perdida de calidad respecto al modelo base.
- La calibracion se realizo solo con RazorCal (2048 muestras, 2048 tokens), por lo que la seleccion de expertos puede estar sesgada hacia la distribucion de ese corpus y no ser optima para otros dominios.
- La licencia no esta indicada en la informacion disponible; es imprescindible verificar la licencia del modelo base Qwen3.6-35B-A3B antes de cualquier uso comercial.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es esperable un comportamiento similar al del modelo base, potencialmente agravado por la compresion.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue.
- Longitud de contexto no documentada en esta ficha; debe consultarse la del modelo base.
- El formato NVFP4 W4A4 requiere runtimes con soporte de compressed-tensors; no todos los motores de inferencia lo soportan.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inference-optimization/Qwen3.6-35B-A3B-NVFP4-HOPE20
- Modelo base NVFP4: https://huggingface.co/inference-optimization/Qwen3.6-35B-A3B-NVFP4
- Paper HOPE (Higher-Order Pruning of Experts): https://arxiv.org/abs/2609.18916
- Dataset de calibracion RazorCal: https://huggingface.co/datasets/inference-optimization/RazorCal
- Documentacion de poda de expertos RAZOR en LLM Compressor: https://github.com/vllm-project/llm-compressor/tree/main/examples/razor_expert_pruning
- Repositorio LLM Compressor: https://github.com/vllm-project/llm-compressor
