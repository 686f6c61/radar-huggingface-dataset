# DorianAtSchool/RoboTalk-Qwen3-VL-8B-Thinking-Rationale-30traj

## Resumen

RoboTalk-Qwen3-VL-8B-Thinking-Rationale-30traj es un adaptador LoRA de una sola epoca entrenado sobre el modelo base Qwen/Qwen3-VL-8B-Thinking, desarrollado por DorianAtSchool. El adaptador esta disenado para coordinacion multiagente en entornos roboticos simulados: un unico modelo de politica compartida controla dos agentes con contextos parcialmente observables separados y un protocolo coordinador-seguidor. El objetivo de prediccion es una traza de razonamiento seguida de una llamada a herramienta (tool call).

El adaptador se entrena sobre 1.290 trayectorias (30 trayectorias por tarea en 43 tareas) del dataset RoboTalk, con 10 tareas adicionales reservadas para evaluacion. Al ser un adaptador PEFT, no es un modelo autonomo: requiere el modelo base Qwen3-VL-8B-Thinking y su procesador para funcionar. El repositorio ocupa 0,2 GB y contiene unicamente los pesos LoRA del modelo de lenguaje, sin un backbone de vision ajustado por separado.

La relevancia de este adaptador reside en su enfoque de evaluacion en bucle cerrado con comunicacion completa entre agentes, reportando tasas de exito del 80,23% en tareas de entrenamiento y del 71,00% en tareas reservadas. Esta pensado para investigacion sobre coordinacion de alto nivel en un simulador domestico, no para control directo de hardware ni despliegue en entornos de seguridad critica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer vision-language Qwen3-VL-8B-Thinking |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens durante entrenamiento (incluye tokens visuales); contexto del modelo base no disponible en la informacion |
| Tipos de cuantizacion | no disponible (el adaptador se carga en bfloat16; cuantizacion del modelo base no especificada) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA via PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-8B-Thinking, un modelo vision-language con capacidad de razonamiento extendido (thinking mode). El ajuste LoRA utiliza rango 16, alpha 32 y dropout 0,05, con learning rate de 1e-4, weight decay de 0,01, schedule coseno y un 3% de warmup. El entrenamiento se realizo durante una epoca con batch efectivo de 64 en cuatro GPUs, limite de secuencia de 8.192 tokens incluyendo tokens visuales y semilla 42. El adaptador liberado contiene unicamente pesos LoRA del modelo de lenguaje, no un backbone de vision ajustado por separado.

La innovacion principal del trabajo es el protocolo multiagente: una politica compartida controla dos agentes con historiales privados y observaciones visuales separadas, siguiendo un esquema coordinador-seguidor. El objetivo de prediccion combina una traza de razonamiento (rationale) con una llamada a herramienta, lo que permite al modelo razonar explicitamente antes de actuar. Los historiales no incluyen indices de paso, y la reproduccion de resultados requiere el objetivo de tarea, estado inicial, definiciones globales de herramientas, observaciones visuales por agente, historiales privados y el protocolo de comunicacion completo del dataset RoboTalk.

## Capacidades

- Generacion de trazas de razonamiento (rationale) seguidas de llamadas a herramienta en un unico flujo de salida.
- Tool calling / function calling mediante la plantilla de chat del modelo base.
- Coordinacion multiagente: una politica compartida gestiona dos agentes con contextos parcialmente observables.
- Razonamiento multi-paso orientado a la consecucion de objetivos simbolicos en un simulador.
- Procesamiento de entrada imagen-texto (image-text-to-text) gracias al backbone Qwen3-VL.
- Modo thinking con presupuesto de salida extendido (hasta 2.048 tokens en evaluacion).
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Investigacion en coordinacion multiagente: el adaptador sirve como referencia reproducible para estudiar protocolos coordinador-seguidor con contextos parcialmente observables en simuladores de robotica domestica, usando el codigo de RoboTalk y el dataset publicado.
- Evaluacion de razonamiento antes de accion: util para analizar como un modelo vision-language genera trazas de razonamiento que justifican llamadas a herramienta, permitiendo auditar la cadena de decision en tareas de planificacion.
- Benchmark de modelos vision-language en tareas de planificacion simbolica: el adaptador y sus resultados en bucle cerrado (80,23% en tareas de entrenamiento, 71,00% en reservadas) permiten comparar variantes de modelos sobre el mismo conjunto de tareas y protocolo.
- Desarrollo de agentes con tool calling en entornos simulados: integrable en pipelines de investigacion que requieran que un modelo decodifique llamadas a herramienta estructuradas tras razonar sobre observaciones visuales.
- Estudio de generalizacion a tareas no vistas: las 10 tareas reservadas permiten medir la transferencia del adaptador a escenarios no presentes en entrenamiento, util para investigar sobreajuste en politicas multiagente.
- Reproduccion de experimentos academicos: con el script `scripts/reproduce.py` y el contenedor vLLM indicado en el repositorio, se puede replicar la evaluacion del paper arXiv:2609.23997 en una sola GPU.
- Analisis de protocolos de comunicacion entre agentes: el adaptador facilita experimentos sobre como la informacion compartida entre coordinador y seguidor afecta a la tasa de exito en tareas cooperativas.

## Benchmarks y rendimiento

Evaluacion en bucle cerrado con comunicacion completa, diez episodios por tarea, cohorte fija de 43 tareas de entrenamiento y 10 reservadas. El exito sin errores (FSM) significa alcanzar el objetivo simbolico sin llamadas rechazadas. Los intervalos son intervalos de Wilson al 95% sobre episodios.

| Split | Exitos sin errores / episodios | Tasa de exito | Intervalo 95% |
|---|---:|---:|---|
| in_training_tasks | 345/430 | 80,23% | 76,21–83,72% |
| held_out_tasks | 71/100 | 71,00% | 61,46–78,99% |

Ajustes de inferencia: en evaluacion Instruct, temperatura 0 y presupuesto de salida de 256 tokens; en evaluacion Thinking, temperatura 0,6, top-p 0,95, top-k 20 y presupuesto de salida de 2.048 tokens. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este adaptador.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa 0,2 GB; el modelo base Qwen3-VL-8B-Thinking en bfloat16 requiere aproximadamente 16 GB de VRAM para los pesos, mas memoria para tokens visuales y KV cache.
- GPU recomendadas: el entrenamiento se realizo en cuatro GPUs (modelo no especificado); la evaluacion se ejecuta en una sola GPU con el contenedor vLLM segun el README del repositorio.
- GPU consumer: un modelo de 8B en bfloat16 puede caber en GPUs consumer con 24 GB (RTX 3090, RTX 4090) o mediante cuantizacion en GPUs con 16 GB, aunque la cuantizacion no esta documentada en la informacion disponible.
- Opciones de despliegue: Transformers con soporte Qwen3-VL y PEFT (carga del adaptador), y vLLM para la evaluacion en bucle cerrado segun el repositorio de codigo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables en la informacion proporcionada para establecer una comparativa cuantitativa con otros adaptadores o modelos de la misma categoria. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RoboTalk-Qwen3-VL-8B-Thinking-Rationale-30traj | Adaptador LoRA sobre 8B | 8.192 tokens (entrenamiento) | Apache-2.0 | Hugging Face (5 descargas) |
| Qwen/Qwen3-VL-8B-Thinking (base) | 8B | no disponible | Apache-2.0 | Hugging Face |
| Alternativas multiagente roboticas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base Qwen/Qwen3-VL-8B-Thinking y su procesador; no puede usarse de forma aislada.
- Destinado a investigacion sobre coordinacion de alto nivel en un simulador domestico; no apto para control directo de hardware ni despliegue en entornos de seguridad critica.
- El exito FSM es una metrica simbolica de tarea y no implica necesariamente la satisfaccion de todos los criterios fisicos nativos del entorno.
- La reproduccion de resultados requiere el protocolo completo de RoboTalk (objetivo de tarea, estado inicial, definiciones de herramientas, observaciones visuales por agente, historiales privados y protocolo de comunicacion); un prompt de chat generico no basta.
- Los ajustes de inferencia difieren entre variantes (Instruct: temperatura 0, 256 tokens; Thinking: temperatura 0,6, top-p 0,95, top-k 20, 2.048 tokens), lo que afecta a la comparabilidad.
- Los intervalos de confianza son intervalos de Wilson sobre episodios, no sobre tareas muestreadas de nuevo, lo que limita la generalizacion estadistica.
- Entrenado unicamente en ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion en las trazas de razonamiento no evaluado en la informacion disponible.
- Sesgos conocidos no documentados en la informacion proporcionada.
- Licencia Apache-2.0 tanto para el adaptador como para el modelo base, lo que permite uso comercial, aunque el proposito declarado es la investigacion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/DorianAtSchool/RoboTalk-Qwen3-VL-8B-Thinking-Rationale-30traj
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Thinking
- Dataset RoboTalk: https://huggingface.co/datasets/DorianAtSchool/RoboTalk
- Paper: https://arxiv.org/abs/2609.23997
- Codigo: https://github.com/DorianAtSchool/robotalk
