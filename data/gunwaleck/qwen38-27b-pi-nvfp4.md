# gunwaleck/qwen38-27b-pi-nvfp4

## Resumen

Qwen3.8 27B Pi NVFP4 es una cuantización de precisión reducida del modelo base gunwaleck/qwen38-27b-pi-merged-bf16, publicada por el usuario gunwaleck en Hugging Face. Se trata de un artefacto derivado: el autor tomó un merge en BF16 de un LoRA llamado "Pi" sobre una base Qwen3.8 y lo recuantizó con NVIDIA Model Optimizer aplicando una receta mixta NVFP4 para las capas MLP y la cabeza de salida, y FP8 para la atención. El resultado es un checkpoint de 18.164.649.200 parámetros reales (según safetensors) con un peso en disco de 21,9 GB.

La relevancia de esta ficha es limitada y conviene ser explícito: no es un modelo nuevo ni un entrenamiento desde cero, sino una conversión de formato orientada a inferencia eficiente en hardware NVIDIA Blackwell (que es donde NVFP4 tiene soporte nativo). El autor no publica benchmarks de precisión de tarea; la model card indica literalmente que "task accuracy has not been benchmarked". Por tanto, cualquier evaluación de calidad debe hacerse por cuenta del usuario contra el modelo base en BF16.

El contexto, los idiomas soportados y el pipeline no están declarados en la información disponible. La licencia es Apache 2.0, heredada del modelo base, y el formato de pesos es safetensors con cuantización de 8 bits declarada en los tags (aunque la receta mezcla NVFP4 y FP8, lo que el tag "8-bit" simplifica de forma imprecisa). El número de descargas (16) y likes (1) sitúa el artefacto en una fase muy temprana de adopción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5, según tag); detalles de capas y atención no disponibles |
| Parametros totales | 18.164.649.200 (dato real de safetensors) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 en MLP y cabeza de salida; FP8 en atención; calibración con NVIDIA Model Optimizer (receta Local Hessian mixta) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 21,9 GB) |

## Arquitectura y entrenamiento

El modelo no se entrena en esta publicación: es una cuantización post-entrenamiento de gunwaleck/qwen38-27b-pi-merged-bf16, que a su vez es un merge en BF16 de un adaptador LoRA ("Pi") sobre una base Qwen3.8. La arquitectura subyacente corresponde a la familia qwen3_5 según los tags de Hugging Face, pero la información proporcionada no detalla número de capas, dimensión oculta, tipo de atención ni si incorpora componentes híbridos. El nombre comercial "27B" no coincide con los 18.164.649.200 parámetros reales del checkpoint, discrepancia habitual cuando el nombre refleja el tamaño del modelo original y no el tensor efectivo tras el merge o la poda.

El proceso técnico documentado es una calibración con NVIDIA Model Optimizer bajo una receta "Local Hessian" mixta: NVFP4 para las capas MLP y la cabeza de salida, FP8 para la atención. La calibración usó el dataset nemotron-post-training-v3 con 512 muestras de 2048 tokens y batch size 1. El autor indica que los 15 tensores MTP (multi-token prediction) originales se preservaron bit a bit, lo que sugiere que el modelo base incorpora cabeceras MTP para decodificación especulativa. No se documenta RLHF, DPO ni datos de preentrenamiento propios de esta publicación.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen3.8 con el LoRA Pi aplicado; no verificadas en esta cuantización.
- Código y matemáticas: presumibles por la familia base, sin datos de evaluación publicados para este artefacto.
- Tool calling y function calling: no confirmado en la información disponible.
- Razonamiento multi-paso y uso como agente: no confirmado; la presencia de tensores MTP sugiere soporte de decodificación especulativa, no necesariamente de agentes.
- Capacidades multilingües: no disponibles.
- Modo thinking: no disponible; si el modelo base emplea etiquetas think, esta cuantización las heredaría, pero no se documenta.
- Visión o audio: no disponible; los tags no indican modalidad adicional.

## Casos de uso

- Despliegue en GPUs NVIDIA Blackwell con memoria limitada: NVFP4 reduce el peso a 21,9 GB, lo que permite servir el modelo en una sola GPU de 24-32 GB donde el BF16 equivalente no cabría con margen para KV cache.
- Evaluación de precisión de cuantización: útil como referencia para medir la degradación de NVFP4+FP8 frente al BF16 base en tareas concretas del usuario, dado que el autor no publica benchmarks.
- Prototipado de pipelines de inferencia con TensorRT-LLM o Model Optimizer: el checkpoint está calibrado con la herramienta de NVIDIA, lo que facilita su integración en flujos de compilación con esas librerías.
- Investigación sobre decodificación especulativa: la preservación bit a bit de los 15 tensores MTP permite estudiar el impacto de la cuantización en las cabeceras de predicción multi-token.
- Servicio de generación de texto en entornos con restricciones de VRAM: para aplicaciones internas donde la latencia importa más que la fidelidad absoluta al BF16.
- Base para comparativas de recetas de cuantización: permite contrastar la receta Local Hessian mixta del autor con alternativas como AWQ, GPTQ o GGUF Q4/Q5 sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la precisión de tarea no ha sido evaluada ("task accuracy has not been benchmarked"). Tampoco se aportan métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 21,9 GB en disco; en VRAM se requiere al menos esa cifra más overhead de runtime y KV cache. Con contexto corto, un mínimo práctico de 24 GB es ajustado; 32 GB o más es recomendable.
- GPU recomendadas: NVIDIA Blackwell (B200, RTX 50 series) para soporte nativo de NVFP4; GPUs Hopper (H100, H200) y Ada (RTX 4090, L40S) pueden requerir emulación o no soportar NVFP4 de forma nativa, en cuyo caso el rendimiento se degrada.
- Cabe en GPU de consumo: potencialmente en RTX 5090 (32 GB) y, con margen escaso, en RTX 4090 (24 GB) si el runtime permite offload parcial; no cabe en GPUs de 16 GB o menos.
- Opciones de despliegue: TensorRT-LLM y flujos basados en NVIDIA Model Optimizer son los más alineados con la receta; vLLM y TGI pueden requerir conversión adicional; llama.cpp y Ollama no soportan NVFP4 de forma estándar, por lo que habría que reconvertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gunwaleck/qwen38-27b-pi-nvfp4 | 18,16 B reales | no disponible | NVFP4 + FP8 | Apache 2.0 | Hugging Face |
| gunwaleck/qwen38-27b-pi-merged-bf16 (base) | no disponible | no disponible | BF16 | Apache 2.0 (presumible) | Hugging Face |
| Otras cuantizaciones del mismo base (AWQ, GPTQ, GGUF) | no disponible | no disponible | 4-8 bits | Apache 2.0 (presumible) | no disponible en la información |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Precisión no verificada: el autor no ha medido la degradación frente al BF16; NVFP4 en MLP y cabeza puede afectar especialmente a tareas sensibles a la precisión numérica (matemáticas, código, logits de salida).
- Sesgos: no documentados; se heredan del modelo base y del LoRA Pi, sin evaluación publicada.
- Riesgo de alucinación: no cuantificado para esta cuantización; la reducción de precisión puede amplificarlo respecto al BF16.
- Contexto e idiomas: no declarados; no se puede asumir la ventana del modelo base sin verificarla.
- Dependencia de hardware: NVFP4 requiere soporte nativo (Blackwell); en otras GPUs el rendimiento o la corrección pueden verse comprometidos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de calibración (nemotron-post-training-v3) por si imponen restricciones adicionales.
- Madurez: 16 descargas y 1 like indican un artefacto sin validación comunitaria; no recomendable para producción sin evaluación propia.
- Nomenclatura engañosa: el nombre "27B" no coincide con los 18,16 B reales del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/gunwaleck/qwen38-27b-pi-nvfp4
- Modelo base: https://huggingface.co/gunwaleck/qwen38-27b-pi-merged-bf16
- NVIDIA Model Optimizer: no disponible en la información proporcionada
- Dataset de calibración nemotron-post-training-v3: no disponible en la información proporcionada
- Papers, blogs o demos adicionales: no disponible en la información proporcionada
