# DorianAtSchool/RoboTalk-Qwen3-VL-8B-Thinking-Rationale-150traj

## Resumen

RoboTalk-Qwen3-VL-8B-Thinking-Rationale-150traj es un adaptador LoRA de una sola época entrenado sobre el modelo base Qwen/Qwen3-VL-8B-Thinking, un transformer multimodal de 8.000 millones de parámetros desarrollado por Alibaba Qwen. Lo publica el usuario DorianAtSchool como artefacto de investigación asociado al artículo arXiv:2609.23997 y al conjunto de datos RoboTalk. Su propósito es generar una traza de razonamiento (rationale) seguida de una llamada a herramienta, dentro de un protocolo de coordinación entre dos agentes robóticos con contextos parcialmente observables y un esquema coordinador-seguidor.

El adaptador se entrena con 150 trayectorias por tarea sobre 43 tareas (6.450 trayectorias en total), dejando diez tareas fuera para evaluación. No es un modelo autónomo: requiere descargar el modelo base Qwen3-VL-8B-Thinking y cargar los pesos LoRA con PEFT. Solo se ajustan los pesos del modelo de lenguaje; la torre de visión permanece congelada.

Su relevancia es acotada y experimental: demuestra que un ajuste LoRA de rango 16 sobre un VLM de 8B puede aprender a emitir razonamiento estructurado y tool calls para coordinación multiagente en un simulador doméstico, con una tasa de éxito del 92,56% en tareas vistas y del 73,00% en tareas retenidas. El repositorio tiene un tamaño de 0,2 GB y un uso muy bajo (4 descargas, 0 likes) en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL) con adaptador LoRA sobre el modelo de lenguaje |
| Parametros totales | 8.000 millones (modelo base Qwen3-VL-8B-Thinking); el adaptador LoRA no se especifica en número de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el entrenamiento usó un límite de secuencia de 8.192 tokens incluyendo tokens visuales |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (adaptador y modelo base) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base en su formato original |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-8B-Thinking, un transformer multimodal de tipo vision-language con modo de razonamiento (thinking). El ajuste es un LoRA de rango 16, alpha 32 y dropout 0,05, aplicado únicamente a los pesos del modelo de lenguaje; la torre de visión no se reentrena. El entrenamiento consistió en una época con learning rate 1e-4, weight decay 0,01, schedule coseno y 3% de warmup, con batch efectivo de 64 repartido en cuatro GPUs y límite de secuencia de 8.192 tokens (incluidos los tokens visuales). Semilla 42.

Los datos provienen del dataset RoboTalk: 150 trayectorias por tarea en 43 tareas (6.450 trayectorias), con diez tareas adicionales retenidas para evaluación. El objetivo de predicción es una traza de rationale seguida de una llamada a herramienta. Un único policy compartido controla dos agentes con contextos parcialmente observables separados y un protocolo coordinador-seguidor. Los historiales no incluyen índices de paso. Los conjuntos a mayor escala contienen las selecciones de menor escala. Los ajustes completos están en `training_config.json` y la pertenencia de tareas en `task_split.json`.

## Capacidades

- Generación de trazas de razonamiento (rationale) seguidas de llamadas a herramienta en formato de chat con tool calling.
- Coordinación multiagente: un mismo policy gestiona dos agentes con contextos privados distintos bajo un protocolo coordinador-seguidor.
- Comprensión de observaciones visuales por agente (entrada image-text-to-text) y de historiales privados de comunicación.
- Razonamiento de varios pasos orientado a alcanzar un objetivo simbólico en un simulador doméstico.
- Modo thinking del modelo base, con presupuesto de salida de 2.048 tokens en evaluación.
- Capacidades multilingües limitadas al inglés según la model card.
- No incluye control directo de hardware ni capacidades de audio.

## Casos de uso

- Investigación en coordinación multiagente: reproducir los experimentos del paper cargando el adaptador sobre Qwen3-VL-8B-Thinking y ejecutando el script de evaluación con el perfil thinking, para comparar tasas de éxito en tareas vistas y retenidas.
- Estudio de razonamiento estructurado con tool calling: analizar cómo un LoRA de rango 16 modifica la emisión de trazas de rationale y llamadas a herramienta respecto al modelo base en tareas de planificación doméstica.
- Evaluación de generalización a tareas no vistas: usar las diez tareas retenidas como cohorte fija para medir la caída de rendimiento (92,56% a 73,00%) y estudiar qué tipo de tareas se degradan.
- Simulación de protocolos coordinador-seguidor: emplear el adaptador como policy de referencia en un simulador de hogar para probar variantes del protocolo de comunicación entre dos agentes con observabilidad parcial.
- Generación de datos sintéticos de trayectorias: usar el modelo para producir nuevas trazas de rationale y tool calls que amplíen el dataset RoboTalk, dado que el entrenamiento es de una sola época y el adaptador es ligero (0,2 GB).
- Docencia e investigación en VLMs ajustados con PEFT: servir como ejemplo reproducible de pipeline LoRA sobre un VLM de 8B con configuración, splits y resultados de evaluación publicados.

## Benchmarks y rendimiento

Evaluación en bucle cerrado con comunicación completa, diez episodios por tarea, cohorte fija de 43/10 tareas. Éxito FSM sin errores significa alcanzar el objetivo simbólico sin llamadas rechazadas. Los intervalos son intervalos de Wilson al 95% sobre episodios, no sobre tareas remuestreadas.

| Split | Éxitos sin errores / episodios | Tasa de éxito | Intervalo 95% |
|---|---:|---:|---|
| in_training_tasks | 398/430 | 92,56% | 89,68–94,68% |
| held_out_tasks | 73/100 | 73,00% | 63,57–80,73% |

Ajustes de inferencia: evaluación thinking con temperatura 0,6, top-p 0,95, top-k 20 y presupuesto de salida de 2.048 tokens; la evaluación instruct usa temperatura 0 y 256 tokens de salida. No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este adaptador.

## Requisitos de hardware

- El adaptador pesa 0,2 GB, pero requiere cargar el modelo base Qwen3-VL-8B-Thinking completo en memoria.
- VRAM estimada para el modelo base en bfloat16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y tokens visuales; en la práctica se recomienda 24 GB o más para inferencia cómoda.
- GPU recomendadas: A100 o H100 para evaluación a escala; una RTX 4090 (24 GB) puede alojar el modelo en bf16 con margen ajustado.
- Cabe en GPU de consumo de gama alta (RTX 4090, RTX 3090 de 24 GB); en GPUs de 16 GB requeriría cuantización, no documentada en la información disponible.
- Despliegue: el autor referencia vLLM (contenedor) para reproducir la evaluación; la carga estándar usa Transformers con soporte Qwen3-VL y PEFT. No se documentan opciones llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboTalk-Qwen3-VL-8B-Thinking-Rationale-150traj | 8B (base) + LoRA | No disponible (entrenamiento a 8.192 tokens) | VLM con rationale y tool calling para coordinación multiagente | Apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen3-VL-8B-Thinking (base) | 8B | No disponible en la información | VLM generalista con modo thinking | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoría (otros adaptadores robóticos sobre VLMs) | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye resultados comparativos frente a otros adaptadores o modelos en las mismas tareas, por lo que no es posible establecer una comparación de rendimiento.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base Qwen3-VL-8B-Thinking y PEFT para cargarse.
- Diseñado para investigación en coordinación de alto nivel en un simulador doméstico; no para control directo de hardware ni despliegue crítico para la seguridad.
- El éxito FSM es una métrica simbólica de tarea y no implica necesariamente el cumplimiento de todos los criterios físicos nativos.
- Reproducir las puntuaciones exige el objetivo de tarea, estado inicial, definiciones globales de herramientas, observaciones visuales por agente, historiales privados y el protocolo de comunicación completo; un prompt de chat genérico no basta.
- Solo se ha validado en inglés.
- El ajuste cubre únicamente el modelo de lenguaje; la torre de visión no está especializada.
- Riesgo de alucinación en las trazas de rationale no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache-2.0 tanto para el adaptador como para el modelo base, lo que permite uso comercial, aunque el propósito declarado es investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DorianAtSchool/RoboTalk-Qwen3-VL-8B-Thinking-Rationale-150traj
- Paper: https://arxiv.org/abs/2609.23997
- Código: https://github.com/DorianAtSchool/robotalk
- Dataset: https://huggingface.co/datasets/DorianAtSchool/RoboTalk
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Thinking
