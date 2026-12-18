# ioSquishy/citation-extractor

## Resumen

El modelo `citation-extractor` es un encoder de tipo ModernBERT desarrollado por el usuario ioSquishy, obtenido mediante fine-tuning del modelo base `jhu-clsp/ettin-encoder-17m`. Su propósito, inferido a partir del nombre y del dataset de entrenamiento (`ioSquishy/s2orc-inline-citation-mask`), es la extracción o detección de citas en línea dentro de texto cientifico en ingles. Con 16,86 millones de parametros, se trata de un modelo muy ligero (repo de 0,1 GB) pensado para tareas de clasificacion o etiquetado de tokens a bajo coste computacional.

Su relevancia practica radica en que permite procesar grandes volumenes de articulos cientificos (por ejemplo, corpus tipo S2ORC) en hardware modesto, identificando referencias incrustadas en el cuerpo del texto para tareas de indexacion, analisis bibliometrico o limpieza de corpus. La licencia ODC-BY facilita su reutilizacion y redistribucion con atribucion.

No obstante, la model card publicada es practicamente vacia: solo declara la licencia, el dataset de entrenamiento, el idioma (ingles) y la metrica (F1), sin detalles sobre hiperparametros, resultados numericos ni instrucciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder) |
| Parametros totales | 16.863.746 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | odc-by |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en `jhu-clsp/ettin-encoder-17m`, un encoder de la familia ModernBERT con aproximadamente 17 millones de parametros. ModernBERT es una arquitectura transformer encoder que incorpora mejoras como rotatory positional embeddings y atencion optimizada, orientada a tareas de comprension y clasificacion de texto. Al ser un fine-tuning, el modelo hereda la arquitectura del base y se especializa en la tarea de extraccion de citas.

El entrenamiento se realizo sobre el dataset `ioSquishy/s2orc-inline-citation-mask`, cuyo nombre sugiere datos derivados de S2ORC (Semantic Scholar Open Research Corpus) con mascaras de citas en linea. La metrica declarada es F1. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, hiperparametros, ni sobre si se aplico RLHF/DPO (poco probable en un encoder de clasificacion). Tampoco se documentan innovaciones tecnicas adicionales.

## Capacidades

- Deteccion y extraccion de citas en linea en texto cientifico en ingles (segun el nombre y el dataset de entrenamiento).
- Clasificacion o etiquetado a nivel de token/secuencia propia de un encoder ModernBERT.
- Procesamiento de texto en ingles unicamente.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta modo de razonamiento, vision ni audio.
- No se documenta generacion de texto libre (es un encoder, no un modelo generativo).

## Casos de uso

- Indexacion de corpus cientifico: el modelo puede procesar articulos en ingles y marcar las citas en linea, facilitando la construccion de grafos de citas y la recuperacion de referencias para bases de datos academicas.
- Limpieza y normalizacion de texto para NLP: al detectar citas incrustadas, permite eliminar o aislar ruido bibliografico antes de alimentar el texto a otros modelos de analisis.
- Analisis bibliometrico: identificar donde se citan trabajos dentro del cuerpo del articulo (no solo en la bibliografia) para estudiar patrones de citacion.
- Extraccion de entidades en pipelines de investigacion: integrado como paso previo en un pipeline de mineria de texto cientifico para separar contenido sustantivo de referencias.
- Procesamiento a gran escala en hardware modesto: con 17M de parametros y 0,1 GB de repo, puede ejecutarse en CPU o en GPUs consumer para procesar millones de documentos sin coste elevado.
- Filtrado de calidad de corpus: detectar documentos con exceso de citas en linea para tareas de seleccion de datos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara la metrica F1 sin valores numericos ni conjuntos de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (17M de parametros en fp32 ocupan aproximadamente 68 MB, mas overhead de activaciones), por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU; tambien compatible con A100/H100 aunque no son necesarias.
- Cabe en GPU consumer: si, en practicamente cualquier modelo.
- Opciones de despliegue: al ser un encoder ModernBERT con pesos safetensors, es compatible con la libreria `transformers` de Hugging Face; el despliegue en vLLM, llama.cpp u Ollama no esta documentado y depende de la conversion a formatos soportados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| ioSquishy/citation-extractor | 16,9M | no disponible | Extraccion de citas (fine-tuning) | odc-by |
| jhu-clsp/ettin-encoder-17m | ~17M | no disponible | Encoder general (base) | no disponible |
| ModernBERT-base | ~149M | hasta 8192 tokens (segun documentacion publica del base) | Encoder general | no disponible |

El modelo es un fine-tuning especializado del encoder Ettin-17M; frente al base, aporta especializacion en citas pero sin documentacion de mejoras cuantificadas. Frente a encoders mas grandes como ModernBERT-base, sacrifica capacidad general a cambio de un tamano mucho menor y un coste de inferencia minimo.

## Limitaciones y advertencias

- La model card es practicamente vacia: no hay instrucciones de uso, ejemplos de inferencia ni resultados de evaluacion, lo que dificulta su adopcion en produccion sin validacion propia.
- Solo soporta ingles; no hay evidencia de rendimiento en otros idiomas.
- Al ser un encoder de 17M de parametros, su capacidad de generalizacion es limitada y puede fallar en dominios distintos al de entrenamiento (S2ORC).
- Riesgo de sesgo derivado del corpus S2ORC, que puede sobrerrepresentar ciertas disciplinas o estilos de citacion.
- Riesgo de alucinacion no aplica en sentido generativo, pero si puede producir falsos positivos o negativos en la deteccion de citas.
- La licencia ODC-BY permite uso comercial con atribucion, pero conviene verificar las condiciones del modelo base `jhu-clsp/ettin-encoder-17m`, cuya licencia no se detalla en la informacion disponible.
- No se documenta la longitud de contexto soportada, lo que es critico para procesar articulos largos.
- El modelo tiene 35 descargas y 0 likes, lo que indica una validacion comunitaria muy escasa.

## Enlaces

- Hugging Face: https://huggingface.co/ioSquishy/citation-extractor
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-17m
- Dataset de entrenamiento: https://huggingface.co/datasets/ioSquishy/s2orc-inline-citation-mask
