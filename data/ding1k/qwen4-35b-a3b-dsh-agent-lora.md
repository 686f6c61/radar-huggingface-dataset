# Ding1k/Qwen4-35B-A3B-DSH-Agent-LoRA

## Resumen

Qwen4-35B-A3B-DSH-Agent-LoRA es una colección de adaptadores LoRA de 4 bits (QLoRA) entrenados sobre el modelo base Qwen4-35B-A3B en su versión pre-cuantizada de Unsloth. Lo desarrolla el usuario Ding1k como proyecto personal y experimental, orientado a comportamiento de agente de largo horizonte y tool calling en formato DSH. No es un modelo completo: cada subdirectorio (V1, V2, V3) contiene un adaptador independiente entrenado sobre el mismo base, con un tamaño de repositorio de 0,4 GB.

El interés del modelo radica en su enfoque: adaptadores de bajo coste (rango 16, 21,1 millones de parámetros entrenables) que buscan mejorar capacidades de razonamiento y uso de herramientas en un modelo MoE de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, mediante entrenamiento supervisado sobre datos de agente. La versión V2 step-480 es la única verificada con éxito en la tarea de evaluación FEAL (reward 1.000), mientras que V3 explora el enmascaramiento de tokens de razonamiento con resultados negativos.

Es relevante ahora porque demuestra el patrón de fine-tuning ligero sobre modelos MoE grandes con cuantización 4 bits y porque documenta de forma transparente tanto los aciertos como las regresiones de cada iteración, algo poco habitual en adaptadores experimentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer, según el modelo base Qwen4-35B-A3B; adaptador LoRA rango 16, alpha 32, dropout 0, 310 módulos objetivo |
| Parametros totales | 35B en el modelo base; adaptador con 21.166.080 parámetros entrenables |
| Parametros activos | A3B (aproximadamente 3B activos en el modelo base) |
| Longitud de contexto | No disponible en la información proporcionada (los entrenamientos usan ventanas de 8k y 16k) |
| Tipos de cuantizacion | Base pre-cuantizado en 4 bits: expertos enrutados en NF4, tabla n-gram PLE en FP8, resto de pesos en BF16; adaptador en safetensors |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo de arquitectura MoE con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, cargado en su checkpoint de Unsloth pre-cuantizado a 4 bits. El LoRA tiene rango 16, alpha 32, dropout 0 y 310 módulos objetivo, con 21.166.080 parámetros entrenables. La carga se realiza con Unsloth/PEFT sobre el mismo checkpoint base, o con Strata mediante `--lora-adapter <path>/adapter_model.safetensors`.

El entrenamiento se organiza en tres versiones. V1 se entrenó 1 época sobre 15.341 filas (aproximadamente 21,95 millones de tokens) con 959 pasos. V2 utilizó 15.187 filas con ventana de 16k (103,47 millones de tokens) durante 950 pasos, con pérdida media de entrenamiento de 0,4817 y un pico en el último lote de 1,249. V3 parte del warm-start de V2 step-950 y se entrenó 0,5 épocas (169 pasos) sobre 5.400 filas con ventana de 8k (29,33 millones de tokens), enmascarando todos los tokens de razonamiento salvo la etiqueta de cierre think. No se documenta uso de RLHF ni DPO; el entrenamiento es supervisado sobre datos de agente y tool calling en formato DSH.

## Capacidades

- Generación de texto y razonamiento de largo horizonte orientado a tareas de agente.
- Tool calling y function calling en formato DSH; en la evaluación holdout de V1 sobre 300 ejemplos Glaive se obtuvo un 99,7 % de llamadas a herramienta, 99,3 % de acierto en el nombre y 87,3 % de coincidencia completa.
- Comportamiento de agente multi-paso con razonamiento extendido: V2 step-480 resolvió la tarea FEAL en 16 pasos y aproximadamente 21 minutos de tiempo de agente.
- Modo de razonamiento con etiquetas think, con control opcional mediante `reasoning_budget_tokens` en inferencia.
- Capacidades matemáticas y de prueba formal limitadas: V2 con presupuesto de 8k produjo un ataque correcto de 2^20 en 5 minutos en una ejecución, pero otra generó una variante de 2^40 inestable.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Agente de resolución de tareas criptográficas o de búsqueda estructurada: V2 step-480 es el checkpoint verificado en la tarea FEAL (reward 1.000, 16 pasos), adecuado para experimentos de razonamiento de largo horizonte donde se requiera encadenar hipótesis y verificar resultados.
- Automatización de tool calling en pipelines internos: el adaptador V2 step-950, con 99,7 % de precisión en llamadas a herramienta en el holdout de V1, puede integrarse en flujos donde el modelo deba invocar funciones de forma fiable y con coincidencia completa del 87,3 %.
- Investigación sobre enmascaramiento de razonamiento: V3 sirve como ablación negativa documentada para estudiar cómo el enmascaramiento de tokens think reduce la longitud de pensamiento (aproximadamente 5 veces) a costa de perder la idea clave.
- Evaluación comparativa de adaptadores LoRA: el repositorio ofrece tres versiones independientes sobre el mismo base, útil para estudiar el efecto de épocas, ventana de contexto y composición de datos en un MoE de 35B.
- Prototipado de agentes con presupuesto de inferencia limitado: la documentación recomienda `reasoning_budget_tokens` de 8k junto con `presence_penalty=0.3` y `preserve_thinking=false` para evitar razonamiento desbocado.
- Base para fine-tuning posterior: V2 step-950 actúa como warm-start de V3, demostrando un patrón reutilizable para iteraciones sucesivas de adaptadores sobre el mismo modelo pre-cuantizado.
- Experimentos de bajo coste en GPU consumer: al ser un adaptador de 0,4 GB sobre un base 4 bits, permite probar variantes sin reentrenar el modelo completo.

## Benchmarks y rendimiento

| Evaluación | V1 | V2 step-480 | V2 step-950 | V3 step-80 | V3 step-169 |
|---|---|---|---|---|---|
| Tool calling (holdout 300 Glaive): llamada | 99,7 % | no evaluado | no evaluado | no evaluado | no evaluado |
| Tool calling: nombre | 99,3 % | no evaluado | no evaluado | no evaluado | no evaluado |
| Tool calling: coincidencia completa | 87,3 % | no evaluado | no evaluado | no evaluado | no evaluado |
| FEAL | fallido | 1/1, reward 1.000 | no verificado | fallido (2^40) | reward 0,0 (timeout 1800 s) |
| Pérdida media de entrenamiento | no disponible | no disponible | 0,4817 | no disponible | no disponible |
| Tokens de pensamiento en FEAL | no disponible | referencia | no disponible | 18.122 (≈1/5 de V2-480) | reducción ≈5× |

Los resultados son de ejecución única y muestra pequeña (una tarea FEAL y una prueba de demostración matemática), por lo que son direccionales y no constituyen afirmaciones de leaderboard. V2-480 y V2-950 son checkpoints distintos de la misma ejecución; V2-950 no está verificado como aprobado en FEAL. La evaluación de V3 se realizó sin inyección de presupuesto de inferencia y su regresión se atribuye al enmascaramiento completo del razonamiento junto con cambios de datos (eliminación de datos de matemáticas y demostración, filtrado de turnos largos, límite de 8k y 0,5 épocas), no a una ablación de variable única.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el base está pre-cuantizado en 4 bits (expertos NF4, PLE FP8, resto BF16), lo que reduce el requisito respecto a un checkpoint BF16 de 35B, pero no se publica cifra concreta.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU consumer: no disponible; el tamaño del adaptador (0,4 GB) es reducido, pero el requisito depende del modelo base de 35B en 4 bits.
- Opciones de despliegue: carga con Unsloth/PEFT sobre el mismo checkpoint base, o con Strata mediante `--lora-adapter <path>/adapter_model.safetensors`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; como referencia cualitativa, V2-480 resolvió FEAL en 16 pasos y aproximadamente 21 minutos de tiempo de agente, y V2-950 con presupuesto de 8k escribió un ataque de 2^20 en 5 minutos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DSH-Agent-LoRA (este) | 35B totales / ≈3B activos + LoRA 21,1M | no disponible (entrenado a 8k y 16k) | FEAL 1/1 en V2-480; tool calling 87,3 % coincidencia completa en V1 | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen4-35B-A3B (base) | 35B totales / ≈3B activos | no disponible | FEAL fallido en la evaluación del autor | según modelo base | disponible vía Unsloth en 4 bits |
| Qwen4-35B-A3B-DSH-Agent-LoRA-EXP (V1) | mismo base + LoRA 21,1M | no disponible | tool calling 87,3 %; FEAL fallido | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-DSH-Agent-LoRA-V2 | mismo base + LoRA 21,1M | no disponible | FEAL 1/1 en step-480; step-950 no verificado | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-DSH-Agent-LoRA-V3-masked | mismo base + LoRA 21,1M | no disponible | regresión en FEAL (reward 0,0) | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría fuera de la familia del propio autor.

## Limitaciones y advertencias

- Todos los resultados son de ejecución única y muestra pequeña (una tarea FEAL y una prueba de demostración matemática); son direccionales y no deben interpretarse como rendimiento de leaderboard.
- V2-480 y V2-950 son checkpoints de la misma ejecución; V2-950 no está verificado como aprobado en FEAL.
- La evaluación de V3 se hizo sin inyección de presupuesto de inferencia y su regresión no es una ablación de variable única: combina enmascaramiento de razonamiento, eliminación de datos de matemáticas y demostración, filtrado de turnos largos, límite de 8k y 0,5 épocas.
- Riesgo de razonamiento desbocado en V2-950: el autor recomienda limitar con `reasoning_budget_tokens` (8k resultó borderline) y usar `presence_penalty=0.3` con `preserve_thinking=false`.
- Los adaptadores son independientes: V2 step-950 ya contiene el entrenamiento de V2 y V3 step-169 es un fine-tuning posterior desde V2 step-950; no deben apilarse V2 y V3.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; el autor advierte explícitamente de no usar el modelo para decisiones de alto riesgo o críticas para la seguridad.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: Apache-2.0 para el adaptador, pero el modelo base y los datasets conservan sus licencias originales, que deben respetarse.
- El repositorio tiene 0 descargas y 0 likes, y está marcado como experimental; no hay evidencia de uso en producción.
- La información de benchmarks y hardware es escasa; cualquier despliegue real requiere validación propia.

## Enlaces

- Repositorio principal: https://huggingface.co/Ding1k/Qwen4-35B-A3B-DSH-Agent-LoRA
- Tarjeta V1 (EXP): https://huggingface.co/Ding1k/Qwen4-35B-A3B-DSH-Agent-LoRA-EXP
- Tarjeta V2 (950): https://huggingface.co/Ding1k/Qwen4-35B-A3B-DSH-Agent-LoRA-V2
- Tarjeta V3 (169, masked): https://huggingface.co/Ding1k/Qwen4-35B-A3B-DSH-Agent-LoRA-V3-masked
- Modelo base: unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit (referenciado en la model card; no se proporciona URL directa en la información disponible)
