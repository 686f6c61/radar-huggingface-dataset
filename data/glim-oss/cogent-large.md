# glim-oss/cogent-large

## Resumen

Cogent-Large es un modelo encoder de 395,8 millones de parámetros desarrollado por glim-oss (publicado bajo el identificador `eyed-labs/cogent-large`) que resuelve un problema concreto: tomar decisiones tipadas de múltiples preguntas sobre un estado dado (texto libre o JSON). En lugar de generar texto, el modelo devuelve una distribución de probabilidad sobre las opciones de cada pregunta, lo que lo hace adecuado para enrutamiento, validación y control de agentes.

El modelo se apoya en un backbone ModernBERT de 28 capas (hidden size 1024, 16 cabezas de atención), derivado del reranker público `cross-encoder/ettin-reranker-400m-v1`, al que se añade una pequeña cabeza lectora (menos de 1 millón de parámetros). Su rasgo técnico más destacable es el uso de una máscara de atención en árbol que garantiza independencia entre opciones por construcción: cada opción solo lee el estado, su propia pregunta y a sí misma, nunca otras opciones ni otras preguntas.

Es relevante ahora porque está diseñado para ejecutarse en CPU, admite estado compartido entre todas las preguntas de una petición (codificado una sola vez), y su licencia GPL-3.0 lo sitúa en el terreno del software libre. El repositorio incluye tres semillas entrenadas de forma independiente (ensamblable como ensemble) en bf16 y fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (28 capas, hidden size 1024, 16 cabezas de atencion) con mascara de atencion en arbol y cabeza lectora |
| Parametros totales | 395,8 M (backbone 394,8 M; cabeza lectora < 1 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Estado: 2048 tokens (incluyendo `[CLS]` y `[SEP]`); pregunta: 512 tokens; opcion: 128 tokens. Peticiones de mas de 1024 tokens se dividen en varias secuencias |
| Tipos de cuantizacion | bf16 (por defecto) y fp32; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | GPL-3.0 (el backbone deriva de un encoder Apache-2.0) |
| Formato de pesos | safetensors (bf16 y fp32; tres semillas: raiz, `seed1/`, `seed2/`) |

## Arquitectura y entrenamiento

Cogent-Large es un encoder de estilo ModernBERT que procesa una petición completa como una única secuencia de tokens: primero el estado, y después cada pregunta seguida de sus opciones. La máscara de atención en árbol impone tres restricciones: el estado solo se lee a sí mismo (se codifica una vez y se comparte entre todas las preguntas), cada pregunta lee el estado y a sí misma, y cada opción lee el estado, su propia pregunta y a sí misma, pero nunca otra opción ni otra pregunta. La cabeza lectora agrupa (pool) los tokens de cada opción en un vector, permite que este lea el estado agrupado mediante dos capas de cross-attention y emite un logit por opción; un softmax sobre las opciones de cada pregunta produce las probabilidades finales.

El backbone desciende del encoder reranker público `cross-encoder/ettin-reranker-400m-v1`. El método de entrenamiento se describe en el preprint *Cogent: CPU-First Typed Decision Models with Option Independence by Construction* (noviembre de 2026). El repositorio contiene tres copias entrenadas de forma independiente (semilla 0 en la raíz, `seed1/` y `seed2/`), que pueden combinarse como ensemble promediando probabilidades opción por opción. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Decisiones de clasificación tipada: tres tipos de pregunta (`choice` para elegir entre opciones arbitrarias, `score` para puntuar en una escala ordenada y `noul` para afirmaciones sí/no con opciones `["false", "true"]`).
- Múltiples preguntas por petición, sin límite en el número de preguntas ni de opciones, con independencia garantizada entre opciones por construcción (el orden y la presencia de otras preguntas no alteran la respuesta).
- Procesamiento de estados en texto libre o JSON (cualquier valor JSON se serializa a texto antes de leerlo).
- Descripciones opcionales por opción que mejoran la interpretación de etiquetas.
- Ejecución en CPU como caso de uso principal, con soporte opcional de `avx512_bf16` (se recomienda fp32 si la CPU no lo incluye).
- Modo ensemble de 3 semillas para mejorar la calibración (Brier y KL más bajos).
- No soporta generación de texto, tool calling, agentes conversacionales ni visión/audio: solo clasificación de opciones con probabilidades.

## Casos de uso

- Enrutamiento de agentes en producción: el modelo recibe el estado de una traza del agente (Por ejemplo, un JSON con la tarea y la última acción) y decide entre `continue`, `human_review` o `stop`, o etiqueta si el caso requiere revisión humana con una pregunta `noul`. Es adecuado porque devuelve probabilidades calibradas y funciona en CPU.
- Control de calidad de decisiones previas: con una pregunta `score` sobre una escala ordenada, se puntúa la idoneidad de una respuesta antes de enviarla al usuario, integrable en un pipeline de moderación.
- Clasificación multi-etiqueta sobre documentos: con varias preguntas `choice` independientes sobre un mismo estado (por ejemplo, tipo de soporte, urgencia y departamento), el estado se codifica una sola vez y todas las preguntas comparten esa codificación.
- Enrutamiento de tickets de soporte: un ticket (texto libre) pasa por preguntas `choice` para categoría y `score` para prioridad; la ventana de 2048 tokens permite tickets y resúmenes largos.
- Validación de structured outputs de LLM: dado un JSON generado por un modelo generativo, Cogent-Large responde preguntas `noul` como «este campo cumple el esquema» o «el importe es coherente», actuando como verificador barato en CPU.
- Ensamblaje de decisiones sensibles: en flujos donde la calibración importa más que la latencia, el ensemble de 3 semillas promedia probabilidades y logra los valores de Brier y KL más bajos medidos por los autores (a coste de triple tiempo y memoria).
- Filtrado de trazas en sistemas tipo ReAct: ante un estado que describe la última acción del agente, se decide si continuar o derivar a revisión humana, con independencia asegurada respecto a otras preguntas del lote.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. La model card sí reporta resultados sobre su propio conjunto de prueba *typed-decisions*:

| Configuracion | Exactitud reportada |
|---|---|
| Seed 0 (bf16) | 0,8000 |
| Seed 0 (fp32) | 0,8005 |
| Ensemble de 3 semillas | 0,8000 |

| Configuracion | Brier / KL |
|---|---|
| Ensemble de 3 semillas | Los mas bajos de las configuraciones medidas (sin cifras publicadas) |
| Semilla 0 individual | No disponible |

Los autores señalan que el ensemble no tiene la exactitud más alta medida (es una decisión por debajo del fp32 de la semilla 0), aunque sí la mejor calibración (Brier y KL).

## Requisitos de hardware

- Inferencia en CPU como diseño principal: el modelo se declara *CPU-first* y no requiere GPU.
- En bf16: un único modelo ocupa aproximadamente 0,8 GB (según indica la model card); con fp32 ocupa el doble.
- Memoria total del repositorio: 7,1 GB en total, 6,7 GB si se descargan las tres semillas en bf16 y fp32 (los lotes por defecto son 3 semillas × 2 precisiones).
- VRAM en GPU: no disponible de forma explícita (el paquete `cogent` y PyTorch permiten ejecución en GPU si hay CUDA, pero la documentación disponible no la cuantifica).
- Despliegue: el paquete oficial de inferencia es `cogent` (https://github.com/eyed-labs/cogent-infer), que requiere Python 3.10+, `torch`, `transformers>=5.22`, `safetensors` y `numpy`. No se documenta soporte con `transformers` por sí solo, ni con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El ensamblaje multiplica por tres el tiempo y la memoria de una sola copia.

## Comparativa con modelos similares

No se dispone de resultados publicados de otros modelos comparables en la informacion disponible. Tabla comparativa limitada a los datos de la model card:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cogent-Large | 395,8 M | Estado 2048; pregunta 512; opcion 128 | GPL-3.0 | Hugging Face (`eyed-labs/cogent-large`) y GitHub (`cogent-infer`) |
| Cogent-Nano | No disponible | No disponible | No disponible | `eyed-labs/cogent-nano` |
| Cogent-Small | No disponible | No disponible | No disponible | `eyed-labs/cogent-small` |
| Cogent-Base | No disponible | No disponible | No disponible | `eyed-labs/cogent-base` |
| Ettin reranker 400m v1 (modelo base) | No disponible | No disponible | Apache-2.0 | `cross-encoder/ettin-reranker-400m-v1` |

## Limitaciones y advertencias

- Riesgo de alucinación acotado al formato: el modelo no genera texto libre, sino probabilidades; las decisiones erróneas se manifiestan como clasificaciones incorrectas.
- Idiomas: solo inglés. El rendimiento en castellano u otros idiomas no está documentado y probablemente sea degradado.
- Contexto: estado limitado a 2048 tokens, preguntas a 512 y opciones a 128; las entradas más largas se truncan por la derecha sin aviso adicional. Las peticiones de más de 1024 tokens se fragmentan en varias secuencias.
- Dependencia de la librería `cogent`: no funciona con `transformers` por sí solo, lo que limita la integración con stacks estándar.
- Licencia GPL-3.0: puede imponer obligaciones de distribución de código fuente en productos derivados; el backbone Apache-2.0 no elimina la licencia GPL del conjunto.
- Precisión limitada: la exactitud publicada sobre su test set es de 0,80–0,8005; no está pensado para decisiones de alto riesgo sin supervisión.
- Requiere `avx512_bf16` para bf16 en CPU; sin esa extensión debe usarse la copia fp32, con el coste de memoria correspondiente.
- Se trata de un preprint y un modelo con poco despliegue (32 descargas en el momento de la consulta): no hay validación externa independiente.
- Sesgos: no se documentan sesgos específicos en la información disponible; al estar entrenado en inglés, es esperable sesgo hacia casos idiomáticos estadounidenses.

## Enlaces

- Hugging Face: https://huggingface.co/glim-oss/cogent-large
- Repositorio de inferencia: https://github.com/eyed-labs/cogent-infer
- Paper (preprint, DOI): https://doi.org/10.17613/vq50q-4kz38
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-400m-v1
- Modelos hermanos: `eyed-labs/cogent-nano`, `eyed-labs/cogent-small`, `eyed-labs/cogent-base`
