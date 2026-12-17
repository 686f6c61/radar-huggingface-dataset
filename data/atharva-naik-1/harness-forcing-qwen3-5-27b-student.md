# atharva-naik-1/harness-forcing-qwen3.5-27b-student

## Resumen

El repositorio `atharva-naik-1/harness-forcing-qwen3.5-27b-student` contiene un adaptador LoRA (no un modelo completo) obtenido mediante destilación automática sobre `Qwen/Qwen3.5-27B`. El adaptador se entrena para que el modelo base gestione su propio tiempo como agente de investigación autónoma sin necesidad de un arnés externo de forzado: anticipa el coste de las evaluaciones caras (`forecast`), reflexiona después de ejecutarlas (`reflect`) y reinicia el contexto cuando detecta estancamiento (`flush`). La técnica, denominada Harness Forcing, se describe en el blog del autor y en el repositorio de código asociado.

El entrenamiento parte de 90 rollouts del propio Qwen3.5-27B bajo el arnés de forzado sobre 30 tareas de MLS-Bench, de los cuales 81 superaron los controles de aceptación. Un reescritor (el mismo modelo) eliminó las trazas del arnés y generó 640 segmentos de contexto limpios (556 de entrenamiento, 84 de validación, 34 millones de tokens). El fine-tuning emplea LoRA de rango 32 y alpha 64 sobre las proyecciones de atención, atención lineal y MLP, durante tres épocas (135 pasos) con prime-rl.

Su relevancia radica en que demuestra una vía de auto-destilación que transfiere el comportamiento de un arnés de orquestación directamente a los pesos del modelo, reduciendo la dependencia de infraestructura externa para agentes de investigación autónoma.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen3.5-27B (transformer con atención lineal, según las proyecciones entrenadas) |
| Parámetros totales | No disponible (el adaptador ocupa 0,4 GB en disco; el modelo base tiene 27B según su nombre) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los pesos del adaptador se distribuyen en safetensors; la cuantización aplica al modelo base) |
| Idiomas soportados | No disponible |
| Licencia | MIT (el uso del modelo base se rige por su propia licencia) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-27B, un transformer con capas de atención lineal, y actualiza únicamente las proyecciones de atención, atención lineal y MLP mediante LoRA de rango 32 con alpha 64. El entrenamiento se realizó con prime-rl durante tres épocas (135 pasos), seleccionando el checkpoint con menor pérdida de validación (paso 100, 0,1985).

Los datos provienen de rollouts forzados del propio modelo base bajo el arnés Harness Forcing (`eval_mlsbench_forcing_v5e.toml`) sobre 30 tareas de MLS-Bench fuera de MLS-Bench-Lite, con tres rollouts por tarea. De los 90 rollouts, 81 pasaron los controles de aceptación. Un reescritor (el mismo Qwen3.5-27B) eliminó las trazas del arnés y produjo 640 segmentos limpios (556 de entrenamiento, 84 de validación, 34 millones de tokens). El prompt forzado de la tarea se sustituyó por el prompt de herramientas ofrecidas. La innovación técnica es la auto-destilación de un comportamiento de orquestación (forecast, reflect, flush) directamente en los pesos, de modo que el modelo lo reproduce sin el arnés externo.

## Capacidades

- Gestión autónoma del tiempo en tareas de investigación de larga duración (presupuesto de 5 horas en MLS-Bench-Lite).
- Anticipación del coste de evaluaciones caras mediante la acción `forecast`.
- Reflexión posterior a las evaluaciones mediante la acción `reflect`.
- Reinicio de contexto ante estancamiento mediante la acción `flush`.
- Ejecución en modo thinking activado (según la configuración de evaluación del repositorio).
- Uso con herramientas ofrecidas (tools-offered harness), sin arnés de forzado.
- Capacidades heredadas del modelo base Qwen3.5-27B: no detalladas en la información disponible.

## Casos de uso

- Investigación autónoma con presupuesto temporal: el adaptador permite que un agente planifique qué evaluaciones costosas ejecutar y cuándo, usando `forecast` antes de cada evaluación y `reflect` después, lo que reduce el gasto de presupuesto (64 % usado frente al 98 % del arnés de forzado en MLS-Bench-Lite).
- Orquestación de agentes sin infraestructura de forzado: al integrar el comportamiento de reinicio de contexto (`flush`) en los pesos, se elimina la necesidad de un arnés externo que monitorice el estancamiento, simplificando el despliegue en producción.
- Evaluación de tareas de machine learning engineering (MLS-Bench): el adaptador está entrenado específicamente sobre tareas de MLS-Bench, por lo que es adecuado para pipelines de evaluación y benchmarking de agentes en ese dominio.
- Servido con vLLM y LoRA dinámico: el adaptador se carga con `--enable-lora --max-lora-rank 32 --lora-modules`, lo que permite servir el modelo base y el adaptador en el mismo despliegue y comparar comportamientos sin duplicar pesos.
- Experimentación en auto-destilación: el repositorio y el blog documentan la metodología completa (arnés, reescritor, datos), por lo que sirve como referencia reproducible para investigadores que quieran aplicar Harness Forcing a otros modelos base.
- Agentes de investigación de contexto largo con reinicio controlado: la acción `flush` permite descartar contexto obsoleto cuando el progreso se estanca, un patrón útil en tareas de varias horas donde el contexto acumulado degrada la calidad.

## Benchmarks y rendimiento

Evaluación en MLS-Bench-Lite (29 tareas, presupuesto de 5 horas, un rollout por tarea). Las puntuaciones son las puntuaciones normalizadas de held-out de MLS-Bench (por tarea, 0 = peor baseline de la tarea, 0,5 = mejor).

| Qwen3.5-27B | Puntuación media held-out | Rollouts con reinicio | Presupuesto usado |
|---|---|---|---|
| Arnés simple (plain harness) | 0,162 | - | 54 % |
| Herramientas ofrecidas (tools offered) | 0,235 | 1 / 29 | 53 % |
| Harness Forcing | 0,296 | 24 / 29 | 98 % |
| **Este adaptador** (tools offered, sin forzado) | 0,290 | 16 / 29 | 64 % |

El autor advierte de que, con un solo rollout por tarea, las diferencias de puntuación no son estadísticamente significativas tras corrección. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el adaptador ocupa 0,4 GB y se suma a los requisitos del modelo base Qwen3.5-27B (27B parámetros), que no se detallan.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM con soporte LoRA (`vllm serve Qwen/Qwen3.5-27B --enable-lora --max-lora-rank 32 --lora-modules harness-forcing-student=atharva-naik-1/harness-forcing-qwen3.5-27b-student`). No se mencionan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La comparativa más cercana es la del propio modelo base con distintas configuraciones de arnés (tabla de benchmarks), no con otros adaptadores o modelos.

| Modelo / configuración | Parámetros | Contexto | Puntuación MLS-Bench-Lite | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-27B + este adaptador | 27B (base) + LoRA | No disponible | 0,290 | MIT (adaptador) | Hugging Face |
| Qwen3.5-27B + Harness Forcing | 27B | No disponible | 0,296 | Según modelo base | Repositorio de código |
| Qwen3.5-27B + tools offered | 27B | No disponible | 0,235 | Según modelo base | Modelo base |

## Limitaciones y advertencias

- Las diferencias de puntuación frente a Harness Forcing (0,290 frente a 0,296) no son estadísticamente significativas con un rollout por tarea tras corrección.
- El adaptador está entrenado específicamente sobre 30 tareas de MLS-Bench; su generalización a otros dominios de agentes no está documentada.
- Es un adaptador LoRA: requiere cargar el modelo base Qwen/Qwen3.5-27B, cuyo uso se rige por su propia licencia, distinta de la MIT del adaptador.
- No se han publicado datos sobre sesgos, tasas de alucinación, idiomas soportados ni longitud de contexto.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación por terceros.
- La evaluación se realizó con thinking activado y en el arnés de herramientas ofrecidas; el comportamiento fuera de esa configuración no está verificado.
- No se detallan requisitos de hardware ni latencias, lo que dificulta estimar costes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/atharva-naik-1/harness-forcing-qwen3.5-27b-student
- Blog: https://atharva-naik.github.io/blog/harness-forcing/
- Código: https://github.com/atharva-naik/harness-forcing
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
