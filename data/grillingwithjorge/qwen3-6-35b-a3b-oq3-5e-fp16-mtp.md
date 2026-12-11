# GrillingWithJorge/Qwen3.6-35B-A3B-oQ3.5e-fp16-mtp

## Resumen

Qwen3.6-35B-A3B-oQ3.5e-fp16-mtp es una cuantización mixta del modelo Qwen3.6-35B-A3B, una arquitectura Mixture of Experts (MoE) de la familia Qwen con 35.952 millones de parámetros totales. El trabajo lo publica el usuario GrillingWithJorge en Hugging Face usando oQ (oMLX v0.8.4), una herramienta de cuantización de precisión mixta orientada al runtime MLX de Apple. El checkpoint está pensado para ejecutarse en hardware Apple Silicon mediante MLX, no en GPUs CUDA convencionales.

La relevancia de esta ficha está en que permite ejecutar un MoE de casi 36.000 millones de parámetros en un formato de aproximadamente 4,37 bits por peso efectivos, con un repo de 19,7 GB. El checkpoint incorpora además una cabeza MTP (multi-token prediction) de 0,845B parámetros y un codificador visual de 0,447B, lo que sugiere capacidades multimodales y decodificación especulativa. La cuantización es mixta: la mayoría de los pesos (60,7%) están en 3 bits afín con grupo 64, mientras que capas sensibles se mantienen en 4, 5, 6 y 8 bits, e incluso FP16/FP32 en una fracción pequeña.

No se dispone de información sobre la licencia, los idiomas soportados, el pipeline ni los datos de entrenamiento originales del modelo base en la información proporcionada. Todo lo que sigue se basa en los metadatos de Hugging Face y en la model card del autor de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Qwen3.5/Qwen3.6, con cabeza MTP y torre visual |
| Parametros totales | 35.951.822.704 (35,952B) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: afín 3-bit (grupo 64), 4-bit (grupo 64), 5-bit (grupo 128), 6-bit (grupo 64), 8-bit (grupo 128 y 64), FP16 y FP32; media efectiva 4,370 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), repo de 19,7 GB (18,290 GiB de pesos) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen3.5/Qwen3.6, según el tag `qwen3_5_moe`. El checkpoint cuantizado desglosa tres componentes: el modelo de lenguaje (34,661B parámetros lógicos, 16,171 GiB de almacenamiento), una torre de visión (0,447B, 1,664 GiB) y una cabeza MTP (0,845B, 0,456 GiB). La presencia de la cabeza MTP apunta a decodificación multi-token, una técnica de decodificación especulativa que predice varios tokens por paso para aumentar el throughput.

La cuantización se realizó con oQ (oMLX v0.8.4), que asigna precisión variable por tensor según su sensibilidad. La distribución es: 21,819B pesos en 3-bit afín grupo 64 (60,689%), 11,824B en 4-bit grupo 64 (32,888%), 861M en 6-bit grupo 64, 515M en 8-bit grupo 64, 327M en 5-bit grupo 128, 129M en 8-bit grupo 128, 447M en FP32 y 31M en FP16. No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento: el modelo base Qwen3.6 está orientado a tareas de razonamiento, aunque no se detallan modos thinking en la información disponible.
- Procesamiento de imagen: la presencia de una torre visual de 0,447B parámetros indica capacidades multimodales de entrada de imagen.
- Decodificación especulativa: la cabeza MTP de 0,845B permite multi-token prediction para acelerar la inferencia.
- Soporte de tool calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponible.
- Ejecución en Apple Silicon: diseñado para el runtime MLX, con cuantización optimizada para memoria unificada.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de 19,7 GB cabe en equipos Apple Silicon con 32 GB o más de memoria unificada, lo que permite ejecutar un MoE de 36B en un portátil o Mac Studio sin GPU dedicada.
- Prototipado de asistentes multimodales en local: la torre visual integrada permite procesar imágenes junto con texto en un entorno de desarrollo sin depender de APIs externas.
- Evaluación de cuantizaciones mixtas: sirve como referencia para comparar la calidad de oQ frente a otras estrategias de cuantización (GGUF, AWQ, GPTQ) en un MoE grande.
- Investigación en decodificación especulativa: la cabeza MTP permite medir el impacto del multi-token prediction en latencia y throughput dentro de MLX.
- Despliegue de bajo consumo en estaciones de trabajo Apple: para tareas de generación de texto y análisis de documentos donde el coste energético y la privacidad local son prioritarios.
- Pruebas de pipelines de agentes en local: aunque el tool calling no está confirmado, el modelo puede integrarse en frameworks de agentes que operen sobre MLX para experimentar con razonamiento multi-paso sin salir del equipo.
- Fine-tuning o adaptación posterior: al estar en safetensors MLX, puede servir de base para LoRA o adaptaciones ligeras sobre el modelo cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 19,7 GB (18,290 GiB de pesos). Para inferencia se necesita margen adicional para KV cache y activaciones; se recomienda al menos 24-32 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (M1/M2/M3/M4 en variantes Pro, Max o Ultra) por el runtime MLX. No es compatible de forma nativa con CUDA.
- ¿Cabe en GPU consumer? Sí, en Mac con memoria unificada de 32 GB o superior. En GPUs NVIDIA consumer no se puede ejecutar directamente con MLX.
- Opciones de despliegue: MLX (librería `mlx`), oMLX para carga del checkpoint cuantizado. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La cabeza MTP está pensada para mejorar el throughput mediante decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-oQ3.5e-fp16-mtp | 35,952B (MoE) | no disponible | Mixta 3-8 bit + FP16/FP32, 4,37 bits/peso | no disponible | MLX |
| Modelo base Qwen3.6-35B-A3B | ~35,95B (MoE) | no disponible | Original en BF16/FP16 | no disponible | Múltiples |
| Otras cuantizaciones GGUF del mismo base | ~35,95B (MoE) | no disponible | Q4_K_M, Q5_K_M, etc. | no disponible | llama.cpp |

No se dispone de datos de rendimiento comparado ni de especificaciones del modelo base en la información proporcionada, por lo que la comparativa se limita a formato y runtime.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; hay que consultar la licencia del modelo base Qwen3.6-35B-A3B antes de usarlo en producción.
- Cuantización agresiva: el 60,7% de los pesos están en 3 bits, lo que puede degradar la calidad en tareas de razonamiento complejo, matemáticas o código frente al modelo en BF16.
- Solo MLX: el checkpoint no es portable a llama.cpp, vLLM ni GPUs NVIDIA sin reconversión.
- Idiomas no documentados: no se puede garantizar el rendimiento en castellano u otros idiomas distintos del inglés.
- Riesgo de alucinación: inherente a los modelos generativos; la cuantización puede amplificarlo en dominios especializados.
- Sesgos: no documentados en la información disponible.
- Contexto desconocido: no se especifica la longitud de ventana, lo que impide planificar casos de uso con documentos largos.
- Repo de baja tracción: 36 descargas y 0 likes; no hay validación comunitaria de la calidad del checkpoint.
- Fecha de creación futura (2026-11-29): el checkpoint está marcado con una fecha posterior a la actual, lo que conviene verificar antes de confiar en él para producción.

## Enlaces

- Hugging Face: https://huggingface.co/GrillingWithJorge/Qwen3.6-35B-A3B-oQ3.5e-fp16-mtp
- oQ / oMLX (herramienta de cuantización): https://github.com/jundot/omlx
