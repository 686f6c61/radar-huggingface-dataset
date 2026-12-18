# ljding94/NeutronGym-Qwen3-8B-guide-match

## Resumen

NeutronGym-Qwen3-8B-guide-match es un adaptador LoRA entrenado mediante aprendizaje por refuerzo (GRPO) sobre el modelo base Qwen/Qwen3-8B, publicado por el autor ljding94. El adaptador está especializado en una tarea concreta de diseño de instrumentación de neutrones: seleccionar la anchura de entrada, la anchura de salida y el índice de recubrimiento de supermirror de una guía de neutrones de geometría fija para igualar el tamaño de punto horizontal y la divergencia de un diseño oculto con una tolerancia de ±5%.

El modelo forma parte del proyecto NeutronGym, descrito en el artículo arXiv:2610.03631 "NeutronGym: Physics-Graded Neutron Instrument Design for LLM Agents". La relevancia de este checkpoint radica en que demuestra que un ajuste fino con refuerzo sobre un modelo de 8B parámetros puede elevar la tasa de éxito de la tarea del 11,3% (Qwen3-8B sin entrenar) al 76,7% en 300 instancias de evaluación retenidas, con recompensas calculadas mediante simulación física con McStas en lugar de un juez LLM.

El repositorio contiene únicamente los pesos del adaptador (0,3 GB, 504 tensores float32 en safetensors) y su configuración PEFT; el modelo base debe cargarse por separado. No es un modelo de propósito general, sino un especialista de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3-8B (rank 32, alpha 64, dropout 0; proyecciones q/k/v/o de atención y gate/up/down de MLP) |
| Parametros totales | No disponible (adaptador de 0,3 GB; el modelo base Qwen3-8B tiene 8B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (pesos del adaptador en float32; entrenamiento en bf16) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible para el adaptador; el modelo base es Apache-2.0 (texto en LICENSE.base-model) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, 504 tensores float32) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-8B, un transformer decoder-only de 8.000 millones de parámetros. El ajuste fino emplea LoRA con rank 32, alpha 64 y dropout 0, aplicado a las proyecciones de atención (q, k, v, o) y a las proyecciones del MLP (gate, up, down). El entrenamiento usa Group Relative Policy Optimization (GRPO) con recompensas procedentes del simulador McStas, sin demostraciones humanas ni destilación de modelos más fuertes.

El calendario de entrenamiento consta de 220 actualizaciones: las primeras 120 con learning rate 1e-5 y peso KL 0,02, y las siguientes con learning rate 3e-5 y peso KL 0,01. En cada actualización se registran ocho estados de decisión y se muestrean ocho completados por estado. El cálculo se realiza en bf16. La configuración registra PEFT 0.20.0 y el modelo base Qwen/Qwen3-8B. La evaluación del estudio se hizo con pesos fusionados (merge_and_unload) servidos mediante vLLM y con el modo de razonamiento desactivado (enable_thinking=False en la plantilla de chat).

## Capacidades

- Selección de parámetros de diseño de una guía de neutrones de geometría fija: anchura de entrada, anchura de salida e índice de recubrimiento de supermirror.
- Igualación de tamaño de punto horizontal y divergencia frente a un diseño oculto con tolerancia de ±5%.
- Razonamiento multi-turno dentro del entorno NeutronGym: la evaluación usa 10 turnos con realimentación del monitor.
- Aprendizaje por refuerzo guiado por simulación física (McStas) como señal de recompensa.
- Capacidades de propósito general heredadas del modelo base Qwen3-8B (generación de texto, código, matemáticas), aunque no se han medido ni validado en este adaptador.
- Soporte de tool calling y agentes: no disponible en la información proporcionada para este adaptador.
- Capacidades multilingües: solo inglés declarado.
- Modo de razonamiento: el estudio evalúa con las etiquetas think desactivadas.

## Casos de uso

- Diseño asistido de guías de neutrones en instalaciones de dispersión: el adaptador propone anchuras de entrada/salida y recubrimiento de supermirror para reproducir un tamaño de punto y una divergencia objetivo, reduciendo el número de simulaciones McStas necesarias frente a una búsqueda manual.
- Optimización de parámetros en pipelines de simulación: integrado en un bucle multi-turno con realimentación del monitor, el modelo ajusta sus propuestas turno a turno hasta cumplir la tolerancia del ±5%.
- Investigación en agentes científicos con recompensa física: sirve como referencia reproducible de GRPO con recompensas de simulador (código y evidencia en el repositorio NeutronGym, commit 9fb216d7677fa6bfc62601791408a6e3a8a5a026).
- Generación de candidatos iniciales para búsqueda clásica: las propuestas del adaptador pueden sembrar una búsqueda clásica posterior (que alcanza 81,0% de éxito con el mismo presupuesto de simulación).
- Evaluación comparativa de métodos de RL para LLM: el par base sin entrenar (11,3%) frente al adaptador (76,7%) en 300 instancias retenidas ofrece una línea base cuantitativa para comparar algoritmos.
- Docencia y divulgación sobre instrumentación de neutrones: el entorno NeutronGym permite estudiar el efecto de los parámetros de guía sobre el punto y la divergencia con un agente que propone configuraciones.

## Benchmarks y rendimiento

Evaluación sobre 300 instancias emparejadas retenidas (índices 300–599), 10 turnos, temperatura 0, calificación mediante simulación McStas:

| Política | Tasa de éxito |
|---|---:|
| Qwen3-8B sin entrenar | 11,3% |
| Este adaptador (checkpoint de 76,7%) | 76,7% |
| Repetición independiente con otra semilla de entrenamiento | 69,0% |
| Búsqueda clásica con semilla física (mismo presupuesto de simulación) | 81,0% |
| Modelos frontera (primeras 100 instancias) | 98–99% |

Estas cifras son tasas de éxito específicas de la tarea, no medidas de calidad general de chat o razonamiento. El checkpoint publicado es el de 76,7%, no la repetición de 69,0%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, el modelo base Qwen3-8B en bf16 requiere aproximadamente 16 GB de VRAM para pesos; el adaptador añade 0,3 GB.
- GPU recomendadas: no disponible en la información proporcionada. El estudio evaluó con vLLM sobre pesos fusionados, lo que suele requerir GPU de centro de datos (A100, H100) o GPUs consumer de gama alta con suficiente VRAM.
- Cabe en GPU consumer: no confirmado en la información proporcionada; depende de la cuantización del modelo base, que no se detalla.
- Opciones de despliegue: vLLM con pesos fusionados (merge_and_unload) según el estudio; PEFT con transformers para cargar el adaptador sin fusionar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros adaptadores o modelos de la misma categoría en la información disponible. Como referencia interna del propio estudio:

| Sistema | Tasa de éxito en guide_match | Notas |
|---|---:|---|
| Qwen3-8B sin entrenar | 11,3% | Línea base |
| Este adaptador | 76,7% | GRPO con recompensa McStas, 220 actualizaciones |
| Búsqueda clásica con semilla física | 81,0% | Mismo presupuesto de simulación |
| Modelos frontera | 98–99% | Primeras 100 instancias |

## Limitaciones y advertencias

- El adaptador solo selecciona parámetros de una geometría de instrumento fija; no diseña topologías abiertas ni realiza validación de instalación.
- No demuestra aprendizaje transferible de leyes físicas; los resultados dependen de las definiciones de tarea, tolerancias, configuración de servicio y semillas de simulación.
- La variabilidad entre semillas de entrenamiento es notable: 76,7% frente a 69,0% en la repetición independiente.
- Reproducir las tasas de éxito exige el entorno NeutronGym completo (hojas de tarea, realimentación del monitor, protocolo de evaluación fijado y arnés multi-turno), no un prompt de generación de texto aislado.
- Licencia del adaptador no especificada; el modelo base es Apache-2.0. Verificar antes de uso comercial.
- Solo inglés declarado; sin datos sobre sesgos, alucinación o comportamiento fuera de la tarea.
- El artículo discute sondas de atajos (shortcut probes) y comparaciones con búsqueda clásica; conviene revisarlas antes de extrapolar resultados.
- El repositorio no incluye pesos del modelo base, credenciales, registros de experimentos ni datos privados.

## Enlaces

- Hugging Face: https://huggingface.co/ljding94/NeutronGym-Qwen3-8B-guide-match
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Artículo: https://arxiv.org/abs/2610.03631
- Código y evidencia: https://github.com/ljding94/NeutronGym
