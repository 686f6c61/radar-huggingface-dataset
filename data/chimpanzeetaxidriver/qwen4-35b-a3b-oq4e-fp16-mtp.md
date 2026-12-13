# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ4e-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ4e-fp16-mtp es una cuantizacion mixta del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario chimpanzeetaxidriver. Se trata de una conversion al formato MLX (Apple Silicon) mediante la herramienta oQ de oMLX v0.8.6rc1, que aplica precision mixta por tensor en lugar de una cuantizacion uniforme. El checkpoint resultante ocupa 33,628 GiB y emplea una media efectiva de 5,084 bits por peso sobre el total, o 5,131 bits excluyendo la tabla de embeddings N-gram.

El modelo base es un MoE de Qwen con vision integrada y cabeza MTP (multi-token prediction), orientado a tareas image-text-to-text. Esta version cuantizada conserva la arquitectura completa: 35.038B de pesos logicos en el language model, 20.480B en el embedding N-gram, 0.447B en el encoder de vision y 0.859B en la cabeza MTP. El pipeline declarado es image-text-to-text, por lo que hereda capacidades multimodales del original.

Su relevancia practica es que permite ejecutar un MoE de gran tamano en hardware Apple Silicon con un footprint de almacenamiento de aproximadamente 34 GiB, manteniendo en FP16/FP32 las capas consideradas sensibles (vision y MTP) y comprimiendo agresivamente el embedding N-gram y el cuerpo del transformer. La licencia Apache 2.0 facilita su uso comercial, aunque la ficha del modelo base debe consultarse para condiciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con vision encoder y cabeza MTP (multi-token prediction); formato MLX |
| Parametros totales | 56.823.261.843 (56,823B) |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit grupo 64, 6-bit grupo 64, 8-bit grupo 128, 8-bit grupo 64, FP16, FP32, N-gram affine 4-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion, no un entrenamiento nuevo. La arquitectura subyacente es un MoE de Qwen con cuatro componentes diferenciados segun el desglose de almacenamiento: language model (35.038B pesos logicos), N-gram embedding (20.480B), vision (0.447B) y MTP head (0.859B). La presencia de una cabeza MTP indica soporte de decodificacion multi-token, tecnica que permite predecir varios tokens por paso y acelerar la generacion. El encoder de vision confirma que el modelo base es multimodal.

La cuantizacion oQ aplica precision mixta: el cuerpo principal del transformer se almacena mayoritariamente en affine 4-bit grupo 64 (33.018B pesos, 58,1% del total, 4,50 bits efectivos), mientras que el embedding N-gram usa affine 4-bit grupo 32 (20.480B, 36,0%, 5,00 bits efectivos). Las capas de vision se mantienen en FP32 (0.447B, 1,664 GiB) y la cabeza MTP en FP16 (0.023B). No se dispone de informacion sobre el dataset de entrenamiento del modelo base, numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento image-text-to-text: el pipeline declarado es multimodal, con encoder de vision de 0.447B pesos conservado en FP32.
- Decodificacion multi-token mediante la cabeza MTP (0.859B pesos logicos), orientada a reducir latencia en generacion.
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion disponible, pero esperables en un modelo Qwen de esta familia.
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta en formato MLX y ocupa 33,628 GiB, por lo que encaja en Macs con 48 GB o 64 GB de memoria unificada, permitiendo ejecutar un MoE de 56,8B parametros en un equipo de sobremesa sin GPU dedicada.
- Prototipado multimodal en local: al conservar el encoder de vision en FP32, permite experimentar con tareas image-text-to-text (descripcion de imagenes, VQA) sin depender de APIs externas.
- Evaluacion de tecnicas de cuantizacion: la distribucion detallada por tipo de tensor (4/6/8 bits, grupos 32/64/128) sirve como referencia para estudiar el impacto de la precision mixta en calidad y velocidad.
- Generacion acelerada con MTP: la cabeza multi-token prediction permite medir ganancias de throughput en decoding especulativo sobre hardware Apple.
- Despliegue de bajo coste para investigación: la licencia Apache 2.0 y el formato MLX facilitan su uso en laboratorios con presupuesto de hardware limitado.
- Fine-tuning ligero o adaptadores sobre base cuantizada: util para experimentar con LoRA sobre un MoE multimodal sin necesidad de infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint pesa 33,628 GiB; se recomienda al menos 48 GB de memoria unificada para dejar margen a KV cache y overhead, y 64 GB para contextos largos.
- Hardware objetivo: Apple Silicon (M-series) con soporte MLX; el formato no es directamente compatible con CUDA sin conversion.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables directamente al formato MLX; requeririan conversion a otro runtime.
- Cabe en consumer GPU: no en el formato actual; en GPUs NVIDIA habria que reconvertir los pesos.
- Opciones de despliegue: MLX (libreria declarada); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan confirmadas para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-fp16-mtp (este) | 56,8B totales (MoE) | no disponible | MLX safetensors, 5,08 bits/peso | Apache 2.0 | Cuantizacion mixta oQ, vision + MTP |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales (MoE) | no disponible | safetensors originales | Apache 2.0 | Pesos sin cuantizar, referencia de calidad |
| Otras cuantizaciones MLX del mismo base | no disponible | no disponible | MLX | Apache 2.0 | No se dispone de datos comparativos en la informacion |

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo entrenado: la calidad puede degradarse respecto al base, especialmente en el cuerpo del transformer a 4,50 bits efectivos.
- El embedding N-gram a 4 bits (grupo 32) puede afectar a la fidelidad de tokens raros o de baja frecuencia.
- No se dispone de evaluacion de benchmarks que cuantifique la perdida de calidad frente al modelo base.
- Formato MLX: no es portable directamente a CUDA, ROCm ni a la mayoria de servidores de inferencia estandar.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- Riesgo de alucinacion inherente a modelos generativos; no se han publicado evaluaciones especificas.
- Sesgos: no documentados en la informacion disponible.
- Licencia Apache 2.0 en este checkpoint, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de uso comercial.
- El autor indica que el modelo se re-cuantizo el 2026-12-12 con oMLX v0.8.6rc1; copias anteriores pueden diferir y deberian descartarse.
- Modelo con 0 likes y 221 descargas: poca validacion comunitaria, usar con cautela en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ4e-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
