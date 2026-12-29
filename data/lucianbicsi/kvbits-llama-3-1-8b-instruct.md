# lucianbicsi/kvbits-llama-3.1-8b-instruct

## Resumen

KVBits 2KB/Token Codec es un códec de compresión de caché KV para el modelo base meta-llama/Llama-3.1-8B-Instruct, desarrollado por Lucian Bicsi en el marco del articulo arXiv:2612.40502, titulado "The 2KB Token: Attending Directly to a Shared Cross-Layer KV Cache". No es un modelo de lenguaje nuevo, sino un checkpoint de codec de 403,4 MB que comprime el estado de atencion de 131.072 bytes por token en bf16 a 2.048 bytes por token en int4, una reduccion de 64 veces, y permite que la atencion opere directamente sobre codigos comprimidos sin materializar de nuevo las claves y los valores en precision completa.

El problema que resuelve es el cuello de botella de memoria de la caché KV en inferencia de contexto largo: con 8.000 millones de parametros y una ventana de 128.000 tokens, la caché KV original de 32 capas excede con holgura la VRAM de GPU de 24 GB a partir de lotes pequenos. La propuesta combina un codec cross-layer con decodificacion especulativa sin materializacion (Triton) y una geometria de sectores globales y locales con buffer circular, con la que cada una de las 32 capas lee solo 1.536 de las 4.096 coordenadas int4 compartidas.

Es relevante porque demuestra que es posible atender con perdida minima (98,83 % de la precision bf16 en LongBench a 8 tareas) y ganar rendimiento real: a 32.000 tokens de contexto, un solo L4 de 24 GB pasa de 13,0 tok/s y lote 1 con FlashDecoding exacto a 102,0 tok/s con lote 75 y 2,53 millones de tokens en caché, cifras que el autor reporta como 7,84 veces el pico y un lote 79 veces superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codec de caché KV (int4, cross-layer) para transformer Llama-3.1-8B-Instruct; atencion Triton sin materializacion |
| Parametros totales | No disponible como modelo generativo; el codec es un checkpoint de 403,4 MB acoplado a los 8.000 millones de parametros congelados de Llama-3.1-8B-Instruct |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Ventana del modelo base: 128.000 tokens segun la documentacion de Llama-3.1; el ejemplo de uso configura max_len=32.768 en la caché KVBits |
| Tipos de cuantizacion | Caché KV en int4 (16 niveles impares {-15, ..., 15}); los pesos del modelo base permanecen en bf16 |
| Idiomas soportados | No disponibles en la ficha del codec (los del modelo base Llama-3.1-8B-Instruct) |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE License); el uso con los pesos de Llama-3.1-8B-Instruct queda sujeto ademas a la Meta Llama 3.1 Community License |
| Formato de pesos | Checkpoint PyTorch .pt (kvbits_llama-3.1-8b-instruct_sector1536_r4096_folded.pt, 403,4 MB); tamano del repo: 0,4 GB |

## Arquitectura y entrenamiento

El codec sigue una arquitectura folded cross-layer: un unico espacio compartido de r = 4096 coordenadas int4 (16 niveles impares) codifica la caché KV de las 32 capas de atencion de Llama-3.1-8B-Instruct. Cada capa lee un subconjunto r_layer = 1536, compuesto por g = 256 coordenadas globales compartidas y 1280 correspondientes a un sector de buffer circular ciclico entre capas. Ademas se conserva una ventana exacta con 4 tokens sink, una ventana local de 128 tokens y bloques de 16. La decodificacion se implementa en Triton y atiende directamente sobre los codigos int4 de 2 KB, sin desempaquetarlos a bf16, lo que reduce el trafico de HBM por capa 2,67 veces por debajo de bf16.

El entrenamiento se realizo sin modificar los pesos del modelo base (100 % congelados): 3.600 pasos de destilacion del tipo KL healing auto-destilada en una unica GPU NVIDIA L4 de 24 GB, partiendo de la salida del modelo original como referencia. No se documentan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO; tampoco se especifican innovaciones como atencion lineal o SSM, ya que la innovacion principal es el esquema de compresion y la atencion directa sobre codigos.

## Capacidades

- Herencia de capacidades de Llama-3.1-8B-Instruct: generacion de texto en ingles y otros idiomas, razonamiento, codigo y matematicas, dentro de los limites del modelo base.
- Compresion de caché KV a 64 veces: de 131.072 B/token en bf16 a 2.048 B/token en int4.
- Atencion directa sobre codigos int4 compartidos sin desempaquetado, con decodificacion en kernels Triton.
- Sharding de sectores global y ciclico por capa: r = 4096 coordenadas totales, r_layer = 1536 por capa (256 globales + 1280 locales ciclicos).
- Ventana exacta para tokens recientes y sinks: 4 sinks, 128 tokens de ventana, bloques de 16.
- Integracion con Hugging Face Transformers mediante kvbits.KVBitsCache y past_key_values, sin modificar el modelo; tambien hay interfaz CLI (kvbits generate).
- Soporte de lotes grandes con CUDA Graph en contextos de 32.000 tokens, segun el benchmark del autor.
- Compatibilidad con el modelo base para generacion autoregresiva estandar; no se documentan capacidades especiales adicionales como tool calling o vision en el codec.
- Estado del proyecto: 41 descargas y 0 likes en el momento de la consulta; actualizado el 2026-12-27, un dia despues de su creacion.

## Casos de uso

- Atencion al cliente con conversaciones muy largas: el codec mantiene en 32.000 tokens una caché de solo 2 KB/token, por lo que un servidor con un L4 de 24 GB puede sostener historiales extensos de dialogo multi-turno sin renunciar a las ultimas 128 posiciones exactas y a los tokens sink.
- Servicio de chat de alto lote en GPU consumer: el autor reporta 102,0 tok/s con lote 75 y 22,83 GB en una L4 a 32k, lo que permite desplegar un modelo de 8B para decenas de sesiones concurrentes en hardware modesto.
- Analisis de documentos extensos (informes, contratos, codigo): el modelo base procesa ventanas largas y el codec reduce la memoria necesaria para mantener hasta 2,53 millones de tokens en caché agregada en el benchmark, lo que abre la puerta a procesar corpus largos por lotes.
- Evaluacion de atencion larga en investigacion: el checkpoint permite reproducir el experimento de 32k RULER (85,0 % de exactitud, 100 % en NIAH) y comparar con SnapKV y bf16 exacto en una sola GPU de 24 GB.
- Aceleracion de pipelines de evaluacion de agentes con muchas llamadas: la reduccion de 64 veces en memoria de caché reduce el coste de mantener estado de conversacion en un runtime de inferencia con Transformers, integrándose con past_key_values sin modificar el modelo.
- Prototipado de sistemas de recuperacion de larga duracion: al caber contextos de decenas de miles de tokens en 24 GB, se pueden probar flujos de resumen iterativo sobre historiales completos antes de escalar a hardware mayor.
- Generacion de codigo con contexto de repositorio: el modelo base es apto para codigo y el codec permite mantener archivos extensos en contexto; util para experi­mentos de asistencia de codigo en local en GPU que con bf16 exacto no cabrian.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos sobre meta-llama/Llama-3.1-8B-Instruct en una unica NVIDIA L4 de 24 GB:

| Metodo | Cache / token | LongBench 8 tareas (% bf16) | 32k RULER |
|---|---|---|---|
| Exact bf16 | 131.072 B (1x) | 59,08 (100 %) | 82,5 % |
| SnapKV (500 tok, orthog.) | 2.048 B (64x) | 57,24 (96,89 %) | no disponible |
| KVBits (este codec, 2 KB/tok) | 2.048 B (64x) | 58,39 (98,83 %) | 85,0 % (100 % NIAH) |

| Tamano de lote | Exact bf16 FlashDecoding | KVBits (2 KB/tok) |
|---|---|---|
| B = 1 | 13,0 tok/s (20,4 GB, maximo antes de OOM) | 13,8 tok/s (1,06x) |
| B = 2 | OOM | 24,6 tok/s |
| B = 75 | OOM | 102,0 tok/s (22,83 GB, 7,84x pico) |
| B = 79 | OOM | 100,8 tok/s (23,14 GB, 2,53M tokens en cache, 79x lote) |

## Requisitos de hardware

- VRAM estimada: elcodec ocupa 403,4 MB en disco; en ejecucion requiere el modelo base Llama-3.1-8B-Instruct en bf16 (en torno a 16 GB de pesos) mas la cache KVBits de 2 KB/token. El autor documenta 22,83 GB para B = 75 con 32k de contexto y 23,14 GB para B = 79, todo dentro de 24 GB.
- GPU recomendadas: NVIDIA L4 de 24 GB es el hardware de referencia del entrenamiento y de todos los benchmarks publicados; no se han documentado mediciones en A100, H100 u otras GPU.
- GPU consumer: no es un modelo que quepa completo en una tarjeta de 8-12 GB, dado que los pesos bf16 del base rondan 16 GB; con cuantizacion de los pesos (no soportada por el codec segun la informacion disponible) habria que validar compatibilidad.
- Opciones de despliegue: libreria kvbits (pip install git+https://github.com/hashgrid-labs/kvbits.git) sobre Transformers con attn_implementation="kvbits", y CLI kvbits generate. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 13,8 tok/s con B = 1 a 32k en L4 y 102,0 tok/s con B = 75, segun la tabla del autor.

## Comparativa con modelos similares

| Aspecto | KVBits (este codec) | SnapKV (500 tok, orthog.) | bf16 exacto (FlashDecoding) |
|---|---|---|---|
| Tecnica | Codec int4 cross-layer + atencion Triton directa a codigos | Pruning ortogonal de 500 tokens | Cache KV sin compresion |
| Cache por token | 2.048 B | 2.048 B | 131.072 B |
| LongBench 8 tareas (% bf16) | 98,83 % (58,39) | 96,89 % (57,24) | 100 % (59,08) |
| 32k RULER | 85,0 % (100 % NIAH) | no disponible | 82,5 % |
| Lote maximo a 32k en L4 24 GB | 79 | no disponible | 1 |
| Throughput pico a 32k en L4 | 102,0 tok/s (B = 75) | no disponible | 13,0 tok/s (B = 1) |
| Licencia | MITNC-1.0 + Meta Llama 3.1 | no disponible | Meta Llama 3.1 (Llama-3.1-8B-Instruct) |
| Disponibilidad | Hugging Face, 41 descargas, 2026-12-26 | no disponible | model card publica de Meta |

La comparativa con alternativas equivalentes del mismo tamano o tarea no esta disponible en la informacion proporcionada; SnapKV y bf16 exacto son las unicas referencias publicadas por el autor en la model card.

## Limitaciones y advertencias

- El codec no es un modelo autonomo: solo funciona con los pesos de meta-llama/Llama-3.1-8B-Instruct y la libreria kvbits; no se documenta compatibilidad con otros fines-tunes ni con pesos cuantizados del base.
- La licencia MITNC-1.0 incluye una clausula de prohibicion de uso con Claude ("NO CLAUDE") cuyos terminos exactos conviene leer en el archivo LICENSE antes de un despliegue comercial; ademas, el uso conjunto con Llama-3.1-8B-Instruct esta sujeto a la Meta Llama 3.1 Community License.
- Precisión aproximada, no identica a bf16: 58,39 frente a 59,08 en LongBench (perdida de 1,17 % relativo) y presion sobre el rendimiento en tareas de recuperacion larga; aunque 32k RULER sube a 85,0 % frente a 82,5 %, no debe asumirse rendimiento identico al modelo exacto en todos los dominios.
- Riesgo de alucinacion y sesgos: heredados del modelo base Llama-3.1-8B-Instruct; la ficha del codec no documenta evaluaciones de sesgo ni de toxicidad.
- Idiomas: la ficha no especifica idiomas soportados; debe consultarse la documentacion de Llama-3.1-8B-Instruct.
- Hardware: las cifras de rendimiento provienen de una sola GPU NVIDIA L4 de 24 GB; no se han publicado mediciones en A100, H100 ni GPU consumer.
- Proyecto muy reciente y poco adoptado: 41 descargas, 0 likes, creado el 2026-12-26 y actualizado el 2026-12-27; el modelo de la beta es dependiente de un paquete instalado desde GitHub (no desde PyPI) y de un paper de diciembre de 2026, por lo que la madurez de la implementacion no esta verificada.
- Restricciones de contexto: la ventana de 128.000 tokens es del modelo base; en los ejemplos y benchmarks el codec se usa con max_len de 32.768 y no se documenta comportamiento a 128k.

## Enlaces

- Hugging Face del codec: https://huggingface.co/lucianbicsi/kvbits-llama-3.1-8b-instruct
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper arXiv: https://arxiv.org/abs/2612.40502
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2612.40502
- Repositorio GitHub: https://github.com/hashgrid-labs/kvbits
- Licencia del codec: archivo LICENSE en el repositorio de Hugging Face del modelo
