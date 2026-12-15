# mittwald/clef-2-FP8

## Resumen

Clef-2-FP8 es una cuantizacion en FP8 de Clef-2, el modelo multimodal de decision desarrollado por Cloudflare. No es un modelo generativo de texto: recibe un estado (texto, JSON o imagenes) junto con un esquema de preguntas tipadas (`noul`, `choice`, `score`) y devuelve, en un unico forward pass, una probabilidad para cada opcion permitida. La cuantizacion la ha realizado mittwald, que no esta afiliada a Cloudflare ni cuenta con su respaldo.

El checkpoint parte del backbone Qwen4-35B-A3B (mezcla de expertos con encoder de vision y tablas de n-gramas PLE) mas la cabeza de esquema conjunta de Cloudflare. Solo se cuantizan los expertos enrutados (40 capas x 256 expertos x gate/up/down) a FP8 E4M3 con escalas de bloque 128x128; el resto de tensores, incluida la cabeza de esquema, permanece byte a byte identico a la release original. El resultado reduce el peso en GPU de 66 GiB a 36,7 GiB (-44 %) manteniendo una precision practicamente identica (86,2 % frente a 86,0 % en la suite de evaluacion), lo que permite servirlo en una sola GPU de 96 GB con margen.

Es relevante ahora porque habilita el despliegue de un modelo de decision multimodal de gran tamano en infraestructura de una sola tarjeta, con una perdida de fidelidad respecto al BF16 del 1,4 % en coincidencia de respuesta principal y una divergencia KL media de 0,0038.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4-35B-A3B (mezcla de expertos, encoder de vision, tablas PLE de n-gramas) + cabeza de esquema conjunta de Cloudflare |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (valor por defecto `max_length` de Cloudflare) |
| Tipos de cuantizacion | FP8 E4M3 en expertos enrutados, escalas de bloque 128x128, round to nearest; activaciones cuantizadas dinamicamente en inferencia; resto de tensores sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (archivo de licencia de Cloudflare sin modificar) |
| Formato de pesos | `compressed-tensors`, `float-quantized` (safetensors) |
| Tamano del repositorio | 81,7 GB |
| Memoria en GPU (vLLM) | 36,7 GiB; las tablas PLE de n-gramas (41 GB) permanecen en RAM del host con `--engram-config '{"cpu_offload":true}'` |
| Modelo base | Cloudflare/clef-2 (revision `0fe0dd34811ce7402715d7f37ea48ae3147394df`) |
| Libreria | vLLM |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4-35B-A3B: un transformer de mezcla de expertos con encoder de vision y tablas de n-gramas PLE, al que Cloudflare anade una cabeza de esquema conjunta que produce probabilidades sobre opciones tipadas en un solo paso. No genera texto libre; su salida es una distribucion de probabilidad por pregunta.

La cuantizacion afecta exclusivamente a los expertos enrutados (aproximadamente 64 de los 67 GB que residen en GPU), que se convierten a FP8 E4M3 con escalas de bloque 128x128 y redondeo al mas cercano. FP8 con round to nearest no requiere estadisticas de calibracion, por lo que los pesos no contienen datos de calibracion. El resto de tensores (atencion, atencion lineal, hiperconexiones, expertos compartidos, routers, normas, encoder de vision, embeddings, `lm_head`, tablas PLE, cabeza MTP y cabeza de esquema conjunta) se mantiene sin cambios. El script `recipe/quantize.py` verifica tras la escritura que cada uno de esos tensores es byte a byte identico al original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base, ya que la model card remite a la documentacion de Cloudflare para todo lo relativo al modelo original.

## Capacidades

- Decision multimodal: recibe texto, JSON e imagenes y devuelve probabilidades por opcion en un unico forward pass.
- Preguntas tipadas: soporta los tipos `noul` (booleano), `choice` (seleccion entre opciones) y `score` (puntuacion sobre criterios).
- Procesamiento de imagenes: hasta 4 imagenes por peticion; audio y video se rechazan con HTTP 400.
- Sin generacion de texto: el modelo no produce respuestas en lenguaje natural, solo distribuciones de probabilidad.
- Ventana de contexto de 16.384 tokens para el estado de entrada.
- Endpoint `/v1/systemone` en vLLM con el plugin `clef2_vllm_plugin.py`.
- Sin tope de 26 opciones en la estrategia de esquema conjunto (a diferencia de la estrategia por defecto de vLLM).
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible (el modelo no es generativo).
- Capacidades multilingues: no disponible.

## Casos de uso

- Clasificacion de incidencias en soporte tecnico: el modelo recibe la descripcion textual del problema y un esquema con preguntas como "es una caida de servicio" (`noul`) y "urgencia" (`score`), y devuelve probabilidades por opcion en un solo paso, sin generacion de texto. Adecuado por su latencia de decenas de milisegundos y su capacidad de evaluar multiples preguntas simultaneamente.
- Triaje de tickets con imagenes: al aceptar hasta 4 imagenes por peticion, permite clasificar capturas de error o estados de interfaz junto con el texto del ticket, devolviendo probabilidades para cada categoria.
- Enrutamiento de solicitudes en pipelines de atencion al cliente: el esquema `choice` permite asignar cada conversacion a un departamento o cola con una distribucion de probabilidad, util para umbrales de confianza y escalado a revision humana.
- Evaluacion de riesgo o prioridad: el tipo `score` con criterios ordenados ("Puede esperar", "Esta semana", "Hoy") permite puntuar solicitudes de forma consistente y auditable.
- Moderacion o validacion de estados estructurados: al aceptar JSON como estado de entrada, puede evaluar registros estructurados contra un esquema de preguntas tipadas, por ejemplo para validar coherencia de datos antes de procesarlos.
- Despliegue en una sola GPU de 96 GB: con 36,7 GiB de pesos en GPU y las tablas PLE en RAM del host, es viable en una RTX PRO 6000 Blackwell Server Edition, lo que facilita entornos de produccion con una unica tarjeta.
- Clasificacion por lotes de alta concurrencia: al ser cada peticion un unico prefill, con `--max-num-batched-tokens 16384` y 4 GiB de KV cache se pueden procesar lotes de hasta 64 secuencias simultaneas.

## Benchmarks y rendimiento

| Metrica | BF16 (release) | clef-2-FP8 |
|---|---|---|
| Peso en GPU (vLLM) | 66 GiB | 36,7 GiB (-44 %) |
| Precision "gold", 1.480 registros, 9 tareas | 86,0 % | 86,2 % |
| Misma respuesta principal que BF16 | - | 98,60 % |
| Divergencia KL media respecto a BF16 | - | 0,0038 |
| Latencia mediana por peticion (una a la vez) | 77 ms (vLLM) | 94 ms |

La suite de evaluacion consta de 1.480 registros de los splits de test de nueve datasets publicos, generada con `recipe/validation/build_suite.py` (semilla 20261214). Todas las ejecuciones se realizaron el 14 de diciembre de 2026 en una RTX PRO 6000 Blackwell Server Edition. La referencia BF16 es `load_release_model` de Cloudflare sobre transformers 5.27.1.

## Requisitos de hardware

- VRAM para inferencia: 36,7 GiB de pesos en GPU; con `--max-num-batched-tokens 16384` el motor utilizo 50,0 GiB en la tarjeta y 43,8 GiB de RAM del host.
- Las tablas PLE de n-gramas (41 GB) permanecen en RAM del host mediante `--engram-config '{"cpu_offload":true}'`.
- KV cache: 4 GiB (170.104 tokens) es suficiente con `--max-num-batched-tokens 16384`; el prefix caching no aporta beneficio y puede desactivarse.
- GPU recomendada: NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB), donde se valido el despliegue. No se dispone de datos de otros modelos de GPU.
- Cabe en GPU de consumo: no disponible; el peso en GPU de 36,7 GiB mas el estado de ejecucion excede la VRAM de las GPU de consumo habituales.
- Despliegue: vLLM nightly `vllm/vllm-openai:cu135-nightly-44d15cc43dd72c1ef9eca8e37ff08704897eb7b8` (vLLM `0.35.0rc1.dev928+g44d15cc43`, transformers 5.27.1) con el plugin `recipe/serve/clef2_vllm_plugin.py` en `PYTHONPATH`. Las versiones publicadas de vLLM hasta 0.35.0 no pueden cargar Clef-2 porque su transformers no reconoce el tipo `qwen4_moe`.
- Latencia: mediana de 94 ms por peticion con una peticion a la vez (frente a 77 ms del BF16).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (suite de 9 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-2-FP8 | no disponible (Qwen4-35B-A3B) | 16.384 | 86,2 % | Apache 2.0 | Hugging Face (mittwald/clef-2-FP8) |
| Cloudflare/clef-2 (BF16) | no disponible (Qwen4-35B-A3B) | 16.384 | 86,0 % | Apache 2.0 | Hugging Face (Cloudflare/clef-2) |

No se dispone de datos de otros modelos comparables de la misma categoria (modelos de decision multimodal con esquema tipado) en la informacion proporcionada.

## Limitaciones y advertencias

- No es una release de Cloudflare ni cuenta con su respaldo; mittwald no esta afiliada a Cloudflare.
- El modelo no genera texto: solo devuelve probabilidades sobre opciones de un esquema tipado, por lo que no sirve para tareas generativas.
- Audio y video no estan soportados: se rechazan con HTTP 400; el maximo es de 4 imagenes por peticion.
- Las versiones publicadas de vLLM hasta 0.35.0 no cargan el modelo; se requiere la nightly indicada y el plugin `clef2_vllm_plugin.py`.
- La cuantizacion introduce una divergencia respecto al BF16: 98,60 % de coincidencia en la respuesta principal y 1,4 % de respuestas distintas en la suite evaluada.
- Las tablas PLE (41 GB) deben residir en RAM del host; sin el offload configurado el despliegue no es viable en una sola GPU de 96 GB.
- El prefix caching no aporta beneficio y puede desactivarse.
- Riesgo de alucinacion, sesgos conocidos y limitaciones de idioma: no disponible en la informacion proporcionada; deben consultarse en la model card de Cloudflare/clef-2.
- Licencia Apache 2.0 con el archivo de licencia de Cloudflare sin modificar; deben revisarse los terminos de la release original para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/mittwald/clef-2-FP8
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Backbone: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web de mittwald: https://www.mittwald.de
