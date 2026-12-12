# inference-optimization/Qwen3.6-35B-A3B-NVFP4-REAP10

## Resumen

Qwen3.6-35B-A3B-NVFP4-REAP10 es una variante podada del modelo Qwen3.6-35B-A3B en su version cuantizada NVFP4, publicada por el usuario inference-optimization. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) al que se le han eliminado estructuralmente el 10 % de los expertos de cada capa MoE del backbone, aplicando el algoritmo REAP (router-weighted expert importance) sobre el corpus de calibracion RazorCal. El checkpoint resultante conserva la cuantizacion NVFP4 (W4A4) del modelo base y la capa MTP intacta.

El modelo parte de Qwen3_5MoeForConditionalGeneration, con 40 capas MoE de backbone, 256 expertos enrutados por capa y 8 expertos activos por token. Tras la poda se retienen 230 de los 256 expertos por capa. El checkpoint en safetensors declara 31.833.494.896 parametros totales y un tamano de repositorio de 23,2 GB.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de compresion de expertos (REAP) aplicada sobre un modelo ya cuantizado en 4 bits; por otro, sirve como ejemplo de pipeline de optimizacion para despliegue de modelos MoE de gran tamano en infraestructura con VRAM limitada. No se dispone de informacion sobre licencia, idiomas ni resultados de evaluacion en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5MoeForConditionalGeneration (transformer MoE con capa MTP) |
| Parametros totales | 31.833.494.896 (segun safetensors) |
| Parametros activos | 8 expertos enrutados por token de 256 por capa (valor del modelo base; no se especifica el computo activo exacto tras la poda) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4), formato compressed-tensors de 8 bits declarado en los tags |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 40 capas de backbone, cada una con 256 expertos enrutados y 8 expertos activos por token, mas una capa MTP (multi-token prediction) que se mantiene sin modificar respecto al checkpoint base. Sobre esta arquitectura se aplica una poda estructural de expertos mediante REAP (referencia arXiv:2510.02761), que puntua cada experto por su importancia ponderada por el router y elimina los de menor puntuacion. En concreto se eliminan 26 de los 256 expertos de cada capa de backbone (10 %), reteniendo 230.

El proceso de calibracion se realizo con LLM Compressor sobre el corpus RazorCal (2048 muestras, longitud maxima de secuencia 2048), acumulando estadisticas de saliencia por experto en una pasada de solo informe. La poda se aplica directamente sobre el checkpoint safetensors con la herramienta ExpertPruner, preservando la cuantizacion NVFP4 del modelo base. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo original ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen3.6-35B-A3B, aunque no se documentan evaluaciones especificas tras la poda.
- Capacidades de codigo y matematicas: presumibles por la familia base, sin datos verificables en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: la arquitectura base Qwen3 emplea etiquetas think, pero no se confirma su comportamiento tras la poda.
- Capa MTP: conservada intacta del checkpoint base, lo que permite decodificacion especulativa si el runtime la soporta.

## Casos de uso

- Despliegue en GPU con VRAM limitada: la combinacion de cuantizacion NVFP4 y poda del 10 % reduce el peso del checkpoint a 23,2 GB, lo que facilita servir el modelo en GPUs de 24-48 GB frente al modelo base sin podar.
- Servicio de inferencia de alto throughput: al eliminar expertos de baja saliencia, se reduce el numero de expertos a enrutar por capa, lo que puede disminuir el coste de memoria y el trafico de pesos en servidores de inferencia con vLLM.
- Investigacion sobre compresion de MoE: sirve como punto de comparacion para estudiar el impacto de REAP en calidad frente al modelo base NVFP4, midiendo degradacion en tareas concretas.
- Prototipado de asistentes conversacionales: el modelo puede emplearse en entornos de desarrollo para validar pipelines de atencion al cliente multi-turno, siempre que se valide la calidad tras la poda.
- Generacion de codigo en pipelines internos: utilizable en herramientas de autocompletado o revision de codigo en entornos controlados, con validacion previa de su rendimiento real.
- Experimentacion con decodificacion especulativa: la capa MTP conservada permite probar tecnicas de speculative decoding en runtimes compatibles.
- Benchmarking de infraestructura: util para medir latencia y throughput de un MoE cuantizado y podado en distintos backends (vLLM, TGI) antes de adoptar el modelo base completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 23,2 GB en safetensors NVFP4; se requiere al menos esa cantidad mas overhead de activaciones y cache KV, por lo que se estima un minimo practico de 24-32 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB; en consumer, RTX 4090 24 GB o RTX 5090 si el runtime y el margen de memoria lo permiten.
- Cabe en consumer GPU: probablemente en RTX 4090 24 GB con cuantizacion NVFP4 y contexto corto, aunque no se dispone de confirmacion oficial.
- Opciones de despliegue: vLLM (soporte de compressed-tensors y NVFP4), LLM Compressor para reproducir la poda; llama.cpp y Ollama no estan confirmados para NVFP4.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-NVFP4-REAP10 | 31,8 B | no disponible | NVFP4 (W4A4) | no disponible | Hugging Face |
| inference-optimization/Qwen3.6-35B-A3B-NVFP4 (base) | no disponible | no disponible | NVFP4 | no disponible | Hugging Face |
| Qwen3.6-35B-A3B (original) | no disponible | no disponible | BF16/FP16 | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La poda del 10 % de expertos puede degradar la calidad en dominios poco representados en el corpus de calibracion RazorCal; no se han publicado evaluaciones que cuantifiquen esa perdida.
- El corpus de calibracion tiene 2048 muestras con longitud maxima de 2048, lo que puede sesgar la seleccion de expertos hacia ese tipo de contenido.
- La cuantizacion NVFP4 (W4A4) introduce perdida de precision adicional respecto al modelo en BF16; el impacto combinado con la poda no esta documentado.
- No se dispone de informacion sobre licencia, lo que impide confirmar si el uso comercial esta permitido.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma especificas de esta variante.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.
- La capa MTP solo es util si el runtime de inferencia implementa decodificacion especulativa compatible.

## Enlaces

- Hugging Face: https://huggingface.co/inference-optimization/Qwen3.6-35B-A3B-NVFP4-REAP10
- Modelo base NVFP4: https://huggingface.co/inference-optimization/Qwen3.6-35B-A3B-NVFP4
- Dataset de calibracion RazorCal: https://huggingface.co/datasets/inference-optimization/RazorCal
- Paper REAP: https://arxiv.org/abs/2510.02761
- Documentacion de poda de expertos RAZOR en LLM Compressor: https://github.com/vllm-project/llm-compressor/tree/main/examples/razor_expert_pruning
- Repositorio LLM Compressor: https://github.com/vllm-project/llm-compressor
