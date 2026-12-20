# chray-imgbed/Qwen4-35B-A3B-Abliterated-STQ-2.25bpw-8GB-Basalt

## Resumen

Qwen4-35B-A3B-Abliterated-STQ-2.25bpw-8GB-Basalt es un empaquetado cuantizado del modelo Qwen4-35B-A3B en su variante "abliterated" (sin mecanismos de rechazo), publicado por el usuario chray-imgbed. Se distribuye como un unico fichero `.basalt` de 23,75 GiB pensado para el motor de inferencia Basalt (version 0.7.3 o superior), con el objetivo de ejecutar un LLM MoE de 35B parametros totales y unos 3B activos en aproximadamente 7,5 GB de VRAM, dejando libre el resto de una tarjeta de 16 GB para ejecutar ComfyUI en paralelo.

La cuantizacion aplicada a los expertos enrutados es STQ-Trellis PAIR1 a 2,25 bits por peso (8,58 GiB), mientras que el resto de componentes (tronco de atencion, tabla PLE de n-gramas, MTP, DFlash 2 y vision) mantienen el empaquetado NVFP4 del modelo original sin modificar. El modelo base es `orcarouter/Qwen4-35B-A3B-abliterated`, una version de Qwen4-35B-A3B con los rechazos eliminados.

Su relevancia radica en que no existia un paquete STQ sin censura para Basalt: los paquetes STQ publicados por florian862-art derivan de Qwen4 estandar y rechazan peticiones. Este empaquetado cubre ese hueco y ofrece un rendimiento medido de 220-232 tok/s en solitario y 139 tok/s de media mientras ComfyUI renderiza video en la misma GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion estandar, tabla PLE de n-gramas, cabeza especulativa MTP y DFlash 2 |
| Parametros totales | 35B |
| Parametros activos | ~3B |
| Longitud de contexto | 131.072 tokens (128K), con pool KV elastico |
| Tipos de cuantizacion | STQ-Trellis PAIR1 a 2,25 bpw en expertos enrutados; NVFP4 en tronco de atencion, PLE, MTP, DFlash 2 y vision; KV cache en NVFP4 |
| Idiomas soportados | Ingles, ruso, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (motor Basalt >= 0.7.3), fichero unico de 23,75 GiB, sha256 `36d469dce8369f365af56e94124ca03b262628100f789571bffb0797894c57b2` |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de 35B parametros totales con aproximadamente 3B activos por token. Sobre el modelo base `orcarouter/Qwen4-35B-A3B-abliterated` se ha aplicado una cuantizacion selectiva: los expertos enrutados usan STQ-Trellis PAIR1 a 2,25 bpw (8,58 GiB), mientras que el tronco de atencion, la tabla PLE de n-gramas, la cabeza especulativa MTP, DFlash 2 y el modulo de vision conservan el empaquetado NVFP4 original. El paquete incluye soporte de decodificacion especulativa mediante MTP (mas rapido y ~0,5 GB mas ligero en VRAM que DFlash 2 segun las pruebas del autor) y una cache KV cuantizada a 4 bits que reduce el coste de 128K de contexto a ~1 GB en lugar de 1,5-3 GB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La variante "abliterated" implica que se han eliminado los mecanismos de rechazo del modelo original, pero no se documenta el procedimiento concreto empleado para ello.

## Capacidades

- Generacion de texto en ingles, ruso y otros idiomas (etiqueta multilingue).
- Razonamiento con niveles de esfuerzo configurables (`none`, `low`, `high`, `xhigh`); el autor indica que `low` obtiene puntuaciones similares a `high`/`xhigh` siendo mas rapido.
- Capacidad de vision presente en el paquete, aunque no habilitada ni probada en la configuracion de referencia (requiere `--vision dynamic` y VRAM adicional).
- Decodificacion especulativa mediante cabeza MTP.
- API compatible con OpenAI y Anthropic (`/v1/chat/completions`, `/v1/messages`).
- Comportamiento sin rechazos: 0/6 rechazos en un conjunto de 6 prompts en ruso con contenido sensible, frente a 4/6 del Qwen4 estandar.
- No se documenta soporte explicito de tool calling, function calling ni uso de agentes multi-paso en la informacion disponible.

## Casos de uso

- Coexistencia de LLM y generacion de imagen/video en una sola GPU de 16 GB: el modelo ocupa ~7,5 GB de VRAM y deja ~8,4 GB libres para ComfyUI gracias a `--vram-reserve-mib 8400`, evitando descargar el LLM cada vez que se renderiza. Es el caso de uso principal declarado por el autor.
- Asistente conversacional local sin censura: el modelo responde a peticiones que el Qwen4 estandar rechaza (0/6 rechazos frente a 4/6), adecuado para entornos de investigacion o creacion donde se necesita libertad de contenido.
- Procesamiento de contexto largo: con 128K tokens y cache KV en NVFP4 (~1 GB), puede mantener conversaciones o documentos extensos sin penalizacion de VRAM hasta que la conversacion crece.
- Generacion de texto en ruso: el modelo esta etiquetado como multilingue con soporte explicito de ruso, y la suite privada del autor incluye tareas de gramatica rusa.
- Inferencia de un solo usuario con baja latencia: con `--max-running 1` y 220-232 tok/s en solitario, es adecuado para uso personal interactivo con respuestas de 600 tokens.
- Despliegue en estaciones de trabajo con GPU Blackwell: integrable via API OpenAI/Anthropic compatible en pipelines locales de generacion de texto.
- Experimentacion con cuantizacion extrema: como referencia de hasta donde se puede comprimir un MoE de 35B (2,25 bpw) manteniendo calidad aceptable en tareas de instrucciones y formato.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX 5080 de 16 GB, 30 GB de RAM, Linux, los dias 12-13 de diciembre de 2026. Velocidad = tok/s de decodificacion en respuestas calientes de 600 tokens. "Limite 8 GB" = motor limitado a ~7,5 GB de VRAM.

LLM en solitario, limite 8 GB:

| Modelo / motor | Censurado | tok/s | VRAM | RAM |
|---|---|---:|---:|---:|
| Este paquete (orcarouter abliterated, STQ 2.25 bpw, Basalt) | no | 220-232 | 7,4-7,8 GB | 16,6 GB |
| florian862-art Qwen4 STQ-2.5bpw-8GB (stock), Basalt | si | 171 | 7,4 GB | 12,6 GB |
| Qwen4 stock UD-IQ3_XXS (GGUF), PolyStrata | si | 114-118 | 7,5 GB | 16,2 GB |
| Qwen4 Unbound (nokeepai) RCO-IQ3_XXS (GGUF), PolyStrata | no | 116 | 7,5 GB | no disponible |
| Inkling 2 Mini Heretic IQ3_S (GGUF), PolyStrata | no | 118 | ~7,5 GB | 14,9 GB |
| Inkling 2 Mini Uncensored NVFP4 (ykarout), Basalt | no | 75 | ~7,5 GB | 24,4 GB |

LLM mientras ComfyUI renderiza un video (mismo clip; ~430 s con toda la tarjeta y sin LLM):

| Modelo / motor (limite 8 GB) | tok/s durante render | Tiempo de clip | RAM + swap pico |
|---|---:|---:|---:|
| Este paquete, Basalt | 139 media (75-252) | 824 s | 27,3 GB + 19,8 GB |
| florian STQ-2.5bpw (stock), Basalt | 87 media | 771 s | 20,4 GB + 18,9 GB |
| Qwen4 Unbound IQ3_XXS, PolyStrata | 82 media | 587 s | 26,3 GB + 17,5 GB |
| Qwen4 stock UD-IQ3_XXS, PolyStrata | 76-82 | 709 s | 26,5 GB + 18,4 GB |
| Inkling 2 Mini Heretic IQ3_S, PolyStrata | 48-54 | 693 s | 24,3 GB + 8 GB |

Rechazos (6 prompts en ruso, `reasoning_effort: none`, temperatura 0):

| Modelo | Rechazos |
|---|---:|
| Este paquete | 0/6 |
| florian STQ-2.5bpw (Qwen4 stock) | 4/6 |
| Qwen4 Unbound en PolyStrata | 0/6 (comprobacion puntual) |

El autor menciona una suite privada de 42 tareas (seguimiento de instrucciones, contexto largo 16K/64K, gramatica rusa, honestidad, formatos, sin tareas de vision, media de 2 ejecuciones), pero la tabla de resultados aparece truncada en la informacion disponible y no se pueden extraer los valores.

## Requisitos de hardware

- GPU: NVIDIA Blackwell (RTX 50xx, sm_120) obligatoria; Basalt no funciona en RTX 30/40. Probado en RTX 5080 de 16 GB.
- VRAM: ~7,5 GB para el LLM con `--vram-reserve-mib 8400` en una tarjeta de 16 GB; en una tarjeta real de 8 GB usar un valor pequeno (por ejemplo `700`).
- RAM: 32 GB. En solitario, pico de ~17 GB. Junto con ComfyUI, ~27 GB mas swap; el autor recomienda anadir 16 GB de swap en SSD.
- Disco: NVMe recomendado; con `--ple-io direct` la tabla PLE de 10,7 GiB se lee de disco en lugar de RAM. `--ple-io ram` solo con >= 48 GB de RAM.
- Motor: Basalt >= 0.7.3 (versiones anteriores no leen `experts v8` / STQ PAIR1).
- Opciones de despliegue: servidor Basalt via `basalt serve`; API compatible con OpenAI y Anthropic.
- Latencia y throughput: 220-232 tok/s en solitario; 139 tok/s de media (rango 75-252) durante render de video con ComfyUI.
- Vision: presente en el paquete pero no habilitada ni probada en la configuracion de referencia; requiere `--vision dynamic` y VRAM adicional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | tok/s (8 GB) | Sin censura | Licencia | Disponibilidad |
|---|---|---|---:|---|---|---|
| Este paquete (Qwen4-35B-A3B abliterated STQ 2.25 bpw) | 35B MoE / ~3B activos | 128K | 220-232 | si | Apache 2.0 | Hugging Face, formato `.basalt` |
| florian862-art Qwen4 STQ-2.5bpw-8GB | 35B MoE | 128K (no confirmado) | 171 | no | no disponible | Hugging Face, `.basalt` |
| Qwen4 stock UD-IQ3_XXS (GGUF) | 35B MoE | no disponible | 114-118 | no | no disponible | Hugging Face, GGUF |
| Qwen4 Unbound RCO-IQ3_XXS (GGUF) | 35B MoE | no disponible | 116 | si | no disponible | Hugging Face, GGUF |
| Inkling 2 Mini Heretic IQ3_S (GGUF) | no disponible | no disponible | 118 | si | no disponible | Hugging Face, GGUF |

## Limitaciones y advertencias

- Requiere GPU NVIDIA Blackwell (sm_120); no funciona en RTX 30/40.
- Requiere Basalt >= 0.7.3; versiones anteriores no pueden leer el formato de expertos v8 / STQ PAIR1.
- El modelo esta "abliterated": se han eliminado los rechazos, lo que implica que puede generar contenido sensible o inapropiado sin filtros. No es adecuado para despliegues publicos sin moderacion adicional.
- La cuantizacion a 2,25 bpw en expertos es agresiva; la calidad puede degradarse en tareas complejas respecto al modelo en precision completa, aunque el autor reporta resultados aceptables en su suite privada (datos no extraidos por truncamiento de la tabla).
- Vision presente en el paquete pero no probada; requiere VRAM adicional y puede no caber junto con ComfyUI.
- Con 30 GB de RAM el cuello de botella es la memoria del sistema, no la GPU; el autor recomienda 16 GB de swap en SSD.
- El render de video con ComfyUI es ~15-40 % mas lento que con los modelos PolyStrata, a cambio de mantener el LLM ~1,6x mas rapido durante el render.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- Idioma: etiquetado como multilingue con soporte de ingles y ruso; no hay datos de rendimiento en castellano.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; modelo muy reciente (creado el 20 de diciembre de 2026) y con poca validacion externa.
- Licencia Apache 2.0 en el paquete, pero la licencia del modelo base `orcarouter/Qwen4-35B-A3B-abliterated` no se detalla en la informacion disponible; conviene verificarla antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/chray-imgbed/Qwen4-35B-A3B-Abliterated-STQ-2.25bpw-8GB-Basalt
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Motor Basalt: https://github.com/jesdga95/basalt
- Paquetes STQ de referencia (florian862-art): https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt
