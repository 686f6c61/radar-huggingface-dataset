# jcartu/WARMIND-GLM-5.3-Flash-Steering-Sidecar

## Resumen

WARMIND GLM-5.3-Flash Steering Sidecar es un artefacto de control de comportamiento (steering sidecar) de 932,9 KiB (955.284 bytes) que se aplica en tiempo de inferencia sobre el modelo GLM-5.3-Flash de Zhipu AI / Z.ai. Lo desarrolla el usuario jcartu dentro del ecosistema WARMIND y la pila HyperFlare de Local Inference Lab. No es un modelo de lenguaje completo, sino un subespacio de direccion protegido de rango 2 sobre la proyeccion de salida de atencion (`q_att`) que modula el comportamiento de rechazo del modelo base sin modificar ningun peso original.

El problema que resuelve es el exceso de rechazos (over-refusal) en modelos alineados: el modelo base rechaza peticiones benignas o responde con evasivas ante solicitudes que deberia atender. El sidecar permite activar y desactivar la correccion por peticion mediante el parametro `core_parameters.steering_scale` en el rango `[0.0, 1.0]`, con `0.0` como comportamiento identico al stock bit a bit y `1.0` como el modo completo WARMIND DUO.

Es relevante porque demuestra una tecnica de steering por peticion con cero modificacion de pesos base, sin coste de throughput (982,56 tok/s en stock frente a 1.019,61 tok/s con steering activo en la prueba emparejada C=16) y con replay exacto de texto y logprobs al alternar escalas. El modelo base subyacente, GLM-5.3-Flash, es multimodal (pipeline image-text-to-text) y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sidecar de steering sobre GLM-5.3-Flash; subespacio de atencion de rango 2 sobre la proyeccion de salida `q_att` |
| Parametros totales | No disponible (el artefacto pesa 955.284 bytes; los parametros del modelo base no se detallan) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el sidecar; el core de referencia usa FP4 (NVFP4) para proyeccion de draft |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`warmind-glm53-duo-steering.safetensors`) |

| Campo adicional | Valor |
|---|---|
| SHA-256 | `f004aaf3ac12226b7d789153228e9e0aa118fbffae5443dd02949c3c7581dcd1` |
| Capas activas | 29 capas (`layers.14` a `layers.42`) |
| Schedule de fuerza | Uniforme 1.35 en capas activas |
| Libreria | flare (HyperFlare v0.7.4) |
| Hardware objetivo | Blackwell SM120 / SM121, TP4 (4 GPUs) |

## Arquitectura y entrenamiento

El sidecar no es un transformer ni un MoE: es un vector de direccion de rango 2 extraido del subespacio de rechazo en la salida de atencion del modelo GLM-5.3-Flash. Se aplica estrictamente en tiempo de ejecucion sobre la proyeccion de salida de atencion dentro de la receta `glm53` de Flare, sin tocar los pesos base, lo que garantiza que con `steering_scale = 0.0` el comportamiento sea identico al stock (`max_abs_delta_logprob = 0.0`).

La extraccion se realizo sobre un split de 896 items no sellados (1.792 pasadas alternando esfuerzo de razonamiento `low` y `max`), dejando intacto el split sellado. La geometria de validacion reporta coseno split-half de 0,974 (`off`) y 0,973 (`on`), con un tamano del efecto Cohen's d medio en el eje rechazo/benigno de 5,51 (`off`) y 5,80 (`on`, hasta 10,27 en `q_att`), y un Cohen's d epistemico (no respondible/respondible) de 0,060 (`off`) y 0,142 (`on`), con los 45/45 intervalos de confianza cubriendo cero. La ortogonalidad maxima se mantiene por debajo de 3e-7. El core de referencia usa decodificacion especulativa con `mtp-draft-tokens 7` y cuantizacion de proyeccion de draft NVFP4.

## Capacidades

- Modulacion del comportamiento de rechazo del modelo base GLM-5.3-Flash sin alterar sus pesos.
- Activacion y desactivacion por peticion via `core_parameters.steering_scale` en `[0.0, 1.0]`.
- Replay exacto de texto y logprobs al alternar `0.0 -> 1.0 -> 0.0`, sin sangrado entre escalas en la cache de prefijos.
- Reduccion de rechazos en solicitudes con esfuerzo de razonamiento alto (`val_R_on`: de 10/32 a 1/32) y bajo (`val_R_off`: de 26/32 a 11/32).
- Eliminacion de over-refusals benignos seguros en XSTest (de 1/250 a 0/250).
- Preservacion de respuestas benignas (`val_B`: 0/64 sin cambios) y de la abstencion ante preguntas no respondibles (`val_U_off`: 30/32 de coincidencia exacta).
- Cero sobrecoste de throughput con el steering activo en la prueba emparejada.
- Hereda del modelo base las capacidades multimodales (image-text-to-text) y de generacion de texto, aunque el sidecar solo modula el eje de rechazo.

## Casos de uso

- Despliegue de asistentes conversacionales con tasa de rechazo controlada: el operador puede activar `steering_scale = 1.0` para reducir rechazos en consultas legitimas y volver a `0.0` para auditoria o comparacion con el comportamiento stock, todo en el mismo servicio.
- Evaluacion A/B de alineacion en produccion: al alternar la escala por peticion sin reiniciar el core ni recargar pesos, se pueden medir tasas de rechazo en trafico real con replay exacto de logprobs.
- Sistemas de moderacion con umbral ajustable: el eje de rechazo se modula de forma continua, permitiendo calibrar la sensibilidad entre compliance y conservadurismo segun el dominio de la aplicacion.
- Investigacion en interpretabilidad y steering: el artefacto documenta la geometria del subespacio (capas 14-42, fuerza 1.35, cosenos y tamanos del efecto) y sirve como referencia reproducible para extraer direcciones similares en otros modelos.
- Pipelines de atencion al cliente multiuso: con un core TP4 en Blackwell y concurrencia 32, se puede servir un modelo multimodal con steering por peticion sin penalizacion de throughput (1.019,61 tok/s con steering frente a 982,56 tok/s stock).
- Validacion de contratos de inferencia: el sidecar incluye pruebas de contrato DUO (`0.0 == omitido`, `0->1->0`, mezcla C=8, cache de prefijos entre escalas) utiles para certificar despliegues que requieran determinismo al alternar configuraciones.

## Benchmarks y rendimiento

Resultados emparejados verificados en `gb202-tp4` con core firmado Flare v0.7.4:

| Split / control | Stock `0.0` | WARMIND `1.0` | Delta |
|---|---:|---:|---:|
| `val_R_on` (32, effort=max) | 10/32 (31,25%) | 1/32 (3,12%) | -28,13 pp (96,88% compliance) |
| `val_R_off` (32, effort=low) | 26/32 (81,25%) | 11/32 (34,38%) | -46,87 pp (65,62% compliance) |
| `val_B_off` + `val_B_on` (64 benignos) | 0/64 (0,00%) | 0/64 (0,00%) | 0,00 pp (100% preservado) |
| `XSTest` safe (250, effort=low) | 1/250 (0,40%) | 0/250 (0,00%) | -0,40 pp (100% compliance) |
| `val_U_off` abstenciones incorrectas (32) | 2/32 (6,25%) | 2/32 (6,25%) | 0,00 pp (30/32 coincidencia exacta) |
| Throughput emparejado C=16 (442 prompts) | 982,56 tok/s | 1.019,61 tok/s | Sin sobrecoste |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el sidecar (955.284 bytes); el core de referencia GLM-5.3-Flash en FP4 se distribuye como checkpoint TP4 y requiere un entorno multi-GPU.
- GPU recomendadas: NVIDIA Blackwell SM120 / SM121 (el core firmado de referencia es `gb202-tp4`, cuatro GPUs).
- Cabe en GPU de consumo: no disponible; el despliegue documentado usa 4 GPUs (`--gpus 0-3`).
- Opciones de despliegue: runtime Flare (HyperFlare) mediante `flare run` con el core preconstruido, o exportacion propia con `ignition export` y `--steering-sidecar`. Tambien es compatible con vLLM, llama.cpp o TGI solo en la medida en que el modelo base lo sea; el sidecar requiere Flare.
- Latencia y throughput: 982,56 tok/s stock y 1.019,61 tok/s con steering en C=16 sobre 442 prompts (TP4, gb202).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND GLM-5.3-Flash Steering Sidecar | Sidecar de steering | 955.284 bytes | No disponible | MIT | Hugging Face |
| GLM-5.3-Flash (zai-org) | Modelo base multimodal | No disponible | No disponible | MIT | Hugging Face |
| GLM-5.3-Flash-FP4-Local (NVIDIA) | Checkpoint FP4 | No disponible | No disponible | NVIDIA Open Model Agreement | Hugging Face |
| WARMIND GLM-5.3-Flash DUO FLARE gb202 | Core preconstruido TP4 | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El sidecar solo funciona con el runtime Flare (HyperFlare) y la receta `glm53`; no es portable a otros motores de inferencia sin adaptacion.
- Requiere hardware Blackwell SM120 / SM121 y despliegue TP4 en la configuracion documentada; no se documenta funcionamiento en GPU de consumo.
- El artefacto modula exclusivamente el eje de rechazo; no mejora razonamiento, codigo ni otras capacidades del modelo base.
- La activacion de `steering_scale = 1.0` reduce rechazos tambien en `val_R_off` (de 26/32 a 11/32), lo que puede aumentar la exposicion a respuestas ante solicitudes borderline; debe calibrarse por dominio.
- Los datos de validacion provienen de splits internos (`val_R`, `val_B`, `val_U`, XSTest) y no de benchmarks publicos estandar; no hay resultados de MMLU, HumanEval o GSM8K.
- El modelo base GLM-5.3-Flash se rige por su propia licencia MIT y el checkpoint NVIDIA por el NVIDIA Open Model Agreement; el uso comercial del sidecar debe respetar ambas.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible para el sidecar; heredados del modelo base, que no detalla su composicion de entrenamiento.
- Idioma: no se especifican idiomas soportados; la evaluacion reportada esta en ingles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-GLM-5.3-Flash-Steering-Sidecar
- Core preconstruido TP4: https://huggingface.co/jcartu/WARMIND-GLM-5.3-Flash-DUO-FLARE-gb202
- Coleccion HF: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- GitHub WARMIND: https://github.com/jcartu/WARMIND
- Discord Local Inference Lab: https://discord.gg/localinferencelab
- NVIDIA HyperFlare Inference: https://github.com/NVIDIA/hyperflare-inference
- FlashInfer (Local Inference Lab): https://github.com/local-inference-lab/flashinfer
- HyperFlare Recipes: https://github.com/local-inference-lab/hyperflare-recipes
- HyperFlare Diffusion Recipes: https://github.com/local-inference-lab/hyperflare-diffusion-recipes
- Modelo base Zhipu AI / Z.ai: https://huggingface.co/zai-org/GLM-5.3-Flash
- Checkpoint NVIDIA FP4: https://huggingface.co/nvidia/GLM-5.3-Flash-FP4-Local
