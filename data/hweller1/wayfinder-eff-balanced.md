# hweller1/wayfinder-eff-balanced

## Resumen

wayfinder-eff-balanced es un modelo especializado en búsqueda de código para agentes de programación, desarrollado por el usuario de Hugging Face hweller1 con la plataforma Muse Spark Open. No es un modelo de propósito general: recibe un brief de tarea y un repositorio, y devuelve la lista de archivos que un agente de código necesita para completar el cambio solicitado. Está construido sobre Qwen/Qwen4-35B-A3B mediante fine-tuning supervisado (LoRA de rango 64) seguido de 25 pasos de aprendizaje por refuerzo con GRPO.

El modelo parte de una arquitectura Qwen4 MoE y sus pesos completos en el Hub suman 56.823.261.843 parámetros. La nomenclatura del modelo base indica 35B de parámetros totales y 3B de parámetros activos por token. El repositorio ocupa 113,7 GB y se distribuye en formato safetensors con los LoRA ya fusionados.

Su relevancia es acotada pero concreta: el autor publica resultados propios en los que una pipeline de agente de programación (Claude Opus 5.5 como editor) usa este modelo como buscador y obtiene un mayor porcentaje de tareas resueltas (76 % frente a 69 %) con un coste por tarea resuelta de 0,42 USD frente a 0,53 y 0,60 USD de sistemas rivales. Son datos reportados por el autor, sin replicación independiente y con varias salvedades metodológicas que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), derivada de Qwen/Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 (metadatos del Hub); la nomenclatura del base indica 35B |
| Parametros activos | 3B activos segun la nomenclatura `A3B` del modelo base |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `apache-2.0-and-muse-model-license` (Apache 2.0 combinada con la Muse Model License) |
| Formato de pesos | safetensors |
| Libreria / pipeline | transformers; `text-generation` |
| Modelo base | Qwen/Qwen4-35B-A3B (relacion: finetune) |
| Tamano del repositorio | 113,7 GB |
| Tipo de adaptacion | LoRA de rango 64 fusionado (SFT y uma nueva LoRA de rango 64 en RL) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B, con 35B de parametros totales y 3B activos por token segun la nomenclatura del modelo base. El autor no documenta en la model card detalles de la arquitectura interna del backbone (numero de capas, dimension de embedding, arquitectura exacta de routing o mecanismos de atencion), por lo que esos datos quedan como no disponibles.

El entrenamiento se hizo en dos fases. Primero, fine-tuning supervisado con LoRA de rango 64 durante 2 epocas y learning rate 5e-5 sobre unos 1.350 transcripts de busqueda generados por Muse Spark Open, cubriendo 340 tareas en 150 repositorios publicos. Solo se retuvieron transcripts que encontraban todos los archivos correctos, con evidencia y en un numero de turnos razonable. Segundo, 25 pasos de GRPO con 16 tareas por paso, 4 busquedas por tarea y learning rate 6e-5, sobre 304 tareas de 126 repositorios publicos, mayoritariamente en TypeScript, Python, Rust, Go y C/C++, y centradas en nuevas funcionalidades y refactorizacion.

La innovacion tecnica mas destacable esta en la funcion de recompensa del RL. La version nueva puntua unicamente la lista propia del modelo (no la lista tras el cascade) y combina recall ponderado, nDCG@12, una penalizacion por archivos correctos leidos y omitidos, una penalizacion de coste en turnos y tokens, y una penalizacion por archivos reportados sin haber sido leidos. El autor reporta que el RL redujo los tokens de busqueda un 29 % al mismo recall, hizo caer del 19,2 % al 11,8 % los archivos correctos descartados y aumento del 4,8 % al 11,8 % los archivos reportados sin leer, lo cual es una consecuencia explicita de que un acierto de busqueda cuente como evidencia.

## Capacidades

- Busqueda de codigo orientada a agentes: dada una descripcion de cambio y un repositorio, selecciona y reporta los archivos relevantes.
- Uso de herramientas y llamadas a herramientas (tool-use) con un esquema de busqueda y lectura de archivos; el modelo reporta resultados en varias rondas.
- Razonamiento multi-paso acotado: el autor mediu 6,4 turnos por busqueda de media.
- Trabajo como subagente dentro de una pipeline mayor: el modelo no edita codigo, solo entrega la lista de archivos a un agente programador.
- Capacidad multilingue de codigo: entrenado sobre repositorios con codigo en TypeScript, Python, Rust, Go y C/C++.
- Generacion de texto: el pipeline tag del Hub es `text-generation`.
- Capacidades de vision o audio: no disponibles; aunque el tag de pipeline secundario es `image-text-to-text`, no hay documentacion al respecto en la model card.

## Casos de uso

- Agentes de programacion autonomos: el modelo actua como etapa de localizacion de archivos antes de que un LLM editor aplique el cambio, reduciendo el coste total de la tarea frente a usar un LLM generalista como buscador.
- Refactorizaciones en repositorios grandes: los resultados del autor (200 tareas, TipoScript, Python, Rust, Go y C/C++) apuntan a un uso viable para localizar los archivos afectados en cambios de refactorizacion con un recall propio de 0,786.
- Implementacion de nuevas funcionalidades en pipelines CI/CD asistidas por IA: el modelo consume un brief de 120 a 185 palabras y devuelve la lista de archivos a tocar, encajando en un flujo automatizado de propuesta de cambios.
- Indexacion semantica de repositorios: el modelo puede combinarse con un indice de busqueda mediante el cascade del autor para mejorar el recall de archivos (0,803 con cascade frente a 0,786 sin el).
- Reduccion de costes en agentes existentes: sustituir un LLM generalista de alto coste ahi solo como buscador por este modelo de 3B activos reduce el coste de busqueda de 0,064 o 0,127 USD por tarea a 0,020 USD en lote grande (0,060 USD en lote pequeno).
- Formacion y evaluacion de pipelines de busqueda: las tarifas de tokens y turnos reportadas permiten usar el modelo como linea base cuantitativa en estudios de agentes de programacion.
- Entornos con repositorios de codigo propietarios: al ser un MoE de 3B activos, el despliegue en infraestructura propia es economicamente mas viable que el de un LLM generalista de tamano comparable en coste.

## Benchmarks y rendimiento

Rendimiento de agente de programacion (88 tareas, 176 ejecuciones; el agente editor es Claude Opus 5.5):

| Pipeline de busqueda | Aprobadas | Coste por tarea resuelta | Coste de busqueda por tarea | Tokens de busqueda |
|---|---|---|---|---|
| wayfinder-eff-balanced + cascade | 134 (76 %) | 0,42 USD | 0,020 USD | 141k |
| GPT-6.1 Sol | 121 (69 %) | 0,53 USD | 0,064 USD | 52k |
| Claude Sonnet 5.5 | 121 (69 %) | 0,60 USD | 0,127 USD | 89k |
| Punto de partida supervisado + cascade | 115 (65 %) | 0,51 USD | 0,030 USD | 228k |

Busqueda de archivos (200 tareas reservadas, sin agente editor):

| Modelo de busqueda | Recall | Recall con cascade | Tokens | Turnos |
|---|---|---|---|---|
| GPT-6.1 Sol | 0,833 | 0,815 | 85k | 6,4 |
| Claude Sonnet 5.5 | 0,818 | 0,830 | 123k | 7,2 |
| wayfinder-eff-balanced | 0,789 | 0,803 | 139k | 6,4 |
| Punto de partida supervisado | 0,778 | 0,804 | 196k | 8,2 |
| Agents-A1-35B | 0,702 | 0,783 | 679k | 29,3 |

Comparacion dentro de la familia Wayfinder (mismas 200 tareas):

| Modelo | Base | Recall lista propia | Recall con cascade | Tokens por busqueda | Turnos |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B sin ajustar | Qwen3.6 | 0,706 | 0,801 | 340k | 13,9 |
| wayfinder-qwen (copia reentrenada) | Qwen3.6 | 0,758 | 0,796 | 213k | 7,9 |
| wayfinder-qwen-eff | Qwen3.6 | 0,762 | 0,793 | 106k | 5,3 |
| wayfinder-eff-balanced | Qwen4 | 0,786 | 0,803 | 139k | 6,4 |

No hay resultados publicados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros). Todas las cifras son mediciones del autor; no se ha publicado replicacion independiente.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con 56,8 millardos de parametros almacenados y 113,7 GB de repo en safetensors, la inferencia en BF16 no cabe en GPU de consumo; las cifras exactas de VRAM por cuantizacion no estan documentadas.
- GPU recomendadas: no disponibles de forma explicita. Por el tamano de pesos, un despliegue en BF16 apunta a aceleradores de centros de datos (A100, H100 o equivalentes); no hay datos del autor sobre latencia en GPU concretas.
- GPU de consumo: no se indica compatibilidad; el modelo no esta cuantizado en formatos de consumo en el repositorio.
- Opciones de despliegue: se lista la libreria `transformers` y el tag `endpoints_compatible`. No hay instrucciones para vLLM, llama.cpp, Ollama o TGI en la model card.
- Latencia y throughput: no disponibles. Solo se publican tarifas y consumo de tokens por busqueda (141k tokens, 6,4 turnos de media), no tiempos por token.

## Comparativa con modelos similares

| Modelo | Parametros | Herramienta de rival | Recall propio | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| wayfinder-eff-balanced | 35B (3B activos) | GPT-6.1 Sol | 0,789 | no disponible | Apache 2.0 + Muse Model License | Hugging Face |
| Claude Sonnet 5.5 | no disponible | Claude Sonnet 5.5 | 0,818 | no disponible | propietaria | API |
| GPT-6.1 Sol | no disponible | GPT-6.1 Sol | 0,833 | no disponible | propietaria | API |
| Agents-A1-35B | 35B | Agents-A1-35B | 0,702 | no disponible | no disponible | no disponible |
| wayfinder-qwen-eff | 35B (3B activos) | Qwen3.6 | 0,762 | no disponible | no disponible | Hugging Face |

La comparativa con Claude Sonnet 5.5 y GPT-6.1 Sol es en coste de pipeline, no en rendimiento bruto: en recall propio ambos superan al modelo de hweller1 (0,833 y 0,818 frente a 0,789). La ventaja de wayfinder se concentra en el coste de busqueda por tarea.

## Limitaciones y advertencias

- El autor reconoce varias salvedades: la comparativa frente a Sol y Sonnet es de pipelines, con wayfinder recibiendo hasta 3 archivos del cascade mientras los rivales entregan su lista tal cual; el limite superior del intervalo de confianza para la mejora de tareas aprobadas es +13,1 puntos, lo que indica incertidumbre estadistica considerable.
- La mayor parte de la diferencia de coste proviene del precio de la busqueda; el coste del editor por tarea resuelta varia solo un 5-9 %, dentro del ruido.
- El precio de busqueda de 0,020 USD por tarea supone lotes grandes; en lotes pequenos sube a 0,060 USD por tarea y 0,47 USD por tarea resuelta, lo que elimina buena parte de la ventaja.
- La penalizacion de recompensa premia reportar archivos sin leer: el autor reporta que los archivos reportados haber sido leidos sin serlo pasaron del 4,8 % al 11,8 %. Esto implica riesgo de recomendaciones de archivos no verificadas por el propio modelo.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idioma: entrenado y evaluado solo en ingles; no hay evidencia de cobertura en castellano u otros idiomas.
- Modelo de nicho: no sirve como LLM generalista; su dominio es localizar archivos de codigo para agentes.
- Licencia: `apache-2.0-and-muse-model-license`; hay que revisar los terminos de la Muse Model License antes de uso comercial. La model card enlaza a LICENSE-MUSE-SPARK-OPEN.md en el repositorio.
- Adopcion nula: 0 descargas y 0 me gusta en el momento de redactar la ficha, sin revision externa ni uso comunitario documentado.
- Riesgo de alucinacion: el propio promedio de reportar archivos no leidos sugiere que la lista de salida debe contrastarse con el repositorio antes de pasarla al editor.

## Enlaces

- Hugging Face: https://huggingface.co/hweller1/wayfinder-eff-balanced
- Licencia Muse Spark Open: https://huggingface.co/hweller1/wayfinder-eff-balanced/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
