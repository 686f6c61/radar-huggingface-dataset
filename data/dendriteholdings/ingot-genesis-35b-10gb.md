# dendriteholdings/Ingot-genesis-35B-10GB

## Resumen

Ingot-genesis-35B-10GB es una cuantización GGUF del modelo Qwen4-35B-A3B de Alibaba Cloud, publicada por dendriteholdings como modelo de referencia («modelo génesis») de la competición de la subred 97 de Bittensor, un certamen donde los participantes deben superar a este modelo base con pesos de menos de 9,8 GB en memoria. El modelo combina una arquitectura híbrida con atención, capas de estado recurrente (SSM) y hyper-connections, con un total de 55.518.065.792 parámetros de pesos completos según los metadatos del Hub, aunque el archivo cuantizado ocupa 17,7 GB en disco y solo 9,66 GB en memoria.

La relevancia de esta ficha radica en que documenta un artefacto de competición con restricciones muy específicas de despliegue: requiere un fork concreto de llama.cpp (DendriteLabs/llama.cpp), utiliza una cuantización UD-IQ1_S de Unsloth, y separa los pesos en memoria (9,66 GB) de una tabla n-gram de 8,0 GB leída bajo demanda desde disco. Es un caso práctico de cuantización extrema (1 bit efectivo) sobre un modelo MoE de 35B con 3B activos, orientado a entornos con memoria muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: atención + SSM + hyper-connections (según tensores del GGUF); MoE con 35B totales y 3B activos según el nombre del modelo base |
| Parametros totales | 55.518.065.792 (metadatos del Hub); nombre comercial 35B |
| Parametros activos | 3B (según el sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-IQ1_S (Unsloth); 193 tensores pequeños en BF16; tabla n-gram de 8,0 GB leída de disco |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único de 17.673.998.464 bytes) |

## Arquitectura y entrenamiento

El modelo base, Qwen4-35B-A3B, es un transformer híbrido con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, que integra capas de estado recurrente (SSM) y hyper-connections además de atención estándar. Esta cuantización concreta no ha sido entrenada de nuevo: es una conversión de los pesos de Unsloth (`UD-IQ1_S`, revisión `3260a77d`) al formato de la competición mediante `scripts/conform_gguf.py --plain`.

Los detalles técnicos de la conversión son relevantes para entender el artefacto: 658 tensores son idénticos byte a byte a los de Unsloth; los 30 pesos fusionados `attn_qkv_gate` se dividen en `attn_qkv` y `attn_gate` bloque a bloque; 193 tensores pequeños (hyper-connections, `ssm_beta_alpha`) se almacenan en BF16 sin cuantizar; se elimina el bloque de drafting (`blk.40`) para dejar 40 bloques; y se incluye una tabla n-gram (`per_layer_token_embd.weight`) de 8,0 GB que se lee desde disco en lugar de mantenerse en memoria. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen4-35B-A3B, aunque no hay evaluación publicada de esta cuantización.
- Generación de código: no confirmado explícitamente para esta versión; depende del modelo base.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están declarados en el Hub).
- Modo thinking: no disponible.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse mediante la infraestructura de endpoints del Hub.

## Casos de uso

- Evaluación de referencia en la competición Bittensor subnet 97: este modelo es el «génesis» que cualquier challenger debe superar; se usa como línea base para medir mejoras de cuantización o ajuste fino bajo el límite de 9,8 GB en memoria.
- Despliegue en hardware con VRAM muy limitada: con 9,66 GB en memoria, cabe en GPUs de 12 GB (RTX 3060, RTX 4070) y en equipos con 16 GB de RAM si se usa el fork de llama.cpp; útil para prototipos en portátiles o estaciones de trabajo modestas.
- Investigación en cuantización extrema: sirve para estudiar el impacto de IQ1_S (1 bit efectivo) sobre un MoE de 35B, comparando calidad frente a cuantizaciones de 4-8 bits del mismo modelo base.
- Servicio de chat conversacional de bajo coste: la etiqueta `conversational` y el tamaño reducido permiten montar un endpoint de chat con latencia baja en GPUs consumer, aunque la calidad será inferior a la del modelo sin cuantizar.
- Integración en pipelines de llama.cpp personalizados: al requerir el fork DendriteLabs/llama.cpp, es un caso de uso para equipos que ya mantienen forks propios de llama.cpp y necesitan validar compatibilidad de formato GGUF con tensores divididos y tablas n-gram externas.
- Benchmarking de inferencia con lectura desde disco: la tabla n-gram de 8,0 GB leída bajo demanda permite medir el impacto de I/O en el rendimiento de decodificación especulativa basada en n-gramas, un escenario poco común en modelos GGUF estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,66 GB en memoria (límite de la competición: 9,8 GB), más 8,0 GB de tabla n-gram leída desde disco; el archivo completo ocupa 17,7 GB.
- GPU recomendadas: no especificadas por el autor; por el tamaño en memoria, encaja en GPUs de 12 GB o más (RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090, A10, L4) y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en GPU consumer: sí, en modelos con 12 GB de VRAM o más, siempre que se use el fork DendriteLabs/llama.cpp.
- Opciones de despliegue: exclusivamente llama.cpp en el fork DendriteLabs/llama.cpp según la model card; no se menciona compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-genesis-35B-10GB | 55,5B totales / 3B activos (MoE) | no disponible | Apache 2.0 | GGUF (IQ1_S) | Hugging Face, 360 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | Apache 2.0 | safetensors (presumible) | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF (UD-IQ1_S) | 35B / 3B activos | no disponible | Apache 2.0 | GGUF | Hugging Face |

La diferencia clave frente a las dos alternativas es el formato de competición: Ingot-genesis divide los pesos `attn_qkv_gate`, elimina el bloque de drafting, añade la tabla n-gram de 8,0 GB y fija el límite de memoria en 9,8 GB. Frente al modelo base sin cuantizar, la pérdida de calidad por IQ1_S no está documentada en la información disponible.

## Limitaciones y advertencias

- Cuantización extrema (UD-IQ1_S, ~1 bit efectivo): es esperable una degradación notable de calidad frente al modelo base en tareas de razonamiento, código y matemáticas, aunque no hay mediciones publicadas.
- Dependencia de un fork específico: solo funciona con DendriteLabs/llama.cpp; no es compatible con llama.cpp estándar, Ollama, vLLM ni TGI según la información disponible.
- Requiere 8,0 GB adicionales de disco para la tabla n-gram, que se lee bajo demanda; el rendimiento dependerá de la velocidad del almacenamiento.
- Sin datos de idiomas declarados: no se puede garantizar soporte multilingüe más allá de lo que herede del modelo base.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en MMLU, HumanEval, GSM8K ni similares.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen4-35B-A3B también es Apache 2.0 según la model card, por lo que no hay restricciones adicionales conocidas.
- Riesgo de alucinación: no evaluado para esta cuantización; en modelos de 1 bit el riesgo suele aumentar.
- El modelo está pensado como línea base de competición, no como modelo de producción optimizado; su uso fuera de ese contexto no está validado por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-10GB
- Modelo GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Reglas y herramientas de la competición: https://theingot.ai/llms.txt
