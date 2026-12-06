# imhlg/qwen3-4b-finops-w4a16-vllm

## Resumen
qwen3-4b-finops-w4a16-vllm es un checkpoint de servicio derivado de Qwen/Qwen3-4B, publicado por el usuario imhlg en el marco del sprint Applied AI Foundry (curons.org). No es un modelo entrenado desde cero, sino una demostración del flujo completo de post-entrenamiento y despliegue: ajuste fino con QLoRA de 4 bits (NF4 con doble cuantización) sobre el modelo base, fusión de los deltas LoRA en bfloat16 y compresión posterior con GPTQ W4A16 mediante llm-compressor para servir con vLLM y el kernel Marlin.

El interés práctico reside en que documenta una cadena de reducción de huella verificada: de 7,49 GB en bfloat16 a 2,47 GB en W4A16 (una reducción del 67,0%), manteniendo activaciones en 16 bits. El modelo base Qwen3-4B aporta la arquitectura transformer densa de Qwen con aproximadamente 4.022 millones de parámetros, y este checkpoint conserva esa estructura con pesos cuantizados a 4 bits.

Es relevante ahora como referencia reproducible para equipos que quieran evaluar el paso de entrenamiento adaptativo a serving optimizado en GPUs de gama media, aunque el propio autor lo califica como artefacto de aprendizaje y no como material para producción. La calidad tras la cuantización aún no se ha medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B), pesos cuantizados W4A16 (4 bits pesos, 16 bits activaciones) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | W4A16 GPTQ via llm-compressor; entrenamiento QLoRA NF4 4-bit con doble cuantizacion (bitsandbytes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |
| Tamano del repo | 2,7 GB |
| Modelo base | Qwen/Qwen3-4B |
| Metodo de ajuste | QLoRA (r=8, alpha=16) con TRL SFTTrainer |
| Kernel de serving | vLLM Marlin CUDA |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-4B, un transformer denso de aproximadamente 4.022 millones de parámetros. Sobre él se aplicó un ajuste fino supervisado con QLoRA: cuantización NF4 de 4 bits con doble cuantización de bitsandbytes, rango r=8 y alpha=16, ejecutado con SFTTrainer de TRL. El entrenamiento constó de 30 pasos en 88,2 segundos sobre una NVIDIA L4 en Colab, con una pérdida que descendió de 3,6569 a 0,9182. En paralelo se documenta una línea base en Apple M4 con backend MPS en bfloat16, a 10,5 tok/s y 7,50 GB de memoria del driver Metal.

Tras el entrenamiento, los deltas LoRA se fusionaron en el modelo base con merge_and_unload() en torch.bfloat16, generando un checkpoint de 7,49 GB. Posteriormente se comprimió con GPTQ W4A16 de llm-compressor hasta 2,47 GB en disco, con un pico de 9,14 GB durante el proceso de compresión. El resultado se empaqueta en formato compressed-tensors para su carga en vLLM con kernel Marlin. No se documentan detalles sobre el dataset de ajuste, el número de tokens de preentrenamiento del modelo base ni fases de RLHF o DPO específicas de este checkpoint.

## Capacidades
- Generación de texto y razonamiento heredados de Qwen3-4B (no se detallan capacidades específicas del ajuste fino más allá del dominio finops).
- Ajuste orientado a tareas de finops (FinOps), presumiblemente extracción de campos y generación de JSON válido, según el plan de evaluación del autor.
- Serving de alto rendimiento con vLLM y kernel Marlin en GPUs CUDA.
- Cuantización W4A16 que reduce la huella de memoria manteniendo activaciones en 16 bits.
- Compatibilidad con el ecosistema compressed-tensors y llm-compressor.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso
- Extracción estructurada de datos financieros: el ajuste fino apunta a tareas de finops con salida en JSON; el modelo puede emplearse para extraer campos exactos de documentos de costes y facturación cloud, evaluando la coincidencia exacta de campos.
- Serving de bajo coste en GPUs de gama media: con 2,47 GB en disco y W4A16, cabe en una NVIDIA L4 y permite desplegar un endpoint de inferencia económico para cargas moderadas.
- Pruebas de concepto de pipelines QLoRA a producción: sirve como referencia reproducible del flujo entrenamiento adaptativo, fusión y compresión para equipos que diseñen sus propias cadenas.
- Evaluación comparativa de cuantización: útil para medir la degradación entre BF16 y W4A16 sobre el mismo conjunto de prompts, tal como planea el autor.
- Prototipado de asistentes de análisis de costes: con prompts de hasta 800 tokens y respuestas de 300, el modelo puede gestionar consultas multi-turno sobre datos de facturación.
- Benchmarking de throughput en vLLM: permite reproducir pruebas de carga con 1, 4, 16 y 32 usuarios concurrentes para dimensionar infraestructura.
- Docencia y formación en MLOps: artefacto didáctico para ilustrar el handoff entre entrenamiento y serving.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor indica que la calidad tras la cuantización aún no se ha medido. Sí se documentan métricas de serving:

| Usuarios concurrentes | Tokens/s totales | Tokens/s por usuario |
|---|---|---|
| 1 | 81 | 81 |
| 4 | 300 | 75 |
| 16 | 954 | 60 |
| 32 | 1.495 | 47 |

Prueba realizada el 22 de noviembre de 2026 en una NVIDIA L4 de Google Colab con vLLM, prompts de 800 tokens y respuestas de 300 tokens.

| Etapa / Backend | Precision / Formato | Memoria pico | Velocidad |
|---|---|---|---|
| Apple M4 baseline | bfloat16 (mps) | 7,50 GB | 10,5 tok/s |
| Colab CUDA QLoRA (L4) | NF4 4-bit + doble cuant. | 4,11 GB pico CUDA | 30 pasos en 88,2 s |
| Checkpoint fusionado BF16 | torch.bfloat16 | 7,49 GB | no disponible |
| Produccion GPTQ W4A16 | W4A16 | 2,47 GB disco / 9,14 GB pico | 81 tok/s (1 usuario) |

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 2,47 GB de pesos en W4A16; con overhead de activaciones y KV cache, un despliegue en vLLM requiere varios GB adicionales según longitud de contexto y lote.
- GPU recomendadas: NVIDIA L4 (validada por el autor), así como A100, H100 o RTX 4090 por capacidad; el kernel Marlin requiere CUDA.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 de 12 GB o superiores, dado el tamaño de pesos; no verificado por el autor.
- Opciones de despliegue: vLLM con kernel Marlin (validado); llama.cpp, Ollama o TGI no están documentados para este checkpoint.
- Latencia y throughput: 81 tok/s con un usuario y 1.495 tok/s totales con 32 usuarios en una L4.
- Memoria pico durante la compresión: 9,14 GB.

## Comparativa con modelos similares
No se dispone de datos de benchmarks de este checkpoint que permitan una comparación de rendimiento. Comparación estructural:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-4b-finops-w4a16-vllm | 4.022 M | no disponible | W4A16 GPTQ | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | 4.022 M | no disponible | bfloat16 original | Apache 2.0 | Hugging Face |
| Alternativas de 4B cuantizadas a 4 bits | no disponible | no disponible | W4A16 / GGUF | variable | no disponible |

## Limitaciones y advertencias
- El autor declara explícitamente que es un artefacto de aprendizaje de su sprint y no debe usarse como consejo de producción.
- La calidad tras la cuantización no se ha medido; se desconoce la degradación frente a BF16.
- No se documenta el dataset de ajuste fino, por lo que se desconoce el dominio exacto y los posibles sesgos introducidos.
- Riesgo de alucinación inherente a modelos de 4B, agravado por la cuantización a 4 bits sin evaluación de calidad.
- Idiomas soportados no disponibles; no se garantiza un comportamiento multilingüe específico.
- El ajuste fino de solo 30 pasos es muy limitado y puede no generalizar más allá de las tareas de finops previstas.
- Solo se ha validado el serving con vLLM y kernel Marlin; otros backends no están soportados de forma documentada.
- Licencia Apache 2.0 permite uso comercial, pero el autor desaconseja su uso en producción tal cual.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/imhlg/qwen3-4b-finops-w4a16-vllm
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Proyecto Applied AI Foundry / curons.org: https://curons.org
- Perfil del autor: https://huggingface.co/garg-achal
- llm-compressor: no disponible en la información proporcionada
- vLLM: no disponible en la información proporcionada
