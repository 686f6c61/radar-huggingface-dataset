# Alhasan/qwen3-1.7b-egyptian-arabic-lora

## Resumen

El modelo `Alhasan/qwen3-1.7b-egyptian-arabic-lora` es un adaptador LoRA sobre el modelo base Qwen3-1.7B de Alibaba, desarrollado por el usuario Alhasan. Resuelve una tarea muy concreta de comprensión del lenguaje natural (NLU) para asistentes de voz: convertir un comando de voz en árabe egipcio en una llamada a herramienta representada como JSON, con un intent y sus slots correspondientes. No es un modelo conversacional general, sino un componente especializado de un pipeline de voz.

El adaptador se entrenó sobre el conjunto Amazon MASSIVE en su variante `ar-SA` (árabe saudí/árabe estándar moderno) más 6.500 reescrituras en dialecto egipcio generadas por LLM y filtradas por reglas. Con solo 1.7 mil millones de parámetros en el modelo base y un adaptador de rango 16, el resultado es un artefacto ligero (0,4 GB en el repositorio) que puede ejecutarse en hardware modesto, incluso en un Apple M4 mediante MLX.

Su relevancia radica en que demuestra que un ajuste fino pequeño supera a un modelo frontera con prompting few-shot en una tarea de NLU dialectal: alcanza 0,590 de exact match frente a 0,435 de Claude Sonnet 5 con 5 ejemplos, una mejora de 15,5 puntos con intervalo de confianza del 95 % de [+8,5, +22,5]. Es un caso práctico de especialización eficiente para dialectos árabes poco representados en los corpus habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B); adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con longitud maxima de 256 tokens) |
| Tipos de cuantizacion | bf16 (GPU), fp16 (MLX), 4-bit (MLX) |
| Idiomas soportados | arabe (ar), con enfasis en dialecto egipcio; evaluado tambien en arabe saudita/arabe estandar moderno |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); conversion a MLX disponible |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. El LoRA tiene rango 16, alpha 32 y dropout 0,05, y se aplica a todas las proyecciones de atencion y MLP. El entrenamiento consistio en 1.200 pasos de optimizador con batch de 16, learning rate 2e-4 con decaimiento coseno, longitud maxima de 256 tokens y calculo de perdida unicamente sobre el JSON del asistente (completion-only). Se uso TRL `SFTTrainer` en una sola GPU durante aproximadamente una hora.

Los datos de entrenamiento combinan el split `ar-SA` de Amazon MASSIVE con 6.500 reescrituras en egipcio generadas por LLM y filtradas por reglas. El formato de prompt es estricto: un system prompt fijo que instruye a responder solo con JSON con la estructura `{"intent": "<intent>", "slots": {"<slot_type>": "<value>"}}`, sin ejemplos few-shot, y el turno de usuario contiene unicamente el comando crudo. La generacion se realiza con decodificacion greedy y `enable_thinking=False`. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Clasificacion de intenciones (intent classification) para comandos de voz en arabe egipcio.
- Extraccion de slots (slot filling) y serializacion del resultado como JSON.
- Generacion de JSON valido en el 100 % de los casos con decodificacion greedy simple.
- Comprension de comandos en dialecto egipcio coloquial, incluyendo expresiones como referencias temporales ("بكرة", "ستة الصبح").
- Capacidad de generalizacion parcial a arabe estandar moderno y saudita (0,583 de exact match en el test de MASSIVE).
- No dispone de tool calling generico, razonamiento multi-paso, agentes, vision ni audio; su funcion es exclusivamente NLU de un solo turno.
- El modelo base Qwen3 soporta modo thinking, pero el adaptador se entreno y evalua con `enable_thinking=False`.

## Casos de uso

- Asistente de voz para alarmas y recordatorios: el adaptador convierte "صحيني بكرة الساعة ستة الصبح" en `{"intent": "alarm_set", "slots": {"date": "بكرة", "time": "ستة الصبح"}}`, listo para ejecutar la accion en el backend.
- Control de dispositivos del hogar por voz: comandos como encender luces o ajustar termostatos se mapean a intents y slots del esquema MASSIVE, lo que permite integrarlo con un motor de automatizacion domestica.
- Consultas meteorologicas y de informacion: comandos del tipo "الجو عامل ايه في اسكندرية النهارده" se traducen a un intent de consulta del tiempo con el slot de ubicacion, para encadenarlo a una API externa.
- Enrutamiento de intenciones en un asistente multi-skill: dado que el JSON es valido el 100 % de las veces con greedy, el resultado puede alimentar un dispatcher que seleccione la skill o el microservicio adecuado sin postprocesado fragil.
- Despliegue en dispositivo (on-device) en hardware Apple: la version MLX 4-bit ocupa 948 MB y tiene una latencia p50 de 345 ms en un M4, lo que permite un asistente de voz local sin enviar audio ni transcripciones a la nube.
- Prototipado rapido de NLU dialectal: sirve como linea base reproducible para equipos que quieran evaluar la viabilidad de un asistente en arabe egipcio antes de invertir en un encoder especializado o en datos propios.
- Investigacion sobre dialectos arabes: el adaptador y su metodologia (datos sinteticos filtrados por reglas mas evaluacion con intervalos de confianza) son un punto de partida para experimentos con otros dialectos.

## Benchmarks y rendimiento

Exact match (intent y todos los slots correctos) sobre 200 comandos egipcios escritos por nativos y sobre el test de MASSIVE:

| Modelo | Test egipcio | Test MASSIVE (saudi/MSA) |
|---|---:|---:|
| Este adaptador (Qwen3-1.7B + LoRA) | 0,590 | 0,583 |
| Qwen3-0.6B + LoRA | 0,510 | 0,539 |
| Claude Sonnet 5, 5-shot | 0,435 | 0,450 |
| Qwen3-0.6B sin entrenar, 5-shot | 0,040 | 0,030 |

Rendimiento en dispositivo (MLX, Apple M4, 50 comandos, uno a uno):

| Build | Test egipcio | Test MASSIVE | Disco | Latencia p50 |
|---|---:|---:|---:|---:|
| GPU (transformers, bf16) | 0,590 | 0,583 | — | — |
| MLX fp16 | 0,595 | 0,577 | 3,2 GB | 881 ms |
| MLX 4-bit | 0,555 | 0,577 | 948 MB | 345 ms |

La mejora frente a Claude Sonnet 5 con 5 ejemplos es de +15,5 puntos (IC 95 % [+8,5, +22,5], bootstrap emparejado). La cuantizacion a 4-bit no tiene coste neto en MSA pero pierde unos 4 puntos en egipcio (-4,0 pts, IC 95 % [-8,0, 0,0], p = 0,10, no significativo con n=200). Un encoder dialect-BERT de 110M alcanza 0,625 en esta tarea con 25 veces menos latencia.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,4 GB para los pesos del modelo base (1.700 millones de parametros a 2 bytes) mas overhead de activaciones y cache KV; en la practica cabe en GPUs consumer con 8 GB o mas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060/4060, RTX 4090, A100, H100). El modelo es pequeno y no requiere aceleradores de datacenter.
- Cabe en GPU consumer: si, en RTX 3060 de 12 GB, RTX 4060 Ti, RTX 4090 y similares. Tambien en Apple Silicon mediante MLX (fp16: 3,2 GB; 4-bit: 948 MB).
- Opciones de despliegue: transformers + peft (referencia oficial), MLX en Apple Silicon, y potencialmente vLLM o TGI con soporte de adaptadores LoRA (no verificado en la informacion disponible).
- Latencia y throughput: p50 de 345 ms con MLX 4-bit en M4 y 881 ms con MLX fp16, medidos comando a comando. No se proporcionan cifras de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exact match egipcio | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este adaptador (Qwen3-1.7B + LoRA) | 1.700M + LoRA r16 | no disponible | 0,590 | Apache 2.0 | Hugging Face |
| Qwen3-0.6B + LoRA | 600M + LoRA | no disponible | 0,510 | Apache 2.0 (base) | Hugging Face |
| Claude Sonnet 5 (5-shot) | no disponible | no disponible | 0,435 | propietaria | API |
| Encoder dialect-BERT | 110M | no disponible | 0,625 | no disponible | no disponible |

El encoder dialect-BERT de 110M supera al adaptador en precision (0,625 frente a 0,590) con 25 veces menos latencia, segun la propia model card; para un conjunto cerrado de 60 intents es la opcion de despliegue mas economica. Frente a Qwen3-0.6B con LoRA, el modelo de 1.7B gana 8 puntos en egipcio y 4,4 en MASSIVE.

## Limitaciones y advertencias

- Solo se entreno y evaluo en dialecto egipcio; otros dialectos arabes no estan cubiertos.
- El dominio esta acotado a los comandos de altavoz inteligente de MASSIVE y a sus convenciones arbitrarias de spans para los slots.
- El prompt es obligatorio: usar un system prompt distinto degrada gravemente el rendimiento. El turno de usuario debe contener solo el comando crudo.
- La cuantizacion a 4-bit cambia aproximadamente el 22 % de las salidas en ambos conjuntos de test; en egipcio el efecto tiende a ser negativo (5 corregidos frente a 13 rotos), por lo que conviene validar con un conjunto dialectal mayor antes de desplegarla.
- Riesgo de alucinacion en intents o slots fuera del esquema: aunque el JSON es valido el 100 % de las veces con greedy, no se garantiza que el intent pertenezca al catalogo valido; debe validarse contra `configs/schema.json`.
- No se han publicado datos sobre sesgos demograficos o dialectales mas alla de la limitacion de dialecto.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo base Qwen3-1.7B tiene sus propias condiciones que deben respetarse.
- Con solo 21 descargas y 0 likes, es un artefacto de investigacion con poca validacion externa; no se recomienda para produccion sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/Alhasan/qwen3-1.7b-egyptian-arabic-lora
- Repositorio GitHub con metodologia, tests de significancia y figuras: https://github.com/Alhasan-Abdellatif/Egyptian-Arabic-understanding-for-voice-assistants
- Dataset Amazon MASSIVE: https://github.com/alexa/massive
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
