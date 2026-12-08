# jayasuryajsk/Looped-Qwen4-35B-A3B-Stage2

## Resumen

Looped-Qwen4-35B-A3B-Stage2 es una conversión de ajuste fino completo del modelo Qwen/Qwen4-35B-A3B que transforma su transformer estándar en un transformer con bucles (looped transformer). Lo desarrolla el usuario jayasuryajsk y se publica bajo licencia Apache 2.0. La idea central es permitir que las capas intermedias (12 a 27) se recorran varias veces de forma iterativa, de modo que el modelo pueda "pensar" más sin aumentar el número de parámetros. El checkpoint publicado tiene 35.041.875.072 parámetros totales (35,04 mil millones) y un tamaño de repositorio de 70,1 GB.

El modelo parte de la arquitectura MoE de Qwen4 (etiqueta qwen4_moe_text, con 35B totales y 3B activos según la nomenclatura A3B). Sobre esa base se aplicó un entrenamiento en dos etapas: primero una autodestilización con un puente de bucles de inicialización a cero (Qwen4LoopBridge) de cuatro ramas, y después un RLVR iterativo on-policy con GRPO, usando el recorte DAPO clip-higher y las ventajas insesgadas de Dr. GRPO. El entrenamiento se centró en tests unitarios ejecutables de Python (BigCodeBench y TACO verificado), matemáticas de OpenR1-Math, razonamiento procedimental de estados, grafos y lógica, y tool calling de Nemotron.

Es relevante ahora porque explora una vía poco común para mejorar el razonamiento sin escalar parámetros: reutilizar capas intermedias en varios pasos (T=1, 2, 3) y controlar el "esfuerzo" de cómputo en inferencia. El autor reporta métricas en MATH-500, BigCodeBench, razonamiento procedimental fuera de distribución y tool calling, lo que permite comparar el efecto del número de bucles y del modo de esfuerzo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucles (looped transformer) sobre Qwen4-35B-A3B; puente Qwen4LoopBridge de 4 ramas con inicialización a cero sobre capas 12..27 |
| Parametros totales | 35.041.875.072 (35,04 mil millones) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base; no se detalla desglose en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el entrenamiento incluye anclaje de replay en inglés Top-16, pero no se declara lista de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (se omite la tabla N-gram de CPU congelada de 38,15 GiB, referenciada vía looped_manifest.json) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de Qwen4 con 35B parámetros totales y 3B activos, modificado para funcionar como looped transformer. Las capas intermedias 12 a 27 se recorren de forma iterativa mediante un puente de cuatro ramas (Qwen4LoopBridge) con inicialización a cero, lo que permite activar los bucles sin romper el comportamiento inicial del modelo base. El número de bucles se controla con el parámetro T (T=1, 2, 3) y existe además un modo de "esfuerzo" (effort off/low) que modula el cómputo en inferencia.

El entrenamiento consta de dos etapas. La etapa 1 es una autodestilización pura de dos mandos (2-Knob Self-Distillation) que convierte el razonamiento verbal (CoT) en bucles silenciosos con T=1, 2, 3 sobre las capas 12..27. La etapa 2 es un RLVR iterativo on-policy con GRPO, recorte DAPO clip-higher y ventajas insesgadas de Dr. GRPO, estrictamente con T=2 y T=3, sobre tests unitarios ejecutables de Python (BigCodeBench y TACO verificado), OpenR1-Math, razonamiento procedimental profundo de estados, grafos y lógica, y tool calling de Nemotron, con anclaje de replay en inglés Top-16. Los metadatos de entrenamiento indican 6 rondas, 138 pasos de GRPO, 1440 trayectorias, 95 grupos conservados y 6893,4 segundos de entrenamiento. El checkpoint omite la tabla N-gram de CPU congelada de 38,15 GiB para reducir el almacenamiento a unos 65,3 GiB.

## Capacidades

- Generación de texto y razonamiento matemático, con evaluación en MATH-500.
- Generación de código en Python, evaluada con BigCodeBench sobre tests unitarios ejecutables.
- Razonamiento procedimental de estados, grafos y lógica, con evaluación fuera de distribución (OOD).
- Tool calling y function calling, entrenado con datos de Nemotron y evaluado en una tarea de tool calling.
- Modo de bucles iterativos (T=1, 2, 3) que permite ajustar el cómputo de razonamiento en inferencia.
- Modo de esfuerzo (effort off/low) que incrementa el número de tokens generados y el rendimiento en tareas procedimentales.
- Capacidades multilingües: no disponible (solo se documenta anclaje de replay en inglés).
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Razonamiento matemático con cómputo ajustable: en MATH-500 alcanza el 80,0 % con T=2 y effort low, por lo que puede usarse en pipelines de resolución de problemas donde se quiera equilibrar precisión y coste eligiendo T y effort.
- Generación de código verificable: con un 66,7 % en BigCodeBench en T=2 y T=3, es adecuado para generar funciones Python que se validan contra tests unitarios en CI/CD antes de fusionar.
- Agentes con tool calling: el 90,0 % en la tarea de tool calling con T=1, T=2 y T=3 effort off lo hace apto para asistentes que invocan APIs y funciones externas en flujos multi-paso.
- Razonamiento procedimental y planificación: el salto de 48,3 % a 80,0-81,7 % con effort low en tareas procedimentales OOD sugiere su uso en planificación de estados, resolución de laberintos lógicos y simulación de grafos.
- Investigación sobre looped transformers: sirve como checkpoint de referencia para estudiar el efecto del número de bucles y del esfuerzo en el rendimiento, con métricas publicadas por condición.
- Evaluación de RLVR en código y matemáticas: útil como punto de partida para experimentos de GRPO/DAPO sobre modelos MoE de 35B, dado que el autor documenta rondas, pasos y trayectorias.
- Despliegue en entornos con VRAM limitada: al tener 3B parámetros activos, la inferencia puede ser más asequible que un modelo denso de 35B, aunque el peso total sigue siendo de 35B.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card:

| Condición | MATH-500 | BigCodeBench | Procedural (OOD) | Tool-Calling |
|---|---:|---:|---:|---:|
| looped_T1_effort_off | 78,0 % (244t) | 63,3 % (329t) | 48,3 % (OOD 44,4 %, 6t) | 90,0 % (83t) |
| looped_T2_effort_off | 78,0 % (229t) | 66,7 % (329t) | 51,7 % (OOD 44,4 %, 6t) | 90,0 % (88t) |
| looped_T3_effort_off | 78,0 % (247t) | 66,7 % (330t) | 50,0 % (OOD 44,4 %, 6t) | 86,7 % (89t) |
| looped_T2_effort_low | 80,0 % (439t) | 66,7 % (557t) | 80,0 % (OOD 50,0 %, 396t) | 80,0 % (170t) |
| looped_T3_effort_low | 78,0 % (448t) | 63,3 % (552t) | 81,7 % (OOD 55,6 %, 393t) | 90,0 % (184t) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible. No se dispone de comparación directa con el modelo base Qwen4-35B-A3B en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 35,04B parámetros en safetensors, en FP16 se requieren aproximadamente 70 GB de VRAM; en cuantización de 8 bits, unos 35 GB; en 4 bits, unos 18-20 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: para FP16, A100 80 GB, H100 80 GB o dos GPU de 48 GB; para cuantización 8 bits, A100 40 GB o RTX 6000 Ada; para 4 bits, RTX 4090 24 GB o RTX 3090 24 GB (estimación).
- Cabe en GPU de consumo: probablemente en RTX 4090/3090 con cuantización de 4 bits, aunque no se confirma en la información disponible.
- Opciones de despliegue: no se documentan en la model card. Al ser safetensors con arquitectura qwen4_moe_text, requeriría soporte en vLLM, TGI o llama.cpp (este último solo si se generan GGUF, no disponibles).
- Latencia y throughput: no disponibles. El modo effort low incrementa los tokens generados (por ejemplo, de 229t a 439t en MATH-500 con T=2), lo que implica mayor coste de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B-Stage2 | 35,04B totales / 3B activos | no disponible | MATH-500 78-80 %, BigCodeBench 63,3-66,7 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible en la información | no disponible | Hugging Face |
| Alternativas de 30-40B densas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Qwen4, hereda los sesgos del modelo base, no evaluados aquí.
- Riesgo de alucinación: no se reportan tasas de alucinación; el entrenamiento con RLVR sobre tests ejecutables reduce errores en código, pero no garantiza veracidad en texto libre.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica; el entrenamiento incluye anclaje de replay solo en inglés Top-16, por lo que el rendimiento en otros idiomas no está validado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B, que puede imponer condiciones adicionales.
- Caveat de checkpoint: el repo omite la tabla N-gram de CPU congelada (38,15 GiB), referenciada en looped_manifest.json; es necesario descargar el modelo base para reconstruir el checkpoint completo.
- Madurez: solo 54 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni demo; es un checkpoint de investigación, no un modelo listo para producción.
- Cómputo variable: el modo effort low multiplica los tokens generados (hasta ~440t en MATH-500), lo que encarece la inferencia y puede afectar a la latencia en producción.
- Compatibilidad: al ser una arquitectura looped con puente personalizado, puede no cargarse directamente en frameworks estándar sin adaptaciones.

## Enlaces

- Hugging Face: https://huggingface.co/jayasuryajsk/Looped-Qwen4-35B-A3B-Stage2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper o blog del autor: no disponible
- Repositorio de código: no disponible
- Demo: no disponible
