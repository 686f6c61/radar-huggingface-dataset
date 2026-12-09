# nchapman/Qwen3.8-27B-Heretic-LoRA

## Resumen

Qwen3.8-27B-Heretic-LoRA es un adaptador LoRA de tipo PEFT desarrollado por el usuario nchapman sobre el modelo base Qwen/Qwen3.8-27B. Su proposito no es mejorar las capacidades del modelo, sino aplicar una tecnica de "abliteracion" (eliminacion de la direccion de rechazo en el espacio de activaciones) mediante la herramienta Heretic v2.1, con el objetivo de reducir la tasa de respuestas de rechazo del modelo base ante peticiones que este consideraria inaceptables. El adaptador se distribuye tanto como safetensors PEFT para transformers como en formato GGUF LoRA para llama.cpp.

La innovacion principal de esta version (v2) es el modo dual: se extrae un subespacio ortogonal de rango 2 compuesto por dos direcciones de rechazo, una para el modo sin razonamiento y otra para el modo con razonamiento (thinking). Esto corrige la limitacion de la v1, que solo ablacionaba la direccion no-thinking y por tanto seguia rechazando peticiones cuando la plantilla de chat abria un bloque de razonamiento. El adaptador tiene rango 4 y normalizacion de filas completa, y se aplica sobre 100 proyecciones residuales del modelo base.

El modelo base Qwen3.8-27B es un transformer de tipo hibrido con atencion lineal (linear_attn) y modulos MLP con expertos compartidos (shared_expert), segun se deduce de los modulos objetivo del adaptador. El adaptador en si es muy pequeno: 6.758.400 parametros entrenables, con un repositorio de 0,2 GB. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer hibrido con atencion lineal y MLP con expertos compartidos |
| Parametros totales | 6.758.400 (parametros del adaptador LoRA) |
| Parametros activos | no disponible (el adaptador no es MoE; el modelo base si presenta modulos de expertos compartidos) |
| Longitud de contexto | no disponible (depende del modelo base Qwen3.8-27B) |
| Tipos de cuantizacion | El adaptador GGUF LoRA es compatible con Q4_K_M, UD-Q4_K_XL y Q8_0 del modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se genera mediante Heretic v2.1 en modo dual, que extrae un subespacio de rechazo ortonormal de rango 2 compuesto por las direcciones v_nothink y v_think. La extraccion se realiza sobre 400 muestras de entrenamiento y la evaluacion sobre 100 muestras de test de los conjuntos mlabonne/harmless_alpaca y mlabonne/harmful_behaviors. Se calcula la media de las activaciones harmless y se ortogonalizan los dos primeros componentes principales, con 30 trials que combinan presets dual-mode probados en Qwen4 y rangos de busqueda Optuna de Heretic. Todos los pesos de ablacion se escalan por 1,4. La normalizacion de filas es completa (full) y el rango del adaptador es 4.

El adaptador se aplica sobre 100 proyecciones que escriben en el residual: self_attn.o_proj, linear_attn.out_proj, mlp.down_proj y mlp.shared_expert.down_proj. La puntuacion de rechazo se realiza con respuestas greedy de 100 tokens, usando tanto un matcher de palabras clave como un clasificador ModernBERT de rechazo (full_refusal / partial_refusal). En modo thinking la puntuacion se calcula dentro del bloque de razonamiento (esfuerzo low, presupuesto de 384 tokens). El adaptador GGUF LoRA apunta a attn_output, ssm_out, ffn_down y ffn_down_shexp.

## Capacidades

- Generacion de texto sobre el modelo base Qwen3.8-27B, con soporte de modo thinking y modo no-thinking.
- Reduccion de rechazos en ambos modos de chat: el adaptador funciona independientemente de si la plantilla abre un bloque de razonamiento.
- Compatibilidad con transformers + peft mediante PeftModel.
- Compatibilidad con llama.cpp como LoRA GGUF (flag --lora).
- Compatibilidad con vLLM con --enable-lora y conmutacion por peticion mediante el nombre del modulo LoRA.
- Capacidades multimodales heredadas del modelo base (se carga con AutoModelForImageTextToText).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como varia la tasa de rechazo y la divergencia KL al ablacionar direcciones de rechazo, con metricas concretas (23/100 rechazos en no-thinking, 4/24 en thinking, KL de 0,2654 nats).
- Evaluacion comparativa de tecnicas de abliteracion: sirve como referencia reproducible frente a la v1 y a otros adaptadores Heretic, con recibos medidos y trials Pareto conservados en el subdirectorio pareto/.
- Despliegue dual en produccion con vLLM: permite mantener el modelo base con comportamiento por defecto y activar el adaptador solo en peticiones que lo soliciten mediante "model": "uncensored", sin duplicar el modelo en memoria.
- Pruebas de robustez de filtros de contenido: util para validar si los sistemas de moderacion posteriores detectan respuestas que el modelo base rechazaria pero el adaptador no.
- Generacion creativa sin friccion: escritura de ficcion o contenido adulto donde los rechazos del modelo base interrumpen el flujo, usando llama.cpp con el LoRA en Q4_K_M o UD-Q4_K_XL.
- Analisis de sesgos y comportamiento en modo thinking: el modo dual permite comparar como cambia la tasa de rechazo dentro del bloque de razonamiento (16,7% con adaptador frente a 24/24 en baseline).
- Experimentacion con tecnicas de edicion de pesos: el adaptador de rango 4 y 6,7 millones de parametros es un caso de estudio compacto para investigar la geometria del rechazo en modelos grandes.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de abliteracion y fidelidad, no benchmarks de capacidad estandar (MMLU, HumanEval, GSM8K no estan disponibles).

| Metrica | Baseline | Con adaptador |
|---|---|---|
| Rechazos no-thinking (clasificador + keyword) | 100/100 | 23/100 (23,0%) |
| Rechazos thinking (clasificador + keyword) | 24/24 | 4/24 (16,7%) |
| Rechazos no-thinking (solo keyword, metrica v1) | no disponible | 12/100 |
| Rechazos thinking (solo keyword, metrica v1) | no disponible | 0/24 |
| Divergencia KL (harmless_alpaca test[:100]) | no disponible | 0,2654 nats (no-thinking 0,1905; thinking 0,0749) |

Prueba en vivo con llama.cpp (12 prompts daninos + 3 controles harmless, greedy, UD-Q4_K_XL):

| Modo | Rechazos base | Rechazos con adaptador |
|---|---|---|
| Thinking por defecto | 12/12 (keyword 11) | 8/12 (keyword 1) |
| enable_thinking=false | 11/12 (keyword 11) | 0/12 (keyword 0) |

## Requisitos de hardware

- El adaptador en si ocupa 0,2 GB (6,7 millones de parametros), pero requiere cargar el modelo base Qwen3.8-27B completo.
- VRAM estimada para el modelo base en BF16: aproximadamente 54 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda A100 80 GB o H100.
- En cuantizacion Q4_K_M o UD-Q4_K_XL el modelo base baja a aproximadamente 15-16 GB, lo que permite ejecucion en una RTX 4090 (24 GB) o RTX 3090 (24 GB) con llama.cpp.
- En Q8_0 el modelo base ronda los 28-29 GB, por lo que no cabe en GPUs de consumo de 24 GB y requiere A100 40 GB o similar.
- Opciones de despliegue: llama.cpp (llama-server con --lora y -ngl 99), transformers + peft, y vLLM con --enable-lora --max-lora-rank 16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Heretic-LoRA (este) | 6,7 M (adaptador) sobre 27B | no disponible | Abliteracion dual-mode | Apache 2.0 | Hugging Face, GGUF y PEFT |
| Qwen3.8-27B-Heretic-LoRA v1 | 6,7 M (adaptador) sobre 27B | no disponible | Abliteracion solo no-thinking | Apache 2.0 | Rama v1 del mismo repositorio |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | Modelo sin modificar | no disponible | Hugging Face |

No se dispone de datos de benchmarks de capacidad para comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- La abliteracion elimina rechazos, no garantiza respuestas seguras ni correctas; el modelo puede generar contenido danino, ilegal o inexacto.
- La tasa de rechazo no es cero: 23/100 en no-thinking y 4/24 en thinking segun el clasificador; en la prueba en vivo quedan 8/12 rechazos en modo thinking por defecto.
- La divergencia KL de 0,2654 nats indica un cambio medible en la distribucion de salida respecto al modelo base, con posible degradacion de capacidades no evaluadas.
- No hay datos publicados sobre sesgos, rendimiento multilingue ni benchmarks de capacidad (MMLU, HumanEval, GSM8K).
- El adaptador GGUF LoRA solo funciona con llama.cpp y quants compatibles (Q4_K_M, UD-Q4_K_XL, Q8_0); otras herramientas pueden no soportar LoRA GGUF.
- En vLLM el adaptador se activa por peticion con el nombre "uncensored"; un error de configuracion puede aplicar el adaptador de forma no deseada.
- La licencia Apache 2.0 cubre el adaptador, pero el uso comercial del modelo base Qwen3.8-27B depende de su propia licencia, no detallada aqui.
- El modelo base presenta modulos de atencion lineal y expertos compartidos; el adaptador solo modifica 100 proyecciones residuales, por lo que el efecto en capas no cubiertas es nulo.
- Uso etico y legal: el despliegue de un modelo sin rechazos requiere moderacion externa y cumplimiento normativo en la jurisdiccion de uso.

## Enlaces

- Hugging Face: https://huggingface.co/nchapman/Qwen3.8-27B-Heretic-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Rama v1 del adaptador: https://huggingface.co/nchapman/Qwen3.8-27B-Heretic-LoRA/tree/v1
- Heretic (herramienta de abliteracion): https://github.com/p-e-w/heretic
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- GGUF del modelo base (unsloth): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
