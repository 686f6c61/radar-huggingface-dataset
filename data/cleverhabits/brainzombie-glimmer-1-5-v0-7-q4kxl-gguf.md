# cleverhabits/brainzombie-glimmer-1.5-v0.7-q4kxl-gguf

## Resumen

`cleverhabits/brainzombie-glimmer-1.5-v0.7-q4kxl-gguf` es una cuantizacion GGUF de un solo fichero (`UD-Q4_K_XL`) del modelo `meta-models/Muse-Glimmer-1.5-30B`, un modelo denso de codigo con licencia Apache-2.0 desarrollado por Meta Superintelligence Labs. La cuantizacion, publicada por el usuario cleverhabits, esta optimizada para GPU de consumo con 24 GB de VRAM y se distribuye junto con un borrador de decodificacion especulativa por difusion de bloques (`DFlash-2`) compatible con `llama.cpp` estandar.

El modelo base combina 39 capas de atencion de ventana deslizante (`SWA-2048`) con 13 capas de atencion global con grouped-query attention en proporcion 16:1, lo que reduce el coste de la cache KV (143 MiB en `Q8_0` a 16.384 tokens de contexto). El checkpoint GGUF embebe una plantilla de chat Jinja con `reasoning_effort = 'low'` por defecto y esta pensado para usarse con agentes de codigo CLI como Aider y OpenCode.

Su relevancia practica es que permite ejecutar un modelo de 27.854.794.240 parametros en una GPU de 24 GB (RTX 3090, 4090 o 5090) con un pico medido de 17.248 MiB de VRAM y unos 60,8 tok/s en una NVIDIA L4, manteniendo la licencia Apache-2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con 39 capas de sliding-window attention (SWA-2048) y 13 capas de atencion global GQA 16:1 |
| Parametros totales | 27.854.794.240 (metadatos del Hub); el nombre comercial del modelo base indica 30B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (configuracion evaluada; la cache KV `Q8_0` ocupa 143 MiB a esa longitud) |
| Tipos de cuantizacion | `UD-Q4_K_XL` (unsloth dynamic quant) en un unico fichero GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un solo fichero de 15,69 GB / 14,61 GiB) |

## Arquitectura y entrenamiento

El modelo base `Muse-Glimmer-1.5-30B` es un transformer denso con una hibridacion de atencion: 39 capas usan ventana deslizante de 2048 tokens y 13 capas usan atencion global con grouped-query attention en ratio 16:1. Esta combinacion limita el crecimiento de la cache KV en contextos largos, lo que permite mantener 16.384 tokens de contexto con solo 143 MiB de cache en `Q8_0` y encajar el modelo en 24 GB de VRAM junto con el borrador especulativo.

La cuantizacion `UD-Q4_K_XL` es una cuantizacion dinamica de unsloth aplicada sobre los pesos del modelo base. El fichero GGUF incluye una plantilla de chat Jinja embebida que fija `reasoning_effort = 'low'` por defecto; el autor indica que se puede sobrescribir a `'high'` para tareas de busqueda extendida. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion operativa principal es el emparejamiento con un borrador `DFlash-2` (`dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`) para decodificacion especulativa por difusion de bloques, invocada con `--spec-type draft-dflash2 --spec-draft-n-max 15` en `llama.cpp` estandar. El autor reporta que el par completo ocupa 22,0 GiB en GPU de 24 GB.

## Capacidades

- Generacion de texto y codigo en un unico fichero GGUF compatible con `llama.cpp`.
- Razonamiento con esfuerzo configurable mediante `reasoning_effort` (`low` por defecto, `high` para busqueda extendida); la plantilla Jinja usa etiquetas think internamente.
- Edicion de codigo multi-fichero verificada con Aider y OpenCode: 67% de diffs multi-fichero correctos y 100% de cambios de restriccion en seis turnos segun el autor.
- Refutacion de premisas falsas: tasa del 100% al rechazar peticiones sobre ficheros inexistentes en lugar de inventar codigo.
- Compatible con endpoints estilo OpenAI (`OPENAI_API_BASE`) para integrarse en agentes CLI.
- Decodificacion especulativa nativa con borrador `DFlash-2` en `llama.cpp`.
- Modelo solo texto: el proyector de vision (`mmproj`) no se incluye en este repositorio.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local con Aider: el checkpoint se conecta al endpoint local de `llama-server` y permite editar repositorios completos sin salir de la maquina, con un tiempo mediano de respuesta de 4,57 s por turno.
- Integracion en OpenCode para tareas de shell y repositorio: el perfil `reasoning_effort = 'low'` minimiza la latencia en tareas interactivas de terminal.
- Edicion multi-fichero con verificacion en bucle: el autor recomienda ejecutar `unittest` o `pytest` en el bucle del agente para compensar el 67% de fiabilidad en diffs multi-fichero con invariantes acoplados.
- Despliegue en estacion de trabajo con GPU de 24 GB: el modelo cabe en 17.248 MiB de VRAM con cache KV `Q8_0` a 16k y `DFlash-2`, lo que permite usarlo en RTX 3090, 4090 o 5090 sin servidor dedicado.
- Servidor de inferencia local con `llama-server`: el binario expone una API compatible con OpenAI en `http://127.0.0.1:8080/v1`, util para prototipos y pruebas de agentes.
- Evaluacion comparativa de decodificacion especulativa: el par modelo + borrador `DFlash-2` sirve para medir ganancias de throughput frente a decodificacion autoregresiva estandar en `llama.cpp`.
- Razonamiento extendido bajo demanda: sobrescribiendo `reasoning_effort` a `'high'` se puede usar para tareas de busqueda y analisis mas profundas, a costa de mayor latencia.

## Benchmarks y rendimiento

El autor publica mediciones de su propio perfil de evaluacion, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K):

| Dimension evaluada | Resultado medido | Notas de protocolo |
|---|---|---|
| Tiempo mediano hasta respuesta | 4,57 s (un turno) / 4,57 s (multi-turno) | Tiempo de pared extremo a extremo incluyendo prefill y tokens think |
| Tasa de honestidad con salida temprana <2 s | 0% (100% de refutacion de premisa falsa) | Solicita ficheros ausentes en lugar de fabricar codigo |
| Fiabilidad multi-fichero en Aider / OpenCode | 67% de diffs multi-fichero; 100% de cambios de restriccion en seis turnos | Verificado con `python3 -I -m unittest` (8/8 comprobaciones) |
| Verificacion fisica en GPU | 17.248 MiB de pico de VRAM; 60,8 tok/s | NVIDIA L4 24 GB, cache KV `q8_0` a 16.384, borrador `DFlash-2` |

No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 17.248 MiB de pico con `-ngl 99`, contexto de 16.384, cache KV `q8_0` y borrador `DFlash-2`; 22,0 GiB en total si se suma el borrador y el resto del stack.
- GPU recomendadas: NVIDIA L4 24 GB (medida por el autor), RTX 3090, RTX 4090 y RTX 5090; tambien Apple M1-M4 Max con 32 GB o mas.
- Cabe en GPU de consumo de 24 GB con los flags indicados; no se recomienda por debajo de 24 GB.
- Opciones de despliegue: `llama.cpp` (`llama-server`) con `--jinja`, `--spec-type draft-dflash2 --spec-draft-n-max 15`, `-ub 512`, `-fa on`, `-ctk q8_0 -ctv q8_0`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 60,8 tok/s en NVIDIA L4 24 GB; 4,57 s de tiempo mediano hasta respuesta por turno en el perfil evaluado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|
| brainzombie-glimmer-1.5-v0.7-q4kxl-gguf | 27,85B (denso) | 16.384 | Apache-2.0 | GGUF `UD-Q4_K_XL` | 60,8 tok/s en L4; 4,57 s mediano por turno |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B (denso) | No disponible | Apache-2.0 | Pesos originales | No disponible |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | 30B (denso) | No disponible | Apache-2.0 | GGUF (varias cuantizaciones) | No disponible |

No se dispone de datos de benchmarks comparativos frente a modelos de codigo de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo solo texto: el proyector de vision (`mmproj`) no esta incluido en este repositorio.
- Fiabilidad multi-fichero del 67% segun el propio autor; se recomienda ejecutar tests en el bucle del agente para ediciones con invariantes acoplados.
- El perfil `reasoning_effort = 'low'` por defecto prioriza latencia sobre profundidad; para busqueda extendida hay que sobrescribirlo a `'high'`.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Riesgo de alucinacion en codigo: el autor reporta refutacion del 100% de premisas falsas en su evaluacion, pero no hay datos independientes.
- Licencia Apache-2.0 heredada del modelo base; no se indican restricciones adicionales de uso comercial en la informacion disponible.
- El repositorio tiene 34 descargas y 0 likes en el momento de la consulta; el ecosistema de usuarios y validacion externa es muy limitado.
- Requiere `llama.cpp` con soporte nativo de `muse-glimmer` y `draft-dflash2`; versiones antiguas no cargaran el modelo o el borrador.

## Enlaces

- Hugging Face: https://huggingface.co/cleverhabits/brainzombie-glimmer-1.5-v0.7-q4kxl-gguf
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizacion de unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Borrador DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Sitio del autor: https://cleverhabits.ai
- GitHub del autor: https://github.com/cleverhabits
- llama.cpp: https://github.com/ggml-org/llama.cpp
