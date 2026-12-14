# jackhan-amd/Nemotron-3-Nano-Omni-30B-A3B-Quark-FP8

## Resumen

Nemotron-3-Nano-Omni-30B-A3B-Quark-FP8 es una cuantización en FP8 del modelo multimodal nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16, publicada por el usuario jackhan-amd. Se trata de un modelo any-to-any de arquitectura híbrida NemotronH (MoE con expertos enrutados) que combina razonamiento, procesamiento multimodal y generación de texto, con 33.015.632.214 parámetros totales y aproximadamente 3B activos por token (denominación A3B). El proceso de cuantización emplea Quark 0.13 para convertir las 5.888 matrices de expertos enrutados a FP8 E4M3 con cuantización W8A8, pesos por canal de salida y activaciones dinámicas por token, manteniendo el resto de tensores en la precisión original.

La relevancia de esta versión radica en que reduce el tamaño del repositorio a 36,7 GB frente al BF16 original, facilitando el despliegue en GPUs AMD con ROCm (etiqueta rocm) y en hardware con soporte FP8. Sin embargo, el autor advierte explícitamente de que el export no ha sido probado (smoke-test) en MI300X, por lo que su validación en producción está pendiente. La licencia es la NVIDIA Open Model Agreement, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH_Nano_Omni_Reasoning_V3 (MoE híbrida) |
| Parametros totales | 33.015.632.214 |
| Parametros activos | Aproximadamente 3B (denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3 W8A8 (Quark 0.13), pesos por canal de salida y activaciones dinámicas por token en las 5.888 matrices de expertos enrutados; resto de tensores en precisión original |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model Agreement (license: other) |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

El modelo base es Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16, de NVIDIA, con arquitectura NemotronH de tipo Mixture of Experts (MoE) y pipeline any-to-any, lo que implica capacidad de entrada y salida multimodal. La nomenclatura A3B indica que, pese a los ~33B parámetros totales, solo se activan aproximadamente 3B por token, lo que reduce el coste computacional de inferencia. El modelo incorpora capacidades de razonamiento (Reasoning) y de procesamiento omnicanal (Omni).

La versión publicada por jackhan-amd no reentrena el modelo: aplica una cuantización post-entrenamiento con Quark 0.13 sobre las 5.888 matrices de expertos enrutados, usando FP8 E4M3 con esquema W8A8, cuantización por canal de salida en los pesos y activaciones dinámicas por token. El export reemplaza los shards de pesos y su índice, y añade metadatos de cuantización Quark a la configuración del modelo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO, ya que la model card remite a la del modelo upstream.

## Capacidades

- Generación de texto y razonamiento multi-paso, según la denominación Reasoning del modelo base.
- Procesamiento multimodal any-to-any (entrada y salida de múltiples modalidades), según el pipeline_tag.
- Capacidades omnicanal (Omni) heredadas del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada; la model card indica que esta release no contiene resultados de rendimiento de AgentX.
- Capacidades multilingües: no disponible.
- Modo de razonamiento con etiquetas think: no confirmado explícitamente en la información disponible.

## Casos de uso

- Inferencia multimodal en GPUs AMD con ROCm: el modelo está etiquetado como rocm y fp8, por lo que se orienta a despliegues en aceleradores AMD (como MI300X) donde la cuantización FP8 reduce el uso de memoria frente al BF16 original de 36,7 GB.
- Servicio de razonamiento y generación de texto en producción: con ~3B parámetros activos por token, el coste de inferencia por petición es menor que el de un modelo denso de 33B, adecuado para cargas de razonamiento general.
- Evaluación de cuantización FP8: útil para investigadores que quieran medir la degradación de calidad de Quark 0.13 W8A8 frente al modelo BF16 upstream en tareas de razonamiento y multimodalidad.
- Despliegue con vLLM o TGI en entornos con soporte FP8: el formato safetensors con metadatos Quark permite integrarse en servidores de inferencia que soporten FP8 E4M3.
- Prototipado de pipelines any-to-any: el pipeline_tag any-to-any permite experimentar con entradas y salidas de múltiples modalidades en un único modelo.
- Base para futuras cuantizaciones: al conservar el resto de tensores en precisión original, sirve como punto de partida para experimentos de cuantización selectiva adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que el export FP8 no ha sido sometido a smoke-test en MI300X y que esta release no contiene resultados de rendimiento de AgentX. Se remite a la model card del modelo upstream para detalles de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 36,7 GB en FP8; se requiere al menos esa cantidad de memoria más overhead de activaciones y KV cache, por lo que se necesitan GPUs con 40-48 GB o más para el modelo completo sin cuantización adicional.
- GPU recomendadas: AMD MI300X (objetivo declarado por la etiqueta rocm, aunque no validado), NVIDIA H100, A100 80GB.
- Cabe en consumer GPU: no de forma completa en GPUs de 24 GB; requeriría cuantizaciones adicionales (p. ej. a 4 bits) no incluidas en esta release.
- Opciones de despliegue: vLLM, TGI y otros servidores con soporte FP8 y custom_code; llama.cpp/Ollama no están confirmados para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-3-Nano-Omni-30B-A3B-Quark-FP8 (este) | 33B totales, ~3B activos | no disponible | NVIDIA Open Model Agreement | Hugging Face (jackhan-amd) |
| nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16 | 33B totales, ~3B activos | no disponible | NVIDIA Open Model Agreement | Hugging Face (nvidia) |
| Otras alternativas MoE de ~30B | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo upstream en BF16: misma arquitectura y parámetros, pero mayor tamaño en disco y sin cuantización FP8. No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- El export FP8 no ha sido smoke-tested en MI300X; su funcionamiento en producción no está validado.
- No se han publicado resultados de benchmarks ni de AgentX para esta release.
- La cuantización FP8 de los expertos enrutados puede introducir degradación de calidad frente al BF16 upstream; no se aportan métricas de dicha degradación.
- La licencia NVIDIA Open Model Agreement impone condiciones al uso comercial; es necesario revisar el acuerdo antes de desplegar en producción.
- El modelo requiere custom_code, lo que puede complicar la integración en frameworks que no soporten código personalizado.
- Sesgos conocidos, riesgo de alucinación y limitaciones de contexto o idioma: no disponibles en la información proporcionada.
- Idiomas soportados no especificados.

## Enlaces

- Hugging Face: https://huggingface.co/jackhan-amd/Nemotron-3-Nano-Omni-30B-A3B-Quark-FP8
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
