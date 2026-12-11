# DorianAtSchool/RoboTalk-Qwen3-VL-8B-Instruct-90traj

## Resumen

RoboTalk-Qwen3-VL-8B-Instruct-90traj es un adaptador LoRA de una epoca entrenado sobre el modelo vision-lenguaje Qwen3-VL-8B-Instruct de Alibaba Qwen. Lo publica el usuario DorianAtSchool como artefacto de investigacion asociado al articulo arXiv:2609.23997 y al repositorio de codigo robotalk. No es un modelo autonomo: es un adaptador PEFT que modifica unicamente los pesos del modelo de lenguaje del modelo base, sin reentrenar el backbone visual.

El adaptador resuelve un problema concreto de coordinacion multi-agente en robotica de simulacion domestica: predecir la siguiente llamada a herramienta (next tool call) en un protocolo coordinador-seguidor donde dos agentes mantienen contextos parcialmente observables y separados. Se entrena con 90 trayectorias por tarea en 43 tareas (3.870 trayectorias en total) y se evalua tambien en 10 tareas reservadas. Es relevante ahora porque aborda la coordinacion de agentes con vision e historiales privados, un escenario poco cubierto por los adaptadores genericos de tool calling.

El modelo base aporta una ventana de contexto amplia y capacidad de razonamiento visual; el adaptador anade la politica especifica del protocolo RoboTalk. El repositorio pesa 0,2 GB, lo que confirma que solo contiene los pesos LoRA y no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer vision-lenguaje Qwen3-VL-8B-Instruct |
| Parametros totales | 8B en el modelo base; el adaptador LoRA no declara su recuento (no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens durante entrenamiento, incluyendo tokens visuales; el limite de inferencia del modelo base es mayor (no disponible en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 16, alpha 32, dropout 0,05 |
| Tamano del repositorio | 0,2 GB |
| Libreria | peft (requiere Transformers con soporte Qwen3-VL) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-8B-Instruct, un transformer vision-lenguaje que procesa imagenes y texto y genera respuestas multimodales. El entrenamiento congela el backbone visual y ajusta solo los pesos LoRA del modelo de lenguaje, con rango 16, alpha 32 y dropout 0,05. Se entrena durante una epoca con tasa de aprendizaje 1e-4, weight decay 0,01, schedule coseno y 3% de warmup, con batch efectivo de 64 repartido en cuatro GPU y limite de secuencia de 8.192 tokens incluyendo tokens visuales. La semilla es 42.

Los datos proceden del dataset RoboTalk: 90 trayectorias por tarea en 43 tareas de entrenamiento (3.870 trayectorias) y 10 tareas reservadas para evaluacion. El objetivo de prediccion es la siguiente llamada a herramienta dentro de un protocolo coordinador-seguidor, con dos agentes que tienen contextos parcialmente observables y separados y un unico modelo de politica compartido. Los historiales no incluyen indices de paso. No se menciona RLHF ni DPO en la informacion disponible; el ajuste es supervisado sobre trayectorias. La model card indica que los conjuntos de mayor escala contienen las selecciones de menor escala, y que los ajustes completos estan en training_config.json y la pertenencia de tareas en task_split.json.

## Capacidades

- Prediccion de la siguiente llamada a herramienta en un protocolo multi-agente coordinador-seguidor.
- Coordinacion de dos agentes con contextos parcialmente observables y separados mediante una politica compartida.
- Procesamiento de observaciones visuales por agente junto con historiales privados y definiciones globales de herramientas.
- Tool calling siguiendo la plantilla de chat del modelo base.
- Razonamiento multimodal imagen-texto heredado del modelo base Qwen3-VL-8B-Instruct.
- Dos modos de inferencia documentados: Instruct (temperatura 0, presupuesto de salida de 256 tokens) y Thinking (temperatura 0,6, top-p 0,95, top-k 20, presupuesto de 2.048 tokens).
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Investigacion en coordinacion multi-agente: el adaptador sirve como politica de referencia para estudiar protocolos coordinador-seguidor en simuladores domesticos, con contextos privados por agente y observaciones visuales separadas.
- Reproduccion de experimentos academicos: el script `scripts/reproduce.py evaluate` permite replicar las tasas de exito del articulo con una GPU y el contenedor vLLM, lo que facilita la comparacion con futuras variantes.
- Evaluacion de planificacion con herramientas: al predecir la siguiente llamada a herramienta, se puede usar para medir la calidad de la planificacion simbolica en entornos donde las acciones se expresan como llamadas a funciones.
- Generacion de trayectorias sinteticas: combinado con el simulador RoboTalk, puede generar trayectorias etiquetadas para ampliar el dataset o entrenar variantes con mas datos.
- Estudio de generalizacion a tareas no vistas: las 10 tareas reservadas permiten analizar como decae el rendimiento fuera de la distribucion de entrenamiento (55,00% de exito frente a 92,09% en tareas de entrenamiento).
- Analisis de comunicacion entre agentes: el protocolo incluye mensajes entre coordinador y seguidor, de modo que el adaptador sirve para estudiar como la comunicacion explicita afecta al exito de la tarea.
- Base para ajuste posterior: al ser un adaptador LoRA Apache-2.0 sobre un modelo base tambien Apache-2.0, se puede reentrenar o fusionar con otros adaptadores para experimentos propios.

## Benchmarks y rendimiento

Evaluacion en bucle cerrado con comunicacion completa, diez episodios por tarea y cohorte fija de 43 tareas de entrenamiento y 10 reservadas. El exito sin errores (FSM) significa alcanzar el objetivo simbolico sin llamadas rechazadas. Los intervalos son intervalos de Wilson al 95% sobre episodios.

| Split | Exitos sin errores / episodios | Tasa de exito | Intervalo 95% |
|---|---:|---:|---|
| in_training_tasks | 396/430 | 92,09% | 89,15–94,29% |
| held_out_tasks | 55/100 | 55,00% | 45,24–64,39% |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este adaptador. Los ajustes de inferencia difieren entre variantes del modelo: Instruct usa temperatura 0 y 256 tokens de salida; Thinking usa temperatura 0,6, top-p 0,95, top-k 20 y 2.048 tokens de salida.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa 0,2 GB; el modelo base Qwen3-VL-8B-Instruct en bfloat16 requiere aproximadamente 16 GB de pesos, mas memoria para el procesador visual y la cache KV. En cuantizacion de 8 bits o 4 bits (segun el modelo base) la huella baja de forma sustancial, aunque no se documentan cifras exactas para este adaptador.
- GPU recomendadas: el entrenamiento uso cuatro GPU con batch efectivo de 64; la evaluacion documentada funciona con una sola GPU y el contenedor vLLM. Para inferencia en bfloat16 se recomienda una A100 40 GB, H100 o similar; una RTX 4090 de 24 GB puede alojar el modelo base en bfloat16 con margen limitado y contextos cortos.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o mas con cuantizacion o secuencias moderadas; en 16 GB solo con cuantizacion agresiva del modelo base.
- Opciones de despliegue: vLLM (usado en la evaluacion oficial), Transformers con PEFT y el procesador de Qwen3-VL. No se documentan integraciones con llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de adaptadores comparables en la informacion proporcionada. La comparacion se limita a caracteristicas estructurales frente al modelo base y a variantes del mismo trabajo.

| Modelo | Parametros | Contexto | Tasa de exito (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboTalk-Qwen3-VL-8B-Instruct-90traj | 8B (base) + LoRA r16 | 8.192 tokens de entrenamiento | 55,00% | apache-2.0 | Hugging Face |
| Qwen3-VL-8B-Instruct (base, sin adaptador) | 8B | no disponible en la informacion | no disponible | apache-2.0 | Hugging Face |
| Otras variantes RoboTalk (mayor escala de datos) | 8B (base) + LoRA | 8.192 tokens de entrenamiento | no disponible | apache-2.0 | Hugging Face (segun autor) |

## Limitaciones y advertencias

- Uso previsto exclusivamente para investigacion sobre coordinacion de alto nivel en un simulador domestico; no para control directo de hardware ni despliegue en entornos criticos para la seguridad.
- El exito FSM es una metrica simbolica de tarea y no implica que se cumplan todos los criterios fisicos nativos del entorno.
- Brecha de generalizacion notable: 92,09% en tareas de entrenamiento frente a 55,00% en tareas reservadas, con un intervalo amplio en held-out (45,24–64,39%).
- Solo soporta ingles segun la model card.
- Reproducir las puntuaciones exige el objetivo de tarea, el estado inicial, las definiciones globales de herramientas, las observaciones visuales por agente, los historiales privados y el protocolo de comunicacion completo; un prompt de chat generico no basta.
- Los historiales no incluyen indices de paso, lo que condiciona el formato de las entradas.
- Es un adaptador, no un modelo autonomo: requiere cargar Qwen3-VL-8B-Instruct y el procesador correspondiente con soporte en Transformers.
- El adaptador contiene solo pesos LoRA del modelo de lenguaje; el backbone visual no se ajusto.
- Riesgo de alucinacion y sesgos heredados del modelo base no cuantificado en la informacion disponible.
- Los ajustes de inferencia difieren entre variantes (Instruct frente a Thinking), lo que complica comparaciones directas.
- El repositorio no incluye estados del optimizador ni rutas de la maquina de entrenamiento, lo que limita la reproduccion exacta del proceso de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/DorianAtSchool/RoboTalk-Qwen3-VL-8B-Instruct-90traj
- Dataset RoboTalk: https://huggingface.co/datasets/DorianAtSchool/RoboTalk
- Codigo: https://github.com/DorianAtSchool/robotalk
- Articulo: https://arxiv.org/abs/2609.23997
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
