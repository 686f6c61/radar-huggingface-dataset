# LLM-Uncertainty2/gemma4_12B_zhtw_6144_lr1e-6_ep5_64_128_256_turn_v6_no_cot_aug_original_no_base

## Resumen

Este repositorio contiene un adaptador LoRA (no un modelo completo) entrenado sobre google/gemma-4-12B-it, un modelo de lenguaje de 12 000 millones de parametros desarrollado por Google. El adaptador ha sido publicado por el usuario LLM-Uncertainty2 y esta orientado, a juzgar por la nomenclatura del identificador y de los datasets de entrenamiento, a tareas de gestion de incertidumbre y de invocacion de herramientas (tool calling) en conversaciones multi-turno, con y sin cadena de pensamiento (cot / no_cot).

El nombre del repositorio codifica los hiperparametros principales: contexto de trabajo de 6144 tokens, learning rate de 1e-6, 5 epocas, y una combinacion de tamanos de secuencia 64/128/256 en la variante "turn_v6". Los datasets empleados incluyen variantes "pretokenized" de gemma-4-12B-it con casos de funciones ausentes, parametros ausentes y filtrado de herramientas antes y despues del turno, lo que sugiere un enfasis en robustez ante errores de function calling.

La relevancia de esta ficha es limitada: se trata de un artefacto de investigacion con 16 descargas, sin model card completada, sin benchmarks publicados y con licencia "other" no detallada. Resulta util como referencia para quienes experimentan con LoRA sobre Gemma 4 en escenarios de agentes y tool use, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-12B-it) con adaptador LoRA (PEFT) |
| Parametros totales | 12 000 millones (modelo base); el adaptador LoRA anade un numero no especificado de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 6144 tokens (segun el identificador del repositorio); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos safetensors del adaptador; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (los tags no declaran idiomas; el sufijo "zhtw" podria indicar chino tradicional de Taiwan, pero no se confirma) |
| Licencia | other (no se detalla en la model card) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base para inferencia |
| Tamano del repositorio | 330,6 GB |
| Libreria | peft 0.18.1, transformers 5.14.0.dev0, pytorch 2.8.0+cu128 |
| Fecha de creacion | 2026-11-25 |
| Fecha de actualizacion | 2026-12-01 |

## Arquitectura y entrenamiento

El adaptador se entrena sobre google/gemma-4-12B-it, un transformer decoder-only de 12 000 millones de parametros. El adaptador en si es un LoRA gestionado con PEFT 0.18.1 y entrenado mediante llama-factory, con rango y alpha no especificados en la model card. El repositorio ocupa 330,6 GB, un tamano desproporcionado para un adaptador LoRA tipico, lo que sugiere que incluye checkpoints intermedios o el modelo base empaquetado; no se puede confirmar a partir de la informacion disponible.

Los datos de entrenamiento son ocho datasets "pretokenized" derivados de gemma-4-12B-it, con nombres que describen escenarios de function calling: apigen_gptossver_id_to_str_simple_thinking500_only, no_cot_irrelevance_simple_cot, 6144no_cot_miss_func, 6144no_cot_miss_func_filter_tool_before, 6144no_cot_miss_para_filter_tool_turn, 6144miss_func_before_dup_800_to1_truncated, 6144miss_func_after_dup_simple_cot_800_filter_tool_turn y 6144miss_para_dup_simple_cot_filter_tool_800_turn. La nomenclatura indica un enfasis en casos donde falta una funcion o un parametro, y en el filtrado de herramientas antes o despues del turno, con y sin cot. No se documenta el numero total de tokens de entrenamiento, la composicion exacta ni si hubo RLHF o DPO.

Hiperparametros: learning rate 1e-6, batch efectivo 256 (batch 1 x acumulacion 256), optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, scheduler cosine con 50 pasos de warmup, 5 epocas, semilla 42, 1045 pasos totales. La perdida de validacion final es 0,4544, con una curva que desciende de 1,0276 en el paso 50 a 0,4544 en el paso 1045, sin signos claros de sobreajuste en la ventana registrada.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Gemma 4 12B-it.
- Function calling / tool calling, con entrenamiento especifico en escenarios de funciones y parametros ausentes (miss_func, miss_para).
- Razonamiento con y sin cadena de pensamiento (variantes cot y no_cot en los datasets).
- Filtrado de herramientas antes o despues del turno (filter_tool_before / filter_tool_after), orientado a decidir cuando invocar una herramienta.
- Manejo de contexto de hasta 6144 tokens en los datos de entrenamiento.
- Capacidades multilingues: no confirmadas; el sufijo "zhtw" sugiere posible enfasis en chino tradicional, pero no se documenta.
- Capacidades de vision o audio: no disponibles para este adaptador.
- Modo "thinking" explicito: no confirmado; los datasets mencionan "simple_thinking" y "simple_cot", pero la model card no describe el comportamiento resultante.

## Casos de uso

- Agentes de tool calling en produccion interna: el adaptador esta entrenado especificamente para invocar funciones y manejar casos donde falta una funcion o un parametro, lo que lo hace adecuado para pipelines de agentes que necesitan degradar con elegancia ante entradas incompletas.
- Asistentes conversacionales multi-turno con contexto medio: con 6144 tokens de ventana de entrenamiento, encaja en dialogos de atencion al cliente donde el historial rara vez supera esa longitud.
- Evaluacion de robustez en function calling: util como checkpoint de referencia para estudiar como un LoRA afecta a la tasa de invocaciones correctas cuando se omiten funciones o parametros.
- Investigacion sobre incertidumbre y calibracion: el nombre del autor (LLM-Uncertainty2) y la mezcla de datos con y sin cot apuntan a experimentos sobre cuando el modelo debe abstenerse o pedir aclaracion.
- Filtrado de herramientas en asistentes con muchas funciones: la variante filter_tool_before/after permite experimentar con la seleccion de herramientas antes o despues de generar el turno del asistente.
- Prototipado rapido sobre Gemma 4 12B-it: al ser un adaptador PEFT, se puede cargar junto al modelo base con transformers y peft para comparar comportamiento frente al modelo original sin reentrenar.
- Generacion de respuestas con y sin razonamiento explicito: las variantes cot y no_cot permiten evaluar el coste/beneficio de la cadena de pensamiento en tareas de agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es la perdida de validacion final de 0,4544, registrada en la model card. El model-index del repositorio declara una lista de resultados vacia.

## Requisitos de hardware

- VRAM para el modelo base en bf16: aproximadamente 24 GB solo para pesos de 12B, mas overhead de activaciones y cache KV; en la practica se recomiendan 40-48 GB para contexto de 6144 tokens.
- VRAM con cuantizacion de 8 bits: en torno a 13-14 GB de pesos; con 4 bits, en torno a 7-8 GB de pesos, mas cache KV.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para inferencia en bf16; RTX 4090 (24 GB) viable con cuantizacion 8 bits o 4 bits y contexto reducido.
- Consumer GPU: si, en RTX 4090, RTX 3090 (24 GB) o RTX 4080 (16 GB) con cuantizacion 4 bits; en GPUs de 12 GB probablemente no quepa con contexto completo.
- Opciones de despliegue: transformers + peft (fusionando el adaptador con merge_and_unload), vLLM tras fusionar, TGI tras fusionar; llama.cpp/Ollama requeririan convertir el modelo fusionado a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este adaptador (sobre Gemma 4 12B-it) | 12B + LoRA | 6144 (entrenamiento) | other (no detallada) | Hugging Face, 16 descargas | Enfocado a tool calling e incertidumbre; sin benchmarks |
| google/gemma-4-12B-it | 12B | no disponible en esta ficha | Gemma (terminos de Google) | Hugging Face, ampliamente usado | Modelo base oficial; capacidades generales |
| Adaptadores LoRA genericos sobre Gemma | 12B + LoRA | variable | variable | Hugging Face | Sin entrenamiento especifico en tool calling |

La comparacion con alternativas de la misma categoria (adaptadores LoRA para function calling sobre modelos de 12B) no esta disponible con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card esta generada automaticamente y no documenta usos previstos, limitaciones ni datos de entrenamiento en detalle.
- Licencia "other" sin texto: no se puede confirmar si el uso comercial esta permitido; ademas, el modelo base Gemma tiene sus propios terminos que se heredan.
- No se declaran idiomas soportados; el comportamiento multilingue es incierto y el sufijo "zhtw" sugiere un posible sesgo hacia chino tradicional no confirmado.
- Riesgo de alucinacion inherente al modelo base; el adaptador no lo mitiga y puede amplificarlo en escenarios de tool calling con funciones inexistentes.
- Entrenado con contexto de 6144 tokens; mas alla de esa longitud el comportamiento no esta validado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base en ninguna tarea.
- El repositorio ocupa 330,6 GB, lo que puede indicar checkpoints intermedios o empaquetado del modelo base; conviene revisar el contenido antes de descargar.
- Requiere cargar el modelo base google/gemma-4-12B-it ademas del adaptador, con el coste de almacenamiento y VRAM asociado.
- Proyecto de investigacion con 0 likes y 16 descargas: sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/LLM-Uncertainty2/gemma4_12B_zhtw_6144_lr1e-6_ep5_64_128_256_turn_v6_no_cot_aug_original_no_base
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Libreria PEFT: https://github.com/huggingface/peft
- Llama-factory: https://github.com/hiyouga/LLaMA-Factory
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
