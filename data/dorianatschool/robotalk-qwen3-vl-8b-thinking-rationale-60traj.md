# DorianAtSchool/RoboTalk-Qwen3-VL-8B-Thinking-Rationale-60traj

## Resumen

RoboTalk-Qwen3-VL-8B-Thinking-Rationale-60traj es un adaptador LoRA (PEFT) entrenado sobre el modelo vision-lenguaje Qwen3-VL-8B-Thinking de Alibaba Qwen. Lo desarrolla DorianAtSchool y esta orientado a la investigacion en coordinacion multi-agente dentro de un simulador de robotica domestica. El adaptador no es un modelo autonomo: requiere cargar el modelo base Qwen3-VL-8B-Thinking junto con el procesador correspondiente.

El problema que aborda es la coordinacion de dos agentes con contextos parcialmente observables y un protocolo coordinador-seguidor. El objetivo de prediccion es una traza de razonamiento (rationale) seguida de una llamada a herramienta (tool call), de modo que una unica politica compartida controla ambos agentes. El entrenamiento se realizo durante una epoca sobre 60 trayectorias por tarea en 43 tareas (2.580 trayectorias), con diez tareas adicionales reservadas para evaluacion.

Es relevante por su enfoque de razonamiento explicito antes de la accion en entornos multi-agente con vision, y por publicar resultados de evaluacion en bucle cerrado con intervalos de confianza. El repositorio es pequeno (0,2 GB) porque solo contiene los pesos LoRA del modelo de lenguaje, no la vision backbone ni el modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer vision-lenguaje Qwen3-VL-8B-Thinking |
| Parametros totales | no disponible (adaptador LoRA rank 16, alpha 32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens en entrenamiento (incluyendo tokens visuales); contexto nativo del base no disponible en la informacion |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-8B-Thinking, un transformer vision-lenguaje con capacidad de razonamiento (thinking mode). El LoRA tiene rango 16, alpha 32 y dropout 0,05, y se entrena unicamente sobre los pesos del modelo de lenguaje; la vision backbone no se ajusta de forma separada. El entrenamiento consistio en una epoca con tasa de aprendizaje 1e-4, weight decay 0,01, schedule coseno y 3% de warmup, con batch efectivo de 64 repartido en cuatro GPUs y limite de secuencia de 8.192 tokens incluyendo tokens visuales. Semilla 42.

El dataset RoboTalk contiene trayectorias de dos agentes con contextos parcialmente observables, un protocolo coordinador-seguidor y definiciones globales de herramientas. La tarea de prediccion combina una traza de razonamiento seguida de una llamada a herramienta. No se menciona en la informacion disponible el uso de RLHF o DPO; el ajuste es supervisado sobre trayectorias. Los historiales no incluyen indices de paso, y la reproduccion de resultados exige el objetivo de tarea, el estado inicial, las definiciones de herramientas, las observaciones visuales por agente y los historiales privados completos.

## Capacidades

- Generacion de trazas de razonamiento (rationale) antes de emitir una accion, en el estilo del modo thinking del modelo base.
- Llamada a herramientas (tool calling) mediante el chat template del modelo, con definiciones globales de herramientas.
- Coordinacion multi-agente: una unica politica compartida controla dos agentes con contextos parcialmente observables y un protocolo coordinador-seguidor.
- Comprension de imagenes (image-text-to-text) para interpretar observaciones visuales por agente.
- Razonamiento multi-paso orientado a alcanzar un objetivo simbolico en un simulador de hogar.
- Capacidades multilingues: solo ingles declarado en la model card.

## Casos de uso

- Investigacion en coordinacion multi-agente: el adaptador sirve como politica de referencia para estudiar protocolos coordinador-seguidor con contextos parcialmente observables en simulacion.
- Evaluacion de razonamiento antes de la accion: permite analizar como una traza de rationale condiciona la calidad de la llamada a herramienta en tareas de planificacion.
- Simulacion de robotica domestica de alto nivel: util para experimentar con objetivos simbolicos en un simulador de hogar, sin control directo de hardware.
- Reproduccion de experimentos academicos: el repositorio incluye scripts y configuracion para replicar la evaluacion en bucle cerrado descrita en el paper.
- Estudio de generalizacion a tareas no vistas: el split retenido de diez tareas permite medir la transferencia del adaptador a escenarios nuevos.
- Base para fine-tuning posterior: al ser un LoRA ligero (0,2 GB), se puede combinar o continuar entrenando para otras variantes de tareas de coordinacion.
- Analisis de fallos en tool calling: las metricas de exito sin errores (llamadas rechazadas) permiten estudiar modos de fallo en la seleccion de herramientas.

## Benchmarks y rendimiento

Evaluacion en bucle cerrado con comunicacion completa, diez episodios por tarea y cohorte fija de 43 tareas de entrenamiento y 10 retenidas. El exito sin errores (FSM) implica alcanzar el objetivo simbolico sin llamadas rechazadas. Los intervalos son Wilson al 95% sobre episodios.

| Split | Exitos sin error / episodios | Tasa de exito | Intervalo 95% |
|---|---:|---:|---|
| in_training_tasks | 364/430 | 84,65% | 80,94–87,75% |
| held_out_tasks | 72/100 | 72,00% | 62,51–79,86% |

Ajustes de inferencia: en modo instruct, temperatura 0 y presupuesto de salida de 256 tokens; en modo thinking, temperatura 0,6, top-p 0,95, top-k 20 y presupuesto de salida de 2.048 tokens. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este adaptador.

## Requisitos de hardware

- VRAM estimada: el adaptador anade una sobrecarga minima (0,2 GB en disco); el requisito dominante es el del modelo base Qwen3-VL-8B-Thinking en bf16, que ronda los 16-18 GB de VRAM para pesos, mas memoria para tokens visuales y cache KV.
- GPU recomendadas: A100 o H100 para evaluacion con vLLM y batch alto; una unica GPU es suficiente segun el README del codigo de RoboTalk.
- GPU de consumo: es viable en tarjetas con 24 GB (por ejemplo RTX 4090) en bf16 con secuencias moderadas; con cuantizacion del modelo base cabria en GPUs de 16 GB, aunque la cuantizacion no esta documentada para este adaptador.
- Despliegue: Transformers con soporte Qwen3-VL mas PEFT para carga directa; vLLM (contenedor indicado en el repositorio) para la evaluacion; llama.cpp u Ollama requeririan conversion del adaptador y del base, no documentada.
- Latencia y throughput: no disponibles. El presupuesto de salida de 2.048 tokens en modo thinking condiciona la latencia por episodio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboTalk-Qwen3-VL-8B-Thinking-Rationale-60traj | LoRA sobre 8B | 8.192 tokens (entrenamiento) | Razonamiento + tool call multi-agente | apache-2.0 | Hugging Face (adaptador) |
| Qwen3-VL-8B-Thinking (base) | 8B | contexto nativo no disponible en la informacion | Vision-lenguaje general con thinking | apache-2.0 | Hugging Face |
| Alternativas de robotica multi-agente con VLM | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados comparativos frente a otros adaptadores de robotica multi-agente.

## Limitaciones y advertencias

- Disenado para investigacion sobre coordinacion de alto nivel en un simulador de hogar; no apto para control directo de hardware ni despliegue en entornos criticos para la seguridad.
- El exito FSM es una metrica simbolica de tarea y no implica necesariamente el cumplimiento de todos los criterios fisicos nativos del simulador.
- Solo se declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- La reproduccion de resultados exige el prompt completo de RoboTalk (objetivo, estado inicial, herramientas globales, observaciones visuales e historiales privados); un prompt de chat generico no reproducira las puntuaciones.
- Los historiales no incluyen indices de paso, lo que condiciona el formato de entrada esperado.
- Riesgo de alucinacion inherente al modelo base en la generacion de rationales y llamadas a herramienta; las llamadas rechazadas se contabilizan como fallo.
- El adaptador no incluye una vision backbone ajustada, por lo que las capacidades visuales son las del modelo base.
- La evaluacion usa cohortes fijas de tareas y los intervalos son sobre episodios, no sobre tareas muestreadas de nuevo; la generalizacion a tareas arbitrarias no esta garantizada.
- Licencia Apache-2.0 tanto del adaptador como del modelo base, lo que permite uso comercial, aunque el proposito declarado es de investigacion.
- Sesgos especificos no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/DorianAtSchool/RoboTalk-Qwen3-VL-8B-Thinking-Rationale-60traj
- Paper: https://arxiv.org/abs/2609.23997
- Codigo: https://github.com/DorianAtSchool/robotalk
- Dataset: https://huggingface.co/datasets/DorianAtSchool/RoboTalk
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Thinking
