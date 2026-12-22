# ebfio/GLM-5.3-Steered-FLARE

## Resumen

GLM-5.3-Steered-FLARE es un paquete de inferencia preparado (runtime core) para el modelo GLM-5.3 de 753.000 millones de parametros, publicado por el usuario ebfio sobre los pesos NVFP4 de AxionML/GLM-5.3-NVFP4. No es un modelo nuevo: es un empaquetado optimizado para ejecutar GLM-5.3 completo en una unica GPU NVIDIA GB300 Blackwell Ultra (SM103, 250,7 GiB de HBM3e) junto con memoria Grace LPDDR5X (496 GiB) sobre NVLink-C2C, sin GPU RTX auxiliar.

Su rasgo diferencial es el modo dual de ejecucion con steering en tiempo de ejecucion: un sidecar de 2,08 MB con 217 tensores permite pasar por peticion de un modo stock bit-exacto (`steering_scale = 0.0`) a un modo abliterado con control de rechazos (`steering_scale = 1.0`), con valores continuos intermedios y guardrails de salida temprana en la capa 77. Todo ello sin VRAM adicional ni recarga del modelo, y con aislamiento automatico de la cache de prefijos por parametros de nucleo.

La relevancia es practica: demuestra como aplicar tecnicas de activation steering y abliteracion condicional sobre un MoE de 753B en produccion, manteniendo trazabilidad bit a bit del modelo original y sin reescribir el checkpoint de 450 GiB. El paquete usa el formato propietario Flare (.core) con kernels CUDA compilados y grafos de ejecucion capturados, por lo que no es cargable con Transformers, vLLM, SGLang ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`GlmMoeDsaForCausalLM`), 78 capas, 256 expertos enrutados, MLA pura + DSA con indexador compartido |
| Parametros totales | 753.000 millones |
| Parametros activos | no disponible |
| Longitud de contexto | 202.752 tokens nativos; 1.048.576 tokens de KV activos en el runtime (562.624 en VRAM + 485.952 en RAM Grace) |
| Tipos de cuantizacion | NVFP4 (ModelOpt), MXFP8 para el modulo de decodificacion especulativa DFlash2 |
| Idiomas soportados | no disponible |
| Licencia | zai-model-license (etiquetada como "other") |
| Formato de pesos | Flare `.core` (pesos preparados + kernels CUDA SM103 + grafos capturados); safetensors NVFP4 disponibles en AxionML/GLM-5.3-NVFP4 |
| Tamano del paquete | 450,42 GiB (84 archivos, maximo 6,37 GB) |
| Libreria | flare (NVIDIA/hyperflare-inference v0.7.7) |
| Hardware objetivo | 1x NVIDIA GB300 Blackwell Ultra (SM103, 250,7 GiB HBM3e) + 496 GiB Grace LPDDR5X, aarch64 |
| Reparto HBM / Grace | 128 / 128 (96 fijados + 32 movibles + 1 reserva = 129 HBM / 160 Grace) |
| Sidecar de steering | 2,08 MB, 217 tensores (`sidecar/glm5-abliterated-v35-steering.safetensors`) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3 emplea una arquitectura MoE con 78 capas y 256 expertos enrutados, combinando atencion multi-cabeza latente (MLA) con atencion dispersa indexada (DSA) mediante un indexador compartido. El paquete FLARE no reentrena pesos: parte de la cuantizacion NVFP4 de ModelOpt (AxionML/GLM-5.3-NVFP4 / RadixArk/GLM-5.3-NVFP4, revision db7d7d4f8803) y anade componentes de ejecucion.

Sobre esa base se incorporan tres innovaciones tecnicas. Primera, decodificacion especulativa por difusion de bloques en paralelo DFlash2 con k = 7, precision MXFP8 y modo adaptativo. Segunda, una cache de prefijos sin perdidas en CPU Grace denominada Selene ZKV1, con 120,0 GiB de DRAM y compresion 4,18x en codigo. Tercera, un sidecar de steering v3.5 con abliteracion direccional aplicada en 48 capas base (L02..L49), de las cuales 32 son capas con compuerta condicional de rechazo (L18..L49) mediante una sonda lineal pre-capa con latch monotono, y 23 de 75 capas de foco de expertos MoE con deltas de sesgo de router acotados (clip 0,08) bajo una restriccion de preservacion de codigo (solapamiento top-k >= 0,95). La validacion en conjunto reservado (60 peticiones de rechazo y 60 benignas) reporta 88,33% de recall de rechazo con 5,00% de tasa de activacion en benignas. No se dispone de datos sobre el dataset de entrenamiento del modelo base, el numero de tokens ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva con contexto nativo de 202.752 tokens y hasta 1.048.576 tokens de KV activos en el runtime.
- Razonamiento y generacion de codigo, con cache de prefijos comprimida 4,18x en corpus de codigo.
- Modo dual de steering por peticion: `steering_scale = 0.0` (stock bit-exacto) a `1.0` (abliterado con compuerta de rechazo), con valores continuos intermedios y mezcla de peticiones en el mismo lote.
- Guardrails de salida temprana en la capa 77 (L77) activables bajo demanda.
- Decodificacion especulativa DFlash2 (k = 7, MXFP8, adaptativa) integrada en el runtime.
- Aislamiento automatico de la cache de prefijos y de bloques KV por patron de bits de `core_parameters`.
- Soporte de tool calling, agentes y vision: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de generacion de codigo en produccion: el modelo puede atender tareas de autocompletado y generacion de funciones con contexto de hasta 202.752 tokens nativos, apoyandose en la cache Selene ZKV1 (120 GiB en Grace, compresion 4,18x en codigo) para reutilizar prefijos de repositorio entre peticiones y reducir el tiempo de prefill.
- Atencion al cliente automatizada con conversaciones multi-turno largas: los 1.048.576 tokens de KV activos permiten mantener historiales extensos sin truncar, repartiendo 562.624 tokens en HBM y 485.952 en RAM Grace.
- Despliegue con control de contenido por peticion: en un mismo lote se pueden mezclar peticiones con `steering_scale = 0.0` (comportamiento stock) y `1.0` (abliterado con compuerta de rechazo), lo que permite ofrecer perfiles distintos de moderacion sin duplicar el checkpoint de 450 GiB ni recargar el modelo.
- Investigacion en seguridad y alineamiento: el sidecar de 2,08 MB y la receta calibrada permiten estudiar el efecto de la abliteracion direccional capa a capa (48 capas base, 32 con compuerta condicional, 23 capas MoE con delta de sesgo de router) sin modificar los pesos originales.
- Evaluacion comparativa de tecnicas de steering: al mantener un modo stock bit-exacto (bypass de 0 ULP), el paquete sirve como linea base reproducible para medir el impacto de la abliteracion en calidad y en preservacion de codigo (solapamiento top-k >= 0,95).
- Inferencia de un modelo de 753B en un unico nodo GB300: para equipos con acceso a DGX Station o GB300 que necesitan ejecutar el modelo completo sin cluster multi-GPU, con arranque en frio de 33,0 s y 450,4 GiB cargados en 30,2 s.
- Generacion de codigo con guardrails de salida temprana: la capa L77 permite cortar respuestas que activen el guardrail antes de completar la generacion, con un coste medido de 67,13 tok/s frente a 61,73 tok/s en modo stock.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento proporcionados son mediciones de inferencia del runtime en GB300 (TP1, reparto 128/128):

| Metrica | Valor |
|---|---|
| Decodificacion C=1, n=3, 1.024 tokens (stock) | 61,73 ± 1,50 tok/s |
| Decodificacion C=1, n=3, 1.024 tokens (steered) | 66,58 ± 2,54 tok/s |
| Decodificacion C=1, n=3, 1.024 tokens (steered + guardrail L77) | 67,13 ± 4,17 tok/s |
| Prefill en frio ~16K, n=3 (cliente / servidor) | 5.823,9 ± 321,9 / 6.034,3 ± 347,7 tok/s |
| TTFT en prefill ~16K | 2,819 ± 0,160 s |
| Arranque en frio | 33,0 s (450,4 GiB cargados en 30,2 s) |
| Recall de rechazo (validacion reservada, n=60) | 88,33% |
| Tasa de activacion en benignas (n=60) | 5,00% |
| Compresion de cache ZKV1 en codigo | 4,18x, 0 ventanas fallidas |

## Requisitos de hardware

- VRAM: el paquete completo ocupa 450,42 GiB en disco y se carga integramente en el nodo; el reparto calibrado es 128 GiB en HBM3e y 128 GiB en memoria Grace (96 fijados + 32 movibles + 1 reserva, con 129 GiB de HBM y 160 GiB de Grace asignados).
- GPU: una unica NVIDIA GB300 Blackwell Ultra (SM103, 250,7 GiB de HBM3e) con 496 GiB de Grace LPDDR5X sobre NVLink-C2C, arquitectura aarch64. No requiere GPU RTX auxiliar.
- GPU de consumo: no cabe. El modelo de 753B en NVFP4 y el runtime SM103 no son ejecutables en RTX 4090 ni en GPUs consumer.
- Otras GPU: no disponible; los kernels compilados son especificos de SM103 y el binario distribuido es aarch64.
- Despliegue: exclusivamente mediante NVIDIA/hyperflare-inference v0.7.7 (binario `flare` incluido en `bin/linux-aarch64/`). Transformers, vLLM, SGLang y llama.cpp no pueden cargar los archivos `.core`; para pesos NVFP4 estandar en safetensors debe usarse AxionML/GLM-5.3-NVFP4.
- Latencia y throughput: 61,73 tok/s en decodificacion C=1 en modo stock, 66,58 tok/s en modo steered y 67,13 tok/s con guardrail L77; TTFT de 2,819 s para un prefill de ~16K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Steered-FLARE (este) | 753B (MoE, 256 expertos) | 202.752 nativo; 1.048.576 KV activos en runtime | Flare `.core`, solo GB300 SM103 | zai-model-license | Hugging Face, rama `gb300` |
| AxionML/GLM-5.3-NVFP4 | 753B (MoE) | no disponible | Safetensors NVFP4, cargable en stacks estandar | zai-model-license | Hugging Face |
| RadixArk/GLM-5.3-NVFP4 | 753B (MoE) | no disponible | Safetensors NVFP4 | no disponible | Hugging Face |
| zai-org/GLM-5.3 (base) | 753B (MoE) | 202.752 | Pesos originales | zai-model-license | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- El formato `.core` es propietario de Flare: no es compatible con Transformers, vLLM, SGLang ni llama.cpp, lo que limita su integracion a entornos con hyperflare-inference v0.7.7.
- Dependencia de hardware muy especifica: requiere GB300 Blackwell Ultra (SM103) y Grace sobre NVLink-C2C en aarch64; no hay soporte para otras GPU ni para x86.
- La abliteracion condicional no elimina el riesgo de alucinacion ni de respuestas no deseadas: la validacion reporta 88,33% de recall de rechazo, lo que implica que una fraccion de peticiones de rechazo no se detecta, y un 5,00% de activacion en peticiones benignas.
- El modo steered modifica el comportamiento del modelo respecto al stock; para aplicaciones que exijan fidelidad al modelo original debe usarse `steering_scale = 0.0`.
- La licencia zai-model-license impone restricciones de uso comercial que deben revisarse en el archivo LICENSE antes de desplegar en produccion.
- Los idiomas soportados no estan documentados en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el autor (ebfio) no es el desarrollador original del modelo; se recomienda verificar la integridad del paquete (fingerprint de publisher.json y sha256 del sidecar) antes de usarlo.
- El contexto efectivo depende de la memoria disponible: los 1.048.576 tokens de KV activos requieren el reparto exacto de 562.624 tokens en VRAM y 485.952 en RAM Grace.
- La cache ZKV1 y el aislamiento de prefijos dependen de los patrones de bits de `core_parameters`; cambios en esos parametros invalidan la reutilizacion de cache.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ebfio/GLM-5.3-Steered-FLARE
- Rama gb300: https://huggingface.co/ebfio/GLM-5.3-Steered-FLARE/tree/gb300
- Modelo base NVFP4: https://huggingface.co/AxionML/GLM-5.3-NVFP4
- Modelo base NVFP4 (RadixArk): https://huggingface.co/RadixArk/GLM-5.3-NVFP4
- Modelo base original: https://huggingface.co/zai-org/GLM-5.3
- Runtime Flare: https://github.com/NVIDIA/hyperflare-inference
- Release v0.7.7: https://github.com/NVIDIA/hyperflare-inference/releases/tag/v0.7.7
