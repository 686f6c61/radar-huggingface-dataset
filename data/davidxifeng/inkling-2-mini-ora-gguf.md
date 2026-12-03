# davidxifeng/Inkling-2-Mini-Ora-GGUF

## Resumen

Inkling-2-Mini-Ora-GGUF es un paquete de cuantización GGUF del modelo multimodal Inkling-2-Mini, publicado por el usuario davidxifeng. El modelo base lo desarrolla thinkingmachines y combina un backbone de texto con arquitectura MoE (mezcla de expertos) de tipo "looped", una torre de visión ViT de 23 capas y un drafter de decodificación especulativa denominado DFlash2. El paquete está pensado para ejecutarse tanto en `llama.cpp` estándar como en `kajikiri`, un motor propio del autor orientado a Apple Silicon con Metal 4.

La relevancia de esta ficha radica en que empaqueta en un único directorio los tres artefactos necesarios para un despliegue multimodal completo: el backbone de texto cuantizado a ~2,6 bits por peso (7,87 GiB), el proyector de visión en BF16 sin pérdida (612 MiB) y el drafter especulativo DFlash2 en 4 bits (407 MiB). Esta combinación permite inferencia multimodal con aceleración especulativa en hardware de consumo, algo poco habitual en modelos de esta categoría.

El modelo declara 26B parámetros totales con 3B activos, 128 expertos con Top-8, 24 capas físicas con un núcleo recurrente de 3 pasadas (48 capas lógicas) y un contexto de diseño de 1M tokens. La licencia es Apache 2.0. No se dispone de información sobre los idiomas soportados ni de resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE "looped" (24 capas fisicas, nucleo recurrente 3x = 48 capas logicas) + torre ViT de 23 capas + drafter especulativo DFlash2 |
| Parametros totales | 26B (segun model card); 164.285.696 en safetensors del repo (dato del campo de parametros de HF, probablemente parcial) |
| Parametros activos | 3B (MoE, 128 expertos, Top-8) |
| Longitud de contexto | 1M tokens (diseno declarado) |
| Tipos de cuantizacion | Backbone: mixta Q8_0 / Q6_K / Q5_K / Q4_K / IQ4_XS / IQ3_XXS / IQ2_XXS / IQ2_S / IQ1_M / Q2_0 / NVFP4 (~2,6 bpw); vision: BF16; drafter: 4-bit MLX affine (group_size=64) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto, mmproj de vision y drafter DFlash2 por separado) |

## Arquitectura y entrenamiento

El backbone de texto emplea una arquitectura MoE con 128 expertos y enrutamiento Top-8, organizada en 24 capas fisicas con un nucleo recurrente que se ejecuta tres veces, lo que da lugar a 48 capas logicas efectivas. El modelo admite un numero variable de pasadas de bucle (1 a 5), lo que permite ajustar el coste computacional en inferencia. La torre de vision es un ViT de 23 capas con un merger espacial 2x2, exportado en BF16 sin perdida desde los pesos `model.visual.*` del modelo original. El drafter DFlash2 es una red de 5 capas con bloque 8 que propone tokens para decodificacion especulativa sobre el vocabulario completo de 200.058 entradas, sin truncado de shortlist.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona capacidades de razonamiento y tool-use, y el empaquetado incluye soporte para `reasoning_effort` como parametro de plantilla de chat, pero no se detalla el proceso de alineamiento. La innovacion tecnica destacable es el ecosistema de decodificacion especulativa DFlash2 junto con variantes como LoopCD, LoopSpec y 2DSD, ademas de `shared_kv` con ancho 64.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento configurable mediante `reasoning_effort` (incluye el valor "none").
- Codigo y matematicas: la model card incluye ejemplos de aritmetica ("What is 17 * 23?") y menciona capacidades de razonamiento.
- Vision multimodal: respuesta a preguntas sobre imagenes (VQA) mediante la torre ViT y el proyector `mmproj`.
- Tool calling / function calling: etiquetado como capacidad en los tags del modelo.
- Razonamiento multi-paso y uso como agente: soportado por el modo de razonamiento y el tool-use.
- Decodificacion especulativa integrada mediante DFlash2, con propuesta sobre el vocabulario completo.
- Soporte de LoRA (PEFT / vLLM) con intercambio en caliente via HTTP sin recargar los pesos base.
- Pasadas de bucle variables (1 a 5) para ajustar calidad frente a coste.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistencia multimodal en local: un desarrollador puede enviar una imagen y una pregunta de texto al modelo mediante `llama-mtmd-cli` o `kajikiri run --image`, obteniendo descripciones o respuestas VQA sin salir del equipo. La carga perezosa del proyector de vision hace que las cargas solo de texto no consuman VRAM de vision.
- Generacion de codigo asistida en estaciones de trabajo Apple Silicon: con el backbone a 2,6 bpw (7,87 GiB) y el drafter DFlash2, el modelo cabe en un Mac de 24 GB y alcanza 23,9-25,5 tok/s en decodificacion con `kajikiri`, lo que lo hace viable para autocompletado y refactorizacion interactiva.
- Servidor compatible con OpenAI/Anthropic para prototipos: `kajikiri serve` expone endpoints `/v1/models/load` y un WebUI offline, permitiendo integrar el modelo en aplicaciones existentes que ya hablan la API de OpenAI, con hot-swap de LoRAs en ~175 ms.
- Ajuste fino ligero por dominio: mediante adaptadores LoRA PEFT/vLLM se puede especializar el modelo en un dominio concreto (por ejemplo, atencion al cliente o analisis de documentos) sin reentrenar los 26B parametros, y alternar entre adaptadores en caliente.
- Procesamiento de documentos con contexto largo: el diseno de 1M tokens de contexto permite ingerir manuales, contratos o bases de codigo extensas en una sola pasada, aunque el rendimiento real a esa longitud no esta documentado.
- Razonamiento con coste controlado: el parametro `reasoning_effort` y las pasadas de bucle variables (1 a 5) permiten degradar la calidad de forma controlada para tareas simples (clasificacion, extraccion) y elevarla en tareas complejas (matematicas, planificacion).
- Investigacion en decodificacion especulativa: al incluir el drafter DFlash2 como GGUF independiente y soportar LoopCD, LoopSpec y 2DSD, el paquete sirve como banco de pruebas para estudiar aceleracion especulativa en modelos MoE multimodales.

## Benchmarks y rendimiento

La model card incluye mediciones de throughput en Apple M3 con 24 GB y 100 GB/s de ancho de banda, con `temp=0` y `reasoning_effort="none"`, comparando `llama-cli` y `kajikiri`:

| Motor / modo | Prefill | Decodificacion | Notas |
|---|---:|---:|---|
| `llama-cli` (b12906) baseline | 9,2 tok/s (25 tok) / 93,7 tok/s (323 tok) | 12,5-14,8 tok/s | Backend Metal de referencia |
| `kajikiri run` serial (`--drafter off`) | 46,7 tok/s (23 tok) / 155-164 tok/s (323-743 tok) | 23,9-25,5 tok/s | GEMV con LUT constante y MMA MoE 16x32x32; 1,72x-1,91x frente a `llama-cli` |
| `kajikiri serve` serial (caliente) | 46-55 tok/s (corto) / 168,5 tok/s | no disponible en el extracto | Servidor HTTP |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el backbone de texto ocupa 7,87 GiB, el proyector de vision 612 MiB (cargado de forma perezosa) y el drafter 407 MiB. En total, alrededor de 8,9 GiB en disco; en memoria, el modelo completo ronda los 8-9 GiB mas overhead de contexto KV.
- GPU recomendadas: el paquete esta optimizado para Apple Silicon con Metal 4 (mediciones en M3 de 24 GB). En el ecosistema `llama.cpp` puede ejecutarse en GPUs NVIDIA (A100, H100, RTX 4090) y AMD, aunque no se aportan mediciones para esas plataformas.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090) y en Macs con 16-24 GB de memoria unificada.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-mtmd-cli`), `kajikiri` (run y serve con API compatible OpenAI/Anthropic y WebUI), y presumiblemente otros frontends que lean GGUF estandar. No se menciona soporte de vLLM para el GGUF, aunque si se mencionan adaptadores vLLM LoRA.
- Latencia y throughput: en M3 24 GB, 12,5-14,8 tok/s con `llama-cli` y 23,9-25,5 tok/s con `kajikiri` en decodificacion; prefill de 93,7 tok/s (llama-cli) frente a 155-164 tok/s (kajikiri) con prompts de 323-743 tokens.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. A continuacion se indican las alternativas mas directas por categoria (MoE multimodal de ~26B con licencia permisiva), sin datos de rendimiento:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Inkling-2-Mini (este paquete) | 26B totales / 3B activos | 1M (diseno) | Apache 2.0 | GGUF |
| Qwen2.5-VL-32B | 32B | 128K | Apache 2.0 | safetensors, GGUF |
| Gemma 3 27B | 27B | 128K | Gemma license | safetensors, GGUF |
| Mixtral 8x7B | 46B totales / 13B activos | 32K | Apache 2.0 | safetensors, GGUF |

Los datos de los modelos alternativos son orientativos y no se han verificado contra la informacion proporcionada; consultese cada model card antes de usarlos en produccion.

## Limitaciones y advertencias

- La cuantizacion mixta a ~2,6 bpw degrada la calidad frente al modelo en BF16; no se aportan mediciones de la perdida de rendimiento.
- El contexto de 1M tokens es un diseno declarado; no se documenta el rendimiento real a longitudes largas ni la memoria KV necesaria.
- No se especifican los idiomas soportados, por lo que el comportamiento multilingue es desconocido.
- No hay datos publicados de benchmarks estandar, sesgos conocidos ni tasas de alucinacion.
- El paquete esta optimizado y medido unicamente en Apple Silicon con Metal; el rendimiento en otras plataformas no esta documentado.
- El campo de parametros del repo de Hugging Face (164.285.696) no coincide con los 26B declarados en la model card; conviene verificar el tamano real antes de planificar el despliegue.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las licencias del modelo base thinkingmachines/Inkling-2-Mini y de los repos intermedios (oracomputing, incoai) por si imponen condiciones adicionales.
- El ecosistema `kajikiri` es un motor propio del autor, con menor adopcion que `llama.cpp`; su soporte a largo plazo no esta garantizado.
- El drafter DFlash2 solo se descubre automaticamente en `kajikiri`; en `llama.cpp` la decodificacion especulativa no esta disponible con este paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidxifeng/Inkling-2-Mini-Ora-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizacion intermedia Ora: https://huggingface.co/oracomputing/Inkling-2-Mini-Ora-GGUF
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Motor kajikiri (qwen-image-zig): https://github.com/davidxifeng/qwen-image-zig
- Script de exportacion de companions: https://github.com/davidxifeng/qwen-image-zig/blob/main/tools/export_inkling2_gguf_companions.py
