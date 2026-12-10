# DorianAtSchool/RoboTalk-Qwen3-VL-8B-Instruct-150traj

## Resumen

RoboTalk-Qwen3-VL-8B-Instruct-150traj es un adaptador LoRA de una sola época entrenado sobre el modelo vision-lenguaje Qwen3-VL-8B-Instruct, desarrollado por DorianAtSchool. Su objetivo es la predicción de la siguiente llamada a herramienta (next tool call) en un entorno de coordinación multiagente para robótica doméstica simulada. El adaptador forma parte del trabajo RoboTalk, que estudia cómo una única política compartida puede controlar dos agentes con contextos parcialmente observables y un protocolo de comunicación coordinador-seguidor.

El adaptador se entrena con 150 trayectorias por tarea de entrenamiento en 43 tareas (6.450 trayectorias en total), manteniendo diez tareas adicionales fuera del conjunto de entrenamiento para evaluar la generalización. El repositorio es únicamente un adaptador PEFT (0,2 GB), no un modelo autónomo, y requiere cargar el modelo base Qwen3-VL-8B-Instruct junto con su procesador.

Es relevante para investigadores que trabajan en agentes multimodales, coordinación multiagente y planificación simbólica en robótica, ya que publica resultados de evaluación en bucle cerrado con intervalos de confianza Wilson al 95% y libera el código, el dataset y las configuraciones de entrenamiento y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32, dropout 0,05) sobre Qwen3-VL-8B-Instruct (transformer vision-lenguaje) |
| Parametros totales | 8B en el modelo base; el adaptador LoRA solo incluye pesos del modelo de lenguaje (no se ajusta el backbone visual) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | límite de secuencia de entrenamiento de 8.192 tokens, incluidos los tokens visuales |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; el modelo base admite las cuantizaciones habituales de Qwen3-VL) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-8B-Instruct, un transformer vision-lenguaje que procesa observaciones visuales por agente junto con historiales privados y definiciones globales de herramientas. La política entrenada es única y compartida entre dos agentes con contextos parcialmente observables, siguiendo un protocolo coordinador-seguidor. El adaptador contiene únicamente pesos LoRA del modelo de lenguaje; el backbone visual no se ajusta de forma separada.

El entrenamiento consistió en una época con tasa de aprendizaje 1e-4, weight decay 0,01, schedule coseno con 3% de warmup, LoRA de rango 16, alpha 32 y dropout 0,05. El batch efectivo fue de 64 en cuatro GPUs, con límite de secuencia de 8.192 tokens incluyendo tokens visuales y semilla 42. El conjunto de datos son 150 trayectorias por tarea en 43 tareas (6.450 trayectorias), con diez tareas reservadas para evaluación; los datasets de mayor escala contienen las selecciones de menor escala. Las configuraciones saneadas están en `training_config.json` y la pertenencia de tareas en `task_split.json`.

## Capacidades

- Predicción de la siguiente llamada a herramienta en un protocolo multiagente de coordinador y seguidor.
- Procesamiento de observaciones visuales por agente e historiales privados con contexto parcialmente observable.
- Razonamiento multi-paso dentro de un episodio de simulación doméstica, con historiales que no incluyen índices de paso.
- Soporte de tool calling mediante la plantilla de chat del modelo base.
- Capacidad vision-lenguaje heredada del modelo base Qwen3-VL-8B-Instruct.
- Modo de evaluación instruct (temperatura 0, presupuesto de salida de 256 tokens) y modo thinking (temperatura 0,6, top-p 0,95, top-k 20, presupuesto de salida de 2.048 tokens).
- Idioma de entrenamiento: inglés.

## Casos de uso

- Investigación en coordinación multiagente: el adaptador sirve para estudiar cómo una política compartida gestiona dos agentes con contextos parcialmente observables y un protocolo explícito de comunicación, usando el simulador doméstico de RoboTalk.
- Evaluación de generalización a tareas no vistas: con diez tareas reservadas, permite medir la transferencia de la política a objetivos y estados iniciales no presentes en entrenamiento.
- Predicción de llamadas a herramienta en pipelines de agentes: el modelo puede integrarse como cabecera de decisión que selecciona la siguiente herramienta y sus argumentos a partir de observaciones visuales e historial.
- Reproducción de experimentos académicos: los scripts de `reproduce.py` permiten regenerar las cifras de éxito en bucle cerrado y la figura 6 del paper con una GPU y el contenedor de vLLM.
- Estudio de protocolos de comunicación entre agentes: el adaptador facilita comparar variantes del protocolo coordinador-seguidor manteniendo fija la política subyacente.
- Base para fine-tuning posterior en robótica simulada: al ser un adaptador LoRA sobre Qwen3-VL, se puede continuar el ajuste con nuevos conjuntos de trayectorias sin reentrenar el modelo completo.
- Análisis de modos instruct frente a thinking: los dos conjuntos de parámetros de inferencia permiten comparar el comportamiento del modelo con y sin razonamiento extendido en la misma tarea.

## Benchmarks y rendimiento

Evaluación en bucle cerrado con comunicación completa, diez episodios por tarea y muestreo nativo de cohortes fijas 43/10. El éxito sin errores (FSM) significa alcanzar el objetivo simbólico sin llamadas rechazadas. Los intervalos son intervalos de Wilson al 95% sobre episodios.

| Split | Éxitos sin errores / episodios | Tasa de éxito | Intervalo 95% |
|---|---:|---:|---|
| in_training_tasks | 405/430 | 94,19% | 91,56–96,03% |
| held_out_tasks | 65/100 | 65,00% | 55,25–73,64% |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para este adaptador.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 0,2 GB, pero requiere cargar el modelo base Qwen3-VL-8B-Instruct en bfloat16, lo que supone aproximadamente 16 GB de pesos más memoria para tokens visuales y caché KV; el total práctico ronda los 20-24 GB en función de la longitud de contexto.
- GPU recomendadas: A100 o H100 para evaluación a escala; una RTX 4090 (24 GB) puede alojar el modelo base en bfloat16 con contexto moderado.
- Cabe en GPU de consumo: sí, en GPUs con 24 GB o más (RTX 3090, RTX 4090); en GPUs de 16 GB sería necesario cuantizar el modelo base.
- Opciones de despliegue: Transformers con soporte Qwen3-VL y PEFT para carga directa; vLLM (contenedor indicado en el repositorio de RoboTalk) para la evaluación en bucle cerrado; llama.cpp u Ollama requerirían convertir el adaptador y el modelo base a GGUF, lo que no está documentado en la información disponible.
- Latencia y throughput: no disponible. La evaluación usa temperatura 0 y 256 tokens de salida en modo instruct, y temperatura 0,6 con 2.048 tokens de salida en modo thinking.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboTalk-Qwen3-VL-8B-Instruct-150traj | 8B (base) + LoRA | 8.192 tokens de entrenamiento | Adaptador para next tool call en coordinación multiagente | apache-2.0 | Hugging Face (adaptador) |
| Qwen3-VL-8B-Instruct | 8B | no disponible en la información proporcionada | Modelo vision-lenguaje generalista | apache-2.0 | Hugging Face |
| Adaptadores RoboTalk de otras escalas | 8B (base) + LoRA | 8.192 tokens de entrenamiento | Misma tarea con distinto número de trayectorias por tarea | apache-2.0 | Hugging Face (según el autor) |

No se dispone en la información proporcionada de comparativas con otros adaptadores multiagente de la misma categoría ni de métricas cruzadas con modelos alternativos.

## Limitaciones y advertencias

- Diseñado para investigación sobre coordinación de alto nivel en un simulador doméstico; no es apto para control directo de hardware ni para despliegues críticos de seguridad.
- El éxito FSM es una métrica simbólica de tarea y no implica necesariamente el cumplimiento de todos los criterios físicos nativos del entorno.
- La reproducción de las puntuaciones exige el objetivo de tarea de RoboTalk, el estado inicial, las definiciones globales de herramientas, las observaciones visuales por agente, los historiales privados y el protocolo de comunicación completo; un prompt de chat genérico no basta.
- Los historiales no incluyen índices de paso, lo que condiciona el formato de entrada esperado.
- Solo se entrena y evalúa en inglés.
- La generalización a tareas no vistas cae al 65,00% frente al 94,19% en tareas de entrenamiento, con un intervalo amplio (55,25–73,64%).
- Los ajustes de inferencia difieren entre variantes (instruct frente a thinking), por lo que las comparaciones deben hacerse con la misma configuración.
- Riesgo de alucinación de llamadas a herramienta o argumentos no válidos fuera de la distribución de entrenamiento; el autor no documenta sesgos específicos en la información disponible.
- Licencia Apache-2.0 tanto para el adaptador como para el modelo base, lo que permite uso comercial, aunque el ámbito previsto es la investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DorianAtSchool/RoboTalk-Qwen3-VL-8B-Instruct-150traj
- Paper: https://arxiv.org/abs/2609.23997
- Código: https://github.com/DorianAtSchool/robotalk
- Dataset: https://huggingface.co/datasets/DorianAtSchool/RoboTalk
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
