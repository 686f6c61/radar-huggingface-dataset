# DorianAtSchool/RoboTalk-Qwen3-VL-8B-Thinking-Rationale-120traj

## Resumen

RoboTalk-Qwen3-VL-8B-Thinking-Rationale-120traj es un adaptador LoRA de una sola epoca construido sobre el modelo vision-lenguaje Qwen/Qwen3-VL-8B-Thinking. Lo desarrolla el usuario DorianAtSchool en el contexto de la investigacion RoboTalk (arXiv:2609.23997), centrada en la coordinacion multiagente de alto nivel dentro de un simulador domestico. El adaptador no es un modelo autonomo: requiere el modelo base de Qwen y el procesador correspondiente para funcionar.

El problema que aborda es la planificacion cooperativa entre dos agentes con contextos parcialmente observables y un protocolo coordinador-seguidor. El objetivo de prediccion es una traza de razonamiento (rationale) seguida de una llamada a herramienta, de modo que una unica politica compartida controla a ambos agentes. Se entreno con 120 trayectorias por tarea sobre 43 tareas (5.160 trayectorias) y se reservaron diez tareas para evaluacion.

Es relevante ahora porque demuestra como un adaptador ligero (0,2 GB de repositorio, rango LoRA 16) puede especializar un VLM de 8.000 millones de parametros en tareas de coordinacion simbolica con tool calling, manteniendo la licencia Apache-2.0 del modelo base. Su alcance es estrictamente de investigacion: simulador de hogar, no control fisico directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer vision-lenguaje Qwen3-VL con modo thinking |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (limite de secuencia en entrenamiento: 8.192 tokens, incluidos tokens visuales) |
| Tipos de cuantizacion | no disponible (el adaptador se carga en bfloat16 segun el ejemplo de la model card) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; requiere el modelo base Qwen/Qwen3-VL-8B-Thinking) |

## Arquitectura y entrenamiento

El adaptador se aplica exclusivamente sobre el backbone de lenguaje del modelo base: la model card indica que contiene pesos LoRA del modelo de lenguaje y no un vision backbone ajustado por separado. La configuracion de entrenamiento es de una epoca, learning rate 1e-4, weight decay 0,01, schedule coseno con 3% de warmup, rango LoRA 16, alpha 32 y dropout 0,05. El batch efectivo fue de 64 sobre cuatro GPUs, con limite de secuencia de 8.192 tokens incluyendo tokens visuales, y semilla 42.

Los datos proceden del dataset RoboTalk: 120 trayectorias por tarea de entrenamiento en 43 tareas (5.160 trayectorias) y diez tareas reservadas. El objetivo de prediccion combina una traza de razonamiento seguida de una llamada a herramienta, con una politica compartida que controla dos agentes con contextos parcialmente observables bajo un protocolo coordinador-seguidor. Los conjuntos de mayor escala contienen las selecciones de menor escala. La configuracion saneada esta en `training_config.json` y la pertenencia de tareas en `task_split.json`; no se incluyen estados del optimizador ni rutas de la maquina de entrenamiento.

## Capacidades

- Generacion de trazas de razonamiento (rationale) seguidas de llamadas a herramienta en formato de chat con tool calling.
- Coordinacion multiagente: una unica politica compartida controla dos agentes con historiales privados y contextos parcialmente observables.
- Protocolo coordinador-seguidor con comunicacion completa entre agentes.
- Procesamiento de observaciones visuales por agente (entrada image-text-to-text) mediante el modelo base.
- Modo thinking del modelo base, con ajustes de inferencia especificos (temperatura 0,6, top-p 0,95, top-k 20, presupuesto de salida de 2.048 tokens).
- Razonamiento multi-paso orientado a alcanzar un objetivo simbolico en un simulador domestico.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Investigacion en coordinacion multiagente: reproducir los experimentos del paper con el codigo RoboTalk y el perfil thinking para estudiar como una politica compartida resuelve tareas con informacion parcialmente observable.
- Evaluacion de planificacion simbolica en simuladores de hogar: usar el adaptador para medir tasas de exito libre de errores (FSM) en tareas de entrenamiento y en tareas reservadas, comparando variantes de razonamiento.
- Estudio de trazas de razonamiento para tool calling: analizar como el modelo encadena rationale y llamada a herramienta en dominios donde la accion debe justificarse antes de ejecutarse.
- Generacion de datos sinteticos de coordinacion: emplear el adaptador para producir trayectorias etiquetadas en el formato RoboTalk y ampliar el dataset con nuevas configuraciones de tareas.
- Baseline para adaptadores LoRA en VLMs: servir como referencia reproducible (rango 16, una epoca, semilla 42) al comparar tecnicas de ajuste eficiente sobre Qwen3-VL-8B-Thinking.
- Analisis de protocolos de comunicacion entre agentes: variar el protocolo coordinador-seguidor y observar el impacto en la tasa de exito simbolica dentro del simulador.
- Docencia e investigacion academica sobre agentes embodied: entorno controlado y de licencia permisiva para experimentos de planificacion de alto nivel, sin acceso a hardware real.

## Benchmarks y rendimiento

Evaluacion en bucle cerrado con comunicacion completa, diez episodios por tarea y cohorte fija de 43/10 tareas. El exito libre de errores (FSM) significa alcanzar el objetivo simbolico sin llamadas rechazadas; los intervalos son Wilson al 95% sobre episodios.

| Split | Exitos libres de errores / episodios | Tasa de exito | Intervalo 95% |
|---|---:|---:|---|
| in_training_tasks | 388/430 | 90,23% | 87,06–92,69% |
| held_out_tasks | 77/100 | 77,00% | 67,85–84,16% |

Los resultados corresponden al checkpoint real de una epoca y a las selecciones de cohorte corregidas. Los recuentos exactos y los ajustes de evaluacion estan en `evaluation_results.json`. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este adaptador.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base de 8B en bfloat16 requiere del orden de 16 GB solo para pesos, mas overhead de activaciones y tokens visuales. El adaptador en si ocupa 0,2 GB.
- GPU recomendadas: no especificadas en la informacion disponible. El entrenamiento uso cuatro GPUs con batch efectivo 64; la evaluacion se ejecuta con una GPU y el contenedor de vLLM segun el README del codigo.
- GPU de consumo: no confirmado en la informacion proporcionada; un modelo de 8B en bfloat16 no cabe en GPUs de 8-12 GB sin cuantizacion, y no se documentan recetas de cuantizacion para este adaptador.
- Opciones de despliegue: Transformers con soporte Qwen3-VL mas PEFT (carga indicada en la model card) y vLLM para la evaluacion reproducible.
- Latencia y throughput: no disponibles. Los ajustes de inferencia documentados son temperatura 0 y presupuesto de 256 tokens para la variante instruct, y temperatura 0,6, top-p 0,95, top-k 20 y presupuesto de 2.048 tokens para la variante thinking.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboTalk-Qwen3-VL-8B-Thinking-Rationale-120traj | Adaptador LoRA sobre base 8B | no disponible (entrenamiento a 8.192 tokens) | 90,23% in-training, 77,00% held-out (exito FSM) | apache-2.0 | Hugging Face (5 descargas) |
| Qwen/Qwen3-VL-8B-Thinking (modelo base) | 8B | no disponible en la informacion proporcionada | no disponible para la tarea RoboTalk sin el adaptador | apache-2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros adaptadores RoboTalk ni de modelos comparables evaluados en la misma tarea dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Alcance restringido a investigacion sobre coordinacion de alto nivel en un simulador domestico; no esta pensado para control directo de hardware ni para despliegues criticos para la seguridad.
- El exito FSM es una metrica simbolica de tarea y no implica necesariamente el cumplimiento de todos los criterios fisicos nativos del simulador.
- Reproducir las puntuaciones exige el objetivo de tarea RoboTalk, el estado inicial, las definiciones globales de herramientas, las observaciones visuales por agente, los historiales privados y el protocolo de comunicacion completo; un prompt de chat generico no basta.
- Los historiales no incluyen indices de paso, lo que condiciona el formato de las entradas.
- Solo se declara soporte de ingles.
- Riesgo de alucinacion en las trazas de razonamiento y en las llamadas a herramienta no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- El adaptador solo contiene pesos LoRA del modelo de lenguaje; no incluye un vision backbone ajustado, por lo que las capacidades visuales dependen integramente del modelo base.
- Los ajustes de inferencia difieren entre variantes (instruct frente a thinking), lo que complica comparaciones directas entre ellas.
- Uso comercial permitido por Apache-2.0, tanto en el adaptador como en el modelo base, sin restricciones adicionales documentadas.
- Repositorio con muy poca traccion (5 descargas, 0 likes) en el momento de la consulta; conviene verificar la integridad de los artefactos antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DorianAtSchool/RoboTalk-Qwen3-VL-8B-Thinking-Rationale-120traj
- Paper: https://arxiv.org/abs/2609.23997
- Codigo: https://github.com/DorianAtSchool/robotalk
- Dataset: https://huggingface.co/datasets/DorianAtSchool/RoboTalk
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Thinking
