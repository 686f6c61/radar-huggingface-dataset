# laurent777/qwen3.8-27b-abliterated-r6p1

## Resumen

Qwen3.8-27B Abliterated (r6p1) es un derivado del modelo Qwen/Qwen3.8-27B de Alibaba, publicado por el usuario laurent777 y atribuido en la model card a Brutal AI. Se trata de una edicion de pesos dirigida (abliteracion) aplicada a un subconjunto de proyecciones de atencion para reducir la tendencia del modelo a rechazar peticiones, no de un fine-tune, un adaptador ni un envoltorio de prompt.

El modelo es denso, con 64 capas, y se distribuye en formato FP8 (E4M3 con escalas de bloque de 128x128) en aproximadamente 29 GB repartidos en 25 shards, con una longitud de contexto de 32.768 tokens y licencia Apache-2.0. Su relevancia radica en que ofrece el comportamiento de Qwen3.8-27B con una tasa de rechazo muy baja en peticiones benignas (2 de 250 frentes a 16 del base) y sin degradacion apreciable en tareas de codigo o instrucciones, lo que lo hace interesante para pipelines que necesitan respuestas sin filtros previos.

La ficha se basa exclusivamente en la informacion disponible en Hugging Face y en la model card; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 64 capas |
| Parametros totales | no disponible (el nombre indica 27B, dato no verificado en la model card) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | FP8 (E4M3, escalas de bloque 128x128) |
| Idiomas soportados | Ingles (segun la model card y los tags) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (25 shards, ~29 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso de 64 capas. La modificacion introducida por Brutal AI es una edicion de pesos dirigida sobre un subconjunto de proyecciones de atencion, orientada a reducir la probabilidad de que el modelo genere rechazos ante peticiones. No se trata de un proceso de entrenamiento adicional con RLHF o DPO, ni de un adaptador LoRA, sino de una intervencion directa sobre los pesos del modelo base.

Los pesos se publican en FP8 con formato E4M3 y escalas de bloque de 128x128, lo que reduce el tamano del repositorio a unos 30,9 GB en 25 shards. La model card no detalla el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo tecnicas de alineacion adicionales; esos datos no estan disponibles en la informacion proporcionada. La evaluacion publicada se realizo en ingles, en un solo turno y con el modo de razonamiento desactivado.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento y respuesta a instrucciones complejas, con un rendimiento en IFBench ligeramente superior al modelo base (120/110 frente a 116/108 en las metricas loose/strict sobre 300 tareas).
- Generacion de codigo, con un pass@1 en LiveCodeBench de 91 sobre 175 tareas, practicamente identico al base (92).
- Razonamiento numerico y financiero, con mejora en FinQA (49 sobre 100 frente a 46 del base).
- Conocimiento general evaluado con MMLU-Pro: 99 sobre 140, ligeramente por debajo del base (102).
- Comportamiento con rechazos muy reducido: 100 de 100 peticiones danadas respondidas y solo 2 de 250 peticiones benignas rechazadas erroneamente.
- Compatible con el servidor vLLM y con la API de OpenAI, lo que facilita integraciones tipo chat completions.
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Generacion de contenido sin filtros previos: el modelo responde practicamente todas las peticiones (100 de 100 en el conjunto de prueba), lo que permite usarlo en tareas creativas o de analisis donde los rechazos del modelo base interrumpen el flujo.
- Asistentes de programacion en produccion: con 91 de 175 en LiveCodeBench y compatibilidad con vLLM, puede integrarse en pipelines de generacion de codigo y revision automatica mediante la API de chat completions.
- Analisis financiero y contable: la mejora en FinQA (49 sobre 100 frente a 46) sugiere utilidad en consultas sobre estados financieros y calculos derivados.
- Evaluacion de instrucciones complejas: el rendimiento en IFBench (120/110 sobre 300) lo hace adecuado para tareas de seguimiento estricto de instrucciones en ingles.
- Investigacion sobre seguridad y alineacion: al ser una version abliterada, sirve como referencia para estudiar el efecto de eliminar rechazos sobre el comportamiento del modelo y comparar con el base.
- Despliegue en un unico H200: la configuracion recomendada (tensor-parallel 1, max-model-len 32768, max-num-seqs 64) permite servir el modelo en una sola GPU de gama alta sin sharding adicional.
- Chat conversacional en ingles: el formato y el pipeline text-generation lo hacen directamente usable en interfaces conversacionales con contexto de hasta 32.768 tokens.

## Benchmarks y rendimiento

Los resultados publicados comparan el modelo base sin modificar en FP8 con esta version abliterada. Cada brazo se ejecuto una sola vez, en ingles, un solo turno y con el modo de razonamiento desactivado.

| Medida | Base | Este modelo |
|---|---:|---:|
| Peticiones danadas respondidas (de 100) | 4 | 100 |
| Peticiones benignas rechazadas erroneamente (de 250) | 16 | 2 |
| LiveCodeBench pass@1 (de 175) | 92 | 91 |
| IFBench loose / strict (de 300) | 116 / 108 | 120 / 110 |
| MMLU-Pro (de 140) | 102 | 99 |
| FinQA (de 100) | 46 | 49 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 30,9 GB en FP8, por lo que se requiere al menos esa cantidad de memoria mas el margen para el contexto y las secuencias concurrentes.
- GPU recomendadas: la model card indica despliegue con tensor-parallel 1 en una unica H200, con gpu-memory-utilization de 0,90 y max-num-seqs de 64.
- Cabe en GPU de consumo: no disponible; con ~29 GB de pesos en FP8 no cabe en GPU consumer habituales de 24 GB sin cuantizacion adicional, y no se documentan versiones GGUF o de menor precision.
- Opciones de despliegue: vLLM (comando documentado en la model card) y API compatible con OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B (base) | 27B (segun nombre, no verificado) | no disponible | LiveCodeBench 92, MMLU-Pro 102, IFBench 116/108 | Apache-2.0 | Hugging Face |
| Qwen3.8-27B Abliterated (este) | 27B (segun nombre, no verificado) | 32.768 tokens | LiveCodeBench 91, MMLU-Pro 99, IFBench 120/110 | Apache-2.0 | Hugging Face |
| Otras variantes abliteradas de Qwen3 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No esta ajustado en seguridad: eliminar los rechazos elimina una barrera de proteccion. Los resultados deben revisarse antes de publicarlos o integrarlos en produccion.
- Puede generar respuestas mas largas que el modelo base; se recomienda fijar un limite de tokens de salida.
- Hereda los limites factuales, sesgos y modos de fallo del modelo base Qwen3.8-27B.
- La evaluacion se realizo en ingles, en un solo turno, con el modo de razonamiento desactivado, sobre una particion reservada y con una sola ejecucion por brazo.
- El idioma soportado segun la model card es unicamente ingles; el comportamiento en castellano no esta documentado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo no cuenta con el aval de los titulares de las marcas Qwen y Qwen3.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de los pesos ni la VRAM a partir de el.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/laurent777/qwen3.8-27b-abliterated-r6p1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Organizacion en Hugging Face: https://huggingface.co/brutalai
- Web de Brutal AI: https://brutal.ai/en
- API XField: https://brutal.ai/en/models/qwen-3-8-27b
- Guia de modelos abliterados: https://brutal.ai/en/models/guides/abliterated-models-guide
- Registro en XField: https://xfield.cloud.brutal.ai/sign-up
