# jpoehnelt/ironprose-omni

## Resumen

IronProse Omni V4 es un clasificador multi-tarea de calidad de prosa creativa desarrollado por jpoehnelt. Toma como base el modelo BERT destilado `google/bert_uncased_L-4_H-256_A-4` (4 capas, 256 dimensiones ocultas) y lo expande con 24 cabezas de clasificacion binaria calibradas para detectar problemas concretos de escritura narrativa: exceso de palabras, tropos, "show vs tell", filtros, nombrado de emociones, etc.

El artefacto se distribuye como un grafo ONNX autocontenido de 43 MB con batch y secuencia dinamicos, temperaturas por cabeza integradas y tokenizador WordPiece. La salida tiene forma `(batch, 24, 2)` con logits calibrados, lo que permite usarlo como linter editorial en pipelines de revision de ficcion.

Es relevante porque aplica un filtro anti-atajos ("Anti-Codex Shortcut Gate") para evitar que el modelo aprenda a distinguir prosa humana de generada por LLM en lugar de aprender criterios de calidad, y porque publica evaluacion en un holdout bloqueado con mejoras sustanciales respecto a V3 en metricas como AUC por cabeza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (unidireccional, encoder) con 24 cabezas de clasificacion binaria calibradas |
| Parametros totales | No disponible (base BERT L-4 H-256 A-4; grafo ONNX de 43 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (`max_length=128`) |
| Tipos de cuantizacion | No disponible (exportacion ONNX; el modelo base esta cuantizado segun tag `base_model:quantized:`) |
| Idiomas soportados | Ingles (tokenizador `bert_uncased`); no disponible como lista oficial |
| Licencia | No disponible |
| Formato de pesos | ONNX (`model.onnx`), checkpoint PyTorch (`checkpoint/model.pt`), tokenizador JSON |

## Arquitectura y entrenamiento

El modelo parte de `google/bert_uncased_L-4_H-256_A-4`, un BERT muy pequeno (4 capas, 256 de dimension oculta, 4 cabezas de atencion) pensado para inferencia en CPU. Sobre esa representacion se anaden 24 cabezas de clasificacion binaria en paralelo, cada una con su temperatura de calibracion aplicada dentro del grafo ONNX. El export cubre batch y longitud de secuencia dinamicos, con salida `(batch, 24, 2)` de logits calibrados.

El entrenamiento usa 16.130 muestras de entrenamiento y 1.168 de validacion con autores disjuntos, todo derivado de `jpoehnelt/ironprose-data`: anclas de critica humana, resaltados y cambios registrados de Google Docs, y extractos de `modern_published` auditados a ciegas. Las muestras sinteticas heredadas se ponderaron con `synth_weight=0.15` y no se uso ningun parrafo de clase 0 reescrito por LLM. El mejor epoch fue el 2. La validacion real arroja `macro ROC AUC=0.8258`, `F1=0.7615`, `accuracy=0.7971` y ECE reducido de 0.1273 a 0.1167. El "Anti-Codex Shortcut Gate" paso con `n=50`, `mean AUC=0.4403` y 0 de 15 cabezas por encima de 0.60, lo que indica que el modelo no aprende a distinguir autoria sino criterios de prosa.

En el holdout bloqueado (351 historias de `critiques/eval`, 159 extractos de `modern_published/eval` y 62 de `stories` shard 12) las cabezas mejoran de forma marcada respecto a V3: `bloat` pasa de AUC 0.326 a 0.790, `trope_cliche` de 0.565 a 0.791, `show_tell` de 0.328 a 0.760. La tasa global de falsos positivos por CLI en `modern_published/eval` baja de 10.035/1k (0.68x) a 4.263/1k (1.21x).

## Capacidades

- Clasificacion multi-tarea de 24 criterios de calidad de prosa narrativa en formato binario por parrafo o fragmento de hasta 128 tokens.
- Deteccion de problemas concretos como `bloat`, `trope_cliche`, `show_tell`, `floating_body_part`, `filter_words`, `emotion_naming`, `hedging`, `info_dump`, `on_the_nose` y otros hasta 24 cabezas.
- Calibracion por cabeza (temperatura ajustada) y ECE reducido, lo que permite usar los logits como probabilidad operativa.
- Exportacion ONNX dinamica que admite lotes variables y longitudes variables sin recompilar el grafo.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es un encoder de clasificacion.
- Capacidad multilingue limitada al tokenizador uncased en ingles; no hay soporte declarado para otros idiomas.
- No dispone de modo "thinking" ni de etiquetas think.

## Casos de uso

- Revision editorial automatizada de manuscritos: el modelo puntua cada parrafo en 24 cabezas para senalar exceso de palabras o tropos antes de la edicion humana, con umbrales calibrados por cabeza.
- Plataformas de escritura creativa con feedback en tiempo real: integrado como microservicio ONNX en el editor, marca `show_tell` o `filter_words` mientras la persona escribe, con latencia baja por el tamano reducido del modelo.
- Filtrado previo en pipelines de generacion de ficcion: se utilizza como discriminador de calidad para seleccionar variantes de un borrador generado por otro LLM antes de mostrarlo al usuario.
- Control de calidad en editoriales de autopublicacion: se aplica en bloque al catalogo para detectar `info_dump` y `bloat` y priorizar revisiones por volumen de incidencias.
- Analisis comparativo de estilos: al procesar corpus de autores o generos se pueden agrupar las tasas por cabeza para caracterizar habitos de prosa (por ejemplo, frecuencia de `emotion_naming` por genero).
- Investigacion sobre escritura asistida por IA: por su gate anti-atajos y su diseno de validacion con autores disjuntos, sirve como linea base para estudiar si las senales de calidad correlacionan con desempeno editorial real.
- Evaluacion en entornos sin GPU: al ser un BERT de 4 capas exportado a ONNX, se ejecuta en CPU con un presupuesto de memoria bajo, lo que permite correrlo en servidores modestos o en local.

## Benchmarks y rendimiento

Resultados de validacion real y holdout bloqueado publicados en la model card:

| Metrica | Valor |
|---|---|
| Val macro ROC AUC | 0.8258 |
| Val F1 | 0.7615 |
| Val accuracy | 0.7971 |
| ECE (antes -> despues) | 0.1273 -> 0.1167 |
| Anti-Codex Shortcut Gate mean AUC | 0.4403 (0/15 cabezas > 0.60) |
| CLI FPR en `modern_published/eval` (V3 -> V4) | 10.035/1k -> 4.263/1k |

Comparativa V3 -> V4 en holdout bloqueado (AUC en `modern_published/eval`):

| Cabeza | V3 | V4 | Lift regla viva |
|---|---|---|---|
| `bloat` | 0.326 | 0.790 | `word_economy`: 0.54x -> 5.62x |
| `trope_cliche` | 0.565 | 0.791 | `cliches`: 0.94x -> 5.04x |
| `show_tell` | 0.328 | 0.760 | `show_tell`: 0.51x -> 2.77x |
| `floating_body_part` | 0.450 | 0.751 | `floating_body_part`: 1.49x -> 3.38x |
| `filter_words` | 0.355 | 0.741 | `filter_words`: 1.35x -> 2.34x |
| `emotion_naming` | 0.329 | 0.719 | `emotion_naming`: 0.51x -> 1.88x |
| `hedging` | 0.439 | 0.664 | `hedging_language`: 0.71x -> 0.95x |

No se han publicado resultados de benchmarks generales como MMLU, HumanEval o GSM8K porque el modelo no es generativo. Cabezas debiles conocidas: `info_dump` (AUC 0.403 en ModPub holdout) y `on_the_nose` (AUC raw 0.512; lift 8.15x frente a `modern_published/eval` pero 0.17x frente a `stories` shard 12).

## Requisitos de hardware

- VRAM estimada para inferencia: minima. El modelo base tiene 4 capas y 256 dimensiones ocultas y el grafo ONNX pesa 43 MB; cabe en menos de 1 GB de memoria en CPU.
- GPU recomendadas: no requiere GPU. Con GPU, cualquier tarjeta consumer (GTX 1650, RTX 3050, RTX 4090) da latencia muy baja; tambien funciona en A100 o H100 sin ventaja tangible.
- Cabe en consumer GPU: si, incluso en equipos sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), servidores de inferencia compatibles con ONNX (por ejemplo Triton o ONNX Runtime Server), y el checkpoint PyTorch con el script `export_onnx.py` para reexportar. No esta publicado como formato GGUF ni como paquete Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La ventana corta (128 tokens) y el tamano reducido del modelo son los factores determinantes.

## Comparativa con modelos similares

No se han identificado modelos equivalentes publicados que realicen clasificacion multi-tarea de calidad de prosa con 24 cabezas y calibracion por cabeza. Como referencias aproximadas:

| Modelo | Tarea | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| IronProse Omni V4 | Clasificacion de calidad de prosa (24 cabezas) | Base BERT L-4 H-256 | 128 tokens | No disponible | Publicado 2026-03 |
| BERT-base uncased (Google) | Clasificacion generica | 110 M | 512 tokens | Apache 2.0 | Ampliamente disponible |
| DistilBERT | Clasificacion generica | 66 M | 512 tokens | Apache 2.0 | Ampliamente disponible |
| RoBERTa-base | Clasificacion generica | 125 M | 512 tokens | MIT | Ampliamente disponible |

IronProse Omni es especifico del dominio de ficcion y no compite en tareas generales de PNL. Su valor frente a los encoders genericos esta en las cabezas calibradas y el proceso de datos anclado en critica humana, no en los parametros del backbone.

## Limitaciones y advertencias

- Ventana muy corta: `max_length=128`, insuficiente para evaluar arcos narrativos largos o coherencia entre parrafos; el analisis es local.
- Solo ingles: no hay declaracion de soporte para otros idiomas y el tokenizador es uncased en ingles.
- Cabezas poco fiables: `info_dump` (AUC 0.403) y `on_the_nose` (AUC 0.512) presentan umbrales conservadores y deben tratarse con cautela; la documentacion del autor contempla mejorarlas en una V5.
- Riesgo de falsos positivos: la tasa CLI en `modern_published/eval` es de 4.263/1k, esto es, 1.21x la linea base; no es un filtro libre de ruido.
- Sesgos de dominio: el entrenamiento procede sobre todo de critica humana y `modern_published`, lo que puede penalizar estilos no representados en esos corpus (experimental, generos minoritarios).
- Licencia no disponible: antes de integrar en producto comercial conviene confirmar la licencia con el autor.
- Modelo muy pequeno: su discriminacion sera inferior a la de modelos mas grandes si se aplica fuera del dominio de ficcion para el que fue entrenado.
- No es generativo: no puede reescribir ni explicar sus decisiones; solo devuelve logits calibrados por cabeza.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha; ecosistema todavia sin verificar por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/jpoehnelt/ironprose-omni
- Modelo base: https://huggingface.co/google/bert_uncased_L-4_H-256_A-4
- Dataset de entrenamiento: https://huggingface.co/datasets/jpoehnelt/ironprose-data
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
