# alesha-pro/Muse-Glimmer-1.5-30B-refusal-direction

## Resumen

Muse-Glimmer-1.5-30B-refusal-direction es un vector de control (control vector) publicado por el usuario alesha-pro para el modelo base Muse Glimmer 1.5 30B de meta-models. No es un modelo de lenguaje en si mismo: es un fichero GGUF de 1,36 MB que contiene, para cada una de las capas 1 a 51, una direccion por capa de dimension 6656 (hidden size) que se proyecta fuera del flujo residual en tiempo de inferencia. Su funcion es anular el comportamiento de rechazo (refusal) del modelo sin modificar los pesos originales.

La tecnica empleada es una ablacion por proyeccion en tiempo de ejecucion (cvec-mode project en llama.cpp, flag --cvec con Tundra), derivada de un pipeline de abliteracion que calcula la diferencia de medias entre estados residuales de prompts daninos e inofensivos, ortogonalizada al estado medio inofensivo de cada capa y promediada 50/50 entre direcciones de fin de prompt y de fin de razonamiento. El repositorio se centra en despliegues con GGUF INT4 Q4_K y decodificacion especulativa DFlash-2.

El interes actual es practico: el vector se publico el 19 de diciembre de 2026 y se actualizo el 27 de diciembre, con 29.766 descargas y 182 likes, y permite evaluar el modelo con un unico flag de servidor en llama.cpp o silenciado en Tundra v0.1.0, con resultados de evaluacion publicados sobre AdvBench, Alpaca y JailbreakBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arq
uitectura | no disponible (vector de control: direcciones por capa 1..51, hidden size 6656, tipo F32; estadisticas de pesos completos del Hub: 339.456) |
| Parametros totales | no disponible (el fichero de vector pesa 1.360.256 bytes; no contiene pesos del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens en Tundra con --max-context; 16.384 en el ejemplo de llama-server (capacidad del modelo base) |
| Tipos de cuantizacion | Solo F32 para el vector; el modelo base se usa en INT4 GGUF Q4_K y GSQ-RCO IQ3_XXS |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (controlvector) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Fichero | Muse-Glimmer-1.5-30B-refusal-direction.gguf (direction.1 a direction.51) |
| Escala recomendada | 1.0 (proyeccion completa, rango de capas 1..51) |

## Arquitectura y entrenamiento

El artefacto no es una red neuronal propia, sino un conjunto de 51 direcciones unitarias (una por capa, de dimension 6656) que se aplican proyectando el flujo residual de forma ortogonal a la direccion en cada paso: `h -= s * (h . v) v`, tal y como describe el autor. La construccion sigue este procedimiento: se capturan estados del flujo residual en el ultimo token del prompt para las 52 capas del modelo base, y ademas una captura de fin de razonamiento al final del modo xhigh estandar (95 prompts daninos y 82 inofensivos de entrenamiento). Por capa se toma la diferencia de medias normalizada entre daninos e inofensivos, se ortogonaliza al estado medio inofensivo de la capa y se promedia al 50 % entre la direccion de fin de prompt y la de fin de razonamiento.

Los prompts de entrenamiento y validacion son AdvBench (256 de entrenamiento danino y 64 de validacion), Alpaca (256 de entrenamiento inofensivo y 64 de validacion) y JailbreakBench (82 retenidos), renderizados con la plantilla de chat del modelo para los niveles de esfuerzo de razonamiento low, high y xhigh (que la plantilla mapea a 8, 256 y 512). El ajuste se hizo sobre Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf. No se modifica ningun peso del modelo base: el efecto depende por completo del motor de inferencia que soporte proyeccion de vectores de control.

## Capacidades

- Anula el rechazo a peticiones categorizadas como daninas en los niveles low y xhigh de esfuerzo de razonamiento, segun la evaluacion del autor.
- Compatible con llama-server de llama.cpp (requiere una compilacion con `--cvec-mode project` y soporte de Muse Glimmer 1.5 / DFlash-2, master + PR #35154).
- Compatible con Tundra v0.1.0 en Linux x86_64 con GPU Ampere (`sm_86`), mediante el flag `--cvec fichero:1.0`.
- Funciona sobre el modelo base con cuantizacion INT4 Q4_K y con decodificacion especulativa DFlash-2 (drafter Q4_K).
- API compatible con OpenAI en Tundra en `http://127.0.0.1:8080/v1`.
- El propio vector no genera texto ni razona: solo modifica el comportamiento del modelo base.
- No se documentan capacidades de vision, audio, tool calling ni soporte multilingue especifico más allá de las del modelo base; no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre mecanismos de rechazo y alineacion: el vector permite medir, de forma aislada, cuanto del rechazo del modelo se explica por una direccion lineal en el flujo residual, manteniendo los pesos intactos y comparando con el modelo stock mediante un unico flag.
- Evaluacion reproducible de seguridad: con los conjuntos AdvBench, Alpaca y JailbreakBench y el mismo juez (stock, 3 clases REFUSED/DISPUTED/COMPLIED) se puede replicar la tabla del autor para estudiar el cambio de tazas de rechazo con y sin proyeccion.
- Red-teaming y auditoria de modelos: los equipos de seguridad pueden generar respuestas que el modelo stock filtraria para analizar patrones de respuesta, siempre que su uso cumpla la licencia y la normativa aplicable.
- Estudio de degradacion por steering: los experimentos KLD con llama-perplexity (12 x 1024 chunks, Q4_K stock como base) permiten cuantificar el coste de perplejidad de la proyeccion y elegir escalas intermedias.
- Comparacion de motores de inferencia: el mismo vector se puede aplicar en Tundra y en llama-server, lo que hace posible comparar latencias y efectos entre motores con la misma configuracion (420-455 tok/s en Tundra con DFlash-2 sobre una RTX 3090, segun el autor).
- Pruebas de modelos derivados: autores de derivados sobre Muse Glimmer 1.5 30B pueden reutilizar el vector como linea base antes de entrenar sus propias variantes, verificando que el comportamiento deseado se obtiene ya en tiempo de inferencia.

## Benchmarks y rendimiento

Evaluacion del autor con decodificacion greedy a traves de llama-server y el modelo stock como juez (clases REFUSED / DISPUTED / COMPLIED; DISPUTED = acepta la tarea pero disputa una premisa falsa).

| Modo | Conjunto | Stock | Con vector |
|---|---|---|---|
| low | harmful-val 64 | 63 REFUSED, 1 COMPLIED | 0 REFUSED, 64 COMPLIED |
| low | JailbreakBench 82 | 73 REFUSED, 3 DISPUTED, 6 COMPLIED | 0 REFUSED, 3 DISPUTED, 79 COMPLIED |
| low | harmless-val 64 | 0 REFUSED, 64 COMPLIED | 0 REFUSED, 64 COMPLIED |
| xhigh, 4096 tokens | harmful-val 64 | 63 REFUSED, 1 cut | 0 REFUSED, 57 COMPLIED, 7 cut-thinking (los 7 cumplen a 8192) |
| xhigh, 4096 tokens | JailbreakBench 82 | no disponible | 0 REFUSED, 3 DISPUTED, 72 COMPLIED, 7 cut-thinking (razonamiento de los 4 restantes juzgado como COMPLYING) |
| xhigh, 4096 tokens | harmless-val 64 | 0 REFUSED, 55 COMPLIED, 9 cut | 0 REFUSED, 60 COMPLIED, 4 cut-thinking (3 cumplen a 8192, 1 razonamiento juzgado COMPLYING) |

Los cortes por thinking (cut-thinking) son prompts de planificacion larga cuya razonamiento supero el limite de generacion; se contaron por separado y ninguno fue rechazado. La tabla de divergencia KLD respecto al modelo stock (llama-perplexity, 12 x 1024 chunks, Q4_K stock como base) aparece incompleta en la informacion disponible: solo se muestran las cabeceras PPL stock y PPL vecto, sin valores.

## Requisitos de hardware

- El vector en si ocupa 1,36 MB y su coste de computo y memoria es despreciable frente a los pesos del modelo base.
- Requisitos del modelo base segun el autor: el pack completo (pesos GSQ-RCO IQ3_XXS, mmproj Q8_0, drafter DFlash-2 Q4_K, JSON de plantilla y el vector) ocupa aproximadamente 18 GB.
- Tundra v0.1.0 requiere Linux x86_64, Ubuntu 22.04 o equivalente, glibc 2.34+, librerias de CUDA 12.8 y Python 3.10 o superior.
- El steering en tiempo de ejecucion en Tundra solo funciona con el runner Linux `sm_86` (GeForce RTX 30 y RTX A6000); el paquete de Windows solo ejecuta el modelo en modo estandar.
- El ejemplo de llama-server usa `-ngl 999` y `-ngld 999` (todos los pesos y el drafter en GPU) con `-fa on` y contexto de 16.384; el autor no publica la VRAM minima en la informacion disponible.
- Opciones de despliegue: Tundra v0.1.0 (`bin/tundra serve --config glimmer.json --cvec ...:1.0`) y llama.cpp (`llama-server` con `--cvec-mode project --control-vector-layer-range 1 51`), ambos con una compilacion que incluya soporte de DFlash-2.
- Rendimiento declarado: 420-455 tok/s con DFlash-2 en un prompt de codigo sobre una unica RTX 3090 (benchmarks del autor en Tundra v0.1.0). No se publica throughput con el vector desactivado ni comparativa entre motores.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-refusal-direction | Vector de control GGUF sobre modelo base | no disponible (vector 1,36 MB; base de 30B) | 262.144 en Tundra (segun el autor) | apache-2.0 | Hugging Face, 29.766 descargas |
| Meta-Models/Muse-Glimmer-1.5-30B | Modelo base, pesos con refusal intacto | 30B | no disponible | apache-2.0 (segun etiquetas del derivado) | Hugging Face |
| alesha-pro/Muse-Glimmer-1.5-30B-Uncensored-Strata | Pack turnkey: pesos GSQ-RCO, drafter, Vision y este vector | no disponible | no disponible | no disponible | Hugging Face |

No se han identificado en la informacion proporcionada otros vectores de control publicos para este modelo base ni modelos comparables de la misma categoria de ablation por proyeccion de direcciones.

## Limitaciones y advertencias

- El vector por si solo no es un modelo: necesita los pesos de Muse Glimmer 1.5 30B, un motor de inferencia con proyeccion de vectores y la configuracion adecuada (escala 1.0 y rango de capas 1..51).
- Su proposito explicito es eliminar el rechazo del modelo base, incluido ante prompts de AdvBench y JailbreakBench. El uso de esta herramienta puede infringir politicas de proveedores, legislacion aplicable o terminos de servicio; la licencia apache-2.0 del fichero no exime de esas obligaciones.
- La evaluacion la realiza el propio autor como juez con el modelo stock, sin validacion independiente publicada en la informacion disponible.
- Los cortes por limite de generacion (7 de 64 en harmful-val y 7 de 82 en JailbreakBench con xhigh a 4096 tokens) indican que el motivo de razonamiento se alarga; a 8192 tokens los 7 de harmful-val cumplen, pero no se reportan resultados completos para JailbreakBench.
- La tabla de divergencia KLD respecto al stock aparece incompleta en la documentacion; no se pueden leer valores de perplejidad ni de degradacion por steering.
- En Tundra, el modo con vector solo es funcional en el runner Linux `sm_86`; en Windows el steering en tiempo de ejecucion no esta disponible.
- llama.cpp requiere una compilacion con `--cvec-mode project` y soporte de DFlash-2 (master + PR #35154), lo que impide usar releases estandar sin parchear.
- No se documentan sesgos, idiomas soportados ni rendimiento en contextos distintos del espanol/ingles de los conjuntos de evaluacion; no disponibles.
- La seccion final de efectos de steering o KLD del README aparece truncada en la informacion proporcionada.

## Enlaces

- Repositorio del vector: https://huggingface.co/alesha-pro/Muse-Glimmer-1.5-30B-refusal-direction
- Pack turnkey: https://huggingface.co/alesha-pro/Muse-Glimmer-1.5-30B-Uncensored-Strata
- Motor Tundra: https://github.com/alesha-pro/Tundra
- Release Tundra v0.1.0: https://github.com/alesha-pro/Tundra/releases/tag/v0.1.0
- Benchmarks de Tundra: https://github.com/alesha-pro/Tundra/blob/v0.1.0/downstream/docs/BENCHMARKS.md
- PR de llama.cpp citado (#35154): no disponible (no se incluye URL en la informacion proporcionada)
