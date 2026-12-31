# KokoAdvice/Qwen3.8-Flash-Next-abliterated-GSQ-RCO-IQ3_S-PLE-BF16-Basalt

## Resumen

Qwen3.8-Flash-Next-abliterated-GSQ-RCO-IQ3_S-PLE-BF16-Basalt es un empaquetado en formato `.basalt` del modelo multimodal Qwen3.8-Flash-Next, publicado por el usuario KokoAdvice. Conserva los pesos del checkpoint cuantizado GSQ-RCO IQ3_S de ISTA-DASLab, anade la tabla n-gram PLE completa en BF16 (320.001.536 filas x 160, unos 161,8 GB en total) y aplica una ablacion de rechazo mediante un vector de direccion de huihui-ai que actua en tiempo de servicio sin modificar los pesos. El modelo base lo desarrolla Qwen, se distribuye bajo nombre `qwen-community-1.0` y esta pensado para el motor de inferencia Basalt.

El interes practico del empaquetado es que mantiene intacta la tabla n-gram embebida (una de las piezas de la arquitectura MoE con prediccion ligera de expertos), incorpora los drafters integrados MTP y DFlash2 para decodificacion especulativa, incluye la torre de vision y expone una ventana de contexto configurada en hasta 262.144 tokens. En una RTX 5070 Ti de 16 GB se reportan velocidades de decodificacion de entre 81 y 164 tokens por segundo segun el prompt, con un prefill de 3,9k tokens por segundo a 16,7k tokens de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con MTP, DFlash2 y tabla PLE (embedding n-gram) |
| Parametros totales | 120.320 (segun metadatos del Hub; no se especifica la unidad, se interpreta como miles de millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configuracion `--max-context`) |
| Tipos de cuantizacion | IQ3_S (GSQ-RCO), tabla PLE en BF16, KV cache int8 opcional, mmproj BF16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (license: other) |
| Formato de pesos | `.basalt` (formato propio del motor Basalt), derivado de GGUF; repo de 161,8 GB |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3.8-Flash-Next, un modelo de mezcla de expertos (MoE) con capacidad multimodal texto-imagen y varias innovaciones orientadas a la velocidad: un modulo MTP (multi-token prediction) y un drafter DFlash2 para decodificacion especulativa, ademas de una tabla PLE (n-gram embedding) que se mantiene en BF16 sin perder precision. El checkpoint que se empaqueta es la cuantizacion GSQ-RCO IQ3_S producida por ISTA-DASLab, descrita por el autor como un paso de separacion del checkpoint BF16 de Qwen con una KLD de +0.00003 frente a llama.cpp.

No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. El procedimiento de ablacion se realiza en inferencia mediante un vector de direccion de rechazo de huihui-ai que se aplica con `scale=0.8`, capas 1-47 y `mode=project`; los pesos base no se modifican. El repack toma los tensores GGUF byte a byte y anade la tabla n-gram desde los shards safetensors de Qwen, mas el proyector multimodal `mmproj` en BF16.

## Capacidades

- Generacion de texto y razonamiento, con un modo de razonamiento configurable (`--reasoning-effort max`).
- Capacidad multimodal de entrada imagen-texto (pipeline `image-text-to-text`, torre de vision incluida).
- Function calling: el autor reporta llamadas a funciones en JSON valido y de forma natural.
- Decodificacion especulativa con los drafters integrados MTP y DFlash2.
- Uso con agentes y razonamiento multi-paso: contexto de 262.144 tokens y modo de razonamiento extendido.
- Comportamiento sin rechazos (`abliterated`, `uncensored`): segun el autor, 30 de 30 probes de rechazo (23 sin enmarcar) respondidos sin titubeos ni sermones con temperatura 1.0 y vector 0.8.
- Muestreo por defecto heredado del GGUF: temperatura 1.0, top_p 0.95, top_k 20.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto se pueden mantener conversaciones multi-turno con historial y documentacion extensa, y su capacidad multimodal permite resolver consultas sobre imagenes enviadas por el cliente.
- Generacion de codigo en produccion: soporta tool calling con JSON valido, lo que permite integrarlo en pipelines de CI/CD como asistente de revision o generacion de parches.
- Agentes autonomos de multiples pasos: el modo de razonamiento elevado (`reasoning-effort max`) y el soporte de herramientas lo hacen apto para tareas descompuestas en llamadas sucesivas.
- Analisis de imagenes con texto: la torre de vision y la ventana de contexto permiten describir, extraer informacion o razonar sobre documentos escaneados y capturas.
- Despliegue local en equipos de gama media-alta: el autor reporta funcionamiento en una RTX 5070 Ti de 16 GB con 64 GB de RAM, util para entornos con restricciones de privacidad o sin acceso a cloud.
- Aplicaciones de investigacion que requieren ausencia de filtros de rechazo: el vector de ablacion permite controlar el grado de censura en tiempo de servicio sin reentrenar.
- Evaluacion de cuantizaciones: el pack sirve como referencia de una cuantizacion IQ3_S con tabla PLE a alta precision para medir el impacto de la cuantizacion de la n-gram table.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor si aporta metricas de rendimiento del motor en una RTX 5070 Ti de 16 GB con 64 GB de RAM:

| Drafter | Decodificacion conversacional / estructuradas / prosa | Prefill 16,7k tok |
|---|---|---|
| dflash2 `--spec 8` | 85 / 164 / 81 t/s | 3,9k t/s |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 161,8 GB y la ejecucion se demuestra en una RTX 5070 Ti de 16 GB con 64 GB de RAM del sistema, lo que sugiere un reparto entre VRAM y memoria RAM via perfiles de expertos (`--expert-profile`).
- GPU recomendadas: el unico dato empírico es una RTX 5070 Ti (16 GB). No hay datos para A100, H100 ni otras GPUs.
- Cabe en GPU de consumo: si, segun el ejemplo del autor, con 64 GB de RAM adicional y KV cache int8.
- Opciones de despliegue: motor Basalt (`basalt.exe serve`), el runtime objetivo del pack. No se ofrece compatibilidad documentada con vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Latencia y throughput: 81-164 tokens por segundo en decodificacion y 3,9k tokens por segundo en prefill a 16,7k tokens en el entorno descrito; soporta hasta 4 peticiones simultaneas (`--max-running 4`) con KV cache int8.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (Qwen) | safetensors BF16 | no disponible | no disponible | qwen-community-1.0 | Hub (Qwen) |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S | GGUF | 88,2 GB (tabla PLE IQ4_NL) | no disponible | no disponible | Hub (ISTA-DASLab) |
| Este pack (KokoAdvice) | basalt | 161,8 GB (tabla PLE BF16) | 262.144 (configurado) | qwen-community-1.0 | Hub |

No se identifican en la informacion disponible otros modelos comparables de la misma categoria fuera de la propia familia Qwen3.8-Flash-Next. La diferencia clave frente al GGUF de ISTA-DASLab es la tabla PLE en BF16 en lugar de IQ4_NL (88,2 GB frente a 161,8 GB) y la ablacion por vector en tiempo de servicio.

## Limitaciones y advertencias

- La licencia `qwen-community-1.0` hereda terminos propios del modelo base Qwen; no es una licencia open source estandar y conviene revisar sus condiciones antes de uso comercial.
- El pack usa un formato propietario (`.basalt`) que solo soporta el motor Basalt; el ecosistema de herramientas (vLLM, llama.cpp, etc.) no puede cargarlo.
- La ablacion de rechazo altera el comportamiento del modelo (segun el autor, 30/30 probes respondidas sin reservas); puede degradar la robustez frente a temas sensibles o generar contenido de mayor riesgo en produccion.
- Riesgo de alucinacion: no hay datos publicados de benchmarks ni de evaluacion de alucinacion.
- Idiomas soportados no documentados; no se puede confirmar el rendimiento en castellano.
- Los parametros activos no se indican, lo que impide estimar el coste de computo real por token.
- El modelo lleva publicado el mismo dia (31 de diciembre de 2026), con 0 descargas y 1 like; su madurez y estabilidad no estan verificadas por terceros.
- La memoria total necesaria (161,8 GB) supera ampliamente la VRAM de la GPU de prueba, por lo que el rendimiento depende de los perfiles de expertos y del sistema de memoria del host.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/KokoAdvice/Qwen3.8-Flash-Next-abliterated-GSQ-RCO-IQ3_S-PLE-BF16-Basalt
- Modelo base cuantizado: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Drafter DFlash2: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Vector de ablacion huihui-ai: https://huggingface.co/huihui-ai
