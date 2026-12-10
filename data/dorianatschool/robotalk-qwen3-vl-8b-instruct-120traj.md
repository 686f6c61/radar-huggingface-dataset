# DorianAtSchool/RoboTalk-Qwen3-VL-8B-Instruct-120traj

## Resumen

RoboTalk-Qwen3-VL-8B-Instruct-120traj es un adaptador LoRA de una sola epoca construido sobre el modelo vision-lenguaje Qwen3-VL-8B-Instruct, desarrollado por DorianAtSchool en el marco del proyecto RoboTalk. El adaptador resuelve un problema concreto de coordinacion multi-agente: predecir la siguiente llamada a herramienta (next tool call) en un protocolo coordinador-seguidor donde una unica politica compartida controla dos agentes con contextos parcialmente observables y separados. Se entrena sobre 5.160 trayectorias (120 por tarea en 43 tareas) y se evalua sobre 10 tareas reservadas.

El modelo es relevante para la investigacion en agentes roboticos de alto nivel y en coordinacion multi-agente con modelos vision-lenguaje, ya que demuestra como un adaptador de bajo rango puede especializar un VLM de 8B en la generacion de llamadas a herramientas estructuradas dentro de un simulador de hogar. No es un modelo autonomo: requiere el modelo base Qwen3-VL-8B-Instruct y el procesador asociado, y su evaluacion solo es reproducible con el conjunto completo de observaciones visuales, historiales privados y definiciones de herramientas del dataset RoboTalk.

La relevancia practica es acotada: con 6 descargas y 0 likes en el momento de la ficha, es un artefacto de investigacion publicado junto al paper arXiv:2609.23997, no un modelo orientado a produccion. Su licencia Apache-2.0 facilita la reutilizacion experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32, dropout 0.05) sobre Qwen3-VL-8B-Instruct (transformer vision-lenguaje) |
| Parametros totales | 8B en el modelo base; el adaptador contiene solo pesos LoRA del language model (no se publica el numero exacto de parametros del adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | limite de secuencia de entrenamiento de 8.192 tokens, incluidos los tokens visuales; el contexto nativo del modelo base no se detalla en la informacion disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base Qwen/Qwen3-VL-8B-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-8B-Instruct, un modelo vision-lenguaje de 8.000 millones de parametros. El entrenamiento es un LoRA de una sola epoca con learning rate 1e-4, weight decay 0.01, schedule coseno y 3% de warmup, con batch efectivo de 64 repartido en cuatro GPUs y limite de secuencia de 8.192 tokens incluyendo tokens visuales. La semilla es 42. El adaptador publicado contiene unicamente pesos LoRA del language model, no un backbone visual afinado por separado.

El dataset RoboTalk comprende 43 tareas de entrenamiento con 120 trayectorias por tarea (5.160 en total) y 10 tareas reservadas para evaluacion. El objetivo de prediccion es la siguiente llamada a herramienta dentro de un protocolo coordinador-seguidor con dos agentes de contexto parcialmente observable. La evaluacion en bucle cerrado usa un FSM (maquina de estados finitos) que mide exito sin errores, es decir, alcanzar el objetivo simbolico sin llamadas rechazadas. Los ajustes de inferencia difieren entre variantes: la variante Instruct evalua con temperatura 0 y presupuesto de salida de 256 tokens; la variante Thinking usa temperatura 0.6, top-p 0.95, top-k 20 y 2.048 tokens de salida.

## Capacidades

- Prediccion de la siguiente llamada a herramienta (next tool call) en un protocolo multi-agente coordinador-seguidor.
- Razonamiento visual sobre observaciones por agente, integrando imagenes y texto mediante Qwen3-VL.
- Coordinacion de dos agentes con una unica politica compartida y contextos privados separados.
- Soporte de tool calling mediante la plantilla de chat del modelo base.
- Comprension de estado inicial, objetivo de tarea, definiciones globales de herramientas e historiales privados por agente.
- Capacidad multilingue limitada al ingles en el adaptador (el modelo base puede tener mas cobertura, no detallada aqui).
- Variantes Instruct y Thinking mencionadas en la evaluacion (la ficha corresponde a la variante Instruct).

## Casos de uso

- Investigacion en coordinacion multi-agente: el adaptador sirve para estudiar como un VLM de 8B aprende un protocolo coordinador-seguidor con contextos parcialmente observables, usando el dataset RoboTalk y el codigo de reproduccion.
- Evaluacion de politicas de agentes en simuladores de hogar: permite medir tasas de exito sin errores en tareas de 43 categorias con el FSM del proyecto, comparando tareas de entrenamiento frente a reservadas.
- Reproduccion de resultados academicos: con `scripts/reproduce.py evaluate` se regeneran los conteos de exito del paper en una GPU y el contenedor vLLM, util para verificar la metodologia.
- Estudio de generalizacion: las 10 tareas reservadas permiten analizar la brecha entre tareas vistas (93,02%) y no vistas (48,00%) en tareas de coordinacion.
- Base para ablaciones de LoRA: el adaptador sirve como punto de partida para variar rank, alpha o numero de trayectorias por tarea y medir el efecto en la tasa de exito.
- Desarrollo de agentes con tool calling estructurado: el adaptador ejemplifica como especializar un VLM en la generacion de llamadas a herramienta con esquemas fijos, reutilizable como referencia para pipelines propios.
- Analisis de brechas de evaluacion: util para investigar por que el exito simbolico del FSM no implica necesariamente el cumplimiento de todos los criterios fisicos nativos.

## Benchmarks y rendimiento

Evaluacion en bucle cerrado con comunicacion completa, diez episodios por tarea y cohorte fija de 43/10 tareas. Los intervalos son del 95% de Wilson sobre episodios, no sobre tareas nuevas.

| Split | Exitos sin errores / episodios | Tasa de exito | Intervalo 95% |
|---|---:|---:|---|
| in_training_tasks | 400/430 | 93,02% | 90,22–95,07% |
| held_out_tasks | 48/100 | 48,00% | 38,46–57,68% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 8B en bfloat16 requiere aproximadamente 16 GB de VRAM solo para pesos; con el adaptador LoRA el incremento es minimo (repo de 0.2 GB).
- GPU recomendadas: A100 o H100 para evaluacion a escala; una sola GPU es suficiente para el script de reproduccion segun el autor.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bfloat16, y en GPUs de 16 GB con cuantizacion del modelo base (la cuantizacion del adaptador no se detalla).
- Opciones de despliegue: Transformers con soporte Qwen3-VL y PEFT; el autor menciona un contenedor vLLM para la evaluacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboTalk-Qwen3-VL-8B-Instruct-120traj | 8B base + LoRA | 8.192 tokens de entrenamiento | Adaptador LoRA para next tool call multi-agente | Apache-2.0 | Hugging Face (6 descargas) |
| Qwen/Qwen3-VL-8B-Instruct | 8B | no disponible en esta ficha | VLM generalista con tool calling | Apache-2.0 | Hugging Face (modelo base) |
| Alternativas de agentes roboticos con VLM | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros adaptadores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Disenado para investigacion sobre coordinacion de alto nivel en un simulador de hogar; no apto para control directo de hardware ni despliegue en entornos criticos de seguridad.
- El exito del FSM es una metrica simbolica de tarea y no implica necesariamente el cumplimiento de todos los criterios fisicos nativos.
- La reproduccion de las puntuaciones exige el objetivo de tarea, estado inicial, definiciones globales de herramientas, observaciones visuales por agente, historiales privados y el protocolo de comunicacion completo; un prompt de chat generico no basta.
- Brecha notable de generalizacion: 93,02% en tareas de entrenamiento frente a 48,00% en tareas reservadas.
- Solo soporta ingles segun los metadatos del modelo.
- Los historiales no incluyen indices de paso, lo que condiciona el formato de las entradas.
- Riesgo de alucinacion en la generacion de llamadas a herramienta no evaluado de forma explicita en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo es un adaptador de investigacion sin garantias de robustez en produccion.
- El adaptador no incluye un backbone visual afinado por separado, por lo que las capacidades visuales son las del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/DorianAtSchool/RoboTalk-Qwen3-VL-8B-Instruct-120traj
- Paper: https://arxiv.org/abs/2609.23997
- Codigo: https://github.com/DorianAtSchool/robotalk
- Dataset: https://huggingface.co/datasets/DorianAtSchool/RoboTalk
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
