# EliovpAI/Qwen4-35B-A3B-W3A8-Paiton-RDNA4

## Resumen

Qwen4-35B-A3B-W3A8-Paiton-RDNA4 es una cuantizacion de 3 bits en pesos (y 8 bits en activaciones/otras matrices) del modelo MoE Qwen4-35B-A3B de Qwen, publicada por EliovpAI. Su objetivo es servir el modelo completo en una unica GPU AMD Radeon AI PRO R9700 de 32 GB mediante vLLM 0.29 con el plugin Paiton y kernels HIP propios. Es, segun la model card, la variante mas rapida de las dos publicadas y la opcion por defecto de la imagen de release.

El modelo base es un MoE de 35.000 millones de parametros totales con 3.000 millones activos (segun el identificador), lo que permite un coste de decodificacion bajo por token. La cuantizacion reduce el repositorio a 41,2 GB y la cache KV a cientos de miles de tokens, habilitando contextos de hasta 499.712 tokens por peticion sin RAM del host. El rendimiento declarado en una R9700 a 300 W es de 369 tok/s en decodificacion ponderada con una peticion y 843 tok/s con ocho peticiones concurrentes.

Su relevancia practica es que demuestra inferencia de un MoE grande con contexto muy largo en hardware RDNA4 de consumo profesional, algo que en vLLM estandar no es posible porque estos pesos requieren el runtime Paiton.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen4_moe`); detalles internos no disponibles |
| Parametros totales | 35.000 millones (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | 3.000 millones (segun nombre del modelo base) |
| Longitud de contexto | 499.712 tokens por peticion; cache KV total de 766.365 tokens (902.876 con `--exact-prefill`); hasta 1.046.528 tokens por peticion con `--kv-host auto` |
| Tipos de cuantizacion | Pesos de expertos en 3 bits (grupo de escala de 64 pesos; proyecciones down de capas 20-39 en 4 bits, ~3,29 bits por peso de experto); atencion, experto compartido y demas pesos densos en FP8 e4m3 con una escala por fila |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (41,2 GB), libreria `paiton` |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos. Esta publicacion no aporta informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO), solo sobre el proceso de cuantizacion.

La cuantizacion es mixta: los expertos enrutados usan codigos de 3 bits con grupos de escala de 64 pesos, salvo las proyecciones down de las capas 20 a 39, que se mantienen en 4 bits, dando una media de unos 3,29 bits por peso de experto. La atencion, el experto compartido y el resto de matrices densas se almacenan en FP8 e4m3 con una escala por fila. La fidelidad declarada frente al modelo de 16 bits es de KL 0,0593 [0,0537, 0,0652] (el modelo de 16 bits contra si mismo da 0,0142) y un 90,65 % de coincidencia en el token top-1. Incluye un drafter de decodificacion especulativa (Paiton-Q4-35B-Draft) activado por defecto, pensado para 7 borradores por paso, y soporte opcional de vision con `--vision`.

## Capacidades

- Generacion de texto conversacional y de prosa en modo estandar.
- Modo de razonamiento opcional mediante etiquetas think, activado por peticion con `"chat_template_kwargs": {"enable_thinking": true}`.
- Generacion de codigo y edicion de ficheros, evaluados en BetterBench (pesos: codigo 30 %, razonamiento 20 %, prosa 15 %, JSON 15 %, edicion de ficheros 10 %, resumen 10 %).
- Salida estructurada en JSON.
- Capacidad multimodal de vision opcional, con procesador de imagenes incluido en el repositorio y arranque con `--vision`.
- Contexto muy largo: hasta 499.712 tokens por peticion por defecto y hasta 1.046.528 tokens con `--kv-host auto` y cache KV de 3 bits.
- Servidor compatible con la API de OpenAI en el puerto 8000 (nombre de modelo `qwen4`).
- Soporte de tool calling y agentes: no disponible de forma explicita en la informacion.

## Casos de uso

- Analisis de repositorios completos: con 499.712 tokens de contexto por peticion el modelo puede ingerir bases de codigo enteras y responder preguntas sobre ellas sin trocear, leyendo prompts de 47.027 tokens a 13.996 tok/s.
- Servicio de chat concurrente en una sola GPU: con 843 tok/s totales a ocho peticiones simultaneas y 581 tok/s a cuatro, es adecuado para un backend de atencion a usuarios con varias sesiones abiertas en una R9700.
- Edicion de ficheros asistida en pipelines de desarrollo: el modelo se evalua especificamente en edicion de ficheros (10 % del score de BetterBench), por lo que encaja en herramientas de refactorizacion y parcheo automatico.
- Generacion de JSON estructurado para integraciones: la categoria JSON pesa un 15 % en el benchmark declarado, lo que lo hace util para extraccion de datos y respuestas de API con esquema fijo.
- Resumen de documentos extensos: con cache KV de hasta 902.876 tokens y lectura de prompts largos a mas de 12.000 tok/s, permite resumir contratos, informes o hilos largos en una pasada.
- Razonamiento con modo think bajo demanda: activando `enable_thinking` solo en las peticiones que lo requieren se mantiene la latencia baja en el trafico normal y se reserva el razonamiento extendido para tareas complejas.
- Procesamiento de imagenes con `--vision`: el modelo acepta imagenes con el procesador incluido, util para extraccion de informacion de capturas o documentos escaneados, a costa de reducir la cache KV a 683.429 tokens.

## Benchmarks y rendimiento

Resultados declarados en una AMD Radeon AI PRO R9700 (32 GB) a 300 W, imagen r2.4, BetterBench 26.12.1.1, muestreo por defecto (temperatura 0,7, top-p 0,95, top-k 20), thinking desactivado y drafter activado:

| Metrica | Valor |
|---|---|
| Decodificacion ponderada, 1 peticion | 369 tok/s |
| Total con 1 / 2 / 4 / 8 peticiones | 302 / 428 / 581 / 843 tok/s |
| Lectura de prompt a 1.527 / 5.905 / 11.813 / 23.560 / 47.027 tokens | 12.162 / 14.007 / 14.084 / 14.273 / 13.996 tok/s |
| Primer token a profundidad de 512 tokens (435 de prompt) | 63,2 ms |
| Decodificacion en prosa | 185 tok/s |
| KL frente al modelo de 16 bits (r2.2, ruta exacta) | 0,0593 [0,0537, 0,0652] |
| Coincidencia de token top-1 con el modelo de 16 bits | 90,65 % |

Comparativa declarada frente a dos motores alternativos en la misma tarjeta:

| Metrica | r2.4 3-bit | Motor A | Motor B |
|---|---|---|---|
| Decodificacion ponderada, 1 peticion (tok/s) | 369 | 309 | 312 |
| Total con 2 / 4 / 8 peticiones (tok/s) | 428 / 581 / 843 | 278 / 275 / 276 | 393 / 535 / 536 |
| Lectura de prompt a 2K / 32K / 64K (tok/s) | 12.162 / 14.273 / 13.996 | 9.508 / 13.010 / 12.851 | 10.837 / 9.683 / 9.601 |
| Decodificacion en prosa (tok/s) | 185 | 188 | 179 |
| Primer token a 512 tokens (ms) | 63,2 | 92,1 | 60,1 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: los pesos ocupan 41,2 GB en disco; la model card indica que estan pensados para una unica AMD Radeon AI PRO R9700 de 32 GB, por lo que el peso efectivo en memoria debe caber en ese limite (no se detalla el desglose).
- GPU recomendada: AMD Radeon AI PRO R9700 (RDNA4, 32 GB) a 300 W, unica configuracion medida.
- Compatibilidad con GPU de consumo: no disponible; el runtime esta orientado a ROCm y RDNA4.
- Opciones de despliegue: exclusivamente vLLM 0.29 con el plugin Paiton y kernels HIP propios; los pesos no cargan en vLLM estandar. Arranque con `bash models/Qwen4-35B-A3B/run-qwen4-35b.sh` desde el repositorio paiton-vllm-plugin.
- Latencia y throughput: primer token de 63,2 ms a 512 tokens de profundidad; 369 tok/s en decodificacion ponderada con una peticion; 843 tok/s totales con ocho peticiones.
- Cache KV: 766.365 tokens en total (fp8 QSA pages), 902.876 con `--exact-prefill` y 683.429 (782.988 con `--exact-prefill`) con `--vision`. La opcion `--kv-host auto` (desde r2.5) mantiene una cache KV de 3 bits en las capas de atencion y alcanza 2.192.889 tokens, permitiendo 1.046.528 tokens por peticion sin RAM del host; esa cache es con perdida (KL 0,0677 frente a 0,0595 de la ruta exacta).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W3A8-Paiton-RDNA4 | 35B totales / 3B activos, cuantizado a ~3,29 bits | 499.712 tokens por peticion (hasta 1.046.528 con `--kv-host auto`) | 369 tok/s decodificacion ponderada en R9700 | Apache 2.0 | Hugging Face, requiere runtime Paiton |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos, 16 bits | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Motor A (no identificado en la informacion) | No disponible | No disponible | 309 tok/s decodificacion ponderada; maximo 1 peticion simultanea | No disponible | No disponible |
| Motor B (no identificado en la informacion) | No disponible | No disponible | 312 tok/s decodificacion ponderada; maximo 4 peticiones simultaneas | No disponible | No disponible |

## Limitaciones y advertencias

- Los pesos solo cargan con el runtime Paiton y vLLM 0.29 con kernels HIP; no funcionan en vLLM estandar ni, presumiblemente, en llama.cpp, Ollama o TGI.
- Solo se han medido en una AMD Radeon AI PRO R9700; no hay datos de rendimiento en otras GPU.
- La cuantizacion introduce perdida: KL de 0,0593 frente al modelo de 16 bits y 90,65 % de coincidencia en el token top-1, lo que puede degradar tareas sensibles a la precision.
- La cache KV de 3 bits con `--kv-host auto` es con perdida (KL 0,0677 frente a 0,0595 de la ruta exacta); para maxima fidelidad hay que usar `--exact-prefill`.
- El prefill rapido por defecto reduce la cache KV a 766.365 tokens frente a 902.876 con `--exact-prefill`.
- El tiempo hasta el primer token es peor que el del Motor B (63,2 ms frente a 60,1 ms) y la decodificacion en prosa esta un 1,3 % por detras del Motor A, segun reconoce el autor.
- El recuento de parametros del identificador no esta verificado por la plataforma.
- No se especifican idiomas soportados ni sesgos conocidos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue depende de la imagen Paiton, cuyos terminos no se detallan en la informacion disponible.
- El modo vision reduce la cache KV disponible (683.429 tokens frente a 766.365).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EliovpAI/Qwen4-35B-A3B-W3A8-Paiton-RDNA4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Plugin paiton-vllm-plugin: https://github.com/Eliovp-BV/paiton-vllm-plugin
- Guia del modelo (r2.4): https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261214-r2.4/models/Qwen4-35B-A3B/README.md
- Seccion de contexto de 1M: https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261217-r2.5/models/Qwen4-35B-A3B/README.md#1m-context---kv-host
- Informe BetterBench, run 1: https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261214-r2.4/docs/benchmarks/r2.4/qwen4-35b-3bit-run1.html
- Informe BetterBench, run 2: https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261214-r2.4/docs/benchmarks/r2.4/qwen4-35b-3bit-run2.html
