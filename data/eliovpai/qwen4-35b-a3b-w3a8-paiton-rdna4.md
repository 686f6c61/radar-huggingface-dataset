# EliovpAI/Qwen4-35B-A3B-W3A8-Paiton-RDNA4

## Resumen
EliovpAI/Qwen4-35B-A3B-W3A8-Paiton-RDNA4 es una cuantizacion de 3 bits de los pesos de Qwen/Qwen4-35B-A3B, un modelo MoE (mixture-of-experts) orientado a generacion de texto y conversacion. La publica el usuario EliovpAI y esta disenada especificamente para ejecutarse en una unica GPU AMD Radeon AI PRO R9700 de 32 GB, servida mediante vLLM 0.29 con el plugin Paiton y kernels HIP propios. El modelo resuelve el problema de servir un MoE de gran tamano en hardware RDNA4 de gama profesional con un presupuesto de VRAM de 32 GB.

La pieza diferencial no es tanto el modelo base como el esquema de cuantizacion y su runtime: expertos enrutados a 3 bits (con las proyecciones down de las capas 20 a 39 en 4 bits, unos 3,29 bits por peso de experto) y pesos densos (atencion, experto compartido y resto) en punto flotante de 8 bits e4m3 con una escala por fila. El repositorio pesa 41,2 GB y requiere una imagen de runtime Paiton especifica: los pesos no cargan en vLLM estandar.

Es relevante ahora porque reporta un rendimiento de decodificacion de 369 tok/s con una sola peticion y 843 tok/s con ocho peticiones simultaneas en una R9700, con lectura de prompts de hasta 14.273 tok/s y soporte de contextos de hasta 1M tokens mediante el modo `--kv-host`. La ficha recoge ademas el detalle de calidad frente al modelo de 16 bits (KL 0,0631 y 90,32 % de mismo token top en la ruta por defecto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`), transformer con expertos enrutados y experto compartido |
| Parametros totales | 35B segun el nombre del modelo base; recuento no verificado en la informacion disponible |
| Parametros activos | A3B segun el nombre del modelo base (no disponible el detalle exacto) |
| Longitud de contexto | 499.712 tokens por peticion por defecto; 1.046.528 tokens por peticion con `--kv-host auto` (modo 1M) |
| Tipos de cuantizacion | Expertos enrutados a 3 bits (grupo de escala de 64 pesos) con down projections de capas 20-39 en 4 bits (~3,29 bits/peso); atencion, experto compartido y densos en FP8 e4m3 con una escala por fila; KV cache en FP8 QSA pages o 3 bits segun `--kv-host` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `paiton`, tag `paiton_fnq`) |

## Arquitectura y entrenamiento
El modelo base Qwen/Qwen4-35B-A3B es un transformer de arquitectura Mixture-of-Experts con expertos enrutados y un experto compartido; el nombre indica 35B de parametros totales y unos 3B activos por token, aunque la model card del repo cuantizado no detalla la composicion interna. La cuantizacion aplica un esquema mixto: los expertos enrutados se codifican a 3 bits con grupos de escala de 64 pesos, salvo las proyecciones down de las capas 20 a 39, que van a 4 bits para mejorar la fidelidad (resultando ~3,29 bits por peso de experto); el resto de pesos densos (atencion, experto compartido y otras matrices) se guardan en FP8 e4m3 con una sola escala por fila.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos ni si hubo fases de RLHF o DPO. La infraestructura de inferencia incluida en el repo si documenta innovaciones tecnicas de despliegue: decodificacion especulativa con drafter (7 drafts por paso en modo `--kv-host fp8`), prefill acelerado por defecto desde r2.4 y seleccion de ruta exacta mediante `--exact-prefill` para maxima fidelidad y mayor cache KV. El modo `--kv-host auto` (r2.5) mantiene una KV cache de 3 bits para las capas de atencion y permite contextos de hasta 1M tokens, a costa de una ruta ligeramente lossy (KL 0,0677 frente a 0,0595 en la ruta exacta).

## Capacidades
- Generacion de texto y conversacion en formato OpenAI-compatible (nombre de modelo `qwen4`, puerto 8000).
- Razonamiento con modo de pensamiento opcional, activado por peticion con `chat_template_kwargs: {"enable_thinking": true}` (etiquetas think).
- Decodificacion especulativa integrada mediante drafter, activada por defecto.
- Procesamiento de prompts muy largos: hasta 499.712 tokens por peticion por defecto y 1.046.528 tokens con `--kv-host auto`.
- Salida determinista y exacta disponible con `--exact-prefill` y `--kv-host fp8`.
- Soporte de vision opcional (flag `--vision`, con reduccion de capacidad de KV cache documentada).
- Capacidades de tool calling, agentes, multilingue y matematicas del modelo base: no detalladas en la informacion disponible, aunque los benchmarks miden categorias de code, tool, json, file_edit, summarization, reasoning, prose, chat y math.

## Casos de uso
- Servicio de generacion de codigo en produccion sobre una unica GPU AMD: el modelo se despliega con vLLM y el plugin Paiton y atiende peticiones de codigo y edicion de ficheros (categorias medidas en BetterBench: code 30 %, file_edit 10 %) con 369 tok/s de decodificacion a una peticion.
- Atencion al cliente multi-turno con contexto largo: la ventana de 499.712 tokens por peticion permite mantener historiales extensos, y con `--kv-host auto` se alcanzan hasta 1.046.528 tokens sin RAM de host.
- Analisis de documentos extensos y resumen: la lectura de prompts a 14.273 tok/s en profundidades de ~23.600 tokens hace viable procesar contratos, informes o expedientes completos en una sola pasada.
- Asistentes de razonamiento con thinking mode: activando `enable_thinking` por peticion se obtiene la ruta de razonamiento extendido del modelo base, util para tareas de planificacion multi-paso.
- Generacion de JSON estructurado y llamadas a herramientas: la categoria json representa el 15 % del peso de BetterBench y el modelo se sirve con API compatible OpenAI, lo que facilita integrarlo en pipelines de automatizacion.
- Evaluacion e investigacion de cuantizacion: el repo publica KL frente al modelo de 16 bits (0,0631 en ruta por defecto, 0,0593 en ruta exacta) y porcentaje de mismo token top (90,32 % / 90,65 %), lo que permite estudiar el impacto de la cuantizacion de 3 bits en un MoE.
- Despliegue multiusuario en un nodo RDNA4: con 8 peticiones simultaneas alcanza 843 tok/s totales, adecuado para un servidor de inferencia de un solo acelerador en un equipo de trabajo.

## Benchmarks y rendimiento
Rendimiento de inferencia medido con BetterBench 26.12.1.1 (temperatura 0,7; top-p 0,95; top-k 20; thinking off; drafter on) sobre una Radeon AI PRO R9700 a 300 W, imagen r2.4:

| Metrica | Este repo (3 bits, r2.4) | Engine A | Engine B |
|---|---|---|---|
| Decodificacion ponderada, 1 peticion (tok/s) | 369 | 309 | 312 |
| Total con 2 / 4 / 8 peticiones (tok/s) | 428 / 581 / 843 | 278 / 275 / 276 | 393 / 535 / 536 |
| Lectura de prompt a ~2K / 32K / 64K tokens (tok/s) | 12.162 / 14.273 / 13.996 | 9.508 / 13.010 / 12.851 | 10.837 / 9.683 / 9.601 |
| Decodificacion en prosa (tok/s) | 185 | 188 | 179 |
| Primer token a ~512 tokens de profundidad (ms) | 63,2 | 92,1 | 60,1 |

Detalle adicional por profundidad de prompt: 12.162 tok/s a ~1.500 tokens, 14.007 a ~5.900, 14.084 a ~11.800, 14.273 a ~23.600 y 13.996 a ~47.000. Con `--exact-prefill` se leen ~5.900 tokens a 10.895 tok/s (medido en el release candidate).

Fidelidad frente al modelo de 16 bits:

| Metrica | Valor |
|---|---|
| KL, ruta por defecto (fast prefill) | 0,0631 |
| Mismo token top, ruta por defecto | 90,32 % |
| KL, ruta exacta (r2.2, `--exact-prefill`) | 0,0593 (IC [0,0537; 0,0652]); 16 bits contra si mismo: 0,0142 |
| Mismo token top, ruta exacta (r2.2) | 90,65 % |
| KL con `--kv-host auto` (KV 3 bits) | 0,0677 frente a 0,0595 en ruta exacta |

Capacidad de KV cache (r2.4 release candidate): 766.365 tokens por defecto, 902.876 con `--exact-prefill` y 683.429 (782.988 con `--exact-prefill`) con `--vision`. En el arranque por defecto de r2.6: 856.324 tokens. Con `--kv-host auto` y KV de 3 bits: 2.192.889 tokens totales.

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- Objetivo principal: una unica AMD Radeon AI PRO R9700 (RDNA4) de 32 GB de VRAM.
- VRAM estimada: los ficheros de pesos ocupan 41,2 GB, por lo que el despliegue en una tarjeta de 32 GB depende del esquema de carga y de la gestion de cache del runtime Paiton; no se detalla el reparto exacto entre VRAM y RAM de host en la informacion disponible.
- Cabe en GPU de consumo: no disponible. El repo esta especificamente construido y probado para RDNA4 con kernels HIP; no se documenta soporte en RTX 4090 ni en otras GPU de consumo.
- Software requerido: vLLM 0.29 con el plugin paiton-vllm-plugin; los pesos no cargan en vLLM estandar. El arranque se hace con `bash models/Qwen4-35B-A3B/run-qwen4-35b.sh`, que descarga el repo en una revision fijada, verifica cada fichero contra `SHA256SUMS` y levanta un servidor compatible OpenAI en el puerto 8000.
- Latencia y throughput: 369 tok/s de decodificacion ponderada a una peticion; primer token en 63,2 ms a ~512 tokens de profundidad; lectura de prompts de 12.162 a 14.273 tok/s segun profundidad; 843 tok/s agregados con 8 peticiones concurrentes.
- Opciones de despliegue: `--exact-prefill` para maxima cache KV y salida exacta; `--kv-host auto` para contextos de 1M con KV de 3 bits; `--kv-host fp8` para enviar bloques KV antiguos a RAM de host y mantener salida exacta; `--vision` para capacidades visuales. Muchas de estas rutas fijan `--max-model-len 1046528`.
- Consumo: la tarjeta se mide a 300 W.

## Comparativa con modelos similares
La model card compara este despliegue con dos motores de inferencia alternativos sobre la misma R9700, no con otros modelos:

| Criterio | Este repo (3 bits, r2.4) | Engine A | Engine B |
|---|---|---|---|
| Decodificacion ponderada, 1 peticion | 369 tok/s | 309 tok/s | 312 tok/s |
| Total con 8 peticiones | 843 tok/s | 276 tok/s | 536 tok/s |
| Decodificacion en prosa | 185 tok/s | 188 tok/s | 179 tok/s |
| Primer token (ms) | 63,2 | 92,1 | 60,1 |
| Concurrencia documentada | hasta 8 peticiones | 1 peticion | hasta 4 peticiones |

El repo tambien menciona el modelo base Qwen/Qwen4-35B-A3B en 16 bits como referencia de calidad, pero no aparece en la informacion disponible un modelo alternativo equivalente en parametros, contexto o licencia para comparar en igualdad de condiciones. Por tanto, la comparativa con otros modelos de la misma categoria: no disponible.

## Limitaciones y advertencias
- Los pesos dependen de un runtime propietario/especifico (imagen Paiton, plugin de GitHub de Eliovp-BV): no se pueden usar en vLLM estandar ni en backends genericos.
- La cuantizacion introduce perdida de fidelidad medible: KL de 0,0631 frente al modelo de 16 bits y 90,32 % de mismo token top en la ruta por defecto; con KV de 3 bits (`--kv-host auto`) el KL sube a 0,0677.
- El modo `--kv-host auto` para contextos de 1M es lossy en la cache KV (lectura de prompts por la ruta exacta); conviene usarlo solo cuando el tamano de contexto pese mas que la exactitud.
- El prefill acelerado por defecto reduce la cache KV disponible frente a `--exact-prefill` (766.365 frente a 902.876 tokens en el release candidate de r2.4).
- El uso de `--vision` reduce la cache KV a 683.429 tokens (782.988 con `--exact-prefill`).
- El tiempo hasta el primer token es el punto debil declarado por el autor: 63,2 ms frente a 60,1 ms de un motor alternativo.
- La decodificacion en prosa queda un 1,3 % por detras de un motor alternativo (185 frente a 188 tok/s).
- Idiomas soportados: no disponibles; no se documenta cobertura multilingue.
- Recuento de parametros sin verificar: el tamano de 35B/A3B proviene del nombre del modelo base y no de un recuento comprobado en la informacion disponible.
- Licencia Apache-2.0 para el repo cuantizado; deben verificarse aparte las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; el modelo base no incluye aqui ficha de seguridad ni evaluaciones de sesgo.
- Al ser un modelo MoE cuantizado a 3 bits, los casos de uso sensibles a la exactitud numerica deberian validarse frente al modelo de 16 bits.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/EliovpAI/Qwen4-35B-A3B-W3A8-Paiton-RDNA4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Plugin Paiton para vLLM: https://github.com/Eliovp-BV/paiton-vllm-plugin
- Guia del modelo (cabecera y comparativa en una R9700): https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261214-r2.4/models/Qwen4-35B-A3B/README.md#head-to-head-on-one-r9700
- Guia del modelo (contexto de 1M y `--kv-host`): https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261217-r2.5/models/Qwen4-35B-A3B/README.md#1m-context---kv-host
- Informe BetterBench, corrida 1: https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261214-r2.4/docs/benchmarks/r2.4/qwen4-35b-3bit-run1.html
- Informe BetterBench, corrida 2: https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261214-r2.4/docs/benchmarks/r2.4/qwen4-35b-3bit-run2.html
