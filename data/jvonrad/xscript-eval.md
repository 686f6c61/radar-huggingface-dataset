# jvonrad/xscript-eval

## Resumen

`jvonrad/xscript-eval` es un repositorio de checkpoints asociado al trabajo de investigacion "Alignment without Transfer: Tokenization Impacts Cross-lingual Representations during Multilingual Language Model Pretraining" (preprint aun no disponible en arXiv). No es un modelo unico, sino una coleccion de 229 checkpoints de decoders estilo Llama de aproximadamente 1.000 millones de parametros, entrenados desde cero en uno o dos idiomas de un conjunto de cinco (ingles, aleman, frances, arabe y chino) sobre datos FineWeb-HQ / FineWeb2-HQ.

El eje experimental es la tokenizacion: las parejas de modelos difieren unicamente en el tokenizador, es decir, en cuantos idiomas comparten el vocabulario de 65.536 piezas (419, 20, 5 o 2). Esto permite aislar el efecto de compartir vocabulario sobre las representaciones cross-linguales. El repositorio ocupa 3.263,4 GB e incluye checkpoints bilingues y monolingues a distintos presupuestos de tokens, tokenizadores SentencePiece Unigram, un indice `models.json` y estados de entrenamiento.

Su relevancia es fundamentalmente metodologica: ofrece una matriz controlada de modelos identicos en arquitectura, datos y esquema de aprendizaje que solo cambian en el tokenizador, algo poco habitual en la literatura abierta sobre multilingue y transferencia cross-lingual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama: 16 capas, d=2048, SwiGLU, RoPE, embeddings no atados (untied), vocabulario de 65.536 piezas |
| Parametros totales | Aproximadamente 1.000 millones (1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints en PyTorch `torch.save`, sin versiones GGUF/quantizadas publicadas) |
| Idiomas soportados | Ingles, aleman, frances, arabe y chino (estudio principal); tokenizadores ampliados a 20 y ~419 idiomas de FineWeb/FineWeb2 |
| Licencia | No disponible |
| Formato de pesos | Checkpoints PyTorch (`final.pt.part000` a `part004`, uno por checkpoint), tokenizadores SentencePiece Unigram (`sp.model` + `meta.json`) |
| Tamano del repositorio | 3.263,4 GB |
| Numero de checkpoints | 229 (96 bilingues y 133 monolingues) |
| Presupuestos de entrenamiento | 2b, 5b, 10b, 15b, 23b (fase mid-stable) y 30b-final (fase cooled) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder autoregresivo estilo Llama: 16 capas, dimension de modelo 2048, activacion SwiGLU, RoPE y embeddings de entrada y salida no atados, con un vocabulario de 65.536 piezas. Los tokenizadores son SentencePiece Unigram con byte fallback e ids 0-3 reservados para `<unk>`, `<bos>`, `<eos>` y `<pad>`. Hay cuatro variantes de tokenizador segun el numero de idiomas con los que se entreno: `unigram_bi_<X>` (2 idiomas: ingles y un socio), `unigram_destarved` (5 idiomas de estudio con ajuste byte-premium), `unigram_20lang` (los 5 idiomas de estudio mas 15 adicionales: ces, fas, hun, ind, ita, jpn, kor, nld, pol, por, ron, rus, swe, ukr, vie) y `unigram_starved` (~419 idiomas de FineWeb/FineWeb2, T=100).

El entrenamiento sigue un esquema unico de warmup-stable-decay: warmup hasta 1.000 millones de tokens, learning rate pico de 3,0e-3 hasta 24.000 millones de tokens y decaimiento hasta 3,0e-4 a los 30.000 millones. Los checkpoints etiquetados como `2b` a `23b` son instantaneas en fase mid-stable (sin decaimiento), mientras que `30b-final` ha completado la fase de decaimiento; el autor advierte explicitamente de no comparar checkpoints cooled con no cooled. Excepciones relevantes: el modelo `monolingual/de/419-languages/16b` es un reentrenamiento re-seeded que se detiene en 16,1B sin cooling, y los monolingues de chino solo llegan a `15b`. Los monolingues de 20 y 2 idiomas se entrenaron solo hasta 12B tokens (fase estable, para el analisis BTS) y no tienen `30b-final`.

## Capacidades

- Generacion de texto autoregresiva en los idiomas de estudio (ingles, aleman, frances, arabe y chino), en regimen bilingue o monolingue segun el checkpoint.
- Base para analisis de representaciones cross-linguales y alineamiento entre idiomas (embeddings de alineamiento cacheados en el dataset `alignment-without-transfer-embeddings`).
- Modelos de investigacion para estudiar el efecto del tokenizador y del reparto de vocabulario sobre la transferencia cross-lingual.
- Punto de partida para fine-tuning y evaluacion en benchmarks multilingues (los scripts de evaluacion del repositorio de GitHub mapean nombres de modelo a rutas con `scripts/external_bench/hf_layout.py`).
- No hay informacion sobre soporte de tool calling, function calling, agentes, modo thinking, vision, audio ni capacidades especiales: no disponible.

## Casos de uso

- Investigacion sobre tokenizacion multilingue: comparar directamente checkpoints que solo difieren en el tokenizador (2, 5, 20 o 419 idiomas) para medir el impacto del reparto de vocabulario en la calidad y en la alineacion cross-lingual.
- Estudios de transferencia cross-lingual controlados: usar las parejas bilingues `en-de`, `en-fr`, `en-ar` y `en-zh` con el mismo presupuesto de tokens para aislar el efecto del par de idiomas frente al del tokenizador.
- Analisis de trayectorias de entrenamiento: los snapshots a 2b, 5b, 10b, 15b, 23b y 30b-final permiten estudiar la evolucion de las representaciones a lo largo del entrenamiento, respetando la advertencia de no mezclar fases stable y cooled.
- Reproduccion de experimentos del paper: el repositorio de GitHub `XScript-Pretraining` incluye codigo, log de experimentos y scripts de evaluacion que cargan estos checkpoints automaticamente.
- Fine-tuning de modelos base de ~1B en un idioma concreto: los monolingues y bilingues a 30b-final sirven como punto de partida para tareas downstream en los cinco idiomas de estudio.
- Estudio de equidad y asignacion de vocabulario (byte-premium, destarved/starved): comparar los tokenizadores `unigram_destarved`, `unigram_20lang`, `unigram_starved` y `unigram_bi_<X>` para analizar como cambia la eficiencia de tokenizacion por idioma y su correlacion con el rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de ~1B parametros en precision completa (fp32) rondaria los 4 GB de pesos, y en fp16/bf16 alrededor de 2 GB, mas overhead de activaciones y cache KV. No hay datos oficiales publicados en el repositorio.
- GPU recomendadas: no disponible. Por tamano, el modelo cabe en GPUs consumer de gama media-alta (por ejemplo, RTX 3090/4090) en fp16/bf16, aunque el repositorio no publica requisitos oficiales.
- Cabe en consumer GPU: previsiblemente si, dado el tamano de ~1B parametros, pero no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: los checkpoints se distribuyen en formato PyTorch (`torch.save`, dividido en 5 partes) y se cargan con el codigo del repositorio de GitHub (`xscript.model`). No se publican pesos GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.
- Nota de almacenamiento: el repositorio completo ocupa 3.263,4 GB; conviene descargar solo los checkpoints concretos necesarios mediante `huggingface_hub`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con modelos externos ni datos de rendimiento que permitan establecer una comparativa cuantitativa. Como referencia estructural, el modelo comparte configuracion (16 capas, d=2048, SwiGLU, RoPE, vocabulario de 65.536, ~1B parametros) con decoders abiertos de tamano similar, pero el repositorio no ofrece datos de evaluacion frente a ellos.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica licencia en la informacion proporcionada, por lo que el uso comercial queda sin garantia hasta consultar el repositorio original.
- Los checkpoints estan en fase mid-stable (2b a 23b) o cooled (30b-final); comparar ambos tipos directamente sesga la evaluacion a favor del modelo cooled, segun advierte el propio autor.
- Los monolingues de 20 y 2 idiomas solo llegan a 12B tokens (sin 30b-final) y los monolingues de chino solo hasta 15b, lo que limita comparaciones homogeneas entre configuraciones.
- El modelo `monolingual/de/419-languages/16b` es un reentrenamiento re-seeded que no ha pasado por decaimiento; no es directamente comparable con checkpoints cooled.
- Modelos de ~1B parametros entrenados desde cero con presupuestos de hasta 30B tokens: capacidad limitada para tareas complejas de razonamiento, codigo o matematicas avanzadas.
- No se han publicado datos de sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- Longitud de contexto no disponible; no se debe asumir una ventana concreta sin consultar la configuracion del modelo en el repositorio.
- Formato de pesos PyTorch no estandar (partido en 5 ficheros y con diccionario `cfg`/`model`), lo que requiere el codigo del autor para cargarlo; no hay soporte directo en herramientas de inferencia habituales.
- Repositorio de gran tamano (3.263,4 GB): riesgo de descargas costosas si se clona completo en lugar de descargar checkpoints individuales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jvonrad/xscript-eval
- Coleccion del proyecto: https://huggingface.co/collections/jvonrad/alignment-without-transfer-6afdbe0f532d2dd94353ca31
- Codigo y log de experimentos: https://github.com/jvonrad/XScript-Pretraining
- Dataset de embeddings de alineamiento: https://huggingface.co/datasets/jvonrad/alignment-without-transfer-embeddings
- Dataset de procedencia de datos: https://huggingface.co/datasets/jvonrad/alignment-without-transfer-data
