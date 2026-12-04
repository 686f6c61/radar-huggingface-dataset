# auRose94/Qwen4-35B-A3B-waeq

## Resumen

Qwen4-35B-A3B-waeq es una codificación cuantizada del modelo Qwen4-35B-A3B de Qwen (Alibaba), publicada por el usuario auRose94 el 4 de diciembre de 2026, un día después de la liberación del checkpoint base. No es un modelo nuevo: es el mismo checkpoint de 56,82 mil millones de parámetros almacenado en un formato propietario llamado waeq (weights-as-equations), en el que ninguna matriz de pesos se guarda como números, sino como pequeñas curvas monótonas más coordenadas empaquetadas en bits. Se ofrecen dos anchos de cuantización, 4 bits (4,25 bits por parámetro) y 6 bits (6,25 bits por parámetro).

El modelo base es un transformer híbrido de tipo MoE con 40 capas de dimensión oculta 2048, de las cuales 30 son capas de atención lineal gated-delta-net y 10 son capas de atención dispersa. Cada capa contiene 256 expertos enrutados con 8 activos más un experto compartido, un vocabulario de 248.320 entradas y un embedding periférico de n-gramas de 160 millones de filas. La relevancia de esta publicación es fundamentalmente metodológica: demuestra que se puede comprimir un checkpoint de 105,9 GiB a 28,15 GiB (4 bits) o 41,38 GiB (6 bits) con pérdidas de perplejidad de x1,067 y x1,003 respectivamente, y ejecutarlo en CPU sin materializar el embedding de n-gramas.

La librería waeq decodifica las filas del embedding de n-gramas bajo demanda, de modo que el modelo completo se ejecuta en unos 67 GiB de memoria donde un modelo de texto materializado ocuparía 104 GiB. Es, por tanto, una propuesta orientada a despliegues con memoria restringida y a la investigación sobre representación de pesos, no un sustituto directo del checkpoint original en entornos de producción de alto rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con 30 capas de atención lineal gated-delta-net y 10 capas de atención dispersa, más torre de visión de 27 bloques y cabeza MTP de una capa |
| Parametros totales | 56,82 mil millones (checkpoint completo) |
| Parametros activos | 8 expertos enrutados de 256 por capa más un experto compartido (número exacto de parámetros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | waeq pchip a 4,25 bits/parámetro y 6,25 bits/parámetro |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .waeq (archivos binarios con curvas PCHIP de 8 nudos por página de 512 pesos, más coordenadas empaquetadas en bits) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer híbrido que combina atención lineal (gated-delta-net) en 30 de sus 40 capas con atención dispersa en las 10 restantes, una configuración que busca reducir el coste computacional del contexto largo manteniendo la capacidad de recuperación de información. La dimensión oculta es de 2048 y el componente MoE emplea 256 expertos enrutados por capa con 8 activos simultáneamente, además de un experto compartido siempre activo. Incorpora un vocabulario de 248.320 entradas y un embedding periférico de n-gramas de 160 millones de filas, así como una torre de visión de 27 bloques y una cabeza de predicción multi-token (MTP) de una capa.

La codificación waeq sustituye cada matriz de pesos por una representación basada en ecuaciones: cada página de 512 pesos se modela como una curva cuantílica monótona PCHIP de 8 nudos más coordenadas empaquetadas en bits, y cada grupo de capas cuenta además con una trayectoria de profundidad continua. Los archivos fueron generados por el codificador Rust de WoEQ (`woeq encode`), que produce los mismos bytes que el codificador Python. No se han publicado detalles sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO en la información disponible. Tampoco se han calculado métricas de reconstrucción a nivel de peso para estos archivos concretos.

## Capacidades

- Generación de texto autoregresiva con decodificación greedy y muestreo, verificada en las pruebas del autor.
- Razonamiento técnico y explicación de conceptos matemáticos (el ejemplo de la model card aborda oscilaciones de Runge y splines cúbicos).
- Arquitectura MoE con 8 expertos activos por capa, lo que en teoría permite un cómputo por token muy inferior al de un modelo denso de tamaño comparable.
- Capacidades multimodales potenciales a través de la torre de visión de 27 bloques, aunque en esta codificación la torre se almacena pero no se ejecuta.
- Cabeza MTP de una capa para predicción multi-token, también almacenada y no ejecutada en waeq.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre representación de pesos: el formato waeq permite estudiar cómo se degrada la perplejidad al sustituir matrices numéricas por curvas PCHIP, con métricas pareadas token a token frente al checkpoint bf16 original.
- Despliegue en CPU con memoria restringida: la decodificación bajo demanda del embedding de n-gramas reduce el consumo a unos 67 GiB frente a los 104 GiB del modelo materializado, lo que permite ejecutar el modelo en servidores sin GPU de gran capacidad.
- Evaluación de cuantización en arquitecturas híbridas MoE: los dos anchos (4 y 6 bits) permiten comparar el impacto de la compresión en un modelo con atención lineal y dispersa, un caso poco cubierto por las herramientas de cuantización convencionales.
- Generación de texto offline y por lotes: con 5,55 a 5,76 tokens por segundo en CPU de 16 núcleos, es adecuado para tareas de generación no interactivas donde la latencia no es crítica.
- Reproducibilidad y auditoría de checkpoints: cada archivo incluye el SHA-256 del payload en su manifiesto y `waeq inspect --verify` lo recomputa, lo que facilita la verificación de integridad en pipelines de investigación.
- Prototipado de aplicaciones de razonamiento técnico: el modelo produce explicaciones coherentes sobre temas matemáticos y de ingeniería, útil para generar documentación técnica o material didáctico en entornos con recursos limitados.
- Estudio de compresión extrema en modelos de 56B: sirve como referencia para comparar waeq con otras técnicas de cuantización (GPTQ, AWQ, GGUF) sobre el mismo checkpoint base.

## Benchmarks y rendimiento

| Metrica | BF16 (Qwen4-35B-A3B) | waeq 4 bits | waeq 6 bits |
|---|---:|---:|---:|
| Tamano | 105,9 GiB | 28,15 GiB | 41,38 GiB |
| Bits por parametro | 16 | 4,25 | 6,25 |
| Ratio de compresion vs BF16 | 1x | 3,76x | 2,56x |
| Perplejidad | 2,7605 | 2,9446 | 2,7691 |
| Ratio de perplejidad | 1,000x | 1,067x | 1,003x |
| dNLL vs fuente | — | +0,0646 ± 0,0220 | +0,0031 ± 0,0077 |
| Coseno de logits | — | 0,9191 | 0,9869 |
| Acuerdo top-1 | — | 83,70% | 92,68% |
| Tiempo de carga (CPU) | no disponible | 4,2 s | 5,6 s |
| Primer token con carga incluida | no disponible | 8,4 s | 10,0 s |
| Generacion sostenida | 5,89 tok/s | 5,55 tok/s | 5,76 tok/s |

Las métricas de calidad se midieron con teacher forcing sobre 8 pasajes fijos de 1.040 tokens, en CPU y bf16, con redondeo al más cercano y transformers 5.26.0. El autor advierte que la muestra es pequeña y que las diferencias inferiores a dos errores estándar deben interpretarse como ausencia de diferencia medida. La comparación pareada 6 bits frente a 4 bits arroja -0,0614 ± 0,0219 nats.

## Requisitos de hardware

- Memoria estimada en ejecución: unos 67 GiB con el embedding de n-gramas decodificado bajo demanda, frente a los 104 GiB que ocuparía el modelo de texto materializado.
- El archivo de 4 bits ocupa 28,15 GiB en disco y el de 6 bits 41,38 GiB; el repositorio completo suma 74,6 GB.
- GPU recomendadas: no disponible. La model card solo documenta ejecución en CPU con `device="cpu"` y `dtype=torch.bfloat16`.
- ¿Cabe en GPU de consumo? No disponible. Con 67 GiB de memoria en ejecución, no cabe en ninguna GPU de consumo actual sin técnicas adicionales de offloading.
- Opciones de despliegue: exclusivamente la librería waeq (commit `380a413dc54a5c9735ffcf4bfd000ea37309ad7d`), con el módulo Python de WoEQ en el path. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Requisito de software: transformers 5.26.0 o superior, la primera versión con esta arquitectura.
- Latencia y throughput medidos: carga de 4,2 a 5,6 s, primer token de 8,4 a 10,0 s y generación sostenida de 5,55 a 5,76 tokens por segundo en una CPU de 16 núcleos y 32 hilos con Linux y 16 hilos de carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (bf16) | 56,82B totales, MoE con 8 activos | no disponible | safetensors | Apache 2.0 | Checkpoint fuente, 105,9 GiB, 5,89 tok/s en CPU |
| Qwen4-35B-A3B-waeq 4 bits | 56,82B totales | no disponible | .waeq | Apache 2.0 | 28,15 GiB, PPL x1,067, top-1 83,70% |
| Qwen4-35B-A3B-waeq 6 bits | 56,82B totales | no disponible | .waeq | Apache 2.0 | 41,38 GiB, PPL x1,003, top-1 92,68% |
| Qwen2.5-32B (referencia del autor, 4 bits) | 32B densos | no disponible | no disponible | no disponible | dNLL +0,066 ± 0,015 según la model card |
| Qwen3.5-9B (referencia del autor, 4 bits) | 9B híbridos | no disponible | no disponible | no disponible | dNLL +0,080 ± 0,020 según la model card |

No se dispone de datos de benchmarks estandarizados (MMLU, HumanEval, GSM8K) para este modelo en la información proporcionada, por lo que la comparativa se limita a métricas de compresión y latencia.

## Limitaciones y advertencias

- La torre de visión y la cabeza MTP se almacenan pero no se ejecutan en waeq; el modelo es efectivamente solo de texto en este formato.
- El soporte de software es muy restringido: requiere una versión concreta de transformers (5.26.0 o superior) y un commit fijado de waeq, lo que dificulta su integración en stacks existentes.
- No hay soporte para vLLM, llama.cpp, Ollama ni TGI, por lo que no puede desplegarse con las herramientas habituales de producción.
- El rendimiento en CPU es bajo (5,55-5,76 tok/s), insuficiente para aplicaciones interactivas en tiempo real.
- La evaluación de calidad se basa en solo 8 pasajes de 1.040 tokens; el autor reconoce que la muestra es pequeña y que las diferencias inferiores a dos errores estándar no son concluyentes.
- No se calcularon métricas de reconstrucción a nivel de peso para estos archivos; solo se midió el efecto a nivel de logits y perplejidad.
- El modelo de 4 bits pierde un 16,3% de acuerdo top-1 frente a la fuente, lo que puede afectar a tareas que dependen de la distribución exacta de probabilidades.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas específicas del modelo base en la documentación proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el formato waeq y la librería asociada son desarrollos de un autor individual sin garantías de mantenimiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/auRose94/Qwen4-35B-A3B-waeq
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio waeq: https://github.com/auRose94/waeq
- Repositorio WoEQ: https://github.com/auRose94/woeq
- Commit de waeq referenciado: https://github.com/auRose94/waeq/tree/380a413dc54a5c9735ffcf4bfd000ea37309ad7d
