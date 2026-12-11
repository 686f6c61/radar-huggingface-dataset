# goodmai/MiniCPM5-15B-A2.5B-PV-MACaQ-3bit-Affine-MLX

## Resumen

MiniCPM5-15B-A2.5B-PV-MACaQ-3bit-Affine-MLX es una cuantizacion del checkpoint `openbmb/MiniCPM5-15B-A2.5B` realizada por el usuario `goodmai` mediante la tecnica PV-MACaQ, orientada a la inferencia en Apple Silicon a traves de la libreria MLX. No se trata de un modelo entrenado desde cero, sino de una conversion de pesos del modelo original de OpenBMB a un esquema de precision mixta: 3 bits para los expertos MoE, 4 bits para las capas densas y 6 bits para los embeddings y la cabeza de salida, con un tamano de grupo de 64 y bloques Hadamard de 64.

El modelo base es un MoE de la familia MiniCPM5 con 15B parametros nominales y 2,5B parametros activos por token, si bien el checkpoint cuantizado registra 11.625.500.384 parametros almacenados en safetensors. El resultado ocupa 6,93 GB en disco, lo que lo hace manejable en equipos Mac con memoria unificada moderada, a costa de una perdida de calidad cuantificada por el autor en un SQNR medio de 19,86 dB sobre 277 modulos.

La relevancia de esta ficha es acotada: es un artefacto de cuantizacion comunitario, sin pipeline declarado, sin licencia explicitada y sin datos de benchmarks. Resulta util para quien quiera ejecutar el modelo base en Mac con MLX, pero no debe confundirse con el modelo oficial ni asumirse ninguna garantia de calidad o licencia heredada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en transformer (familia MiniCPM5, tag `minicpm5_moe`) |
| Parametros totales | 11.625.500.384 almacenados en safetensors (modelo base nominal: 15B) |
| Parametros activos | 2,5B (segun denominacion del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits expertos MoE / 4 bits capas densas / 6 bits embeddings y cabeza; `group_size=64`, `hadamard_block=64` |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (`mlx`, `macaq`, `pv-macaq`, `basalt`) |
| Tamano del checkpoint | 6,93 GB |
| SQNR medio | 19,86 dB (MoE 3 bits: 15,45 dB; densas 4 bits: 21,55 dB; embed/head 6 bits: 33,00 dB; minimo 15,44 dB) |

## Arquitectura y entrenamiento

El modelo base `openbmb/MiniCPM5-15B-A2.5B` es una mezcla de expertos (MoE) de tipo transformer con 15B parametros totales y 2,5B activos por token, segun la nomenclatura del propio identificador. Esta ficha no dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo original.

La innovacion tecnica de este checkpoint concreto es el esquema de cuantizacion PV-MACaQ, que combina precision mixta por tipo de modulo con transformadas de Hadamard por bloques de 64 elementos y agrupacion de 64 valores por escala afin. El autor reporta la relacion senal-ruido de cuantizacion (SQNR) por familia de modulos, lo que permite estimar el error introducido: los expertos MoE a 3 bits son el componente mas degradado (15,45 dB de media, minimo 15,44 dB), mientras que embeddings y cabeza se mantienen casi intactos a 6 bits (33,00 dB).

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base MiniCPM5.
- Razonamiento multi-paso y soporte de agentes, en la medida en que lo ofrezca el modelo original (no verificado en esta ficha).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio o modo thinking: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Ejecucion en Apple Silicon mediante MLX, con pesos ya convertidos y listos para cargar con la libreria `mlx`.

## Casos de uso

- Prototipado local en Mac: cargar el checkpoint con MLX para experimentar con un MoE de 15B/2,5B activos sin depender de GPU NVIDIA ni de servicios en la nube.
- Evaluacion de la cuantizacion PV-MACaQ: comparar la salida de este checkpoint con el modelo base en tareas concretas para medir el impacto real del esquema de 3/4/6 bits antes de adoptarlo en produccion.
- Asistentes de desarrollo en equipo pequeno: desplegar un endpoint local en un Mac Studio para tareas de generacion de texto y ayuda a la programacion, siempre que se valide la calidad tras la cuantizacion.
- Procesamiento por lotes offline: ejecutar resumenes o clasificaciones sobre volumenes moderados de documentos en hardware Apple, aprovechando el bajo peso del checkpoint (6,93 GB).
- Investigacion sobre compresion de MoE: usar los valores de SQNR reportados por modulo como referencia para estudiar el efecto diferencial de cuantizar expertos a 3 bits frente a capas densas a 4 bits.
- Base para fine-tuning ligero en MLX: partir de un checkpoint compacto para adaptaciones con LoRA sobre dominio especifico en entornos Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de rendimiento es la metrica de fidelidad de cuantizacion SQNR (19,86 dB de media, 15,44 dB minimo), que mide el error de reconstruccion de pesos, no la calidad de las respuestas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 6,93 GB en disco; en carga conviene reservar al menos 8-10 GB de memoria unificada para pesos, estado de ejecucion y cache KV.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y variantes Pro, Max y Ultra) mediante MLX; no esta pensado para CUDA.
- Cabe en GPU de consumo de Apple: si, en configuraciones con 16 GB o mas de memoria unificada; con 8 GB el margen es muy ajustado y dependera de la longitud de contexto.
- Despliegue: libreria `mlx` con el runtime `goodmai/basalt`; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que el formato es MLX nativo y no GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/MiniCPM5-15B-A2.5B-PV-MACaQ-3bit-Affine-MLX | 11,6B almacenados (15B/2,5B activos nominales) | no disponible | 3/4/6 bits MLX | no disponible | Hugging Face, MLX |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B totales / 2,5B activos | no disponible | BF16/FP16 original | no disponible en esta ficha | Hugging Face |
| Otras cuantizaciones comunitarias del mismo base | variable | no disponible | GGUF/MLX segun autor | segun autor | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: los expertos MoE a 3 bits presentan un SQNR medio de 15,45 dB, el componente mas degradado; es esperable un deterioro en tareas que dependan intensamente de la capacidad de los expertos.
- Licencia no declarada: el repositorio no especifica licencia, por lo que no puede asumirse uso comercial sin consultar la licencia del modelo base `openbmb/MiniCPM5-15B-A2.5B`.
- Idiomas no declarados: no hay informacion sobre cobertura linguistica en este checkpoint.
- Riesgo de alucinacion: inherente al modelo base y potencialmente amplificado por el error de cuantizacion; requiere validacion en produccion.
- Es un artefacto comunitario con 0 descargas y 0 likes en el momento de la consulta: no ha pasado por una validacion extendida por parte de la comunidad.
- Formato exclusivo MLX: no es directamente utilizable en stacks CUDA ni en herramientas que esperen GGUF.
- Sin pipeline declarado ni datos de benchmarks: no hay evidencia publicada de su comportamiento en tareas estandar.
- Sesgos: no disponibles en la informacion proporcionada; deben evaluarse sobre el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/MiniCPM5-15B-A2.5B-PV-MACaQ-3bit-Affine-MLX
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Runtime referenciado por el autor: `goodmai/basalt` (no se proporciona URL en la informacion disponible)
