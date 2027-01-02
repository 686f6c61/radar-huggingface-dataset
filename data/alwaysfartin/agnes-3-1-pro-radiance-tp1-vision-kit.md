# AlwaysFartin/Agnes-3.1-Pro-Radiance-TP1-Vision-Kit

## Resumen

Agnes-3.1-Pro-Radiance-TP1-Vision-Kit es un kit de configuracion e inferencia, publicado por el usuario AlwaysFartin, para ejecutar el modelo multimodal Agnes-3.1-Pro (desarrollado por Agnes-AI) con capacidad de vision sobre una unica GPU de 16 GiB utilizando el motor de inferencia Radiance 2.14.0 en su version estandar. No redistribuye pesos: el contenedor de pesos lo aloja davetha/Agnes-3.1-Pro-Radiance-IQ3R-V4 (GPTQ IQ3R, con un borrador DFlash2 y la torre de vision completa en bf16, unos 108 GiB en total).

El problema que resuelve es concreto: segun la propia model card, a fecha de 2 de enero de 2027 no existia ninguna build publicada de Agnes-3.1-Pro en Radiance capaz de servir imagenes en una unica tarjeta de consumo con un motor estandar. Este kit cierra esa brecha con mediciones verificadas: arranque en 16,4 s, 15,27 GiB retenidos en tarjeta, ventana de contexto de 327.680 tokens, decodificacion de 39,2 t/s de mediana y vision nativa con imagenes de hasta 2,1 MP por pasada.

El modelo base es un modelo de lenguaje de gran tamano con torre de vision (vision-language), con una ventana entrenada de 262.144 tokens y una arquitectura que el motor identifica como `qwen4exp_fp8`, con planos de expertos cuantizados en IQ3R que se paginan entre memoria de tarjeta y RAM del host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con planos de expertos cuantizados (motor `qwen4exp_fp8`); vision tower bf16 completa; borrador DFlash2 block-7 para decodificacion especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 327.680 tokens configurados (ventana entrenada: 262.144); KV cache de 4,98 GiB en tarjeta a i8 con 14,98 KiB/token |
| Tipos de cuantizacion | GPTQ IQ3R para expertos; bf16 para la torre de vision; KV cache a i8 (variantes i4r e i6r medidas, descartadas) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license (declarada como `license: other` en los tags) |
| Formato de pesos | `.rad` (contenedor Radiance); no redistribuido en este repositorio, descargado de davetha/Agnes-3.1-Pro-Radiance-IQ3R-V4 |

## Arquitectura y entrenamiento

La model card del kit describe el despliegue, no el preentrenamiento. El motor identifica la arquitectura como `qwen4exp_fp8` y señala que el plano de expertos cuantizado en IQ3R pesa 53,15 GiB, de los cuales unos 5 GiB residen en la tarjeta y unos 45 GiB se transmiten desde RAM del host fijada en memoria (pinned). Existe ademas una tabla PLE de n-gramas de 47,68 GiB que se mantiene fijada en RAM del host (`ngram-placement: ram`, +5,7 % de decodificacion frente a disco). La torre de vision, de 856 MiB, se mantiene fijada en RAM del host y activa un plugin nativo de vision estandar.

La innovacion operativa principal es el uso de decodificacion especulativa con el borrador DFlash2 block-7, que aporta un +74 % de decodificacion, pero solo si se instala el plugin parcheado `qwen4exp_fp8.so`, ya que el motor estandar lee taps incorrectos y se queda en un +24 %. El plugin parcheado se obtiene precompilado desde davetha/Agnes-3.1-Pro-Radiance-IQ3R-V4 o se compila en unos dos minutos desde `plugin/stream-mean.diff`. El kit incluye tambien `build/agnes-fetch.sh` y `build/agnes-fixcfg.py` para adaptar la configuracion actual de Agnes-AI (nombres `AgnesPro*`/`agnes_pro*`, posteriores a un renombrado) a los nombres que declara el plugin de Radiance.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO al modelo base.

## Capacidades

- Generacion de texto y razonamiento en un contexto de hasta 262.144 tokens (327.680 configurados en el kit).
- Capacidad de vision nativa: procesamiento de imagenes de hasta 2,1 MP por pasada con la torre de vision completa en bf16.
- Decodificacion especulativa mediante borrador DFlash2 block-7, con un +74 % de decodificacion si se instala el plugin parcheado.
- Servicio de API compatible con Radiance (`RADIANCE_API_KEY` leida de variable de entorno).
- Soporte de plantilla de chat mediante `chat_template.jinja`.
- Aprovechamiento de cache de prefijos: prefill de unas 19,4k t/s en aciertos de cache.
- Ejecucion con cuantizacion IQ3R de expertos y paginacion controlada de memoria entre tarjeta y host.
- No se documenta soporte de tool calling, agentes, audio ni modo de razonamiento explicito; la model card menciona una sesion real de herramientas de ~50k tokens como caso de prueba de la KV cache, pero no describe una capacidad de tool calling del modelo.

## Casos de uso

- Vision sobre tarjeta de consumo: servir un modelo multimodal de gran tamano en una sola GPU RX 9070 XT (15,92 GiB) o equivalente de 16 GiB, procesando imagenes de hasta 2,1 MP por pasada. Es el caso para el que se diseno el kit y el unico documentado con mediciones.
- Procesamiento de documentos largos con imagenes: la ventana de 262.144 tokens permiten combinar texto extenso e imagenes en una misma sesion; el kit verifica con 3 needles al 20, 50 y 90 % de un prompt de 296k tokens sin repeticiones.
- Inferencia de baja latencia en entorno local: con 39,2 t/s de decodificacion y hasta 19,4k t/s de prefill en aciertos de cache, es viable como servicio interactivo local en AMD ROCm.
- Despliegue en contenedor reproducible: el kit incluye Dockerfile, script de arranque y configuracion de groups/seccomp, lo que permite un despliegue reproducible en hosts ROCm sin privilegios completos.
- Evaluacion comparativa de motores: el directorio `bench/` incluye un arnes de benchmark y `docs/BENCHMARKS.md` documenta las mediciones, util para comparar configuraciones de cuantizacion (i4r, i6r, i8) y de colocacion de la tabla n-gramas.
- Servicio multimodal en memoria reducida: la opcion `ngram-placement: disk` (libera 47,68 GiB de RAM del host a cambio de un -5,7 % de decodificacion) admite hosts con menos de ~64 GiB de RAM.

## Benchmarks y rendimiento

Mediciones publicadas en la model card del kit (una RX 9070 XT, 15,92 GiB de VRAM, 124 GiB de RAM del host, Radiance 2.14.0):

| Metrica | Valor |
|---|---|
| Arranque hasta listo | 16,4 s, 15,27 GiB en tarjeta |
| Decodificacion | 39,2 t/s de mediana |
| Prefill | 2,2k t/s en frio; 7,0k t/s en caliente; ~19,4k t/s con aciertos de cache de prefijos |
| Contexto | 327.680 tokens |
| Prueba de aguja (needles) | 3 needles al 20/50/90 % de un prompt de 296k tokens, sin repeticiones |
| Vision | Nativa; torre de 856 MiB fijada en RAM; imagenes de hasta 2,1 MP/pasada |
| Borrador DFlash2 block-7 | +74 % de decodificacion con plugin parcheado (+24 % sin el) |
| KV cache a i8 | 14,98 KiB/token; 4,98 GiB en tarjeta a 327.680 tokens; 4,04 GiB a 262.144 |
| Variantes de KV | `i4r` midio +11 % de decodificacion pero entro en bucle en una sesion real de herramientas de ~50k tokens; `i6r` fue mas lento |
| Colocacion de tabla PLE | RAM: +5,7 % de decodificacion frente a disco |

No se han publicado resultados de benchmarks comparativos tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM: 15,27 GiB retenidos en tarjeta con la configuracion de 327.680 tokens y 15,92 GiB de VRAM disponibles. Con `max-model-len: 262144` la KV cache baja de 4,98 a 4,04 GiB y se recuperan ~1 GiB de VRAM para los expertos, con la misma decodificacion (39,2 t/s, medido).
- RAM del host: 124 GiB en la medicion. La tabla PLE de n-gramas ocupa 47,68 GiB fijados y el plano de expertos en streaming necesita unos 45 GiB desde RAM fijada; la model card situa el umbral practico de RAM del host en ~64 GiB (con `ngram-placement: disk` y `host-pool-mib` a 57344).
- GPU: la unica medicion publicada es sobre AMD RX 9070 XT con ROCm (`/dev/kfd`, `/dev/dri`, grupos render y video, `memlock` ilimitado). No se publican requisitos para NVIDIA.
- Consumer GPU: si cabe en un dispositivo de 16 GiB (RX 9070 XT). Para tarjetas por debajo de 16 GiB la model card indica que es una extrapolacion, no una medicion: el nucleo denso y la KV caben desde unos 12 GiB, pero se pagina mas del plano de expertos y la decodificacion cae muy por debajo de 39 t/s.
- Despliegue: contenedor `stilldeadcode/radiance:2.14.0` con Docker, `--device /dev/kfd --device /dev/dri`, `--security-opt seccomp=unconfined`, `--ulimit memlock=-1`, `--network host`. Requiere montar el plugin parcheado en `/opt/radiance/share/radiance/architectures/qwen4exp_fp8.so`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 16,4 s de arranque, 39,2 t/s de decodificacion, 2,2k/7,0k/19,4k t/s de prefill (frio/caliente/cache de prefijos). La decodificacion esta limitada por PCIe en la configuracion de una tarjeta; la model card indica que una segunda tarjeta en `tp:` es la unica forma de superar ese techo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agnes-3.1-Pro-Radiance-TP1-Vision-Kit (este) | no disponible | 327.680 configurados / 262.144 entrenados | 39,2 t/s decod.; 16,4 s arranque; vision 2,1 MP/pasada | qwen-community-license | Hugging Face (kit; pesos en davetha/Agnes-3.1-Pro-Radiance-IQ3R-V4) |
| Agnes-3.1-Pro (base, Agnes-AI) | no disponible | 262.144 entrenados | no disponible | no disponible | Hugging Face (Agnes-AI/Agnes-3.1-Pro) |
| Agnes-3.1-Pro-Radiance-IQ3R-V4 (davetha) | no disponible (53,15 GiB de expertos IQ3R + tabla PLE de 47,68 GiB) | no disponible | no disponible en esta ficha; es el contenedor de pesos del kit | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con modelos de la misma categoria (mismo tamano o misma tarea) ajenos al ecosistema Agnes.

## Limitaciones y advertencias

- El kit no redistribuye pesos: requiere descargar ~108 GiB desde davetha/Agnes-3.1-Pro-Radiance-IQ3R-V4.
- Sin el plugin parcheado, el motor lee taps incorrectos del borrador y la decodificacion cae a +24 % en lugar de +74 %. La ausencia de la linea `radiance: qwen4exp: DFlash2 taps: mean of the 4 hc sub-streams` en los logs indica que el plugin no esta cargado. La ruta debe ser exactamente `/opt/radiance/share/radiance/architectures/qwen4exp_fp8.so`; no existe `/opt/radiance/plugin/`.
- La ventana configurada de 327.680 tokens es un slot de prefijo por encima de la ventana entrenada de 262.144; la model card recomienda 262.144 como opcion segura si se quiere recuperar VRAM.
- La KV cache en `i4r` entro en bucle en una sesion real de herramientas de ~50k tokens; no se recomienda.
- La ejecucion por debajo de 16 GiB de VRAM o por debajo de ~64 GiB de RAM del host es extrapolacion, no medicion, y la decodificacion cae al paginar el plano de expertos.
- Solo se ha medido en una RX 9070 XT con ROCm; no hay mediciones en GPUs NVIDIA.
- La licencia declarada es `qwen-community-license` con `license: other` en los tags del repositorio; no se han encontrado en la informacion disponible los terminos exactos de uso comercial, por lo que debe revisarse el fichero LICENSE antes de uso en produccion.
- No se documentan idiomas soportados, sesgos, riesgo de alucinacion ni resultados de benchmarks academicos; deben considerarse no disponibles.
- La model card no describe soporte de tool calling ni de agentes, aunque menciona que la sesion de verificacion fue una sesion de herramientas.
- Ripgrep de configuración: si se utiliza `build/agnes-fixcfg.py`, hay que revisar el renombrado `AgnesPro*`/`agnes_pro*` de Agnes-AI, ya que los scripts de davetha pueden fallar con las versiones actuales.

## Enlaces

- Hugging Face (este kit): https://huggingface.co/AlwaysFartin/Agnes-3.1-Pro-Radiance-TP1-Vision-Kit
- Contenedor de pesos IQ3R + DFlash2: https://huggingface.co/davetha/Agnes-3.1-Pro-Radiance-IQ3R-V4
- Modelo base (Agnes-AI): https://huggingface.co/Agnes-AI/Agnes-3.1-Pro
- Repositorio de Radiance (Codeberg): https://codeberg.org/StillDeadcode/radiance
- Imagen Docker del motor: `stilldeadcode/radiance:2.14.0`
