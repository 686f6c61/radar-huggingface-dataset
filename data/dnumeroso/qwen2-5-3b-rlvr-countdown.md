# dnumeroso/qwen2.5-3b-rlvr-countdown

## Resumen

qwen2.5-3b-rlvr-countdown es un adaptador LoRA sobre Qwen/Qwen2.5-3B-Instruct entrenado mediante aprendizaje por refuerzo con recompensa verificable (RLVR) para resolver la tarea Countdown: dado un conjunto de numeros y un objetivo, construir una expresion aritmetica que use cada numero exactamente una vez y evalue al objetivo. Lo desarrolla el usuario dnumeroso como parte del proyecto nano-rlvr, una implementacion de PPO escrita desde cero.

El adaptador se entrena con PPO (GAE, perdidas de politica y valor recortadas, penalizacion KL por token con beta 0.01) y una recompensa puramente programatica, sin modelo de recompensa. Sobre 512 problemas nuevos de 3 numeros, el adaptador alcanza un 89,5 % de precision con 200 tokens de generacion, frente al 5,5 % del modelo base en las mismas condiciones y el 28 % del base con 1024 tokens. Ademas, no muestra regresiones apreciables en pruebas de MMLU, HellaSwag, ARC-Challenge, IFEval y GSM8K.

Es relevante porque demuestra que un adaptador pequeno (0,2 GB) y un pipeline de RLVR sencillo pueden mejorar drasticamente el razonamiento aritmetico estructurado de un modelo de 3B sin degradar capacidades generales, y sirve como referencia reproducible para quien quiera aplicar RLVR a tareas verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-3B-Instruct |
| Parametros totales | No disponible (modelo base: 3B; el adaptador ocupa 0,2 GB en disco) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se carga sobre el base; la cuantizacion depende del base) |
| Idiomas soportados | No disponible |
| Licencia | qwen-research (uso no comercial, solo investigacion o evaluacion) |
| Formato de pesos | safetensors (adaptador LoRA); incluye value_head.pt para reanudar entrenamiento |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3B parametros. El LoRA tiene rango r=32 y alpha 64, aplicado a todas las capas lineales del modelo base. El entrenamiento usa PPO con GAE, perdidas de politica y valor recortadas, y una penalizacion KL por token con beta 0.01. La tasa de aprendizaje es 1e-5 y se ejecutan 240 pasos con 16 prompts y 8 muestras por prompt.

La innovacion principal es el uso de RLVR: la recompensa es una comprobacion programatica de la expresion aritmetica generada, sin reward model. Se emplea un curriculum adaptativo que pasa de problemas de 2 numeros a 3 numeros. El entrenamiento se realizo en una unica ejecucion con una sola semilla. El modelo espera el prompt definido en tasks/countdown.py del repositorio nano-rlvr y responde con etiquetas think y answer.

## Capacidades

- Generacion de texto y razonamiento aritmetico estructurado en la tarea Countdown.
- Resolucion de expresiones que usan cada numero exactamente una vez para alcanzar un objetivo.
- Razonamiento multi-paso dentro de las etiquetas think antes de emitir la respuesta en las etiquetas answer.
- Capacidades generales heredadas del modelo base Qwen2.5-3B-Instruct (conversacion, codigo, matematicas basicas), sin regresiones detectables segun el autor.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Capacidades multilingues: no disponibles en la ficha (dependen del modelo base).

## Casos de uso

- Investigacion en RLVR: reproducir o extender el pipeline nano-rlvr para estudiar como afecta el PPO con recompensa programatica al razonamiento aritmetico en modelos de 3B.
- Evaluacion de tecnicas de RL sin reward model: usar el adaptador como linea base para comparar con otros metodos de refuerzo verificable en tareas de juguete.
- Generacion de expresiones aritmeticas verificables: integrar el adaptador en un sistema que proponga expresiones y las valide programaticamente, por ejemplo en generadores de problemas de matematicas.
- Educacion y tutoria matematica: generar soluciones paso a paso a problemas de tipo Countdown, con la traza de razonamiento en las etiquetas think.
- Benchmarking de adaptadores LoRA: comparar el impacto de un adaptador de 0,2 GB sobre un base de 3B en tareas especificas frente a ajuste completo.
- Pruebas de regresion de capacidades: usar las metricas del autor (MMLU, HellaSwag, ARC, IFEval, GSM8K) como referencia para validar que el RLVR no degrada el modelo base en otros dominios.
- Prototipado de agentes de razonamiento: emplear el formato think/answer como ejemplo de salida estructurada para pipelines de razonamiento verificable.

## Benchmarks y rendimiento

Resultados publicados por el autor con decodificacion greedy sobre 512 problemas nuevos de 3 numeros no presentes en ningun pool de entrenamiento:

| Configuracion | Precision |
|---|---|
| Base, 200 tokens nuevos | 5,5 % |
| Base, 1024 tokens nuevos (128 problemas) | 28 % |
| Adaptador, 200 tokens nuevos | 89,5 % |

Pruebas de regresion (3B, adaptador activado frente a desactivado, subconjuntos de benchmark):

| Benchmark | Base | Adaptador |
|---|---|---|
| MMLU | 66,0 | 66,1 |
| HellaSwag | 65,0 | 65,0 |
| ARC-Challenge | 45,6 | 47,8 |
| IFEval | 55,5 | 56,0 |
| GSM8K | 60,0 | 66,0 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al cargarse sobre Qwen2.5-3B-Instruct en precision completa se situa en torno a 6-7 GB, y en cuantizacion de 4 bits del base alrededor de 2-3 GB (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: no disponibles en la informacion; por tamano del base, cabe en GPUs consumer como RTX 3090, RTX 4090 o RTX 4080 con cuantizacion, y en A100/H100 para mayor throughput.
- Cabe en GPU consumer: si, con el modelo base cuantizado (no confirmado por el autor).
- Opciones de despliegue: transformers + peft (metodo documentado en la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI para el adaptador.
- Latencia y throughput estimados: no disponibles.
- Nota: el adaptador requiere cargar primero el modelo base y aplicar PeftModel.from_pretrained; value_head.pt solo es necesario para reanudar el entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Countdown (3 numeros) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-3b-rlvr-countdown | 3B (base) + LoRA 0,2 GB | No disponible | 89,5 % (200 tokens) | qwen-research (no comercial) | Hugging Face |
| Qwen2.5-3B-Instruct (base) | 3B | No disponible | 5,5 % (200 tokens); 28 % (1024 tokens) | qwen-research | Hugging Face |
| Otros adaptadores RLVR para Countdown | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la busqueda proporcionada.

## Limitaciones y advertencias

- Licencia qwen-research: uso no comercial, solo para investigacion o evaluacion; no apto para produccion comercial sin autorizacion.
- El adaptador esta especializado en la tarea Countdown con 2 y 3 numeros; no se documenta su comportamiento en problemas de mas numeros ni en otras tareas aritmeticas.
- El prompt debe seguir el formato de tasks/countdown.py del repositorio nano-rlvr; fuera de ese formato el rendimiento no esta garantizado.
- Se recomienda repetition_penalty=1.0 al generar; otros valores pueden degradar la salida.
- Entrenamiento con una unica ejecucion y una sola semilla: no hay estimacion de varianza ni de robustez estadistica.
- Riesgo de alucinacion en expresiones aritmeticas no verificadas: la recompensa programatica solo garantiza el entrenamiento, no la correccion en inferencia; conviene validar la salida con un comprobador.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto o idioma: no disponibles; dependen del modelo base.
- El archivo value_head.pt es el critico del PPO y solo es necesario para reanudar el entrenamiento; no forma parte de la inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dnumeroso/qwen2.5-3b-rlvr-countdown
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio nano-rlvr: https://github.com/danilonumeroso/nano-rlvr
