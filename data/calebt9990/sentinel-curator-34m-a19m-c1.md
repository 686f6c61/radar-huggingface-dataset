# calebt9990/sentinel-curator-34m-a19m-c1

## Resumen

Sentinel-Curator-34M-A19M-C1 es un clasificador de calidad de datos de preentrenamiento desarrollado por el usuario calebt9990. No es un modelo generativo conversacional, sino un scorer de alta velocidad disenado para puntuar documentos de texto en cinco ejes (5-axis) durante la fase de curacion de datasets. Con 34,5 millones de parametros totales y 19,2 millones activos, emplea una arquitectura MoE con transformer en bucle (looped transformer) que permite reutilizar capas en multiples pasadas (K=1 o K=3) para intercambiar velocidad por precision.

El modelo se presenta como un filtro de etapa 1 (Stage-1) para pipelines de curacion de datos: con K=1 alcanza 460 documentos por segundo en una RTX 3060, lo que supone 4,53 veces la velocidad de ModernBERT-base (149M). Con K=3 baja a 217 documentos por segundo pero mejora la correlacion de Spearman con juicios humanos. Esta pensado para emparejarse con un modelo de etapa 2 de mayor precision (Sentinel-Curator-222M-A70M-C1) en una cascada de filtrado.

Su relevancia actual reside en la creciente importancia de la curacion de datos de preentrenamiento: filtrar billones de tokens requiere clasificadores extremadamente rapidos que no degraden la senal de calidad. Este modelo apuesta por un diseno looped-MoE de muy bajo coste computacional para maximizar el throughput manteniendo una correlacion razonable con evaluaciones humanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en bucle (looped transformer) con mezcla de expertos (MoE) |
| Parametros totales | 34.556.133 (34,5M) |
| Parametros activos | 19,2M |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con custom_code, requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo parte de `calebt9990/sentinel-looped-moe-34m-a19m-c1` y se ha afinado como clasificador de calidad de datos con cinco ejes de puntuacion. La arquitectura combina un transformer en bucle, que reaplica el mismo bloque de capas un numero configurable de veces (`num_loops`), con una capa MoE que activa 19,2M de los 34,5M de parametros totales. El parametro `num_loops` controla el compromiso entre coste y precision: K=1 para triage rapido y K=3 para mayor exactitud.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que el modelo se evalua contra un conjunto de validacion de 1.473 documentos, un conjunto externo Pile-200 y un conjunto ciego Human-200 con juicios humanos. La funcion de puntuacion se expone mediante el metodo `score_texts`, que acepta un parametro `tracks` (por ejemplo, "MATH") para seleccionar el eje de evaluacion.

## Capacidades

- Puntuacion de calidad de documentos de texto en cinco ejes (5-axis quality scoring).
- Clasificacion de documentos por track tematico (por ejemplo, MATH).
- Control de precision/velocidad mediante el parametro `num_loops` (K=1 o K=3).
- Filtrado de alta throughput para pipelines de curacion de datos a gran escala.
- Integracion en cascada de dos etapas con un modelo de mayor precision.
- Interfaz programatica via `score_texts` con tokenizador y modelo de Hugging Face.
- Soporte de `trust_remote_code` para cargar la implementacion personalizada.
- No es un modelo generativo: no produce texto, solo puntuaciones.

## Casos de uso

- Filtrado de etapa 1 en pipelines de preentrenamiento: con K=1 procesa 460 documentos por segundo en una RTX 3060, lo que permite descartar rapidamente documentos de baja calidad antes de pasarlos a un clasificador de etapa 2 mas caro.
- Cascada de curacion con Sentinel-Curator-222M: mantener el top 35% con el modelo de 34M retiene el 96% de los documentos del top 25% del modelo de 222M, lo que reduce el coste computacional del filtrado de alta precision.
- Seleccion de datos matematicos: usando `tracks="MATH"` se pueden priorizar documentos con contenido matematico de calidad para mezclas de entrenamiento especializadas.
- Construccion de datasets de instrucciones: puntuar y ordenar grandes volumenes de texto web para construir subconjuntos de alta calidad antes del ajuste fino.
- Deduplicacion y limpieza de corpus: combinar la puntuacion de calidad con heuristicas de deduplicacion para reducir ruido en datasets de miles de millones de tokens.
- Investigacion sobre curacion de datos: servir como baseline ligero y reproducible para experimentos sobre seleccion de datos y su impacto en el entrenamiento.
- Despliegue en hardware de consumo: al caber en GPUs consumer (probado en RTX 3060), permite a equipos pequenos ejecutar filtrado de calidad a escala moderada sin infraestructura dedicada.

## Benchmarks y rendimiento

| Metrica | Sentinel-Curator-34M (K=3) | Sentinel-Curator-34M (K=1) | ModernBERT-base (149M) |
|---|---:|---:|---:|
| Spearman rho en validacion (1.473 docs) | +0,8762 | +0,8528 | +0,9041 |
| Spearman rho en Pile-200 externo | +0,8978 | +0,8704 | +0,9133 |
| Spearman rho en Human-200 ciego vs humanos | +0,5783 | +0,5694 | +0,5667 |
| AUROC OOD High-IQ (s1K+LIMO vs pile-dedup) | 0,9787 | 0,9840 | 0,9638 |
| Throughput (RTX 3060, bs=32) | 217,1 docs/s (2,13x) | 460,2 docs/s (4,53x) | 101,7 docs/s (1,00x) |

Recall de la cascada de dos etapas (K=1 filtrando OpenWebMath + pile-dedup): mantener el top 35% retiene el 96,0% del top 25% de Sentinel-Curator-222M; mantener el top 50% retiene el 100,0% tanto de Sentinel-Curator-222M como de ModernBERT.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 34,5M de parametros en precision FP32 el modelo ocupa aproximadamente 138 MB, y en FP16 unos 69 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: RTX 3060 (referencia de throughput en la model card), cualquier GPU con al menos 1-2 GB de VRAM libre.
- Cabe en GPU consumer: si, incluida la RTX 3060 y modelos inferiores.
- Opciones de despliegue: carga via `transformers` con `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (el modelo no es generativo y expone una API de puntuacion personalizada).
- Latencia y throughput: 460,2 docs/s con K=1 y 217,1 docs/s con K=3 en RTX 3060 con batch size 32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Spearman (val) | Throughput (RTX 3060) | Licencia |
|---|---|---:|---:|---:|---|
| Sentinel-Curator-34M-A19M-C1 (K=1) | 34,5M totales / 19,2M activos | no disponible | +0,8528 | 460,2 docs/s | Apache-2.0 |
| Sentinel-Curator-34M-A19M-C1 (K=3) | 34,5M totales / 19,2M activos | no disponible | +0,8762 | 217,1 docs/s | Apache-2.0 |
| ModernBERT-base | 149M | no disponible | +0,9041 | 101,7 docs/s | no disponible en la informacion |
| Sentinel-Curator-222M-A70M-C1 | 222M totales / 70M activos | no disponible | no disponible | no disponible | Apache-2.0 |

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su comportamiento en otros idiomas.
- No es un modelo generativo: no puede usarse para generar texto, responder preguntas ni mantener conversaciones.
- La correlacion con juicios humanos (Spearman +0,5783 en Human-200) es moderada, lo que implica que la puntuacion no sustituye una evaluacion humana en decisiones criticas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; conviene auditar la implementacion antes de usarla en produccion.
- No se documentan sesgos conocidos, riesgos de alucinacion (no genera texto) ni limitaciones de contexto.
- El rendimiento en benchmarks se ha medido en una unica GPU (RTX 3060) y con batch size 32; el throughput puede variar en otro hardware.
- Licencia Apache-2.0: permite uso comercial, pero al ser un modelo de curacion de datos conviene verificar la procedencia de los datos con los que se entreno.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que carece de validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/calebt9990/sentinel-curator-34m-a19m-c1
- Modelo base: https://huggingface.co/calebt9990/sentinel-looped-moe-34m-a19m-c1
- Modelo de etapa 2: https://huggingface.co/calebt9990/sentinel-curator-222m-a70m-c1
- Repositorio de codigo y CLI: https://github.com/calebtt/sentinel-looped-moe
