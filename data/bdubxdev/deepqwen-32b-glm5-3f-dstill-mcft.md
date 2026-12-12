# bdubxdev/DeepQwen-32b-GLM5.3F-Dstill-MCFT

## Resumen

DeepQwen-32b-GLM5.3F-Dstill-MCFT es un ajuste fino (fine-tune) del modelo DeepSeek-R1-Distill-Qwen-32B, publicado por el usuario bdubxdev bajo la etiqueta "MotorClaw FineTune". El modelo parte de la destilación de razonamiento de DeepSeek-R1 sobre la base Qwen de 32B y ha sido reentrenado con QLoRA (Unsloth) sobre un dataset propio derivado de GLM-5.3-Flash, con el objetivo de transferir el estilo de razonamiento de ese modelo a la arquitectura de Qwen. El resultado se distribuye principalmente en formato GGUF para su uso en llama.cpp y Ollama.

La relevancia de esta ficha es limitada y conviene ser transparente: se trata de un modelo de autor individual, sin métricas de evaluación publicadas, sin licencia declarada y con cero descargas en el momento de la consulta. Su interés es principalmente experimental: permite probar un R1-Distill-Qwen-32B con un "sabor" de razonamiento distinto al original, manteniendo la ventana de contexto nativa de 131.072 tokens y la posibilidad de ejecutarse en GPUs de consumo mediante cuantización.

Arquitectónicamente hereda todo del modelo base: un transformer denso de 32.763.876.352 parámetros (~32,8B) con atención estándar, sin mezcla de expertos. No hay innovaciones propias documentadas más allá del proceso de ajuste con QLoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de DeepSeek-R1-Distill-Qwen-32B) |
| Parametros totales | 32.763.876.352 (~32,8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (ventana nativa del R1-Qwen) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | No disponible (heredados del base Qwen; sin declaracion explicita) |
| Licencia | No disponible |
| Formato de pesos | GGUF (principal), safetensors/BF16 en shards (~65 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso decoder-only de aproximadamente 32,8B parámetros, idéntico en estructura al DeepSeek-R1-Distill-Qwen-32B, que a su vez es una destilación del razonamiento de DeepSeek-R1 sobre la base Qwen2.5-32B. No incorpora mezcla de expertos, atención lineal ni decodificación especulativa propia; las capacidades de razonamiento provienen del proceso de destilación original de DeepSeek.

El ajuste fino se realizó con Unsloth QLoRA sobre una GPU A100, según la model card, usando el dataset "GLM-5.3-Flash-Distill-MCFT-Dataset" del mismo autor. El objetivo declarado es impartir un estilo de razonamiento "con sabor a GLM-5.3-Flash" sobre el R1 reasoning. No se especifican el número de tokens de entrenamiento, la composición del dataset, la configuración de hiperparámetros ni si hubo fases de RLHF o DPO posteriores. Tampoco se documenta ninguna innovación técnica adicional más allá del propio fine-tune.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados del R1-Distill-Qwen-32B (cadena de pensamiento con etiquetas think).
- Razonamiento matemático y resolución de problemas, capacidad característica de la familia R1-Distill.
- Generación de código, heredada de la base Qwen.
- Conversación multi-turno (etiqueta "conversational" en el repo).
- Soporte de contexto largo de hasta 131.072 tokens.
- Capacidades multilingües: no declaradas explícitamente; se asumen las del base Qwen, pero no está verificado para este fine-tune.
- Tool calling / function calling: no documentado para este fine-tune.
- Capacidades de agente: no documentadas.
- Sin visión ni audio (modelo puramente textual).

## Casos de uso

- Experimentación con estilos de razonamiento alternativos: investigadores que quieran comparar el razonamiento del R1-Distill original frente a la variante "GLM-5.3-Flash" sobre el mismo backbone, usando Q4_K_M en una GPU de 24 GB.
- Prototipado local de asistentes de razonamiento: desplegar con Ollama (`ollama run hf.co/...:Q4_K_M`) en una estación de trabajo con RTX 4090 para tareas de análisis y resolución de problemas sin depender de la nube.
- Análisis de documentos largos: aprovechar la ventana de 131.072 tokens para resumir o extraer información de contratos, informes o código extenso en una sola pasada.
- Evaluación de fine-tunes comunitarios: servir como caso de estudio de cómo un QLoRA con Unsloth sobre un dataset pequeño modifica el comportamiento de un modelo de razonamiento ya destilado.
- Generación de código en entornos offline: usar la variante Q5_K_M o Q6_K en llama.cpp para autocompletado y explicación de código sin conexión.
- Docencia y demostraciones: ejecutar el modelo en hardware de consumo (Q2_K en 16 GB) para mostrar en clase cómo funciona un modelo de razonamiento con cadena de pensamiento.
- Pruebas de pipelines de inferencia GGUF: validar integraciones con llama.cpp y Ollama usando las distintas cuantizaciones disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~12,3 GB; Q3_K_M ~15,5 GB; Q4_K_M ~19,9 GB; Q5_K_M ~23,5 GB; Q6_K ~25,4 GB; Q8_0 ~34,8 GB; BF16 ~65 GB.
- GPU recomendadas: A100 80 GB o H100 para BF16/Q8_0; RTX 4090 (24 GB) para Q4_K_M; RTX 3090/4080 para Q5_K_M con cuidado de overhead; GPUs de 32 GB (A6000, V100 32GB) para Q6_K.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con Q4_K_M; en GPUs de 16 GB solo con Q2_K y contexto corto.
- Opciones de despliegue: llama.cpp (`llama-cli -hf ... --jinja`), Ollama (`ollama run hf.co/...`), y cualquier runtime compatible con GGUF. vLLM/TGI requerirían los pesos safetensors, no incluidos como opción principal.
- Latencia y throughput: no disponibles (sin datos publicados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepQwen-32b-GLM5.3F-Dstill-MCFT | ~32,8B | 131.072 | No disponible | GGUF, BF16 | Fine-tune comunitario, sin benchmarks |
| DeepSeek-R1-Distill-Qwen-32B | ~32,8B | 131.072 | MIT (modelo base) | Safetensors, GGUF | Modelo base; benchmarks públicos de razonamiento |
| Qwen2.5-32B-Instruct | ~32,8B | 131.072 | Apache 2.0 | Safetensors, GGUF | Base instructiva sin destilación R1 |
| GLM-4-32B (referencia de familia GLM) | ~32B | Variable | No disponible aquí | Safetensors | Familia que inspira el estilo del fine-tune |

La comparación directa de rendimiento no es posible porque el modelo ajustado no publica evaluaciones; los datos de los modelos de referencia deben consultarse en sus propias fichas.

## Limitaciones y advertencias

- Sin licencia declarada: no se puede asumir uso comercial; hay que contactar con el autor o consultar la licencia del modelo base (MIT para R1-Distill-Qwen).
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validación por la comunidad.
- Ausencia total de benchmarks: no hay garantía de que el fine-tune preserve las capacidades del base; el ajuste QLoRA puede degradar razonamiento, matemáticas o código.
- Riesgo de alucinación inherente a los modelos de razonamiento destilados, agravado por la falta de evaluación.
- Idiomas no declarados: el comportamiento multilingüe no está verificado para este fine-tune.
- Dataset de entrenamiento de autor único y no auditado: posible presencia de sesgos o datos de baja calidad.
- Nomenclatura confusa: los archivos GGUF conservan el nombre "DeepSeek-R1-Distill-Qwen-32B", lo que puede provocar descargas equivocadas.
- Fecha de creación futura (2026) en los metadatos: tratar con cautela la trazabilidad del repositorio.
- Para producción, se recomienda usar el modelo base oficial o esperar a evaluaciones independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bdubxdev/DeepQwen-32b-GLM5.3F-Dstill-MCFT
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B
- Dataset de fine-tune: https://huggingface.co/datasets/bdubxdev/GLM-5.3-Flash-Distill-MCFT-Dataset
