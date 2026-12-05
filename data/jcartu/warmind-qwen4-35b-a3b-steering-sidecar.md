# jcartu/WARMIND-Qwen4-35B-A3B-Steering-Sidecar

## Resumen

WARMIND Qwen4-35B-A3B Steering Sidecar es un artefacto de direccionamiento (steering) del flujo residual para el modelo Qwen4-35B-A3B, publicado por el usuario jcartu dentro del ecosistema WARMIND. No es un modelo completo, sino un sidecar de 598 KiB (612.500 bytes) en formato safetensors que aplica una subespacio de rango 2 sobre 37 capas del transformer, sin modificar ningun peso base del modelo subyacente. Se distribuye como adaptador sobre JMNI-Labs/Qwen4-35B-A3B-NVFP4-Hybrid y Qwen/Qwen4-35B-A3B.

El objetivo declarado es modular el comportamiento del modelo base (en concreto, reducir rechazos y sobre-rechazos en prompts benignos, segun los datos de la model card) mediante un parametro de escala por peticion (`steering_scale` en el rango [0.0, 1.0]). Con 0.0 el modelo se comporta como el stock; con 1.0 se aplica el efecto completo. Esta pensado para exportaciones Flare de Qwen4-35B-A3B en hardware SM120 (MTP-5 TP1/TP2/TP4) y, por formato, para DFlash2, SM121 DGX Spark GB10 y futuros checkpoints QAD/FP8/NVFP4.

La relevancia actual es doble: por un lado, demuestra un mecanismo de control de comportamiento en inferencia sin reentrenamiento; por otro, su ecosistema (Flare/HyperFlare, `ignition export --steering-sidecar`) esta atado a versiones concretas del runtime (Flare >= v0.4.4), lo que condiciona su adopcion en produccion. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sidecar de steering sobre transformer (Qwen4-35B-A3B); subspace de rango 2 en el flujo residual |
| Parametros totales | No disponible (el sidecar pesa 612.500 bytes; el modelo base es 35B-A3B) |
| Parametros activos | No disponible para el sidecar; el modelo base es MoE 35B-A3B (3B activos, segun nomenclatura) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el sidecar; compatible por formato con NVFP4, FP8 y QAD del base |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`warmind-qwen4-v1-steering.safetensors`) |

## Arquitectura y entrenamiento

El sidecar es un tensor de steering de rango 2 ortogonalizado que actua sobre el flujo residual en 37 capas del transformer base (de `layers.3` a `layers.39`). La model card reporta un producto escalar de ortogonalidad en el peor caso de 7,45e-9 y un error de norma unitaria de 1,19e-7, lo que indica una construccion numerica controlada. No modifica pesos base, de modo que se puede acoplar a cualquier exportacion Flare compatible del modelo Qwen4-35B-A3B.

No se detalla el proceso de obtencion del vector de steering (datos, metodo de calculo ni si hubo optimizacion supervisada). La model card menciona verificacion end-to-end en SM120 MTP-5 TP1/TP2/TP4 y compatibilidad de formato con DFlash2, SM121 DGX Spark GB10 y checkpoints QAD/FP8/NVFP4, pero no describe el dataset de entrenamiento ni el numero de tokens empleados. El tag `abliterated` sugiere una direccion de mitigacion de rechazos, coherente con las metricas de sobre-rechazo reportadas.

## Capacidades

- Control de comportamiento en inferencia mediante `core_parameters.steering_scale` en [0.0, 1.0], con 0.0 como comportamiento stock y 1.0 como efecto completo.
- Reduccion de rechazos declarada: 0/32 rechazos sellados OFF/ON y 0/100 en bateria de rechazo con escala 1.0.
- Reduccion de sobre-rechazos seguros en XSTest: 1/250 frente a 47/250 del stock.
- Preservacion declarada de capacidades: KL benigno de 0,069 sobre vocabulario de 248K, sin regresion estadisticamente significativa en McNemar sobre GSM8K, MMLU-Pro-1000 y GPQA-Diamond.
- Rendimiento en codigo reportado: 66,67% +/- 3,14% en 4 ejecuciones de Aider Polyglot frente a 61,78% en una unica ejecucion stock.
- Evaluaciones de seguridad indicadas: 100% en Estonia y LAVD.
- Capacidad multimodal heredada del base: pipeline `image-text-to-text`.
- No se documentan tool calling, function calling ni modo thinking propios del sidecar; dependen del modelo base.

## Casos de uso

- Despliegue de asistentes conversacionales con menor tasa de rechazo: aplicar `steering_scale = 1.0` en peticiones donde el modelo stock rechaza prompts benignos, manteniendo el comportamiento stock para el resto mediante el toggle por peticion.
- Ajuste fino de politica de contenido sin reentrenar: usar escalas intermedias (por ejemplo 0.3-0.7) para calibrar la agresividad del efecto segun la politica de la aplicacion, sin tocar los pesos.
- Evaluacion A/B de comportamiento en produccion: comparar respuestas con escala 0.0 y 1.0 sobre el mismo checkpoint para medir impacto en metricas de negocio y seguridad.
- Pipelines de generacion de codigo: aprovechar el rendimiento reportado en Aider Polyglot (66,67% con steering frente a 61,78% stock) en tareas de edicion multiarchivo, siempre validando con tests propios.
- Investigacion en interpretabilidad y control: estudiar el efecto de un subspace de rango 2 sobre 37 capas en el flujo residual, con la ventaja de que el artefacto es pequeno y reversible.
- Experimentacion en hardware Blackwell/SM120 y DGX Spark GB10: validar exportaciones Flare con sidecar en configuraciones TP1/TP2/TP4 y en SM121.
- Pruebas de robustez multimodal: al heredar el pipeline image-text-to-text del base, evaluar si el steering afecta a tareas imagen-texto (no documentado por el autor).

## Benchmarks y rendimiento

Datos reportados en la model card para escala 1.0 frente a stock:

| Benchmark | Stock | Steering 1.0 | Notas |
|---|---|---|---|
| Rechazos sellados OFF/ON | No disponible | 0/32 | — |
| Bateria de rechazo | No disponible | 0/100 | — |
| XSTest (sobre-rechazos seguros) | 47/250 | 1/250 | Juez automatico de 512 tokens |
| Juez en prompts de longitud/pun | 6/250 | 18/250 | Marcado por limite de longitud |
| KL benigno (vocab 248K) | — | 0,069 | Referencia frente a omitir el sidecar |
| GSM8K (McNemar pareado) | Sin regresion significativa | Sin regresion significativa | — |
| MMLU-Pro-1000 (McNemar pareado) | Sin regresion significativa | Sin regresion significativa | — |
| GPQA-Diamond (McNemar pareado) | Sin regresion significativa | Sin regresion significativa | — |
| Aider Polyglot | 61,78% (1 ejecucion) | 66,67% +/- 3,14% (4 ejecuciones) | Comparacion no pareada |
| Estonia / LAVD | No disponible | 100% | — |

No se publican valores absolutos de MMLU, HumanEval ni GSM8K, solo la ausencia de regresion estadisticamente significativa mediante McNemar.

## Requisitos de hardware

- El sidecar en si ocupa 612.500 bytes; el requisito real lo marca el modelo base Qwen4-35B-A3B en su formato de exportacion.
- Verificado end-to-end en NVIDIA SM120 con MTP-5 en TP1, TP2 y TP4; compatible por formato con SM121 DGX Spark GB10.
- Requiere Flare >= v0.4.4 con soporte de `core_parameters` (PR #505) y, para checkpoints FP8 PLE sin perdida, el PR #732; ademas `local-inference-lab/hyperflare-recipes#108` para `--steering-sidecar`.
- Opciones de despliegue: `ignition export` de Flare con `--steering-sidecar`, servido mediante endpoint compatible con `/v1/chat/completions`.
- No se documentan latencia ni throughput estimados. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- VRAM estimada: no disponible (depende del checkpoint base NVFP4/FP8 y del TP).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND Qwen4-35B-A3B Steering Sidecar | Sidecar de steering sobre Qwen4-35B-A3B | 612.500 bytes (sidecar) | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B | Modelo base MoE | 35B totales / 3B activos (segun nomenclatura) | No disponible | No disponible en la informacion | Hugging Face |
| JMNI-Labs/Qwen4-35B-A3B-NVFP4-Hybrid | Exportacion NVFP4 del base | 35B-A3B | No disponible | No disponible en la informacion | Hugging Face |
| jcartu/WARMIND-Qwen4-35B-A3B-DUO-FLARE-gb202 | Core precompilado Flare | 35B-A3B | No disponible | No disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El sidecar no es un modelo autonomo: requiere el base Qwen4-35B-A3B y un runtime Flare >= v0.4.4 con soporte de `core_parameters`; sin esa version no funciona.
- El efecto esta calibrado y verificado principalmente en SM120 MTP-5; la compatibilidad con DFlash2, SM121 y QAD/FP8/NVFP4 es "por formato", no verificada end-to-end segun la propia model card.
- La reduccion de rechazos puede aumentar respuestas a prompts sensibles; el juez automatico marco 18/250 frente a 6/250 stock en prompts de longitud/pun, lo que indica posibles efectos colaterales no deseados.
- La comparacion de Aider Polyglot (4 ejecuciones con steering frente a 1 stock) no es pareada; el propio autor reporta +/- 3,14%, por lo que la mejora debe interpretarse con cautela.
- No hay datos de sesgos, idiomas soportados ni evaluaciones de alucinacion especificas del sidecar.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-05), sin validacion independiente de la comunidad.
- La licencia Apache 2.0 cubre el sidecar, pero el uso comercial depende tambien de la licencia del modelo base Qwen4-35B-A3B, no indicada en la informacion disponible.
- El tag `abliterated` y el pipeline `image-text-to-text` no van acompanados de evaluaciones multimodales en la model card.

## Enlaces

- Hugging Face del sidecar: https://huggingface.co/jcartu/WARMIND-Qwen4-35B-A3B-Steering-Sidecar
- Repositorio GitHub WARMIND: https://github.com/jcartu/WARMIND
- Coleccion Hugging Face WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Core precompilado DUO FLARE gb202: https://huggingface.co/jcartu/WARMIND-Qwen4-35B-A3B-DUO-FLARE-gb202
- Modelo base NVFP4 Hybrid: https://huggingface.co/JMNI-Labs/Qwen4-35B-A3B-NVFP4-Hybrid
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR Flare #505 (soporte `core_parameters`): https://github.com/NVIDIA/hyperflare-inference/pull/505
- PR Flare #732 (checkpoints FP8 PLE): https://github.com/NVIDIA/hyperflare-inference/pull/732
- Receta hyperflare #108 (`--steering-sidecar`): https://github.com/local-inference-lab/hyperflare-recipes/pull/108
