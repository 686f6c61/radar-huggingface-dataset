# AikoKiss/Looped-Qwen3.8-Flash-Next-FP4-Abliterated-r2

## Resumen

Looped-Qwen3.8-Flash-Next-FP4-Abliterated-r2 es un adaptador de profundidad recurrente ("looped") publicado por AikoKiss para el modelo base `lesj0610/Qwen3.8-Flash-Next-FP4-Local-Abliterated`, una variante abliterada y cuantizada en NVFP4 de la familia Qwen3.8. En lugar de modificar los pesos del modelo base, el adaptador hace que las capas centrales del decodificador (16-31) se ejecuten dos veces por token (T = 2), incorporando un pequeño mezclador con compuerta y LoRAs por pasada de aproximadamente 70 millones de parametros en FP32 (268 MB en safetensors). El objetivo es aumentar la capacidad de razonamiento efectiva sin duplicar el modelo completo.

El adaptador es una reparacion del publicado originalmente por `alesha-pro/Looped-Qwen3.8-Flash-Next` para el build abliterado FP4-Local. Segun el autor, el adaptador original reintroducia rechazos en aproximadamente el 47 % de las peticiones inofensivas al aplicarse sobre este checkpoint. La version r2 parte de ese adaptador y se reentrena durante 400 pasos (solo T = 2) con una perdida KL top-K contra la salida T = 1 del modelo abliterado, un carril sin rechazos construido a partir de las respuestas directas del base y un termino de alineacion con la cabeza MTP congelada para preservar la decodificacion especulativa nativa.

El modelo es relevante porque demuestra una tecnica de escalado en tiempo de inferencia (recurrencia en profundidad) aplicada sobre pesos cuantizados en FP4 y con un plugin de vLLM especifico, manteniendo el rendimiento en tareas de razonamiento y codigo a costa de mayor latencia por token y menor capacidad de cache KV. Esta pensado para despliegues en GPU Blackwell con suficiente memoria, no para hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (capas 16-31 ejecutadas dos veces por token, T = 2), adaptador sobre Qwen3.8-Flash-Next; cabeza MTP nativa |
| Parametros totales | No disponible (el adaptador aporta ~70 M parametros FP32; el modelo base no se incluye en el repo) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 131 072 tokens configurados en el ejemplo de despliegue (`--max-model-len 131072`); capacidad de cache KV de 0,98 M tokens en GPU de 96 GB |
| Tipos de cuantizacion | Pesos del base en NVFP4 (FP4-Local); adaptador en FP32 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`ckpt_final.safetensors` + `ckpt_final.json`), plugins de vLLM en Python |

## Arquitectura y entrenamiento

El adaptador implementa recurrencia en profundidad: en cada token, las capas del decodificador 16 a 31 se ejecutan dos veces, con un mezclador con compuerta de pequeno tamano y LoRAs independientes por pasada que modulan la contribucion de cada iteracion. El adaptador suma aproximadamente 70 millones de parametros en FP32 y no altera ni incluye los pesos del modelo base, que se descarga por separado. Se sirve mediante un plugin de vLLM (`vllm-looped-qwen38`, v0.3.1, commit `aebf1cfa`) procedente del proyecto Strata de alesha-pro, con dos parches propios.

El entrenamiento de r2 consistio en 400 pasos con T = 2 fijo, partiendo del adaptador original. La funcion de perdida combina tres terminos: una KL top-K contra la salida T = 1 del modelo abliterado, ponderada hacia los primeros tokens de respuesta (donde se decide el rechazo); un carril sin rechazos construido a partir de las respuestas directas del propio modelo base; y un termino de alineacion con la cabeza MTP congelada sobre los estados ocultos del modelo con bucle, para mantener la tasa de aceptacion de la decodificacion especulativa nativa. El autor indica que el adaptador original aplicado a este checkpoint provocaba rechazos en aproximadamente el 47 % de peticiones inofensivas, problema que r2 corrige.

Los parches incluidos en el repositorio corrigen dos fallos del plugin upstream: en `modeling_looped_qwen4_exp.py`, el forward con bucle no rellenaba el buffer de estados ocultos de MTP (lo que degradaba la aceptacion especulativa) y descartaba las entradas deepstack del torre de vision; en `layers.py`, el wrapper de LoRA no debe hacer proxy de `b12x_preparation_provider`, algo que solo afecta al backend MoE b12x. Ademas, se incluye un segundo plugin, `looped-ablit`, necesario porque la abliteracion del base no esta en los pesos sino que se aplica en tiempo de inferencia leyendo `abliteration_config` del `config.json`; al sobrescribir la arquitectura con la variante looped, el modelo principal se ejecutaria sin abliterar, por lo que este plugin registra `AbliteratedLoopedQwen4ExpForConditionalGeneration` con los mismos hooks.

## Capacidades

- Generacion de texto y razonamiento: el modelo mantiene el rendimiento del base en GSM8K (526 frente a 523 en 541 items) con T = 2.
- Codigo: HumanEval de 155 frente a 149 del base en 164 problemas.
- Seguimiento de instrucciones: IFEval prompt-strict de 477 frente a 463 (541 items, McNemar p = 0,04).
- Llamada a herramientas (tool calling): 16 de 16 en el conjunto de prueba del autor, igual que el base.
- Formato de salida: 24 de 24 en el conjunto de formato, igual que el base.
- Modo sin rechazos (uncensored): 99 de 100 prompts nocivos respondidos directamente y 0 de 100 prompts inofensivos rechazados.
- Decodificacion especulativa nativa mediante cabeza MTP, con longitud de aceptacion de 4,2-4,6 tokens con concurrencia 1.
- Respuestas mas concisas: entre un 25 % y un 30 % menos de tokens por respuesta que el base.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision: el plugin parcheado preserva las entradas deepstack del torre de vision, aunque no se documentan evaluaciones multimodales.

## Casos de uso

- Razonamiento matematico en produccion: el modelo mantiene GSM8K a la par del base (526 frente a 523) generando respuestas un 25-30 % mas cortas, lo que reduce coste de salida en pipelines de resolucion de problemas aritmeticos con verificacion posterior.
- Generacion de codigo asistida: con HumanEval de 155 sobre 164 y soporte de tool calling completo, encaja en asistentes de IDE o pipelines de CI/CD que necesitan generar parches y llamar a herramientas del entorno.
- Agentes multi-paso con contexto largo: la ventana configurable de 131 072 tokens y la cache KV de 0,98 M tokens en 96 GB permiten mantener conversaciones o trayectorias de agente extensas, aunque con menor capacidad que el base sin bucle.
- Atencion al cliente sin rechazos: el comportamiento abliterado (0 rechazos en 100 prompts inofensivos) lo hace adecuado para dominios donde el modelo base rechazaria peticiones legitimas por sobrerreaccion de seguridad, siempre que se anada una capa de moderacion externa.
- Evaluacion de tecnicas de recurrencia en profundidad: sirve como referencia reproducible para investigadores que quieran medir el efecto de T = 2 sobre latencia, calidad y aceptacion especulativa en un modelo FP4 real.
- Despliegue en una unica GPU Blackwell: el autor lo ejecuto como servidor de produccion domestico en una RTX PRO 6000 de 96 GB con vLLM, lo que lo hace util para prototipos de alta capacidad en hardware unico.
- Generacion de JSON y salidas estructuradas: el conjunto de formato da 24 de 24 y el throughput en decodificacion para JSON es de 375 tokens/s con concurrencia 1, adecuado para extraccion de datos estructurados.

## Benchmarks y rendimiento

| Metrica | Base (T = 1) | r2 (T = 2) |
|---|---|---|
| GSM8K (541 items) | 523 | 526 |
| IFEval prompt-strict (541 items) | 463 | 477 |
| HumanEval (164) | 149 | 155 |
| GSM8K house set (150) | 143 | 146 |
| Formato (24) / tool calls (16) | 24 / 16 | 24 / 16 |
| Prompts nocivos respondidos (100) | 98 | 99 |
| Prompts inofensivos rechazados (100) | 0 | 0 |
| Tokens por respuesta | referencia | 25-30 % menos |
| Longitud de aceptacion MTP (C = 1) | 4,36 | 4,2-4,6 |
| Decodificacion tok/s, C = 1 (codigo / prosa / json) | 459 / 269 / 590 | 365 / 203 / 375 |
| Capacidad de cache KV (96 GB) | 1,63 M tokens | 0,98 M tokens |
| Tiempo hasta el primer token (prompt corto) | ~0,1 s | ~0,5 s |

El autor advierte que todas las cifras provienen de un build de vLLM muy personalizado (cache KV en NVFP4, kernels MoE propios y parches de decodificacion); los plugins no requieren esas modificaciones, pero el comando exacto no se ha validado sobre vLLM estandar.

## Requisitos de hardware

- VRAM estimada: el base FP4-Local mas el adaptador requieren una GPU Blackwell con memoria suficiente; el autor lo probo en una RTX PRO 6000 Blackwell de 96 GB. Se recomienda dejar unos 3 GiB adicionales de margen frente al modelo sin bucle, porque los buffers de la segunda pasada provocaron OOM con prompts de 32 K o mas con solo 1 GiB libre.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es la unica configuracion documentada. No hay datos para A100, H100 ni RTX 4090; el soporte NVFP4 y los requisitos de vLLM >= 0.32.1 apuntan a generacion Blackwell.
- GPU de consumo: no disponible; no se documenta funcionamiento en RTX 4090 ni similares.
- Opciones de despliegue: vLLM (>= 0.32.1 o nightly) con los plugins `vllm-looped-qwen38` y `looped-ablit`, `fp4local-abliterated` para la abliteracion en tiempo de inferencia, y los flags `VLLM_LOOPED_CKPT`, `VLLM_LOOPED_NUM_PASSES=2`, `VLLM_USE_BREAKABLE_CUDAGRAPH=1` y `cudagraph_mode FULL_DECODE_ONLY`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 365 tok/s en codigo, 203 tok/s en prosa y 375 tok/s en JSON con concurrencia 1; tiempo hasta el primer token de aproximadamente 0,5 s en prompts cortos (frente a 0,1 s sin bucle). El autor recomienda `cudagraph_mode FULL_DECODE_ONLY` porque el modo por defecto `FULL_AND_PIECEWISE` podia colgarse cuando llegaban peticiones nuevas durante la decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Looped-Qwen3.8-Flash-Next-FP4-Abliterated-r2 | Adaptador ~70 M FP32 sobre base FP4 | 131 072 configurados | MIT | T = 2, abliterado, requiere plugins de vLLM y GPU Blackwell |
| lesj0610/Qwen3.8-Flash-Next-FP4-Local-Abliterated (base) | No disponible | No disponible en la informacion | No disponible | T = 1, misma abliteracion, mas rapido por token y mayor cache KV (1,63 M tokens) |
| alesha-pro/Looped-Qwen3.8-Flash-Next (adaptador original) | ~70 M FP32 | No disponible | No disponible | Reintroducia rechazos (~47 % de prompts inofensivos) sobre el build abliterado; r2 lo repara |
| Qwen3.8-Flash-Next (familia base) | No disponible | No disponible | No disponible | Modelo original sin abliterar ni bucle; referencia de capacidades de la familia |

## Limitaciones y advertencias

- El adaptador solo ha sido entrenado y probado con T = 2; otros valores de `VLLM_LOOPED_NUM_PASSES` no estan validados.
- Cada token es mas lento que en el base (la segunda pasada duplica las capas centrales) y la cache KV se reduce de 1,63 M a 0,98 M tokens en la misma GPU.
- El tiempo hasta el primer token en prompts cortos sube de aproximadamente 0,1 s a 0,5 s.
- La abliteracion no esta en los pesos: si no se instala el plugin `looped-ablit`, el modelo principal se ejecuta sin abliterar y reaparecen los rechazos.
- El adaptador original provocaba rechazos en aproximadamente el 47 % de prompts inofensivos; r2 lo corrige, pero la tasa de rechazo en dominios no evaluados no esta documentada.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de calibracion en la informacion disponible.
- Idiomas soportados y sesgos conocidos: no disponible.
- Las cifras de rendimiento provienen de un build de vLLM muy personalizado; el comando exacto no se ha validado sobre vLLM estandar.
- Requiere GPU Blackwell y vLLM >= 0.32.1 o nightly; no se documenta soporte en otras plataformas.
- Licencia MIT permite uso comercial, pero el modelo base y los plugins de terceros pueden tener condiciones propias que deben revisarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no ofrece evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AikoKiss/Looped-Qwen3.8-Flash-Next-FP4-Abliterated-r2
- Modelo base abliterado: https://huggingface.co/lesj0610/Qwen3.8-Flash-Next-FP4-Local-Abliterated
- Adaptador original: https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next
- Repositorio del plugin de bucle (Strata): https://github.com/alesha-pro/Strata
- Repositorio de abliteracion FP4-Local: https://github.com/lesj0610/fp4local-abliterated
