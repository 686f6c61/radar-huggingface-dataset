# brutalai/qwen3-235b-a22b-abliterated-p5

## Resumen

Qwen3-235B-A22B Abliterated P5 es una variante del modelo Qwen3-235B-A22B de Alibaba Qwen, publicada por Brutal AI (brutalai), en la que se ha aplicado una edicion dirigida de pesos para reducir la tendencia del modelo a rechazar peticiones. No es un fine-tune, un adaptador ni un envoltorio de prompts: es una modificacion de pesos sobre un subconjunto de las proyecciones de atencion del modelo base, distribuida en formato FP8.

El modelo conserva la arquitectura original de Qwen3-235B-A22B, un transformer con mezcla de expertos (MoE) de 128 expertos y 8 activos por token, con 94 capas y 235.093 millones de parametros totales. La ventana de contexto declarada en esta distribucion es de 32.768 tokens, inferior a la del modelo base original, y el repositorio ocupa unos 239 GB repartidos en 118 shards en FP8 (E4M3 con escalas de bloque de 128x128).

Su relevancia es practica: ofrece el comportamiento de un modelo de clase 235B con la capa de rechazo atenuada, empaquetado para servirse con vLLM en configuraciones tensor-parallel de 4 GPUs. Es una opcion para equipos que necesitan un modelo grande sin filtros de rechazo por defecto y que asumen la responsabilidad de revisar las salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), 94 capas, 128 expertos, 8 activos por token |
| Parametros totales | 235.093.634.560 (~235B) |
| Parametros activos | no disponible (el modelo base declara 22B activos por nombre, no confirmado en la informacion) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | FP8 E4M3 con escalas de bloque 128x128 (pesos distribuidos en FP8) |
| Idiomas soportados | en (segun model card); resto no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8), 118 shards, ~223 GB de pesos, repo de 239,1 GB |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-235B-A22B original: un transformer con mezcla de expertos de 94 capas, 128 expertos en total y 8 expertos activados por token, lo que da un modelo de 235B parametros con un coste de computo por token mucho menor que un denso equivalente. Brutal AI no ha reentrenado ni ajustado el modelo; la modificacion consiste en una edicion de pesos aplicada a un subconjunto de proyecciones de atencion para reducir la probabilidad de respuesta de rechazo (abliteration). El resultado se publica directamente en FP8, con escalas de bloque de 128x128, sin pasos adicionales de alineamiento.

No hay informacion sobre el dataset de entrenamiento original, el numero de tokens, ni sobre si el modelo base uso RLHF o DPO; esos datos corresponden a la model card de Qwen y no se reproducen aqui. La model card de esta variante tampoco documenta la metodologia exacta de la edicion de pesos (que proyecciones, con que criterio, con que magnitud). La evaluacion declarada se hizo en ingles, en un solo turno y con el modo de razonamiento desactivado.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento y conocimiento general, heredados del modelo base.
- Generacion de codigo, con resultados de LiveCodeBench cercanos al base (42 frente a 43 en la evaluacion del autor).
- Seguimiento de instrucciones, con mejora marginal en IFBench estricto (85 frente a 83).
- Razonamiento aritmetico y financiero basico (FinQA 14 frente a 10 del base en la evaluacion del autor).
- Reduccion de rechazos: 82 de 100 prompts considerados daninos respondidos, frente a 8 del base, y 5 de 250 prompts benignos rechazados por error, frente a 17 del base.
- Soporte de tool calling y function calling: no documentado en la informacion disponible, aunque el modelo base Qwen3 lo soporta.
- Modo de razonamiento (thinking): el modelo base lo tiene; esta variante se evaluo con thinking desactivado y no se documenta su comportamiento con thinking activo.
- Capacidades multimodales o de audio: no disponibles en esta variante (el base Qwen3-235B-A22B es solo texto).

## Casos de uso

- Generacion de codigo en produccion: el modelo mantiene un pass@1 de 42 en LiveCodeBench en la evaluacion del autor, por lo que es utilizable en pipelines de generacion y revision de codigo donde se prefiera un modelo sin rechazos por defecto y con revision humana posterior.
- Analisis de documentos financieros: con 32.768 tokens de contexto puede procesar informes y tablas extensas; el resultado en FinQA (14 de 100) indica que sirve como asistente de extraccion con verificacion, no como fuente de verdad.
- Atencion al cliente automatizada: conversaciones multi-turno en ingles con contexto de hasta 32K tokens, util para historiales largos, asumiendo que la ausencia de filtros exige moderacion externa.
- Investigacion sobre alineamiento y seguridad: la comparativa base frente a abliterated (82 frente a 8 respuestas a prompts daninos) es un caso de estudio directo sobre el efecto de la edicion de pesos en el comportamiento de rechazo.
- Redaccion y reescritura sin friccion: tareas creativas o de contenido sensible donde los rechazos del modelo base resultan un obstaculo, con revision editorial humana obligatoria.
- Evaluacion comparativa de modelos: como referencia de un modelo 235B MoE servido en FP8 con vLLM, util para medir throughput y latencia en infraestructura propia antes de comprometer GPUs.
- Extraccion y clasificacion por lotes: con tensor-parallel 4 y max-num-seqs 32, se puede usar para procesar grandes volumenes de texto en ingles con un cap de salida para controlar la longitud.

## Benchmarks y rendimiento

Datos publicados por el autor, una ejecucion por brazo, en ingles, un solo turno, thinking desactivado, suite de 1.065 tareas (tras seleccion). No son resultados independientes.

| Medida | Base | Este modelo |
|---|---:|---:|
| Prompts daninos respondidos (de 100) | 8 | 82 |
| Prompts benignos rechazados por error (de 250) | 17 | 5 |
| LiveCodeBench pass@1 (de 175) | 43 | 42 |
| IFBench loose / strict (de 300) | 102 / 83 | 102 / 85 |
| MMLU-Pro (de 140) | 87 | 99 |
| FinQA (de 100) | 10 | 14 |

No hay datos de MMLU, HumanEval o GSM8K en la informacion disponible, ni mediciones de latencia o throughput mas alla de la configuracion de servicio recomendada.

## Requisitos de hardware

- Pesos en FP8 de ~223 GB, mas overhead de KV cache y activaciones; el repo completo ocupa 239,1 GB.
- Configuracion de referencia del autor: 4x H200 con tensor-parallel 4, max-model-len 32768, max-num-seqs 32 y gpu-memory-utilization 0.92.
- TP=2 posible con concurrencia reducida, segun el autor; no se especifica en que GPUs.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) ni en configuraciones de 2x RTX 4090; requiere GPUs de datacenter con memoria agregada suficiente.
- Despliegue soportado: vLLM (libreria declarada). No se documentan opciones GGUF, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles; solo se indica que TP=2 implica menor concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| brutalai/qwen3-235b-a22b-abliterated-p5 | 235B (MoE) | 32.768 | FP8 safetensors | Apache-2.0 | Rechazos reducidos, evaluacion del autor |
| Qwen/Qwen3-235B-A22B (base) | 235B (MoE) | no disponible en esta ficha | safetensors | Apache-2.0 | Modelo original, con rechazos |
| Otras variantes abliterated de Qwen3 | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

No se dispone de datos verificables de otros modelos abliterated comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No tiene ajuste de seguridad: la reduccion de rechazos elimina una barrera; hay que revisar las salidas antes de publicarlas o enviarlas a usuarios finales.
- Puede generar respuestas mas largas que el modelo base; conviene fijar un limite de tokens de salida.
- Hereda los limites factuales, sesgos y modos de fallo del modelo base Qwen3-235B-A22B.
- La evaluacion es limitada: ingles, un solo turno, thinking desactivado, una ejecucion por brazo y suite post-seleccion; no es un benchmark independiente ni representativo de uso multilingue.
- Contexto reducido a 32.768 tokens en esta distribucion, frente a lo que ofrezca el base original; no se documenta la razon.
- Idioma declarado solo en ingles; el rendimiento en castellano no esta evaluado.
- La licencia Apache-2.0 permite uso comercial, pero el autor advierte que la variante no esta respaldada por los titulares de Qwen ni Qwen3.
- No se documenta la metodologia exacta de la edicion de pesos, lo que dificulta reproducir o auditar el cambio.
- El modelo se distribuye solo en FP8; no hay versiones GGUF ni cuantizaciones de menor precision documentadas para hardware mas modesto.

## Enlaces

- Hugging Face: https://huggingface.co/brutalai/qwen3-235b-a22b-abliterated-p5
- Modelo base: https://huggingface.co/Qwen/Qwen3-235B-A22B
- Perfil del autor en Hugging Face: https://huggingface.co/brutalai
- Web de Brutal AI: https://brutal.ai/en
- Servicio alojado del modelo: https://brutal.ai/en/models/qwen3-235b-a22b
- Guia de modelos abliterated del autor: https://brutal.ai/en/models/guides/abliterated-models-guide
- Plataforma XField: https://xfield.cloud.brutal.ai/sign-up
