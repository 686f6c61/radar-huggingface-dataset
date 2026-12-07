# lugman/Qwen2.5-1.5B-KK-SGR-DeepSeek-V4.1-Flash-3K-SFT

## Resumen

Qwen2.5-1.5B-KK-SGR-DeepSeek-V4.1-Flash-3K-SFT es un ajuste fino (SFT) del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario lugman. El modelo está especializado en la resolución de puzles de "caballeros y escuderos" (Knights and Knaves), un tipo de problema de razonamiento lógico en el que cada personaje miente siempre o dice siempre la verdad. El entrenamiento se realizó sobre 3.000 puzles con soluciones generadas por un modelo profesor (DeepSeek v4.1 Flash) y reescritas mediante una técnica denominada Surprisal-Guided Rewriting (SGR), guiada por un prompt de instrucción de Claude Opus 5.5.

La relevancia de este modelo es acotada y muy específica: demuestra cómo el ajuste fino con datos sintéticos reescritos puede mejorar el rendimiento de un modelo pequeño (1.500 millones de parámetros) en una tarea de razonamiento lógico concreta, a costa de degradar otras capacidades generales. No es un modelo de propósito general, sino una pieza de investigación sobre destilación y reescritura de datos.

Arquitectónicamente hereda la estructura transformer decoder-only de Qwen2.5-1.5B-Instruct, con licencia Apache 2.0 y pesos en safetensors. El modelo solo declara soporte para inglés y tiene 276 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-1.5B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (no se listan en la model card) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros con atención causal estándar. El ajuste fino se realizó sobre 3.000 puzles de Knights and Knaves de entre 3 y 5 personas. Las soluciones del profesor (DeepSeek v4.1 Flash) fueron reescritas bajo una instrucción afinada por Claude Opus 5.5 aplicando Surprisal-Guided Rewriting (SGR), una técnica que aproxima las reescrituras al estilo que el propio modelo estudiante produciría, reduciendo la discrepancia de distribución entre datos del profesor y capacidad del alumno.

El entrenamiento se ejecutó durante tres épocas con semilla 3407. El repositorio incluye las ramas `epoch-1` y `epoch-2` con los pesos tras la primera y segunda época, respectivamente. No se especifican en la model card el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base.
- Razonamiento lógico restringido a puzles de Knights and Knaves de 3 a 5 personas (tarea principal del ajuste).
- Resolución de problemas matemáticos de nivel MATH (rendimiento limitado, 31.3 % de precisión).
- Seguimiento de instrucciones formato IFEval (34.8 % de precisión).
- Razonamiento científico de nivel ARC-Challenge (63.6 %).
- Generación de código Python en tareas tipo MBPP (40.6 % de pass rate).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Investigación sobre destilación de datos: el modelo sirve como caso de estudio reproducible para medir el efecto de Surprisal-Guided Rewriting frente a ajuste fino con datos del profesor sin reescribir. Los pesos de `epoch-1` y `epoch-2` permiten analizar la evolución del aprendizaje.
- Evaluación de puzles lógicos en pipelines de benchmark: útil para comparar la capacidad de razonamiento de modelos pequeños en Knights and Knaves de 3 a 5 personas, donde alcanza 76.7 % de precisión.
- Generación de soluciones de ejemplo para docencia: puede producir explicaciones paso a paso de puzles lógicos sencillos, siempre con revisión humana por su tasa de error del 23.3 % en la tarea principal.
- Prototipado de asistentes de lógica en entornos controlados: adecuado para demos locales en CPU o GPU de gama baja gracias a su tamaño de 1.5B parámetros.
- Filtrado o generación de datos sintéticos de razonamiento: puede emplearse como generador de borradores de puzles y soluciones que luego se validan con un modelo mayor.
- Estudio de degradación por ajuste fino especializado: útil para cuantificar la pérdida de capacidades generales (MATH, IFEval, MBPP) tras el SFT, comparando con el modelo base Qwen2.5-1.5B-Instruct.

## Benchmarks y rendimiento

Media de tres ejecuciones de evaluación, en porcentaje.

| Benchmark | Resultado |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 76.7 |
| Knights and Knaves, 6-8 personas (accuracy) | 37.8 |
| MATH (accuracy) | 31.3 |
| IFEval (accuracy) | 34.8 |
| ARC-Challenge (accuracy) | 63.6 |
| MBPP (pass rate) | 40.6 |

No se proporcionan resultados del modelo base Qwen2.5-1.5B-Instruct en la misma configuración de evaluación, por lo que no es posible cuantificar la mejora neta atribuible al ajuste fino.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 4-5 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,6 GB para pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 0,9 GB para pesos.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en GPUs de datacenter (A100, H100) aunque está sobredimensionado para ellas.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs consumer modernas, e incluso en CPU con cuantización agresiva.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatible; llama.cpp u Ollama requerirían conversión a GGUF, no incluida en el repo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-KK-SGR-DeepSeek-V4.1-Flash-3K-SFT | 1.5B | no disponible | Knights and Knaves 3-5 personas | Apache 2.0 | Hugging Face (276 descargas) |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | 32.768 tokens (según model card oficial de Qwen) | Propósito general | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0.5B | 32.768 tokens (según model card oficial de Qwen) | Propósito general | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks del modelo base ni de alternativas en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste se limita a puzles de Knights and Knaves de 3 a 5 personas; el rendimiento cae al 37.8 % en puzles de 6 a 8 personas.
- Degradación de capacidades generales: MATH (31.3 %), IFEval (34.8 %) y MBPP (40.6 %) indican un rendimiento bajo para tareas de propósito general, probablemente por sobreajuste a la tarea objetivo.
- Riesgo de alucinación: no se documenta ninguna mitigación específica; en tareas fuera de distribución el modelo puede generar razonamientos plausibles pero incorrectos.
- Idioma: solo se declara inglés; no hay evidencia de soporte para castellano u otros idiomas.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Contexto: la model card no confirma la longitud de contexto efectiva tras el ajuste; conviene verificar el `config.json` antes de usarlo en producción.
- Datos sintéticos: las soluciones de entrenamiento provienen de un modelo profesor (DeepSeek v4.1 Flash) reescritas por otro (Claude Opus 5.5), lo que puede introducir errores sistemáticos no auditados.
- Madurez: 0 likes y 276 descargas sugieren un modelo de investigación sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-SGR-DeepSeek-V4.1-Flash-3K-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Qwen2.5-1.5B-DeepSeek-V4.1-Flash-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
