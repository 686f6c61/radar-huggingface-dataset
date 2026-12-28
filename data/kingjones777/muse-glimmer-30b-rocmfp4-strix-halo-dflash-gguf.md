# kingjones777/Muse-Glimmer-30B-ROCmFP4-Strix-Halo-DFlash-GGUF

## Resumen

Muse-Glimmer-30B es un modelo multimodal de tipo image-text-to-text de 30.000 millones de parámetros desarrollado por meta-models, con capacidades de razonamiento, tool calling y visión. Esta ficha cubre la variante cuantizada publicada por el usuario kingjones777 en Hugging Face, empaquetada en formato GGUF con tipos de tensor ROCmFP4 y ROCmFPX específicos para GPU AMD Strix Halo (gfx1151), orientada al Ryzen AI Max+ 395 con gráficos Radeon 8060S y memoria unificada de 128 GB.

El autor publica seis cuantizaciones (cuatro ROCmFP4 y dos 8 bits ROCmFPX) junto con un drafter de decodificación especulativa DFlash y el proyector de visión, cubriendo un rango de tamaño de 13,80 a 27,23 GiB y entre 4,25 y 8,39 bits por peso efectivos. La relevancia inmediata radica en que ni la arquitectura `muse-glimmer` ni los tipos de tensor ROCmFP4 existen simultáneamente en el llama.cpp oficial: el autor distribuye un fork de ROCmFPX con el port completo (grafo de texto, proyector de visión y parser de chat) en un único parche aplicable.

El paquete está pensado para ejecución local en hardware AMD con memoria unificada, no para despliegue en GPUs de centro de datos. Las cifras de rendimiento declaradas por el autor sobre un Ryzen AI Max+ 395 son de hasta 663 tok/s en procesamiento de prompt y 72,1 tok/s de generación con el motor Super Roc 0.27.1 y el drafter activado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (los tags indican arquitectura `muse-glimmer` en el fork de llama.cpp) |
| Parametros totales | 30.000 millones (segun la nomenclatura del nombre del modelo; el recuento de parametros en el repo figura como sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens (unica longitud validada por el autor) |
| Tipos de cuantizacion | ROCmFP4 y ROCmFPX (ggml types 100-115), 6 variantes; BPW efectivo de 4,25 a 8,39 |
| Idiomas soportados | No disponible |
| Licencia | other (categoria "other" en Hugging Face; no se detallan condiciones) |
| Formato de pesos | GGUF |
| Tamano del repositorio | 127,3 GB |
| Tamanos de fichero | 13,80 a 27,23 GiB segun cuantizacion |
| Runtime necesario | Fork `kingjones30/ROCmFPX` de llama.cpp con soporte de `muse-glimmer` y tipos ROCmFP4 |
| Hardware objetivo | AMD Ryzen AI Max+ 395 (Strix Halo), Radeon 8060S, gfx1151 |
| Dimension del pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `meta-models/Muse-Glimmer-30B` ni sus datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO). Lo que si documenta el autor es la capa de adaptacion para ejecucion local: el patch `patches/muse-glimmer-complete.patch` (20 ficheros, 81.968 bytes) anade a la base de ROCmFPX el grafo de texto, el proyector de vision y el parser de formato de chat de la arquitectura `muse-glimmer`.

El componente diferencial de este paquete es la decodificacion especulativa mediante un drafter DFlash (fichero `Muse-Glimmer-30B-DFlash2-Q4_K.gguf`, convertido desde `meta-models/Muse-Glimmer-30B-assistant`). Con `n_max=15` el autor reporta una media de 4,13 tokens aceptados por pasada del modelo objetivo. La vision requiere desactivar el flash attention (`-fa off`) y se valido sobre ground truth espacial. El modelo separa razonamiento y respuesta mediante los campos `reasoning_content` y `content`, con un parametro de esfuerzo de razonamiento configurable (`low`, `high`).

## Capacidades

- Generacion de texto en modo chat, con separacion entre razonamiento (`reasoning_content`) y contenido final (`content`).
- Razonamiento explicito con nivel de esfuerzo configurable (`low`/`high`).
- Tool calling y function calling: paridad con el modelo upstream, 6 de 7 casos superados en una suite de 7.
- Capacidad multimodal de imagen a texto: entrada de imagen y texto, con proyector de vision validado sobre ground truth espacial (requiere `-fa off`).
- Decodificacion especulativa con drafter DFlash2: media de 4,13 tokens aceptados por pasada del modelo objetivo.
- Soporte de reutilizacion de cache de prompt en el servidor de inferencia.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Extraccion de caracteristicas (tag `feature-extraction`).

## Casos de uso

- Asistente de razonamiento local en estacion de trabajo AMD: ejecutar el modelo bajo `llama-server` o Super Roc en un Ryzen AI Max+ 395 con 128 GB unificados, aprovechando los 32.768 tokens de contexto validados para sesiones largas de analisis sin depender de la nube.
- Automatizacion con tool calling en un agente local: la paridad de tool calling con el upstream (6/7 en la suite del autor) permite encadenar llamadas a herramientas desde un servidor compatible con la API de chat, con separacion limpia entre trazas de razonamiento y salida final.
- Escritura de codigo asistida con decodificacion especulativa: la generacion en carga de codigo es la mas rapida de las medidas (93,5 tok/s a 4K y 64,3 tok/s a 32K con DFlash2 activo), lo que hace viable completar codigo en un IDE o pipeline de CI en local.
- Analisis de imagenes con entrada de imagen y texto: el proyector de vision permite describir, clasificar o extraer informacion de imagenes, siempre con `-fa off`; resultaria adecuado para clasificacion documental o revision de capturas en un flujo interno.
- Evaluacion y prototipado de cuantizaciones ROCmFP4/ROCmFPX: las seis variantes (13,80 a 27,23 GiB, 4,25 a 8,39 BPW) permiten medir la compensacion entre tamano, velocidad y verbosidad de salida sobre el mismo hardware antes de fijar una configuracion de produccion.
- Servidor de inferencia de un solo nodo para equipos pequenos: con reutilizacion de cache de prompt y procesamiento de prompt entre 569 y 676 tok/s, puede atender peticiones de varios usuarios internos con contexto de 32K.
- Validacion de razonamiento con registro separado: el par `reasoning_content`/`content` permite auditar la cadena de razonamiento en tareas de analisis, algo util en entornos donde se necesita revisar por que el modelo llego a una conclusion.

## Benchmarks y rendimiento

Cifras declaradas por el autor sobre AMD Ryzen AI Max+ 395 (128 GB), ROCm 7.2.4, contexto 32.768, batch 1, temperatura 0. Se muestran tal como aparecen, sin verificacion independiente.

Rendimiento con Super Roc 0.27.1 (2026-12-28, DFlash2 drafter, esfuerzo `high`, mediana de dos arranques de servidor):

| tok/s | Prosa 4K | Codigo 4K | Prosa 32K | Codigo 32K |
|---|---:|---:|---:|---:|
| Procesamiento de prompt | 676 | 673 | 660 | 644 |
| Generacion | 72,5 | 93,5 | 58,1 | 64,3 |

Rendimiento con Super Roc 0.26.9 (2026-12-21, variante ROCmFP4-FAST, drafter DFlash2, 6 tokens borrador, esfuerzo `low`, mediana de 3 ejecuciones):

| | 2K | 8K | 32K |
|---|---:|---:|---:|
| Prompt tok/s | 616 | 599 | 569 |
| Generacion tok/s, codigo | 48,1 | 27,3 | 26,9 |
| Generacion tok/s, prosa | 35,8 | 23,1 | 23,9 |

Otras metricas declaradas:

| Metrica | Resultado |
|---|---:|
| Tokens aceptados por pasada con DFlash (n_max=15) | 4,13 |
| Memoria pico en residencia (modelo + drafter + proyector + KV a 32K) | 19,99 GiB |
| Suite de 27 preguntas con drafter / sin drafter | 27/27 y 27/27 |
| Suite de tool calling | 6/7 |
| Comparativa FAST frente al GGUF oficial kquant-17gb de Meta | 20,31 frente a 16,65 tok/s (1,22x) |
| Tamano FAST frente al kquant-17gb | 13,80 GiB frente a 15,61 GiB |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/unificada estimada: las cuantizaciones ocupan de 13,80 a 27,23 GiB en disco; la memoria pico residente medida con la variante FAST, el drafter, el proyector y KV a 32K es de 19,99 GiB sobre memoria unificada.
- GPU objetivo: AMD Radeon 8060S integrada en Ryzen AI Max+ 395 (gfx1151, Strix Halo), con 128 GB de memoria unificada.
- Compilacion: requiere el fork `kingjones30/ROCmFPX` con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151 -DGGML_NATIVE=ON`. El llama.cpp oficial no carga estos ficheros.
- Cabe en GPU de consumo: no aplica en el sentido habitual; el paquete esta construido para GPU integrada AMD con memoria unificada, no para GPU discreta NVIDIA o AMD de escritorio. No se reportan pruebas en GPUs discretas.
- Opciones de despliegue: `llama-server` del fork ROCmFPX o el motor Super Roc (comando `superroc serve` con `--speculative dflash2 --dflash-model ... -d 6 --context 32768`).
- Rendimiento segun carga: generacion de ~17 a 45 tok/s a 32K en datos del autor, con ~30 tok/s como valor tipico; las tablas superiores recogen las cifras concretas por variante y motor.
- Vision: requiere `-fa off`.

## Comparativa con modelos similares

No hay informacion suficiente sobre modelos comparables en la misma categoria (multimodal de 30.000 millones cuantizado para Strix Halo). Las unicas referencias de comparacion disponibles son las del propio autor frente a cuantizaciones oficiales de Meta del mismo modelo base:

| Modelo | Formato | Tamano | Velocidad (misma caja y flags) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Muse-Glimmer-30B ROCmFP4-FAST (este paquete) | GGUF ROCmFP4 | 13,80 GiB | 20,31 tok/s | other | Hugging Face |
| Muse-Glimmer-30B kquant-17gb (Meta, oficial) | GGUF k-quant | 15,61 GiB | 16,65 tok/s | other | Hugging Face |

Para el resto de alternativas de la misma categoria: no disponible.

## Limitaciones y advertencias

- No carga en llama.cpp oficial: exige el fork `kingjones30/ROCmFPX` con soporte de `muse-glimmer` y de los tipos ROCmFP4/ROCmFPX. Cualquier ecosistema estandar (Ollama, vLLM, TGI) no es compatible sin modificaciones.
- Hardware restringido: las cifras y la compilacion se limitan a gfx1151 (Ryzen AI Max+ 395 / Radeon 8060S). No hay evidencia de funcionamiento en otras GPU.
- Contexto validado solo a 32.768 tokens. No se ha medido mas alla.
- Con el drafter activo, las respuestas greedy no son identicas palabra por palabra a las generadas sin el, porque la pasada de verificacion redondea de forma ligeramente distinta.
- La vision requiere desactivar flash attention (`-fa off`), lo que puede afectar al rendimiento en contexto largo.
- Las medidas de prompt processing no estan instrumentadas de forma separada en todas las configuraciones; el autor remite a una seccion "Not yet measured" para varios datos.
- Licencia "other": las condiciones no se detallan en la model card. Debe verificarse en el repositorio del modelo base antes de cualquier uso comercial o redistribucion.
- Idiomas soportados no declarados en la informacion disponible: no se puede asumir cobertura multilingue.
- Tool calling con 6 de 7 aciertos en la suite del autor: existe un caso de fallo conocido.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones especificas en la informacion disponible.
- El rendimiento declarado procede del propio autor y no cuenta con validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Muse-Glimmer-30B-ROCmFP4-Strix-Halo-DFlash-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Modelo asistente para el drafter: https://huggingface.co/meta-models/Muse-Glimmer-30B-assistant
- Fork ROCmFPX con soporte muse-glimmer: https://github.com/kingjones30/ROCmFPX
- ROCmFPX upstream: https://github.com/charlie12345/ROCmFPX
- Motor Super Roc (release 0.26.9): https://github.com/kingjones30/superroc/releases/tag/v0.26.9
