# DorianAtSchool/RoboTalk-Qwen3-VL-8B-Instruct-30traj

## Resumen

RoboTalk-Qwen3-VL-8B-Instruct-30traj es un adaptador LoRA de una sola epoca entrenado sobre el modelo vision-lenguaje Qwen3-VL-8B-Instruct de Alibaba Qwen. Lo desarrolla DorianAtSchool en el contexto del proyecto de investigacion RoboTalk, orientado al estudio de coordinacion multi-agente en un simulador de hogar. El adaptador no es un modelo autonomo: requiere cargar el modelo base Qwen3-VL-8B-Instruct junto con PEFT para funcionar.

El problema que aborda es la prediccion de la siguiente llamada a herramienta (next tool call) en un protocolo coordinador-seguidor con dos agentes que mantienen contextos parcialmente observables y separados. Se entrena sobre 1.290 trayectorias (30 por tarea en 43 tareas) y se evalua en un conjunto fijo de 10 tareas reservadas. La hipotesis central es que una unica politica compartida puede controlar a ambos agentes respetando el protocolo de comunicacion.

Es relevante ahora porque aplica un VLM de 8B con capacidades de tool calling a un dominio de robotica simbolica multi-agente, con evaluacion en bucle cerrado (closed-loop) y metricas de exito libres de errores. El modelo base aporta vision y contexto largo; el adaptador especializa la capa de lenguaje para el protocolo RoboTalk. La licencia es Apache-2.0 tanto para el adaptador como para el modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3-VL) con adaptador LoRA |
| Parametros totales | 8B en el modelo base (adaptador LoRA aparte) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (limite de entrenamiento: 8.192 tokens incluyendo tokens visuales) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantizacion aplicable al modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-8B-Instruct, un transformer vision-lenguaje que procesa observaciones visuales por agente junto con historiales privados y definiciones globales de herramientas. El LoRA tiene rango 16, alpha 32 y dropout 0.05, y se entrena durante una epoca con tasa de aprendizaje 1e-4, weight decay 0.01, schedule coseno y 3% de warmup. El batch efectivo es de 64 en cuatro GPUs y la secuencia se limita a 8.192 tokens incluyendo tokens visuales. La semilla es 42. Los pesos liberados contienen solo LoRA del modelo de lenguaje, no del backbone visual.

El dataset RoboTalk comprende 43 tareas de entrenamiento con 30 trayectorias cada una (1.290 trayectorias) y 10 tareas reservadas para evaluacion. El objetivo de prediccion es la siguiente llamada a herramienta dentro de un protocolo coordinador-seguidor con dos agentes de contexto parcialmente observable. No se menciona RLHF ni DPO; el entrenamiento es supervisado sobre trayectorias. La innovacion principal es la politica compartida que controla a ambos agentes con un unico adaptador, y la evaluacion en bucle cerrado con maquina de estados finitos (FSM) que exige alcanzar el objetivo simbolico sin llamadas rechazadas.

## Capacidades

- Prediccion de la siguiente llamada a herramienta en un protocolo multi-agente coordinador-seguidor.
- Procesamiento de observaciones visuales por agente (image-text-to-text) heredado de Qwen3-VL.
- Gestion de contextos parcialmente observables y separados para dos agentes con una politica compartida.
- Soporte de tool calling mediante la plantilla de chat del modelo base.
- Razonamiento multi-paso dentro de episodios de simulacion de tareas del hogar.
- Capacidades multilingues limitadas al ingles segun la model card.
- Modo Instruct (temperatura 0, presupuesto de 256 tokens) y modo Thinking (temperatura 0.6, top-p 0.95, top-k 20, presupuesto de 2.048 tokens).

## Casos de uso

- Investigacion en coordinacion multi-agente: el adaptador permite estudiar como una politica compartida resuelve tareas con dos agentes de informacion parcial, usando el simulador RoboTalk y el protocolo coordinador-seguidor como banco de pruebas reproducible.
- Evaluacion de planificacion simbolica con VLM: sirve para medir la tasa de exito libre de errores en tareas del hogar, comparando variantes Instruct y Thinking con los mismos episodios y cohortes fijas.
- Generacion de llamadas a herramienta en pipelines de agentes: el modelo predice la siguiente accion estructurada, lo que permite integrarlo como modulo de decision en un orquestador que ejecute las llamadas contra un entorno simulado.
- Estudio de generalizacion a tareas no vistas: con 10 tareas reservadas y una tasa de exito del 45%, es util para analizar la brecha entre tareas de entrenamiento y tareas nuevas en dominios de robotica simbolica.
- Reproduccion de resultados academicos: el script `scripts/reproduce.py` del repositorio permite regenerar las cifras del paper y la figura 6 con el adaptador publicado.
- Base para ablaciones de escala de datos: como los datasets mayores contienen las selecciones menores, el adaptador de 30 trayectorias sirve como punto de comparacion frente a variantes con mas datos por tarea.
- Analisis de razonamiento visual en agentes: al recibir observaciones visuales por agente, permite investigar como el VLM usa la informacion visual para decidir la siguiente llamada en contextos parciales.

## Benchmarks y rendimiento

Evaluacion en bucle cerrado con comunicacion completa, diez episodios por tarea y cohortes fijas de 43/10 tareas. El exito libre de errores (FSM) exige alcanzar el objetivo simbolico sin llamadas rechazadas. Los intervalos son del 95% de Wilson sobre episodios.

| Split | Exitos sin errores / episodios | Tasa de exito | Intervalo 95% |
|---|---:|---:|---|
| in_training_tasks | 352/430 | 81,86% | 77,94–85,22% |
| held_out_tasks | 45/100 | 45,00% | 35,61–54,76% |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 8B; en bfloat16 requiere aproximadamente 16 GB solo para pesos, mas memoria para tokens visuales y cache KV. El adaptador LoRA anade una fraccion minima (repo de 0,2 GB).
- GPU recomendadas: A100 o H100 para evaluacion completa con vLLM; el entrenamiento se realizo en cuatro GPUs con batch efectivo de 64.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con cuantizacion del modelo base, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: Transformers con soporte Qwen3-VL y PEFT (carga indicada en la model card); vLLM para la reproduccion de la evaluacion (contenedor vLLM y una GPU segun el repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada. La evaluacion usa temperatura 0 y 256 tokens de salida en modo Instruct, y 2.048 tokens en modo Thinking.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboTalk-Qwen3-VL-8B-Instruct-30traj | 8B (base) + LoRA | no disponible | Adaptador LoRA para coordinacion multi-agente y tool calling | apache-2.0 | Hugging Face |
| Qwen3-VL-8B-Instruct | 8B | no disponible | VLM generalista con tool calling | apache-2.0 | Hugging Face |
| Alternativas de robotica multi-agente | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros adaptadores de robotica multi-agente no esta disponible en la informacion proporcionada. El unico punto de referencia directo es el modelo base sin adaptar, para el que no se ofrecen cifras en la model card.

## Limitaciones y advertencias

- Disenado para investigacion sobre coordinacion de alto nivel en un simulador de hogar; no apto para control directo de hardware ni despliegue en entornos criticos de seguridad.
- El exito FSM es una metrica simbolica y no implica necesariamente el cumplimiento de todos los criterios fisicos nativos.
- La reproduccion de las puntuaciones exige el objetivo de tarea, el estado inicial, las definiciones globales de herramientas, las observaciones visuales por agente, los historiales privados y el protocolo completo de comunicacion; un prompt de chat generico no basta.
- Los historiales no incluyen indices de paso, lo que condiciona el formato de entrada.
- La brecha entre tareas de entrenamiento (81,86%) y tareas reservadas (45,00%) es amplia; la generalizacion a tareas nuevas es limitada.
- Solo se declara soporte de ingles.
- Los ajustes de inferencia difieren entre variantes Instruct y Thinking, lo que complica comparaciones directas.
- Riesgo de alucinacion en la prediccion de llamadas a herramienta no evaluado en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el alcance practico del adaptador queda restringido por su dominio de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/DorianAtSchool/RoboTalk-Qwen3-VL-8B-Instruct-30traj
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper: https://arxiv.org/abs/2609.23997
- Codigo: https://github.com/DorianAtSchool/robotalk
- Dataset: https://huggingface.co/datasets/DorianAtSchool/RoboTalk
