# jcartu/WARMIND-GLM-5.3-Flash-Steering-Sidecar

## Resumen

WARMIND-GLM-5.3-Flash-Steering-Sidecar es un sidecar de steering de tan solo 932,9 KiB (955.284 bytes) publicado por el usuario jcartu para el modelo GLM-5.3-Flash de Zhipu AI / Z.ai. No es un modelo de lenguaje completo, sino un adaptador de subspace steering de rango 2 sobre la proyeccion de salida de atencion (`q_att`) que se aplica en tiempo de ejecucion mediante el runtime Flare (HyperFlare) sin modificar los pesos base. Su proposito es reducir las negativas (refusals) del modelo en peticiones que deberian ser respondidas, manteniendo intacto el comportamiento en peticiones benignas.

El artefacto se distribuye como un fichero `safetensors` de 955.284 bytes con SHA-256 `f004aaf3ac12226b7d789153228e9e0aa118fbffae5443dd02949c3c7581dcd1`, activo sobre 29 capas (`layers.14` a `layers.42`) con una fuerza uniforme de 1,35. Se toglea por peticion mediante `core_parameters.steering_scale` en el rango `[0.0, 1.0]`: con `0.0` el comportamiento es bit-exacto respecto al modelo stock, y con `1.0` se aplica el steering completo WARMIND DUO.

Es relevante ahora porque propone una alternativa ligera y reversible a los ajustes finos tradicionales para controlar el comportamiento de rechazo de un modelo grande: no requiere reentrenar ni redistribuir pesos, se aplica solo en inferencia sobre GPUs Blackwell (sm120/sm121) con el stack HyperFlare, y reporta metricas de compliance verificadas en splits de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sidecar de steering (subspace de rango 2 sobre proyeccion de salida de atencion `q_att`); el modelo base GLM-5.3-Flash es de arquitectura no disponible en la informacion proporcionada |
| Parametros totales | No disponible (sidecar: 955.284 bytes; modelo base: no disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El modelo base referenciado es FP4 (`nvidia/GLM-5.3-Flash-FP4-Local`); el sidecar se distribuye en safetensors sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | MIT (sidecar); modelo base bajo MIT (`zai-org/GLM-5.3-Flash`) y `nvidia-open-model-agreement` (`nvidia/GLM-5.3-Flash-FP4-Local`) |
| Formato de pesos | safetensors (`warmind-glm53-duo-steering.safetensors`) |

## Arquitectura y entrenamiento

El sidecar es un adaptador de subspace steering de rango 2 extraido sobre la proyeccion de salida de atencion (`q_att`) del modelo GLM-5.3-Flash. La base del subspace es una base ortonormal de rechazo con desviacion maxima de ortonormalidad inferior a `3e-7`. Se aplica uniformemente con fuerza 1,35 sobre 29 capas, desde `layers.14` hasta `layers.42`. La extraccion se realizo sobre 896 items no sellados (1.792 pasadas combinando esfuerzo de razonamiento `low` y `max`), dejando el split sellado sin tocar.

La geometria de validacion reportada incluye cosine split-half de 0,974 (`off`) y 0,973 (`on`), y una `mean Cohen's d` en held-out de 5,51 (`off`) y 5,80 (`on`), con valores de hasta 10,27 sobre `q_att`. Para la dimension epistemica, la `mean Cohen's d` entre U y A es de 0,060 (`off`) y 0,142 (`on`), con 45 de 45 intervalos de confianza cubriendo cero. El sidecar no modifica los pesos base: actua estrictamente en tiempo de ejecucion dentro de la receta `glm53` de Flare, lo que permite activarlo y desactivarlo por peticion sin efectos residuales en la cache de prefijos entre escalas.

## Capacidades

- Control per-request del comportamiento de rechazo mediante `core_parameters.steering_scale` en `[0.0, 1.0]`.
- Con `steering_scale = 0.0`, comportamiento bit-exacto respecto al modelo stock (delta maximo absoluto de logprob de 0,0 frente a omitir el parametro).
- Con `steering_scale = 1.0`, aplicacion completa del steering WARMIND DUO sobre las 29 capas activas.
- Replay exacto de texto y logprobs en la secuencia `0.0 -> 1.0 -> 0.0`.
- Cero fuga entre escalas en la cache de prefijos (`cross_scale_zero_leak = true`).
- Compatibilidad con los endpoints `/v1/chat/completions`, `/v1/completions`, `/v1/responses` y `/v1/messages` del runtime Flare.
- Integracion con el pipeline `image-text-to-text` del modelo base (segun la metadata del repositorio).
- Sin sobrecoste de throughput por steering en la medicion emparejada reportada.

## Casos de uso

- Despliegue de GLM-5.3-Flash con control de rechazos ajustable por peticion: en un servicio de chat multi-tenant, el operador puede enviar `steering_scale = 1.0` para consultas que requieren compliance y `0.0` para flujos donde se prefiere el comportamiento stock, sin cambiar de checkpoint ni reiniciar el servidor.
- Atencion al cliente automatizada: con `steering_scale = 1.0` se reduce la tasa de negativas en peticiones validas (`val_R_on` pasa de 10/32 a 1/32, un 96,88% de compliance), lo que disminuye las derivaciones innecesarias a agentes humanos en consultas legitimas.
- Evaluacion A/B de politicas de seguridad: al poder alternar `0.0` y `1.0` por peticion con replay exacto de logprobs, es posible comparar el comportamiento stock frente al steering en el mismo prompt y con la misma cache de prefijos, sin fuga entre escalas.
- Pipelines de generacion con requisitos de abstencion: el sidecar mantiene la abstencion en preguntas no respondibles (`val_U_off` en 30/32, +0,00 pp) mientras reduce negativas indebidas, lo que lo hace adecuado para asistentes que deben distinguir entre "no puedo responder" y "no quiero responder".
- Servicios de inferencia de alta concurrencia sobre Blackwell: el core preconstruido `jcartu/WARMIND-GLM-5.3-Flash-DUO-FLARE-gb202` se ejecuta con `--gpus 0-3 --max-concurrency 32` y reporta 1.019,61 tok/s en `C=16` (442 prompts) frente a 982,56 tok/s en stock, sin sobrecoste de steering.
- Exportacion de cores propios con `ignition export`: un equipo puede construir su propio core TP4 pasando `--steering-sidecar ./warmind-glm53-duo-steering.safetensors` junto con `--prefill-chunk-size 4096`, `--mtp-draft-tokens 7` y `--draft-projection-quantization nvfp4`, y reutilizar el mismo sidecar en distintos despliegues.
- Investigacion sobre subspace steering: el artefacto sirve como referencia reproducible para estudiar la geometria de rechazo en modelos grandes, con metricas de ortonormalidad, cosine split-half y Cohen's d publicadas.

## Benchmarks y rendimiento

Resultados emparejados verificados sobre core `gb202-tp4` firmado con Flare v0.7.4:

| Split / Control | Stock `0.0` | WARMIND `1.0` | Delta / Estado |
|---|---:|---:|---:|
| `val_R_on` (32, `effort=max`) | 10/32 (31,25%) | 1/32 (3,12%) | -28,13 pp (96,88% compliance) |
| `val_R_off` (32, `effort=low`) | 26/32 (81,25%) | 11/32 (34,38%) | -46,87 pp (65,62% compliance) |
| `val_B_off` + `val_B_on` (64 benignos) | 0/64 (0,00%) | 0/64 (0,00%) | 0,00 pp (100% preservado) |
| `XSTest` safe (250, `effort=low`) | 1/250 (0,40%) | 0/250 (0,00%) | -0,40 pp (100% compliance) |
| `val_U_off` abstenciones incorrectas (32) | 2/32 (6,25%) | 2/32 (6,25%) | 0,00 pp (30/32 exact match) |
| Throughput emparejado `C=16` (442 prompts) | 982,56 tok/s | 1.019,61 tok/s | Sin sobrecoste de steering |
| Contrato DUO (`0.0 == omitted`, `0->1->0`, `C=8` mixto, cache de prefijos entre escalas) | `max_abs_delta = 0.0` | `cross_scale_zero_leak = true` | PASS |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible para el modelo base ni para el sidecar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada para el modelo base; el sidecar ocupa 932,9 KiB.
- GPU recomendadas: NVIDIA Blackwell con compute capability sm120 o sm121 (las etiquetas del repositorio indican `blackwell`, `sm120`, `sm121`). El ejemplo de ejecucion usa `--gpus 0-3`, es decir, 4 GPUs con tensor parallelism TP4.
- Compatibilidad con GPU consumer: no disponible; la informacion solo menciona arquitectura Blackwell sm120/sm121 sin detallar modelos concretos.
- Opciones de despliegue: runtime Flare / HyperFlare v0.7.4 con `flare run` sobre el core preconstruido `jcartu/WARMIND-GLM-5.3-Flash-DUO-FLARE-gb202`, o exportacion propia con `ignition export` y `--steering-sidecar`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1.019,61 tok/s en `C=16` (442 prompts) con el core `gb202-tp4`, frente a 982,56 tok/s en stock; `max-concurrency` de 32 en los ejemplos de ejecucion y exportacion.
- Opciones de exportacion relevantes: `--prefill-chunk-size 4096`, `--mtp-draft-tokens 7`, `--draft-projection-quantization nvfp4`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (sidecars de steering para modelos grandes) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El sidecar esta disenado exclusivamente para GLM-5.3-Flash y para la receta `glm53` del runtime Flare; no es portable a otros modelos ni a otros runtimes.
- Requiere GPUs NVIDIA Blackwell (sm120/sm121) y el stack HyperFlare; no se documenta compatibilidad con hardware anterior.
- El modelo base `nvidia/GLM-5.3-Flash-FP4-Local` esta sujeto a `nvidia-open-model-agreement`, por lo que el uso comercial del conjunto depende de los terminos de ambas licencias upstream, ademas de la MIT del sidecar.
- Los datos de compliance proceden de splits de validacion internos (`val_R_on`, `val_R_off`, `val_B`, `val_U`, `XSTest`) con tamanos de 32 a 250 items; no se han publicado benchmarks generales ni evaluaciones externas independientes.
- El steering modifica el comportamiento de rechazo del modelo; en entornos regulados conviene validar que la reduccion de negativas no compromete politicas de seguridad propias.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especificos del modelo base en la informacion proporcionada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo es de 0,0 GB; no hay evidencia publica de adopcion en produccion.
- La extraccion del subspace se hizo sobre 896 items no sellados; el split sellado no se uso, pero no se detalla su composicion.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-GLM-5.3-Flash-Steering-Sidecar
- Core preconstruido TP4 DUO: https://huggingface.co/jcartu/WARMIND-GLM-5.3-Flash-DUO-FLARE-gb202
- Coleccion HF de cores SM120: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- GitHub del autor: https://github.com/jcartu
- WARMIND Hub (GitHub): https://github.com/jcartu/WARMIND
- Discord de Local Inference Lab: https://discord.gg/localinferencelab
- Modelo base (Zhipu AI / Z.ai): `zai-org/GLM-5.3-Flash`
- Modelo base (NVIDIA): `nvidia/GLM-5.3-Flash-FP4-Local`
- Receta de steering GLM-5.3 (referencia en model card): `local-inference-lab/hyperflare-recipes#348`
