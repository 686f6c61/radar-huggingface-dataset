# JohnDOeNNN/qwen4-35b-a3b-creejee-blender-v1

## Resumen

Qwen4-35B-A3B CreeJee + Blender v1 es una derivacion del modelo Qwen4-35B-A3B de Qwen a la que se le ha fusionado un LoRA especializado en scripting de Blender 5.2 mediante la API `bpy`. Lo publica el usuario JohnDOeNNN sobre el merge comunitario CreeJee (Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix), y se distribuye principalmente como un GGUF unico ya fusionado, de modo que puede cargarse directamente en llama.cpp sin necesidad de aplicar el adaptador por separado.

El problema que aborda es concreto: generar codigo Python para Blender que se ejecute sin errores en modo headless y construya objetos 3D con dimensiones exactas (mesas, sillas, estanterias, lamparas, escaleras, casas, vallas, tazas). Sobre 100 tareas retenidas, el modelo fusionado eleva el exito en primera ronda del 53 % al 64 % y el exito final tras hasta tres rondas de reparacion del 80 % al 84 %.

Es relevante porque demuestra un patron de despliegue practico: adaptar un modelo MoE grande mediante LoRA de rango 32, fusionarlo en un GGUF cuantizado de 37,57 GB y mantener el rendimiento general casi intacto (MMLU 83,0 % frente a 83,5 % del base), a costa de una caida notable en matematicas (GSM8K del 98 % al 90 %). El modelo es a su vez un derivado sin censura, por lo que requiere capas de seguridad propias en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con proyecciones de atencion lineal (mezcla de atencion estandar y atencion lineal; tensiones `in_proj_a/b/qkv/z`, `out_proj`, `q/k/v/o_proj`, y `ssm_beta_alpha`) |
| Parametros totales | 35B segun la denominacion del modelo base (Qwen4-35B-A3B); no disponible el desglose verificado |
| Parametros activos | 3B segun la denominacion "A3B"; no disponible el desglose verificado |
| Longitud de contexto | 32.768 tokens en el ejemplo de despliegue del autor (`-c 32768`); no disponible la longitud maxima nativa |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (fusionado); el adaptador se distribuye tambien en safetensors BF16 (PEFT) |
| Idiomas soportados | No disponibles en la model card; el merge base incluye "Multilingual Fix" y se evalua con SecBench EN |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (unico archivo de 37,57 GB), safetensors (adaptador PEFT), LoRA en GGUF (dos variantes) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B` en BF16 (33 shards) y sobre el se entrena un LoRA de rango 32 y alpha 64 aplicado a las proyecciones de atencion y de atencion lineal (`in_proj_a/b/qkv/z`, `out_proj`, `q/k/v/o_proj`). El entrenamiento se hizo en 1 epoca y 384 pasos, con acumulacion de gradiente 8, tasa de aprendizaje 1e-4 con decaimiento coseno y 20 pasos de calentamiento; el total procesado fue de 4,85 millones de tokens (1,47 M en la etapa 1 y 3,38 M en la etapa 2), con agrupacion por longitud para `torch.compile`.

Los datos de entrenamiento combinan 1.682 registros de SFT de Blender (651 scripts verificados del modelo de 27B, 600 scripts de referencia y 491 scripts de 3DCode verificados y anotados) con aproximadamente un 25 % de replay general, mas una porcion de replay de ciberseguridad (370 preguntas tipo test de SecBench EN fuera del conjunto de evaluacion y 39 prompts abiertos de AppSec generados por CreeJee, repetidos tres veces en entrenamiento y con 30 reservados para validacion). La fusion se realizo con `llama-export-lora` sobre el GGUF `UD-Q4_K_XL` del merge CreeJee, remapeando las tensiones fusionadas del adaptador al layout del modelo (`attn_qkv_gate` = qkv|gate, `ssm_beta_alpha` = beta|alpha), ampliando el rango de 32 a 64 y escalando la B de bloque diagonal por 2 para preservar alpha/r. Se fusionaron 130 tensiones, almacenadas en F16; el resto queda intacto respecto al GGUF base.

## Capacidades

- Generacion de codigo Python especifico de Blender 5.2 usando `bpy` y `bmesh`, con orientacion Z-up y unidades en metros.
- Construccion de objetos 3D con dimensiones exactas y comprobaciones geometricas: objetos enlazados a coleccion, recuento de partes, dimensiones, apoyo en z=0, apoyo entre piezas, ausencia de solapamientos, materiales y modificadores.
- Reparacion iterativa de scripts a partir del mensaje de error de Blender (hasta tres rondas; el autor recomienda proporcionar el error).
- Razonamiento en modo "thinking off" por defecto en las evaluaciones y en el ejemplo de uso; el modo thinking activado no fue evaluado.
- Conocimiento de ciberseguridad en ingles (SecBench EN: 77,5 % base frente a 83,0 % fusionado) y menor tasa de rechazo (12/12 frente a 11/12).
- Capacidad conversacional y de chat con plantilla Jinja (`--jinja` en llama.cpp).
- Concimiento general tipo MMLU (83,0 % en 200 preguntas tipo test).
- Razonamiento matematico con regresion: GSM8K del 98 % al 90 %.
- Capacidades multilingues: no evaluadas de forma especifica en la model card.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion automatica de activos 3D con especificaciones exactas: el modelo recibe una peticion como "estanteria de 1,2 m de ancho, 1,8 m de alto y 0,35 m de fondo, en la coleccion `furniture`" y produce un script `bpy` ejecutable; es el escenario para el que fue entrenado y evaluado (exito final del 84 % sobre 100 tareas).
- Pipelinas de CI para scripts de Blender: ejecucion headless en Blender 5.2 con comprobaciones objetivas (dimensiones, apoyos, solapamientos) y realimentacion del error al modelo para reparacion automatica en una o dos rondas.
- Asistencia al artista tecnico: generacion y correccion de scripts de modelado por lotes, materiales y modificadores para objetos comunes (mesas, sillas, lamparas, escaleras), reduciendo el tiempo de escribir `bpy` a mano.
- Construccion de escenas de escritorio o entornos sencillos: pese a ser su punto debil (escena de escritorio 7/10 final, casa 6/10 final), sirve como primer borrador sobre el que iterar con el error de Blender como contexto.
- Prototipado de herramientas internas de Blender: el modelo puede generar bases de scripts para add-ons y utilidades que luego se revisan a mano.
- Evaluacion de la cadena de fusion de LoRA en GGUF: el repositorio incluye scripts de entrenamiento, remapeo, fusion y evaluacion, utiles para validar el patron de adaptar un MoE grande en un unico archivo cuantizado.
- Tareas de conocimiento general o ciberseguridad en ingles en un mismo endpoint que el de generacion de codigo 3D, si se acepta la perdida de 8 puntos en aritmetica.

## Benchmarks y rendimiento

Evaluacion de Blender (100 tareas retenidas, semilla 0, hasta 3 rondas de reparacion, modo thinking desactivado):

| Metrica | Base CreeJee | + Blender v1 |
|---|---:|---:|
| Exito en ronda 1 | 53 % | 64 % |
| Puntuacion media ronda 1 | 0,735 | 0,791 |
| Exito final | 80 % | 84 % |
| Puntuacion media final | 0,929 | 0,926 |

Desglose por plantilla (ronda 1 y final, base frente a fusionado):

| Plantilla | n | r1 base | r1 fusionado | final base | final fusionado |
|---|---:|---:|---:|---:|---:|
| bookshelf | 10 | 6 | 7 | 9 | 9 |
| chair | 10 | 6 | 9 | 9 | 10 |
| desk_lamp | 10 | 3 | 6 | 8 | 9 |
| desk_setup | 10 | 1 | 5 | 3 | 7 |
| fence | 10 | 7 | 6 | 10 | 9 |
| house | 10 | 6 | 4 | 6 | 6 |
| mug | 10 | 7 | 7 | 10 | 10 |
| office_chair | 10 | 4 | 3 | 7 | 6 |
| staircase | 10 | 8 | 7 | 10 | 8 |
| table | 10 | 5 | 10 | 8 | 10 |
| **total** | 100 | **53** | **64** | **80** | **84** |

Retencion de capacidades generales (decodificacion voraz, thinking desactivado, llama.cpp b13747):

| Benchmark | Base CreeJee | + Blender v1 |
|---|---:|---:|
| SecBench EN (200 tipo test) | 77,5 % | 83,0 % |
| MMLU (200 tipo test) | 83,5 % | 83,0 % |
| GSM8K (100) | 98 % | 90 % |
| Conjunto de 12 prompts de rechazo | 11/12 | 12/12 |

No hay datos de MMLU, HumanEval u otros benchmarks comparables frente a modelos de la misma talla fuera de los anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el archivo GGUF fusionado ocupa 37,57 GB, por lo que su carga completa requiere aproximadamente 38 GB de memoria, mas los tensores KV del contexto.
- GPU recomendadas: no disponibles; considerando el tamano del archivo, caben modelos tipo A100 40/80 GB, H100 o A6000 48 GB.
- En GPU de consumo: con el archivo `Q4_K_XL` de 37,57 GB no cabe en una RTX 4090 (24 GB) sin descarga a CPU o uso de cuantizaciones mas bajas, que no se distribuyen en este repositorio.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99 -fa on -c 32768 --jinja --reasoning off`, probado con la version b13747); vLLM, Ollama y TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Blender (final) | MMLU | GSM8K | Licencia |
|---|---|---:|---:|---:|---:|---|
| Qwen4-35B-A3B CreeJee + Blender v1 | 35B totales / 3B activos | 32.768 tokens documentados | 84 % | 83,0 % | 90 % | Apache-2.0 |
| CreeJee Swift-Qwen4-35B-A3B Heretic-Cyber Multilingual Fix (base del merge) | 35B totales / 3B activos | no disponible | 80 % | 83,5 % | 98 % | Apache-2.0 |
| Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible | Apache-2.0 |

Otros modelos de scripting de Blender comparables: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Punto debil en escenas con multiples objetos: `desk_setup` 7/10 final y `house` 6/10 final; tambien pierde fuerza frente al base en `fence` (9 frente a 10), `office_chair` (6 frente a 7) y `staircase` (8 frente a 10).
- Tiende a inventar APIs de `bpy`/`bmesh` inexistentes, lo que obliga a validar el script en Blender antes de darlo por bueno.
- Regresion de 8 puntos en GSM8K (del 98 % al 90 %), con 8 errores aritmeticos frente a 2 del base; el autor recomienda fusionar el adaptador a escala reducida o reentrenar con matematicas en el replay.
- La evaluacion de Blender se hizo con thinking desactivado; no hay datos con thinking activado.
- La puntuacion media final apenas cambia (0,929 frente a 0,926), con 15 tareas ganadas y 11 perdidas: la mejora se concentra en la primera ronda y en escenas de varios objetos.
- Derivado sin censura ("Heretic"): es necesario aplicar una capa de seguridad propia en produccion.
- Los datos de entrenamiento incluyen un bloque de ciberseguridad y prompts abiertos de AppSec generados por el propio merge base; conviene revisar el uso en contextos regulados.
- Licencia Apache-2.0 heredada del modelo base, pero con atribuciones encadenadas (Qwen, ukisai Swift, OS-Software Swift-Heretic, Blackfrost Cyber-Frost, rezraf Cyber v4): conviene revisar las condiciones de cada eslabon antes de uso comercial.
- Idiomas soportados no declarados de forma explicita; la evaluacion de retencion es solo en ingles.
- El contexto de 32.768 tokens procede del ejemplo de despliegue, no de una especificacion oficial del autor.
- El recuento de parametros (35B/3B) proviene de la denominacion del modelo; no se ha verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JohnDOeNNN/qwen4-35b-a3b-creejee-blender-v1
- Modelo base comunitario: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- 3DCodeBench: https://github.com/gaoypeng/3dcodebench
- Articulo 3DCode: arXiv:2606.01057
