# jhlyu/aiwa_ces_r3

## Resumen

`jhlyu/aiwa_ces_r3` es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) publicado por el usuario jhlyu en Hugging Face, derivado del modelo base `Qwen/Qwen3.6-35B-A3B`. Se distribuye en formato safetensors con cuantización FP8 mediante la librería `compressed-tensors`, e incluye artefactos LoRA y etiquetas que apuntan a casos de uso de robótica y generación de texto. El repositorio ocupa 37,8 GB y está sujeto a acceso restringido (gated) en Hugging Face.

El modelo hereda la arquitectura Qwen3 MoE del checkpoint base, con soporte declarado para inglés y chino, y está preparado para servirse con vLLM. Su relevancia radica en que combina un modelo MoE de gran tamaño con cuantización FP8 lista para producción, lo que reduce los requisitos de memoria frente a los pesos en precisión completa, aunque la información pública disponible sobre el entrenamiento específico de este fine-tuning es muy limitada.

No se dispone de model card detallada ni de resultados de evaluación publicados en la información proporcionada, por lo que varios apartados de esta ficha se marcan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Qwen3 |
| Parámetros totales | 35B (según el identificador del modelo base `Qwen/Qwen3.6-35B-A3B`) |
| Parámetros activos | 3B (según el identificador del modelo base `Qwen/Qwen3.6-35B-A3B`) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (formato `compressed-tensors`); artefactos LoRA incluidos |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantización FP8 con `compressed-tensors`) |

## Arquitectura y entrenamiento

El modelo se basa en `Qwen/Qwen3.6-35B-A3B`, un transformer con arquitectura Mixture-of-Experts de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Esta configuración permite un coste de inferencia cercano al de un modelo denso de 3B mientras se mantiene la capacidad representacional de un modelo de 35B. Los pesos se han convertido a FP8 mediante `compressed-tensors`, un formato de cuantización compatible con vLLM que reduce el espacio en disco y la memoria de GPU necesaria para el servicio.

La información disponible no detalla el proceso de entrenamiento de este checkpoint concreto: no se especifica el número de tokens, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o fine-tuning supervisado. Las etiquetas del repositorio indican el uso de LoRA y un enfoque orientado a robótica, lo que sugiere un ajuste fino sobre el modelo base para tareas específicas de ese dominio, pero no se aportan más detalles técnicos.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y resolución de problemas, heredados del modelo base Qwen3.
- Generación de código y matemáticas (capacidades típicas de la familia Qwen3, no verificadas específicamente en este checkpoint).
- Soporte de tool calling y function calling (atribuible a la familia Qwen3, no confirmado en la información proporcionada).
- Capacidades orientadas a robótica, según las etiquetas del repositorio (`robot`).
- Posible modo de razonamiento extendido (etiquetas think), no confirmado en la información disponible.
- Capacidades de visión, audio o multimodalidad: no disponible.

## Casos de uso

- Control y planificación robótica: el modelo puede emplearse como capa de razonamiento para traducir instrucciones en lenguaje natural en secuencias de acciones o llamadas a funciones de control, aprovechando la etiqueta `robot` del repositorio y el soporte de tool calling de la familia Qwen3.
- Atención al cliente bilingüe inglés-chino: el modelo cubre ambos idiomas de forma nativa, lo que permite gestionar conversaciones multi-turno en entornos con usuarios de habla inglesa y china sin modelos auxiliares de traducción.
- Generación de código en pipelines de desarrollo: con 3B parámetros activos y cuantización FP8, el modelo puede integrarse en flujos de autocompletado o revisión de código con un coste de inferencia moderado.
- Servicio de inferencia con vLLM: el formato `compressed-tensors` en FP8 está diseñado para desplegarse directamente en vLLM, lo que facilita su uso en producción con batching continuo y aprovechamiento de la arquitectura MoE.
- Experimentación con fine-tuning LoRA: el repositorio incluye artefactos LoRA, lo que permite a investigadores adaptar el modelo a dominios concretos sin reentrenar los 35B parámetros completos.
- Razonamiento multi-paso en agentes: la combinación de MoE con 3B parámetros activos y soporte de tool calling lo hace adecuado para agentes que encadenan varias llamadas a herramientas con un presupuesto de cómputo contenido.
- Evaluación comparativa de cuantización FP8: el checkpoint sirve como referencia para medir la pérdida de calidad de la cuantización FP8 frente al modelo base en precisión completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 35-40 GB para los pesos del modelo (35B parámetros a 1 byte por parámetro más overhead de activaciones y KV cache). El repositorio ocupa 37,8 GB en disco.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para servicio en producción con contexto largo y batching. Una A100 40GB o L40S 48GB podría ser suficiente para inferencia con contexto moderado en FP8.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en FP8 sin offloading a CPU o cuantización adicional a 4 bits, no incluida en el repositorio.
- Opciones de despliegue: vLLM (soporte nativo de `compressed-tensors` FP8), TGI con soporte de FP8, y llama.cpp/Ollama solo si se genera una cuantización GGUF adicional (no disponible en el repositorio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| jhlyu/aiwa_ces_r3 | 35B / 3B | no disponible | Apache 2.0 | safetensors FP8 | Gated |
| Qwen/Qwen3.6-35B-A3B (base) | 35B / 3B | no disponible | Apache 2.0 | safetensors | Público |
| Qwen3 MoE de menor tamaño (p. ej. variantes 30B-A3B) | ~30B / ~3B | no disponible | Apache 2.0 | safetensors, GGUF | Público |
| Modelos MoE comparables de otras familias (p. ej. Mixtral 8x7B) | 46,7B / 12,9B | 32K | Apache 2.0 | safetensors, GGUF | Público |

La comparativa directa con el modelo base es la más relevante: `aiwa_ces_r3` añade cuantización FP8 y artefactos LoRA orientados a robótica sobre `Qwen/Qwen3.6-35B-A3B`, con la misma licencia Apache 2.0 pero con acceso restringido. Frente a Mixtral 8x7B, este modelo activa menos parámetros por token (3B frente a 12,9B), lo que reduce el coste de inferencia, aunque no hay datos de rendimiento publicados para comparar calidad.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede complicar la automatización en pipelines de CI/CD.
- Idiomas limitados a inglés y chino; no se declara soporte para castellano ni otros idiomas.
- No se han publicado benchmarks, por lo que no es posible verificar la calidad del fine-tuning frente al modelo base ni cuantificar la pérdida introducida por la cuantización FP8.
- La model card no detalla el dataset de entrenamiento ni el proceso de ajuste, lo que dificulta evaluar sesgos y riesgos de alucinación específicos.
- El uso de LoRA y el enfoque en robótica sugieren un ajuste fino acotado; el modelo puede degradarse en tareas generales fuera de ese dominio.
- La cuantización FP8 requiere hardware con soporte (Ada Lovelace, Hopper o superior) para aprovechar las instrucciones nativas; en GPUs anteriores la inferencia puede ser más lenta o requerir de-cuantización.
- Aunque la licencia es Apache 2.0, el acceso gated y la falta de documentación sobre el dataset de ajuste deben considerarse antes de un despliegue comercial.
- Riesgo de alucinación inherente a los modelos de lenguaje de esta familia; no se han publicado evaluaciones específicas de fiabilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jhlyu/aiwa_ces_r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Librería `compressed-tensors`: https://github.com/vllm-project/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
