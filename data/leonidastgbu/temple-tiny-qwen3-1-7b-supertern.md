# LeonidasTGBU/Temple-Tiny-Qwen3-1.7B-SuperTern

## Resumen

Temple-Tiny-Qwen3-1.7B-SuperTern es una versión cuantizada a 1,58 bits en formato ternario (`{-1, 0, +1}`) del modelo Temple-Tiny-Qwen3-1.7B-Super, que a su vez deriva del Qwen/Qwen3-1.7B de Alibaba. Lo publica el usuario LeonidasTGBU bajo la etiqueta `temple-models`, y ocupa 1,664 GiB en disco frente a los aproximadamente 3,4 GB de pesos en BF16 del modelo base de 1.720.574.976 parámetros.

Su relevancia radica en que combina cuantización ternaria agresiva con un proceso de recuperación posterior mediante RLVR (refuerzo con recompensa verificable), de modo que el modelo comprimido mantiene —y en algunos casos supera— métricas de instrucciones del modelo BF16 original. La ficha técnica declara mejoras de +2,00 % en GSM8K y +0,50 % en MMLU-Pro tras la fase RLVR respecto al checkpoint cuantizado previo, además de una reducción del tiempo hasta el primer token (TTFT) de 26,83 ms a 10,26 ms en una RTX 3090.

El modelo está pensado para despliegues con restricciones severas de memoria, especialmente en GPUs de consumo, manteniendo el soporte de razonamiento e instrucciones heredado de la familia Qwen3.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-1.7B), pesos ternarios de 1,58 bits |
| Parámetros totales | 1.720.574.976 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | Ternaria 1,58 bits (`{-1, 0, +1}`), formato SuperTern v3 Pareto |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso de 1.720.574.976 parámetros. Sobre él se aplica el pipeline Temple-Tiny-Qwen3-1.7B-Super y, posteriormente, una cuantización ternaria de 1,58 bits con la técnica SuperTern v3 Pareto QAT. Esta fase incluye ordenación de capas según valores atípicos (low-outlier layer ordering), una guarda de deriva de pesos por similitud coseno con umbral ≥ 0,94, restauración temprana del punto de Pareto y exportación con `export_max_abs_diff = 0.0`, lo que indica que los pesos exportados coinciden exactamente con los del checkpoint cuantizado evaluado.

Tras la cuantización se ejecuta una pasada de RLVR denominada `tern03_ternary_rlvr`, descrita como «Goldilocks Dr.GRPO+DAPO+TIS», que actúa como recuperación posterior a la cuantización. El objetivo declarado es recuperar capacidad de seguimiento de instrucciones y razonamiento matemático perdida por la compresión. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles de la fase de alineamiento original del modelo base.

## Capacidades

- Generación de texto en el marco de la familia Qwen3-1.7B.
- Razonamiento matemático: la model card reporta 35,50 % en GSM8K 5-shot estricto, frente al 68,00 % del base BF16.
- Seguimiento de instrucciones: 28,93 % en IFEval a nivel de instrucción estricto, ligeramente por encima del base BF16 (28,62 %).
- Conocimiento general y razonamiento: 19,00 % en MMLU-Pro (muestra de 200) y 36,86 % en ARC-Challenge.
- Razonamiento científico de nivel avanzado: 26,26 % en GPQA-Diamond 0-shot.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no confirmado en la información disponible; el modelo base Qwen3 lo soporta, pero la model card no lo detalla para este checkpoint.

## Casos de uso

- Despliegue en GPU de consumo con presupuesto de VRAM muy ajustado: al ocupar 1,664 GiB en pesos ternarios, el modelo cabe holgadamente en tarjetas de 8 GB o menos, permitiendo ejecutar inferencia local con contexto amplio sin recurrir a offloading.
- Servicios de chat de baja latencia: el TTFT de 10,26 ms y 114,91 tok/s medidos en RTX 3090 lo hacen adecuado para asistentes conversacionales interactivos donde la primera respuesta rápida es crítica.
- Evaluación de técnicas de cuantización extrema: sirve como referencia reproducible para investigadores que comparan QAT ternario con y sin RLVR posterior, gracias a los puntos de Pareto documentados.
- Razonamiento matemático de nivel básico en entornos embebidos: aunque GSM8K cae al 35,50 %, sigue resolviendo problemas aritméticos de varios pasos en dispositivos con poca memoria.
- Generación de texto con instrucciones estructuradas: el rendimiento en IFEval (28,93 % estricto) lo hace viable para tareas de formato controlado en pipelines ligeros.
- Prototipado rápido en portátiles o estaciones sin GPU dedicada: el reducido tamaño del checkpoint facilita pruebas locales de integración antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Base Qwen3-1.7B BF16 | SuperTern v3 Pareto (1,66 GiB) | SuperTern v3 + RLVR (este repo) |
|---|---:|---:|---:|
| GSM8K (5-shot estricto) | 68,00 % | 33,50 % | 35,50 % |
| IFEval instrucción (estricto) | 28,62 % | 30,82 % | 28,93 % |
| IFEval prompt (estricto) | 13,00 % | 15,00 % | 13,50 % |
| MMLU-Pro (200 muestras) | 25,00 % | 18,50 % | 19,00 % |
| ARC-Challenge (acc_norm) | 42,83 % | 36,86 % | 36,86 % |
| GPQA-Diamond (0-shot) | — | 26,77 % | 26,26 % |
| RTX 3090 TTFT / tok/s | 26,83 ms / 113,10 | — | 10,26 ms / 114,91 |

Los datos provienen de la model card del autor. La caída más pronunciada respecto al base BF16 se produce en GSM8K (de 68,00 % a 35,50 %), mientras que IFEval y la velocidad de inferencia mejoran o se mantienen.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,66 GiB solo en pesos; con overhead de activaciones y caché KV, el consumo real será mayor y depende de la longitud de contexto configurada (no especificada).
- GPU recomendadas: RTX 3090 (medición oficial: 10,26 ms TTFT, 114,91 tok/s); cualquier GPU con ≥ 4 GB de VRAM debería poder cargar el modelo.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas de 6-8 GB o superiores, aunque no se publican mediciones en modelos concretos distintos de la RTX 3090.
- Opciones de despliegue: no se especifican en la información proporcionada; al usar safetensors, sería necesario un runtime compatible con el formato ternario SuperTern (no documentado en la ficha).
- Latencia y throughput: 10,26 ms TTFT y 114,91 tok/s en RTX 3090 según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | IFEval estricto | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| Temple-Tiny-Qwen3-1.7B-SuperTern (este) | 1.720.574.976 | No disponible | 35,50 % | 28,93 % | Apache 2.0 | safetensors (ternario 1,58 bits) |
| Qwen/Qwen3-1.7B (BF16) | 1.720.574.976 | No disponible en la ficha | 68,00 % | 28,62 % | Apache 2.0 | safetensors |
| SuperTern v3 Pareto (sin RLVR) | 1.720.574.976 | No disponible | 33,50 % | 30,82 % | Apache 2.0 | safetensors (ternario) |

La comparativa se limita al propio linaje del modelo, ya que la información proporcionada no incluye otros modelos ternarios comparables.

## Limitaciones y advertencias

- Pérdida sustancial de capacidad matemática: GSM8K cae de 68,00 % a 35,50 % respecto al base BF16, lo que desaconseja su uso en tareas matemáticas exigentes.
- Caída en conocimiento general: MMLU-Pro pasa de 25,00 % a 19,00 % y ARC-Challenge de 42,83 % a 36,86 %.
- Sesgos: no disponibles en la información proporcionada; hereda los del modelo base Qwen3-1.7B.
- Riesgo de alucinación: no cuantificado en la ficha; previsiblemente mayor que en el base BF16 por la compresión.
- Idiomas: no se especifican los idiomas soportados tras la cuantización.
- Licencia: Apache 2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-1.7B.
- Formato ternario propietario: el formato SuperTern v3 puede requerir runtimes específicos no estándar; no se documentan herramientas de despliegue compatibles.
- Modelo con muy poca tracción: 36 descargas y 0 likes en el momento de la consulta, sin validación externa independiente.
- Las métricas publicadas son autoinformadas por el autor y no se han verificado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Qwen3-1.7B-SuperTern
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
