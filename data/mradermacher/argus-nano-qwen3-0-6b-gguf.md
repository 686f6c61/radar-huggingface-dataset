# mradermacher/argus-nano-qwen3-0.6b-GGUF

## Resumen

Argus Nano Qwen3 0.6B es un modelo especializado en seguridad de LLM, disenado para detectar prompt injection, intentos de jailbreak y contenido que deberia activar un guardrail. Se construye como un ajuste fino (LoRA) sobre Qwen3-0.6B, un transformer denso de aproximadamente 596 millones de parametros, y se distribuye en formato GGUF cuantizado por mradermacher a partir del modelo base publicado por jalendarreddy.

El modelo resuelve un problema concreto: clasificar y etiquetar entradas potencialmente maliciosas en pipelines de aplicaciones con LLM, emitiendo respuestas en formato JSON que un sistema posterior puede parsear y usar para bloquear, permitir o marcar contenido. Al ser un modelo de 0.6B, esta pensado para ejecutarse en hardware modesto y con baja latencia, lo que lo hace adecuado como capa de filtrado previo a un modelo mayor.

Es relevante en el contexto actual de despliegue de agentes y asistentes conectados a herramientas, donde la superficie de ataque por inyeccion de prompts es amplia. Su licencia Apache 2.0 y su empaquetado en GGUF facilitan la integracion en entornos de produccion y en herramientas como llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-0.6B) con adaptador LoRA |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer denso de la familia Qwen3, y se especializa mediante un ajuste LoRA orientado a tareas de seguridad: deteccion de prompt injection, identificacion de jailbreaks y clasificacion de contenido para guardrails. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible.

La innovacion tecnica principal no reside en la arquitectura, sino en el uso: el modelo emite salidas estructuradas en JSON, lo que permite integrarlo como clasificador determinista en un pipeline de moderacion. El repositorio incluye ademas variantes MLX y un adaptador LoRA, segun las etiquetas de la model card, aunque los detalles de dichas variantes no estan disponibles en la informacion proporcionada.

## Capacidades

- Deteccion de prompt injection en entradas de usuario.
- Deteccion de intentos de jailbreak y evasion de guardrails.
- Clasificacion de seguridad con salida en formato JSON parseable.
- Etiquetado de contenido para pipelines de moderacion.
- Funcionamiento como guardrail previo o posterior a un LLM principal.
- Soporte de conversacion multi-turno (pipeline conversational).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Filtrado de entrada en asistentes conversacionales: el modelo se situa delante del LLM principal para clasificar cada mensaje del usuario y bloquear intentos de inyeccion antes de que lleguen al modelo mayor.
- Moderacion de contenido generado por usuarios en plataformas: se usa para etiquetar mensajes sospechosos en foros o chats y derivarlos a revision humana.
- Guardrail en agentes con tool calling: antes de ejecutar una herramienta, el modelo evalua si la instruccion contiene un intento de manipulacion y evita acciones no deseadas.
- Clasificacion por lotes en pipelines de datos: al ser pequeno y rapido, permite procesar grandes volumenes de texto para construir datasets etiquetados de ataques.
- Evaluacion de robustez de otros modelos: se emplea como juez auxiliar para medir la tasa de exito de ataques de jailbreak contra un modelo objetivo.
- Despliegue en el borde o en local: con cuantizaciones de 0.4-0.7 GB, puede ejecutarse en portatiles y entornos con recursos limitados para prefiltrar trafico sin depender de la nube.
- Capa de defensa en profundidad: combinado con otros filtros, aporta una senal adicional de seguridad en arquitecturas de multiples capas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.4-0.5 GB con cuantizaciones Q2_K a Q5_K_M; en torno a 0.6-0.7 GB con Q6_K y Q8_0; alrededor de 1.3 GB con f16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien funciona en CPU. Para alto throughput, una RTX 4090 o A100 no son necesarias pero permiten mayor paralelismo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera baja latencia en hardware consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Argus Nano Qwen3 0.6B | 596 M | no disponible | Deteccion de prompt injection y jailbreak | Apache 2.0 | GGUF, safetensors |
| Qwen3-0.6B (base) | 596 M | no disponible | Modelo generalista | Apache 2.0 | safetensors, GGUF |
| Modelos guardrail de mayor tamano | no disponible | no disponible | Moderacion y seguridad | variable | variable |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas; la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; su rendimiento en castellano u otros idiomas no esta garantizado.
- Al ser un ajuste fino de un modelo de 0.6B, su capacidad de razonamiento y de generalizacion es limitada en comparacion con modelos mayores.
- Riesgo de falsos positivos y falsos negativos en la clasificacion de seguridad; debe calibrarse y validarse con datos propios antes de usarse como unico filtro.
- No se han publicado metricas de evaluacion, por lo que no es posible estimar su tasa de deteccion real.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-0.6B.
- La fecha de creacion del repositorio (2026) y la ausencia de descargas o likes sugieren un modelo muy reciente y poco validado por la comunidad.
- No debe tratarse como sustituto de una revision humana en entornos de alto riesgo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/argus-nano-qwen3-0.6b-GGUF
- Modelo base: https://huggingface.co/jalendarreddy/argus-nano-qwen3-0.6b
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#argus-nano-qwen3-0.6b-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
