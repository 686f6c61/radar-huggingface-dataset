# DorianAtSchool/RoboTalk-Qwen3-VL-8B-Thinking-Rationale-90traj

## Resumen

RoboTalk-Qwen3-VL-8B-Thinking-Rationale-90traj es un adaptador LoRA de una sola época entrenado sobre el modelo vision-lenguaje Qwen3-VL-8B-Thinking. Lo desarrolla DorianAtSchool en el contexto del proyecto de investigación RoboTalk, orientado al estudio de coordinación multiagente en entornos simulados de hogar. El adaptador no es un modelo autónomo: requiere el modelo base Qwen3-VL-8B-Thinking y el procesador correspondiente para funcionar.

El problema que aborda es la coordinación de dos agentes con contextos parcialmente observables y un protocolo coordinador-seguidor, donde un único policy compartido debe emitir una traza de razonamiento (rationale) seguida de una llamada a herramienta. Se entrena sobre 90 trayectorias por tarea en 43 tareas (3.870 trayectorias en total), reservando diez tareas para evaluación fuera de entrenamiento.

Es relevante ahora porque ejemplifica el patrón de adaptación ligera de modelos vision-lenguaje para tareas de razonamiento estructurado y tool calling en robótica de alto nivel, con un coste de entrenamiento reducido (LoRA rango 16) y una licencia permisiva (Apache-2.0) que facilita su reutilización en investigación. El repositorio ocupa 0,2 GB y contiene únicamente los pesos del adaptador, no la columna visual del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base Qwen3-VL-8B-Thinking) con adaptador LoRA |
| Parametros totales | no disponible (el adaptador LoRA es un subconjunto; el base tiene 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens durante entrenamiento (incluyendo tokens visuales); contexto nativo del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; cuantizacion aplicable al modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-8B-Thinking, un transformer vision-lenguaje con capacidad de razonamiento en modo thinking. El adaptador LoRA tiene rango 16, alpha 32 y dropout 0,05, y solo contiene pesos LoRA del modelo de lenguaje, no de la columna visual, que permanece congelada. El entrenamiento fue de una época con tasa de aprendizaje 1e-4, weight decay 0,01, schedule coseno y 3% de warmup, con tamaño de lote efectivo 64 repartido en cuatro GPU y límite de secuencia de 8.192 tokens incluyendo tokens visuales. Semilla 42.

El objetivo de predicción es una traza de razonamiento seguida de una llamada a herramienta, con un único policy compartido que controla dos agentes con contextos parcialmente observables y un protocolo coordinador-seguidor. El conjunto de entrenamiento consta de 90 trayectorias por tarea en 43 tareas (3.870 trayectorias), con diez tareas reservadas para evaluación. Los historiales no incluyen índices de paso. Los conjuntos de mayor escala contienen las selecciones de menor escala. Los detalles de configuración están en `training_config.json` y la pertenencia de tareas en `task_split.json`.

## Capacidades

- Generación de trazas de razonamiento (rationale) seguidas de llamadas a herramienta en un formato estructurado.
- Tool calling / function calling mediante la plantilla de chat del modelo base.
- Coordinación multiagente: un policy compartido gestiona dos agentes con contextos privados separados y un protocolo coordinador-seguidor.
- Razonamiento multi-paso en un entorno simulado de hogar con máquina de estados finitos (FSM) como métrica de éxito.
- Procesamiento de observaciones visuales por agente (imágenes) junto con historiales privados y definiciones globales de herramientas.
- Capacidad de modo thinking heredada del modelo base (etiquetas think), con presupuesto de salida de 2.048 tokens en evaluación.
- Idioma: inglés.

## Casos de uso

- Investigación en coordinación multiagente: el adaptador permite reproducir experimentos de un policy compartido que controla dos agentes con observabilidad parcial, usando el código de RoboTalk y el dataset publicado para comparar variantes de entrenamiento.
- Estudio de razonamiento estructurado con tool calling: sirve para analizar cómo un modelo vision-lenguaje encadena una traza de rationale con una llamada a herramienta válida y medir la tasa de éxito sin llamadas rechazadas.
- Evaluación de generalización a tareas no vistas: con diez tareas reservadas, el adaptador es útil para medir la brecha entre tareas de entrenamiento (91,40% de éxito) y tareas fuera de distribución (66,00%).
- Prototipado de asistentes de alto nivel en simuladores de hogar: permite probar protocolos de comunicación entre agentes antes de trasladar el diseño a un sistema físico, dado que el alcance declarado es la coordinación de alto nivel y no el control directo de hardware.
- Reproducción de resultados académicos: los scripts `scripts/reproduce.py evaluate` y `fig6` permiten regenerar las cifras del paper con el checkpoint exacto publicado.
- Análisis de ablaciones de escala de datos: al incluir los conjuntos de mayor escala las selecciones de menor escala, el adaptador facilita estudiar el efecto del número de trayectorias por tarea (90 frente a otras escalas) sobre la tasa de éxito.
- Base para adaptaciones posteriores: al ser un LoRA Apache-2.0 sobre un base también Apache-2.0, puede servir como punto de partida para fine-tuning en dominios de robótica similares.

## Benchmarks y rendimiento

Evaluación en bucle cerrado con comunicación completa, diez episodios por tarea y muestreo nativo de cohorte fija 43/10. El éxito FSM sin errores significa alcanzar el objetivo simbólico sin llamadas rechazadas. Los intervalos son intervalos de Wilson al 95% sobre episodios, no sobre tareas remuestreadas.

| Split | Éxitos sin errores / episodios | Tasa de éxito | Intervalo 95% |
|---|---:|---:|---|
| in_training_tasks | 393/430 | 91,40% | 88,36–93,69% |
| held_out_tasks | 66/100 | 66,00% | 56,28–74,54% |

Ajustes de inferencia: la evaluación Instruct usa temperatura 0 y presupuesto de salida de 256 tokens; la evaluación Thinking usa temperatura 0,6, top-p 0,95, top-k 20 y presupuesto de salida de 2.048 tokens. Estos ajustes difieren entre variantes del modelo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El adaptador LoRA en safetensors ocupa 0,2 GB; el modelo base de 8B en bfloat16 requiere del orden de 16 GB de VRAM solo para pesos, más memoria para tokens visuales y caché KV.
- GPU recomendadas: el entrenamiento se realizó con cuatro GPU (modelo no especificado). Para inferencia, una GPU con al menos 24 GB (RTX 4090, A10G, L4 con cuantización) o A100/H100 para mayor throughput.
- Cabe en GPU de consumo: previsiblemente sí en RTX 4090 (24 GB) con el base en bfloat16 o cuantizado; en GPUs de 16 GB requeriría cuantización del base, no documentada en la información proporcionada.
- Opciones de despliegue: Transformers con soporte Qwen3-VL y PEFT para carga del adaptador; el repositorio de RoboTalk menciona un contenedor vLLM para la reproducción de la evaluación. No se documentan llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboTalk-Qwen3-VL-8B-Thinking-Rationale-90traj | 8B (base) + LoRA rango 16 | 8.192 tokens en entrenamiento | 91,40% in-training / 66,00% held-out (éxito FSM) | Apache-2.0 | Hugging Face (adaptador) |
| Qwen3-VL-8B-Thinking (base) | 8B | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Alternativas de robótica multiagente comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la misma tarea en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no es un modelo autónomo: requiere Qwen3-VL-8B-Thinking y su procesador; no incluye la columna visual fine-tuneada.
- Reproducir las puntuaciones exige el objetivo de tarea RoboTalk, el estado inicial, las definiciones globales de herramientas, las observaciones visuales por agente, los historiales privados y el protocolo de comunicación completo; un prompt de chat genérico no basta.
- El éxito FSM es una métrica simbólica de tarea y no implica necesariamente la satisfacción de todos los criterios físicos nativos del simulador.
- Alcance previsto: investigación sobre coordinación de alto nivel en un simulador de hogar; no para control directo de hardware ni despliegue en entornos de seguridad crítica.
- Brecha de generalización notable: 91,40% en tareas de entrenamiento frente a 66,00% en tareas reservadas.
- Idioma limitado al inglés.
- Los historiales no incluyen índices de paso, lo que condiciona el formato de entrada.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; aplican los del modelo base.
- Licencia Apache-2.0 tanto para el adaptador como para el modelo base, lo que permite uso comercial, aunque el alcance declarado por el autor es de investigación.

## Enlaces

- Hugging Face: https://huggingface.co/DorianAtSchool/RoboTalk-Qwen3-VL-8B-Thinking-Rationale-90traj
- Paper: https://arxiv.org/abs/2609.23997
- Código: https://github.com/DorianAtSchool/robotalk
- Dataset: https://huggingface.co/datasets/DorianAtSchool/RoboTalk
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Thinking
