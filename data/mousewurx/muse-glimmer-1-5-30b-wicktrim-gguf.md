# MouseWurX/Muse-Glimmer-1.5-30B-WickTrim-GGUF

## Resumen

Muse-Glimmer-1.5-30B-WickTrim-GGUF es una cuantizacion de 3 bits en formato GGUF del modelo Muse Glimmer 1.5 30B de Meta, publicada por el usuario MouseWurX. El objetivo es ofrecer una version de 11,5 GB que quepa en tarjetas graficas de 16 GB de VRAM manteniendo una fidelidad al modelo original en BF16 superior a la del archivo estandar de llama.cpp del mismo tamano. Es un modelo solo de texto, orientado a conversacion.

La relevancia de esta ficha radica en la tecnica de cuantizacion empleada, denominada WickTrim, que combina una asignacion de tipos por matriz bajo un presupuesto exacto de bytes (inspirada en el metodo RCO de ISTA DASLab), una matriz de importancia (imatrix) y un redondeo aprendido que optimiza la salida real de cada capa en lugar de operar columna a columna. Segun los datos del autor, el archivo alcanza una divergencia KL de 0,068 frente al modelo BF16 en wikitext-2, frente a 0,105 del IQ3_XXS estandar de llama.cpp.

El modelo base tiene 27.854.794.240 parametros segun los metadatos del Hub y se distribuye bajo licencia Apache-2.0. No se han publicado en la informacion disponible datos sobre arquitectura interna, longitud de contexto, idiomas soportados ni resultados de benchmarks del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixto de 3 bits; el archivo publicado usa el plan WICK-3-R con tipos estandar de llama.cpp (el archivo concreto es IQ3_XXS, 11,50 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Muse Glimmer 1.5 30B en la documentacion proporcionada: no se indica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de capas, dimensiones o mecanismos de atencion. Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Lo que si se documenta es el proceso de cuantizacion aplicado por MouseWurX, que consta de tres pasos. Primero, se estima el coste de cuantizar cada matriz de pesos con cada tipo estandar de llama.cpp y se calibra esa estimacion con seis capas cuantizadas de forma real. Segundo, se asigna a cada una de las 416 matrices el tipo estandar que minimiza el coste total bajo un presupuesto exacto de bytes equivalente al que gasta IQ3_XXS estandar, siguiendo la idea de asignacion bajo presupuesto de RCO (ISTA DASLab). Tercero, se aplica un redondeo aprendido que elige codigos y escalas dentro de los bloques en funcion de su efecto sobre la salida real de la capa, con el mismo objetivo que GSQ (ISTA DASLab, arXiv:2604.18556) pero con busqueda propia. No se recorto ni se reentreno ningun peso.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Modelo solo de texto: no se declaran capacidades de vision, audio ni multimodalidad.
- No se documentan en la informacion disponible capacidades de razonamiento extendido, modo de pensamiento, tool calling ni uso como agente.
- Capacidades multilingues: no disponibles.
- Compatibilidad con endpoints: el repositorio incluye la etiqueta `endpoints_compatible`.
- Todos los tensores son de tipos estandar de llama.cpp, por lo que el archivo es cargable por llama.cpp y las aplicaciones construidas sobre el, siempre que la version soporte Muse Glimmer 1.5.

## Casos de uso

- Despliegue en tarjetas de 16 GB: el archivo de 11,50 GB esta dimensionado para caber en GPU consumer de 16 GB de VRAM, lo que permite ejecutar un modelo de casi 28.000 millones de parametros en equipos de gama alta sin recurrir a servidores.
- Asistentes conversacionales locales: la etiqueta `conversational` y el soporte de llama-server con `--jinja` permiten montar un servidor de chat compatible con plantillas Jinja en una estacion de trabajo.
- Evaluacion de tecnicas de cuantizacion: el repositorio publica metricas de divergencia KL frente a BF16 en wikitext-2 y en codigo C/C++ de llama.cpp, lo que lo convierte en un caso de referencia para comparar planes de cuantizacion mixta.
- Generacion de codigo con modelos cuantizados: el autor reporta una divergencia KL de 0,057 en el test de codigo C y C++ de llama.cpp, inferior a la del IQ3_XXS estandar (0,082), lo que lo hace adecuado para tareas de autocompletado o generacion de codigo en entornos con VRAM limitada.
- Integracion en pipelines de inferencia local: al usar tipos estandar de llama.cpp, el archivo puede servirse con llama-server y consumirse desde clientes compatibles con la API de llama.cpp.
- Investigacion sobre redondeo aprendido: el codigo de las herramientas (`plain_correct.py`, `plain_plan.py`, `iq_round.py`) es abierto, lo que permite reproducir el metodo sobre otros modelos.
- Prototipado de aplicaciones de chat sin conexion: el tamano reducido y el formato GGUF facilitan el despliegue en portatiles con GPU de 16 GB para pruebas de concepto.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan el archivo WickTrim con un plan de redondeo ordinario del mismo tamano y con el IQ3_XXS estandar de llama.cpp. Las metricas son divergencia KL media frente al modelo BF16 (menor es mejor), coincidencia de la palabra siguiente mas probable y velocidad de escritura medida en una A100 80GB PCIe alquilada.

| Archivo | Tamano | KLD wikitext-2 | Misma palabra top | KLD en codigo | Velocidad |
|---|---|---|---|---|---|
| `Muse-Glimmer-1.5-30B-WICK-3-R-IQ3_XXS.gguf` | 11,50 GB | 0,068 | 90,4% | 0,057 | 52 t/s |
| Mismo plan con redondeo ordinario (no publicado) | 11,50 GB | 0,080 | 89,2% | 0,056 | 52 t/s |
| IQ3_XXS estandar de llama.cpp | 11,50 GB | 0,105 | 87,6% | 0,082 | 50 t/s |

La evaluacion se realizo sobre 32 fragmentos de 2.048 tokens. El test de codigo emplea el codigo fuente C y C++ de llama.cpp. La matriz de importancia y el redondeo se calcularon con texto de Wikipedia y codigo de la propia aplicacion del autor, distintos de los textos de test. El hash sha256 del archivo empieza por `9d6ecdc13d37a579`.

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica que la velocidad en tarjetas domesticas, el contexto que cabe en 16 GB y las puntuaciones en tareas no han sido probados en su laboratorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 11,50 GB; con overhead de contexto y cache KV, el autor lo dimensiona para tarjetas de 16 GB de VRAM.
- GPU recomendadas: el autor menciona tarjetas de 16 GB como objetivo de diseno; las pruebas de velocidad se realizaron en una A100 80GB PCIe.
- Cabe en GPU consumer: si, en modelos de 16 GB de VRAM (por ejemplo, gama RTX 4080/4090 o equivalentes), segun la afirmacion del autor; no se han publicado mediciones en esas tarjetas.
- Opciones de despliegue: llama.cpp y aplicaciones construidas sobre el. El autor lo midio en Lamplight en el commit `57d81b408243b808358ccfc7cb0db289322abdc4`. Otros motores no estan probados en su laboratorio.
- Comando de ejemplo: `./build/bin/llama-server -m Muse-Glimmer-1.5-30B-WICK-3-R-IQ3_XXS.gguf --jinja -ngl 99`.
- Latencia y throughput: 52 t/s de velocidad de escritura en A100 80GB PCIe; no se publican datos de latencia ni de throughput en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-WickTrim-GGUF (este) | 27.854.794.240 | no disponible | KLD 0,068 en wikitext-2 frente a BF16 | Apache-2.0 | GGUF, 11,50 GB |
| Muse-Glimmer-1.5-30B (base, BF16) | 27.854.794.240 | no disponible | Referencia (KLD 0) | Apache-2.0 | Modelo base en Hugging Face |
| IQ3_XXS estandar de llama.cpp del mismo modelo | 27.854.794.240 | no disponible | KLD 0,105 en wikitext-2 | Apache-2.0 | GGUF, 11,50 GB |
| ISTA-DASLab Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF | no disponible | no disponible | No comparado por el autor (sin probar) | no disponible | GGUF en Hugging Face |

## Limitaciones y advertencias

- El modelo base no documenta en la informacion disponible su arquitectura, contexto maximo ni idiomas, por lo que no se pueden garantizar prestaciones concretas en esos aspectos.
- La cuantizacion a 3 bits introduce degradacion frente al BF16: KLD de 0,068 en wikitext-2 y 0,057 en codigo, con un 90,4% de coincidencia en la palabra siguiente mas probable. No es equivalente al modelo original.
- Las metricas de calidad y velocidad se obtuvieron en una A100 80GB PCIe; el rendimiento en GPU consumer de 16 GB no esta medido.
- El contexto que cabe en 16 GB de VRAM no esta cuantificado por el autor.
- Solo se ha verificado la carga en llama.cpp y Lamplight; otros motores no estan probados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es de Meta y el autor remite a la licencia de Meta.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MouseWurX/Muse-Glimmer-1.5-30B-WickTrim-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Video sobre WickTrim: https://www.youtube.com/watch?v=-PIdIcnToFA
- Paper de WickTrim: https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Repositorio de la primera version del metodo: https://huggingface.co/MouseWurX/Muse-Glimmer-1.5-30B-WickTrim-work
- Paper GSQ (ISTA DASLab): https://arxiv.org/abs/2604.18556
- Repositorio Lamplight: https://github.com/MouseWurX/lamplight
- Herramientas de cuantizacion (repositorio Bob): https://github.com/MouseWurX/Bob
- Archivos GSQ-RCO de ISTA DASLab: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
