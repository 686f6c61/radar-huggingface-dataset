# kevin510/swm-next-6m-rerun-checkpoints

## Resumen

SWM-Next 6M rerun checkpoints es un repositorio de adaptadores LoRA publicados por el usuario kevin510 sobre el modelo base Qwen/Qwen3-VL-8B-Instruct. No se trata de un modelo independiente, sino de una coleccion de checkpoints de dos repeticiones de entrenamiento de 6 millones de pasos (una por entorno: OGBench y LangTable) orientadas a world models, en las que el adaptador de trayectorias se inicializa en caliente a partir de un warm-up entrenado con datos de un solo ejemplo.

El interes practico reside en que permite reproducir o continuar el entrenamiento de los runs originales (exp10a y lt12) con una unica modificacion respecto al experimento previo, y dispone de checkpoints intermedios cada 8.000 pasos hasta el paso final 160.734. El repositorio ocupa 4,6 GB y emplea el formato PEFT/LoRA con pesos safetensors sobre un backbone de 8.000 millones de parametros con capacidades de vision y lenguaje.

Al ser un conjunto de checkpoints de investigacion, no hay model card con especificaciones de despliegue, licencia declarada ni evaluaciones de benchmarks publicadas; toda la informacion disponible se limita a la estructura del repositorio y a la relacion con el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-VL-8B-Instruct; arquitectura del backbone no detallada en la informacion disponible |
| Parametros totales | No disponible (modelo base de 8B segun su identificador; el repositorio contiene adaptadores LoRA) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF ni AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptadores LoRA, libreria peft) |

## Arquitectura y entrenamiento

El repositorio contiene adaptadores LoRA entrenados sobre el modelo multimodal Qwen/Qwen3-VL-8B-Instruct, etiquetados como "world-model". Se organizan en dos carpetas, una por entorno: `ogbench/` (rerun OGBench 6M, exp10a) y `langtable/` (rerun LangTable 6M, lt12). Cada carpeta incluye su propio README, configuracion de entrenamiento y un fichero `MANIFEST.tsv`.

La unica diferencia declarada respecto a los runs originales es que el adaptador de trayectorias se inicializa en caliente (warm-start) desde un warm-up entrenado con datos de un unico ejemplo. Se conservan checkpoints cada 8.000 pasos y el checkpoint final en el paso 160.734. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen/Qwen3-VL-8B-Instruct.
- Capacidades de vision y lenguaje propias de un modelo VL, segun el identificador del modelo base.
- Especializacion declarada como world model mediante adaptadores LoRA entrenados en entornos OGBench y LangTable.
- Soporte de tool calling, agentes y multi-step reasoning: no documentado para estos adaptadores.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (thinking mode, audio, etc.): no documentadas.

## Casos de uso

- Reproduccion de experimentos de world model: cargar los checkpoints de `ogbench/` o `langtable/` junto a Qwen/Qwen3-VL-8B-Instruct para validar los resultados de los runs exp10a y lt12.
- Reanudacion de entrenamiento: continuar desde el checkpoint final (paso 160.734) usando el `MANIFEST.tsv` y la configuracion incluida en cada carpeta.
- Analisis de la curva de aprendizaje: evaluar el efecto del warm-start del adaptador de trayectorias comparando los checkpoints cada 8.000 pasos con los del run original.
- Investigacion en aprendizaje por imitacion o control en entornos simulados: emplear el adaptador entrenado en OGBench para estudiar politicas o modelos de trayectorias.
- Estudio de adaptadores LoRA sobre backbones multimodales: inspeccionar la configuracion PEFT y el impacto del warm-up con datos de un unico ejemplo.
- Referencia para ablaciones: usar la modificacion concreta (warm-start del adaptador) como punto de comparacion en experimentos de world models sobre Qwen3-VL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, cargar el backbone Qwen3-VL-8B-Instruct completo en precision bf16 requiere del orden de 16-18 GB, mas la memoria de los adaptadores LoRA; estos valores no estan confirmados en el repositorio.
- GPU recomendadas: no disponibles en la informacion.
- Compatibilidad con GPU de consumo: no confirmada; dependeria del modelo base y de la cuantizacion elegida, no documentada aqui.
- Opciones de despliegue: no documentadas; se requiere cargar el modelo base con la libreria `peft` para aplicar los adaptadores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Backbone | Entorno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kevin510/swm-next-6m-rerun-checkpoints | LoRA (PEFT, safetensors) | Qwen/Qwen3-VL-8B-Instruct | Repeticion de 6M pasos (warm-start en adaptador de trayectorias) | No disponible | Hugging Face, 0 descargas |
| kevin510/swm-next-ogbench-6m-checkpoints | LoRA (PEFT) | Qwen/Qwen3-VL-8B-Instruct | Run original OGBench 6M | No disponible | Hugging Face |
| kevin510/swm-next-langtable-6m-checkpoints | LoRA (PEFT) | Qwen/Qwen3-VL-8B-Instruct | Run original LangTable 6M | No disponible | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct | Pesos completos | No aplica | No aplica | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Repositorio experimental con 0 descargas y 0 likes; no hay evidencia de validacion por parte de la comunidad.
- No se declara licencia, lo que impide confirmar si su uso comercial es posible.
- No hay model card del autor con especificaciones de entrenamiento, datos o evaluacion; la informacion disponible es minima.
- Riesgo de alucinacion y sesgos: heredados del modelo base Qwen3-VL-8B-Instruct y no evaluados para estos adaptadores.
- Los adaptadores solo son utiles en los entornos OGBench y LangTable para los que fueron entrenados; su transferencia a otras tareas no esta documentada.
- No se documentan longitudes de contexto ni idiomas; cualquier uso en produccion requeriria verificar el comportamiento con el modelo base.
- El tamano del repositorio (4,6 GB) y la necesidad de cargar un backbone de 8B implican requisitos de memoria que no se detallan.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kevin510/swm-next-6m-rerun-checkpoints
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Run original OGBench 6M: https://huggingface.co/kevin510/swm-next-ogbench-6m-checkpoints
- Run original LangTable 6M: https://huggingface.co/kevin510/swm-next-langtable-6m-checkpoints
