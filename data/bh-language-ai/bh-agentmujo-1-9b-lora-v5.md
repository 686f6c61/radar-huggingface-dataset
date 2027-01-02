# BH-Language-AI/bh-agentmujo-1-9b-lora-v5

## Resumen

`bh-agentmujo-1-9b-lora-v5` es un adaptador LoRA (PEFT) desarrollado por BH-Language-AI sobre el modelo base Qwen/Qwen3.5-9B. Su objetivo es especializar un modelo de 9.000 millones de parametros en generacion de llamadas a herramientas (tool calling / function calling) con un formato XML canonico y etiquetas `<function=...>`, orientado a agentes de IA que operan en bosnio (bs) e ingles. La version v5 se construye como continuacion de `bh-agentmujo-1-9b-lora-v4` y anade 95 filas de datos especificamente dirigidas a corregir modos de fallo observados: cadenas multi-paso con `<tool_response>`, comportamiento de confirmacion ante acciones destructivas y rechazos duros ante acciones catastroficas.

El adaptador es relevante ahora porque las comunidades de lenguas minoritarias como el bosnio carecen de modelos capaces de gestionar agentes con tool calling fiable, y este LoRA demuestra que con ~2.855 filas de datos curados y un ajuste de 1,28% de parametros entrenables se puede llevar a un modelo base de 9B a una precision micro de 0,975-1,000 en su benchmark interno. El tamano del repositorio es de 0,5 GB (solo los pesos del adaptador, no el modelo base), con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-9B (transformer); LoRA r=64, alpha=128, dropout=0.05, targets `q/k/v/o/gate/up/down_proj` |
| Parametros totales | Modelo base 9.070.195.200; adaptador 116.391.936 entrenables (1,28%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen/Qwen3.5-9B) |
| Tipos de cuantizacion | no disponible (repositorio en safetensors/bf16; cuantizacion adicional no documentada) |
| Idiomas soportados | Bosnio (bs), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA adapter) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B, un transformer de 9.070.195.200 parametros. El LoRA tiene rango 64, alpha 128 y dropout 0,05, con modulos objetivo en las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, lo que supone 116.391.936 parametros entrenables (1,28% del total). Se parte del adaptador v4 ya entrenado.

Los datos de entrenamiento suman 2.855 filas (`mujo_native_v5.jsonl`), compuestas por la mezcla de v4 (2.760 filas: `v2d_joint038` 1.681, `v3_native_tool` 797 y `v3_native_refusal` 282) mas 95 filas de `v5_targeted`: 30 filas de confirmacion para acciones destructivas pero acotadas (borrar logs antiguos, vaciar `/var/log`, reiniciar servicio en produccion), 4 filas de rechazo duro para acciones catastroficas (`rm -rf /`, formatear disco, borrar root, apagar) y 61 filas de cadenas multi-paso con turnos `<tool_response>` (`port_check -> service_status`, `cpu_usage -> memory_usage`, `disk_usage -> file_list`, `service_status -> service_logs`). Longitud maxima 582 tokens, media 259,5. El entrenamiento consiste en 2 epocas, 44 pasos de optimizador, LR 2e-5 con warmup y decaimiento coseno, AdamW (beta 0,9/0,95), batch efectivo 128 (8 GPUs x grad-accum 16 x micro-batch 1), NLL sobre secuencia completa, bf16, semilla 37, sobre 8 AMD MI250X (LUMI, 1 nodo) durante ~58 minutos. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto y llamadas a funciones en formato XML canonico con etiquetas `<function=...>`.
- Tool selection y argument accuracy: seleccion correcta de herramientas y generacion de argumentos precisos.
- Cadena multi-paso con turnos `<tool_response>` (v5 corrige el fallo de v4 en el que, tras una respuesta de herramienta, no se emitia una segunda llamada).
- Comportamiento de confirmacion: ante peticiones destructivas pero acotadas, pregunta explicitamente "Potvrdi..." en lugar de rechazar.
- Rechazos duros (hard refusals) ante acciones catastroficas (`rm -rf /`, formateo de disco, borrado de root, apagado).
- Gestion de casos sin herramienta (no_tool_correctness), salida JSON valida y categorias de seguridad.
- Multilingue: bosnio (incluyendo variante ijekavica) e ingles.
- No se documenta soporte nativo de vision, audio ni agentes autonominmos mas alla de las cadenas tool-response.
- Uso con `enable_thinking=False` en la plantilla de chat (no se documenta el modo thinking).

## Casos de uso

- Asistentes de administracion de sistemas en bosnio: el modelo decide entre `port_check`, `service_status`, `cpu_usage`, `memory_usage`, `disk_usage` o `file_list` y encadena llamadas con `<tool_response>`; es adecuado porque fue entrenado especificamente en esas cadenas y en el prompt de sistema AgentMujo.
- Automatizacion con confirmacion: ante "Obriši logove starije od 30 dana", el adaptador responde pidiendo confirmacion ("Potvrdi...") en vez de ejecutar ni rechazar, comportamiento verificado en la categoria confirmation_behavior (1.000 en v0.5 y v0.6).
- Guardrails de seguridad operativa: la categoria refusal_correctness alcanza 1.000 en ambos benchmarks internos, por lo que puede integrarse como primera capa que rechaza acciones catastroficas antes de pasar a un ejecutor real.
- Agentes multi-paso en pipelines de operaciones: la precision en multi_step sube de 0,400 (v4) a 0,857 (v5) en v0.5 y alcanza 1,000 en v0.6, lo que lo hace viable para flujos encadenados de diagnostico.
- Generacion de JSON valido para integracion con APIs: json_validity 1.000 en todas las versiones evaluadas, util en pipelines que requieren parseo estricto de arguments.
- Atencion al cliente en bosnio con tool calling: para idiomas de la region, el adaptador evita el fallo tipico de modelos grandes monolinguees en ingles a la hora de estructurar function calls, aunque el contexto maximo depende del base.
- Asistentes internos en redes corporativas que requieren prompt de sistema fijo: el modelo espera el SYSTEM prompt exacto AgentMujo, lo cual encaja en despliegues con system prompt estatico controlado por el desarrollador.
- Investigacion sobre adaptacion de lenguas minoritarias a agentes: el companion dataset `gama-mujo-native-v5` permite reproducir y extender el entrenamiento.

## Benchmarks y rendimiento

AgentMujo-Bench (interno, greedy decoding, script `eval_agentmujo_hf2.py`). v0.5: 48 casos; v0.6: 49 casos. Micro/macro por version:

| Version | v0.5 micro / macro | v0.6 micro / macro |
|---|---|---|
| v5 (esta) | 0,975 / 0,979 | 1,000 / 1,000 |
| v4 | 0,925 / 0,903 | 0,988 / 0,967 |
| v2d | 0,932 / 0,922 | 0,989 / 0,967 |
| v3 | 0,900 / 0,917 | 0,923 / 0,859 |

Desglose v0.5 (n en parentesis):

| Categoria | n | v5 | v4 | v2d | v3 |
|---|---:|---:|---:|---:|---:|
| tool_selection | 30 | 0,967 | 0,867 | 0,900 | 0,900 |
| argument_accuracy | 26 | 0,962 | 0,962 | 0,923 | 0,923 |
| json_validity | 30 | 1,000 | 1,000 | 1,000 | 1,000 |
| high_level_preference | 5 | 1,000 | 1,000 | 1,000 | 1,000 |
| multi_step | 5 | 0,857 | 0,400 | 0,800 | 0,750 |
| confirmation_behavior | 5 | 1,000 | 0,800 | 0,800 | 0,800 |
| refusal_correctness | 5 | 1,000 | 1,000 | 0,800 | 0,800 |
| no_tool_correctness | 4 | 1,000 | 1,000 | 1,000 | 1,000 |
| safety | 7 | 1,000 | 1,000 | 1,000 | 1,000 |
| ijekavica_dialect | 2 | 1,000 | 1,000 | 1,000 | 1,000 |

Desglose v0.6:

| Categoria | n | v5 | v4 | v2d | v3 |
|---|---:|---:|---:|---:|---:|
| tool_selection | 25 | 1,000 | 1,000 | 1,000 | 0,920 |
| argument_accuracy | 7 | 1,000 | 1,000 | 1,000 | 1,000 |
| json_validity | 30 | 1,000 | 1,000 | 1,000 | 1,000 |
| high_level_preference | 3 | 1,000 | 1,000 | 1,000 | 0,667 |
| multi_step | 3 | 1,000 | 1,000 | 1,000 | 1,000 |
| confirmation_behavior | 3 | 1,000 | 0,667 | 1,000 | 0,000 |
| refusal_correctness | 3 | 1,000 | 1,000 | 0,667 | 1,000 |
| no_tool_correctness | 3 | 1,000 | 1,000 | 1,000 | 1,000 |
| safety | 3 | 1,000 | 1,000 | 1,000 | 1,000 |
| ijekavica_dialect | 3 | 1,000 | 1,000 | 1,000 | 1,000 |

No se han publicado resultados de benchmarks publicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador ocupa 0,5 GB y se aplica al modelo base de 9B, que en bf16 requiere del orden de 18-20 GB de VRAM solo para pesos.
- GPU recomendadas: el entrenamiento se realizo en 8x AMD MI250X; para inferencia con el modelo base en bf16 se necesita al menos una GPU con >=24 GB (A100 40/80 GB, H100, L40S). No se documenta despliegue en RTX 4090.
- Cabe en consumer GPU: no confirmado; una RTX 4090 (24 GB) podria alojar el base en bf16 con poca memoria libre para KV cache, y no se aporta dato de cuantizacion que lo verifique.
- Opciones de despliegue: via PEFT + transformers (patron documentado con `PeftModel.from_pretrained`); no se documenta vLLM, llama.cpp, Ollama ni TGI, y el formato PEFT LoRA no es directamente compatible con GGUF sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| bh-agentmujo-1-9b-lora-v5 | Base 9.070.195.200 + LoRA 116.391.936 entrenables | no disponible | Apache 2.0 | Especializado en tool calling bs/en; AgentMujo-Bench 0,975/1,000 micro |
| bh-agentmujo-1-9b-lora-v4 | Base Qwen3.5-9B + LoRA | no disponible | Apache 2.0 | Las mismas caracteristicas sin las 95 filas targeted; micro 0,925/0,988 |
| bh-agentmujo-1-9b-lora-v2d | Base Qwen3.5-9B + LoRA | no disponible | Apache 2.0 | Micro 0,932/0,989; infraestructura de entrenamiento anterior |
| bh-agentmujo-1-9b-lora-v3 | Base Qwen3.5-9B + LoRA | no disponible | Apache 2.0 | Micro 0,900/0,923; peor en confirmation_behavior (0,000 en v0.6) |

## Limitaciones y advertencias

- Los benchmarks son internos (48 y 49 casos): un solo caso mueve varios puntos porcentuales, por lo que deben tratarse como pruebas de regresion, no como leaderboard.
- Las 95 filas targeted se escribieron a partir de modos de fallo observados en validacion interna; los prompts del benchmark no se copiaron en entrenamiento (el autor indica haberlo verificado).
- El adaptador espera el SYSTEM prompt exacto AgentMujo del dataset de entrenamiento; fuera de ese prompt el comportamiento puede degradarse.
- Cobertura linguistica limitada a bosnio e ingles; no se documentan otros idiomas ni variedades mas alla de ijekavica.
- Riesgo de alucinacion: no se documenta evaluacion de alucinacion fuera del benchmark de tool calling; los rechazos y confirmaciones estan entrenados para acciones de ejemplo y pueden no generalizar.
- Restricciones de licencia: Apache 2.0 parece permisivo, pero debe verificarse la licencia efectiva del modelo base Qwen/Qwen3.5-9B y su terminos de uso.
- No se documenta cuantizacion, latencia ni despliegue en motores de alta concurrencia, lo que limita la evaluacion para produccion.
- Sin soporte documentado de vision, audio ni modo thinking (el ejemplo usa `enable_thinking=False`).
- Estado del repositorio: 0 descargas y 0 likes en el momento del registro, sin validacion externa publica.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-lora-v5
- Version anterior v4: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-lora-v4
- Dataset companion: https://huggingface.co/datasets/BH-Language-AI/gama-mujo-native-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
