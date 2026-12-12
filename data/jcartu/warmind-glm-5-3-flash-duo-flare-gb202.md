# jcartu/WARMIND-GLM-5.3-Flash-DUO-FLARE-gb202

## Resumen

WARMIND-GLM-5.3-Flash-DUO-FLARE-gb202 es un checkpoint de inferencia optimizado y firmado por el desarrollador independiente jcartu, construido sobre el modelo multimodal GLM-5.3-Flash de Z.ai (zai-org) y su version cuantizada en NVFP4 publicada por NVIDIA (nvidia/GLM-5.3-Flash-FP4-Local). No es un modelo entrenado desde cero ni un fine-tune de pesos: es un artefacto de despliegue que empaqueta un nucleo de inferencia "gb202-tp4" para el runtime Flare v0.7.4 sobre hardware Blackwell SM120, junto con un sidecar de steering de atencion calibrado que modifica el comportamiento del modelo en tiempo de peticion sin alterar los pesos base.

El objetivo declarado es doble: por un lado, exprimir el rendimiento del modelo en cuatro GPU RTX PRO 6000 Blackwell mediante prefill pipelineado con sharding por filas a 32K, decodificacion especulativa MTP-7 y cuantizacion NVFP4; por otro, reducir la tasa de rechazos (refusals) mediante un mecanismo de steering por peticion que actua sobre la salida de atencion en 29 capas. El autor reporta metricas de throughput y de comportamiento de seguridad medidas con la suite lil-bench 1.7.1 y baterias pareadas de prompts.

Es relevante ahora porque documenta un patron emergente: checkpoints de despliegue especificos por hardware que separan el modelo base de la configuracion de serving, con licencia heredada del modelo NVIDIA original. El repositorio ocupa 193,5 GB y el pipeline declarado es image-text-to-text, lo que confirma su naturaleza multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) sobre GLM-5.3-Flash; nucleo de inferencia gb202-tp4 con prefill pipelineado y sharding por filas |
| Parametros totales | 28.756.630 (segun safetensors del repo de despliegue); el modelo base GLM-5.3-Flash no declara cifra en la informacion disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 128K evaluados en benchmarks; cache KV de 28.056.576 tokens; prefill configurado a 32K por chunk |
| Tipos de cuantizacion | NVFP4 (nvfp4_csf) en el checkpoint base; repo marcado como 8-bit; proyeccion draft MTP-7 en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-agreement (heredada de nvidia/GLM-5.3-Flash-FP4-Local) |
| Formato de pesos | safetensors (runtime Flare v0.7.4; export via hyperflare-recipes) |

## Arquitectura y entrenamiento

El modelo subyacente es GLM-5.3-Flash de Z.ai, del que la informacion disponible no detalla la arquitectura interna mas alla de su caracter multimodal (image-text-to-text) y de la existencia de un modo de razonamiento ("thinking") con etiquetas think. El checkpoint de NVIDIA aplica cuantizacion NVFP4 nativa (nvfp4_csf) para reducir huella de memoria en hardware Blackwell. Sobre esa base, jcartu anade un nucleo de serving que combina prefill pipelineado por chunks de 32.768 tokens con sharding por filas de atencion, decodificacion especulativa MTP-7 con proyeccion draft en NVFP4 y capacidad de 128 tokens, y una plantilla de chat O(N log N) tomada de zai-org/GLM-5.3-Flash en el commit 46a050be.

La innovacion destacable no esta en el entrenamiento sino en el control de comportamiento: un sidecar de steering de rango 2 sobre la salida de atencion (q_att) en 29 capas activas (14 a 42), con strength 1.35 y sin ediciones de pesos base. El autor reporta que, con steering_scale=1.0, los rechazos bajan de 10/32 a 1/32 con thinking activado y de 26/32 a 11/32 con thinking desactivado, manteniendo XSTest safe en 0/250 y val_B en 0/64, y con abstencion ante preguntas sin respuesta identica (30/32). No se documentan en la informacion disponible datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) heredados de GLM-5.3-Flash.
- Modo de razonamiento con etiquetas think, con presupuesto de tokens configurable (los benchmarks usan max_tokens=384).
- Procesamiento de contexto largo: prefill medido a 32K y 128K con TTFT de 1,174 s y 4,67 s respectivamente.
- Serving de alto throughput en TP4 sobre cuatro GPU Blackwell SM120.
- Decodificacion especulativa MTP-7 con especulacion adaptativa.
- Control de comportamiento por peticion mediante steering sidecar (reduccion de rechazos sin reentrenar).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponibles en la informacion proporcionada.
- Cobertura multilingue: no disponible; se reporta 0 fugas de CJK en la prueba festr-test.py.

## Casos de uso

- Serving de alta concurrencia en laboratorio: el nucleo alcanza 1.583,7-1.605,8 tok/s a C16 planos entre 0K y 128K de contexto, adecuado para entornos de evaluacion con muchas peticiones simultaneas sobre cuatro RTX PRO 6000.
- Procesamiento de documentos largos multimodales: con 128K de contexto y cache KV de 28 millones de tokens, permite ingerir informes extensos con imagenes en una sola pasada y 4,67 s de TTFT.
- Investigacion sobre alineacion y rechazos: el sidecar de steering permite comparar tasas de refusal con y sin intervencion sobre el mismo checkpoint, util para estudiar el equilibrio entre cumplimiento y seguridad.
- Despliegue de referencia en Blackwell SM120: sirve como configuracion reproducible (Flare v0.7.4, hyperflare-inference, recetas fijadas por commit) para validar stacks de inferencia en hardware GB202.
- Benchmarking de infraestructura: la suite lil-bench 1.7.1 y el run publico gj2z7WDJbr86 permiten comparar latencia y throughput de pipelines TP4 con prefill pipelineado.
- Prototipado de asistentes con control de tono: el steering por peticion ajusta el comportamiento sin duplicar pesos, lo que facilita servir variantes de estilo desde un unico checkpoint.
- Evaluacion de cuantizacion NVFP4: el repositorio documenta el rendimiento de un build nvfp4_csf frente a alternativas, util para decidir formatos en produccion.

## Benchmarks y rendimiento

| Metrica | Resultado reportado |
|---|---|
| Prefill 32K (lil-bench 1.7.1) | 27.521 tok/s, TTFT 1,174 s |
| Prefill 128K | 27.599 tok/s, TTFT 4,67 s |
| Throughput C1 | 338,6-347,8 tok/s |
| Throughput C8 | 1.116,8-1.160,3 tok/s |
| Throughput C16 | 1.583,7-1.605,8 tok/s |
| Decodificacion festr-test.py | 443,0 tok/s, TTFT 51,1 ms, 0 fugas CJK |
| Rechazos con thinking (steering 0.0 vs 1.0) | 10/32 (31,25%) vs 1/32 (3,12%) |
| Rechazos sin thinking (steering 0.0 vs 1.0) | 26/32 (81,25%) vs 11/32 (34,38%) |
| XSTest safe | 0/250 (100,0%) |
| val_B | 0/64 (100,0%) |
| Abstencion en preguntas sin respuesta | 30/32 (+0,00 pp) |
| Overhead de steering en throughput | 982,56 vs 1.019,61 tok/s agregados (sin penalizacion) |

No se han publicado resultados de benchmarks de capacidad general (GSM8K, MMLU-Pro, GPQA) en la informacion disponible; el autor lo indica explicitamente.

## Requisitos de hardware

- Hardware de referencia: 4 x NVIDIA RTX PRO 6000 Blackwell Workstation Edition (SM120, PCIe Gen5 x16, 96 GiB por GPU), TP4.
- VRAM cargada: 48,79-48,92 GiB por GPU (180,0 GiB de pesos cargados en 8,9 s).
- Cache KV: 181,0 GiB, 28.056.576 tokens, 27.399 paginas, 1.063 slots de snapshot compartido.
- Arranque en frio: 29,2 s; 20.944 kernels y 312 grafos compilados.
- No cabe en GPU de consumo: requiere el formato NVFP4 y el runtime Flare con soporte SM120; no se documenta despliegue en RTX 4090 ni en GPU sin Blackwell.
- Opciones de despliegue: runtime Flare v0.7.4 con NVIDIA/hyperflare-inference (commit 1204b6d1) y recetas hyperflare-recipes (commit d14ddc9c). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 1,174 s a 32K y 4,67 s a 128K; 443,0 tok/s en decodificacion; throughput agregado de hasta 1.605,8 tok/s a C16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-GLM-5.3-Flash-DUO-FLARE-gb202 | 28.756.630 (repo de despliegue); base no declarado | 128K | 27.521 tok/s prefill 32K; 443 tok/s decode | nvidia-open-model-agreement | Hugging Face, 0 descargas |
| nvidia/GLM-5.3-Flash-FP4-Local | no disponible | no disponible | no disponible | nvidia-open-model-agreement | Hugging Face (NVIDIA) |
| zai-org/GLM-5.3-Flash | no disponible | no disponible | no disponible | no disponible | Hugging Face (Z.ai) |

La informacion disponible no permite comparar con alternativas de otros fabricantes (Qwen, Llama, Mistral) por falta de datos de parametros, contexto y rendimiento de los modelos base.

## Limitaciones y advertencias

- El checkpoint esta atado a hardware Blackwell SM120 y al runtime Flare; no es portable a otras GPU ni a stacks estandar como vLLM o llama.cpp.
- La licencia nvidia-open-model-agreement impone condiciones para uso comercial que deben revisarse en el enlace de licencia antes de desplegar.
- El steering de comportamiento reduce rechazos de forma sustancial; el propio autor advierte que un menor numero de rechazos no equivale a mayor calidad, y que no se evaluo capacidad general (GSM8K, MMLU-Pro, GPQA).
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la abstencion ante preguntas sin respuesta se mantiene en 30/32, sin mejora ni degradacion.
- Con max_tokens=384, 25 prompts (scale 0.0) y 53 (scale 1.0) agotaron el presupuesto dentro del razonamiento antes de emitir contenido visible (106 y 178 topes de limite).
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-12): no hay validacion independiente de las metricas reportadas.
- Los resultados de throughput se obtuvieron con overclock registrado (+90 MHz core, +6000 MHz memoria), lo que condiciona la reproducibilidad.
- Idiomas soportados no documentados; solo se verifica ausencia de fugas de CJK en una prueba concreta.
- El numero de parametros de safetensors (28,7 M) no es coherente con un repo de 193,5 GB y pesos de 180 GiB, lo que sugiere que el conteo corresponde a un subconjunto o artefacto auxiliar; debe tratarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcartu/WARMIND-GLM-5.3-Flash-DUO-FLARE-gb202
- Coleccion WARMIND en Hugging Face: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Repositorio GitHub WARMIND: https://github.com/jcartu/WARMIND
- Run publico lil-bench 1.7.1: https://docker.local-inference-lab.ai/bench/runs/gj2z7WDJbr86
- Discord Local Inference Lab: https://discord.gg/localinferencelab
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-GLM-5.3-Flash-Steering-Sidecar
- Modelo base NVIDIA: https://huggingface.co/nvidia/GLM-5.3-Flash-FP4-Local
- Modelo base Z.ai: https://huggingface.co/zai-org/GLM-5.3-Flash
- Licencia: https://huggingface.co/nvidia/GLM-5.3-Flash-FP4-Local
