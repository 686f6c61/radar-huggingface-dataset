# mtmattqq/Zhiyin-1-Motif-0.1B

## Resumen

Zhiyin 1 Motif 0.1B es un modelo de lenguaje especializado en chino tradicional de Taiwan (zh-TW) desarrollado por el autor mtmattqq dentro del proyecto de metodo de entrada 知音 (Zhiyin). Su funcion principal es el reranking de candidatos y de frases completas generadas a partir de la entrada por Zhuyin (Bopomofo), es decir, la transcripcion fonetica que se usa en Taiwan. Con 103.044.864 parametros, ocupa el escalon de 0,1B de la familia Zhiyin 1, orientado a inferencia local de latencia ultrabaja en dispositivos.

Deriva de `Qwen/Qwen3-0.6B-Base` mediante poda de vocabulario (de 151.936 a 32.768 tokens BPE) y destilacion de conocimiento desde `Qwen/Qwen3-4B-Base`, lo que reduce el tamano a aproximadamente una sexta parte del modelo base manteniendo un vocabulario centrado en caracteres tradicionales, expresiones coloquiales taiwanesas e ingles tecnico intercalado.

Su relevancia practica radica en que mejora en precision de Top-1 y en latencia a un modelo 0.6B de proposito general en la tarea concreta de conversion de Zhuyin a texto, con un pico de memoria RSS de 505 MB en Apple Silicon. Es, por tanto, una pieza de infraestructura para IME en lugar de un asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal `Qwen3ForCausalLM` (12 capas, hidden_size 768, intermediate_size 1792, 8 cabezas de consulta, 4 cabezas KV, head_dim 128, embeddings de palabras atados) |
| Parametros totales | 103.044.864 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat16 sin cuantizar (raiz), 8-bit MLX (`group_size=64`), GGUF `q8_0` |
| Idiomas soportados | Chino (`zh`, tradicional de Taiwan) e ingles (`en`) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | safetensors (bfloat16), MLX 8-bit y GGUF |

Otros datos de la model card: vocabulario de 32.768 tokens con `<|endoftext|>` en el ID 32766 y el token de frontera de palabra o clausula completa `<|commit|>` en el ID 32767; tamano del repositorio de 0,4 GB; libreria `transformers`; compatible con `text-generation-inference` y `mlx-lm`.

## Arquitectura y entrenamiento

El modelo es un transformer casual denso con la arquitectura Qwen3 (12 capas, 768 dimensiones ocultas, 8 cabezas de consulta y 4 cabezas KV, head_dim 128). La poda estructural del vocabulario de Qwen3-0.6B-Base (151.936 a 32.768 tokens BPE) reduce los parametros de unos 596M a 103,0M. El vocabulario podado cubre caracteres chinos tradicionales, expresiones coloquiales taiwanesas, ingles tecnico intercalado y el token `<|commit|>`, que marca la completitud de palabras y clausulas.

El entrenamiento se organiza en dos etapas. La primera es destilacion de conocimiento alineada por token desde `Qwen/Qwen3-4B-Base`, proyectada sobre el subvocabulario de 32.768 tokens, con un corpus de siete dominios en chino tradicional de Taiwan e ingles tecnico filtrado frente a formulaciones de China continental y cantonés. La segunda etapa es un fine-tuning de reranking listwise de conjuntos de confusion de Zhuyin, generados a partir de texto taiwanes real (juegos abreviados `first`/`butlast`, `full` sin tonos y `tones` con tonos). Emplea una perdida softmax listwise (InfoNCE) que prioriza el texto escrito, un margen sobre `<|commit|>` para que los prefijos incompletos no superen a las palabras completas, destilacion KL con etiquetas suaves desde Qwen3-4B-Base sobre los mismos candidatos y una perdida de modelado de lenguaje causal sobre el texto precedente para calibrar las probabilidades.

Los pesos liberados son la media elemento a elemento (WiSE-FT, `alpha = 0.5`) de los checkpoints de la etapa 2 en los pasos 3.000 y 74.000. La media se eligio frente a cualquiera de los dos checkpoints en un conjunto de desarrollo (`seed=1`) y se evaluo una unica vez en un conjunto reservado (`seed=0`).

## Capacidades

- Reranking de candidatos y frases completas para entrada Zhuyin (Bopomofo) en chino tradicional de Taiwan.
- Puntuacion de conjuntos de confusion en tres representaciones: abreviada (`first`/`butlast`), completa sin tonos (`full`) y completa con tonos (`tones`).
- Modelado de lenguaje causal con probabilidades calibradas sobre el texto precedente, lo que permite condicionar la conversion al contexto previo de la frase.
- Token `<|commit|>` especifico para distinguir prefijos incompletos de palabras o clausulas cerradas.
- Generacion de texto en chino tradicional de Taiwan e ingles tecnico, aunque el modelo esta optimizado para tareas de reranking.
- No soporta tool calling ni function calling segun la informacion disponible.
- No soporta vision, audio ni modo de razonamiento explicito segun la informacion disponible.

## Casos de uso

- Metodo de entrada de escritorio en macOS: integrado en 知音 como reranker en tiempo real con pesos MLX 8-bit; la latencia p50/p95 de commit es de 94/226 ms en Apple Silicon, por debajo de los 244/613 ms de Qwen3-0.6B-Base en 4-bit.
- Metodo de entrada en Linux y Windows: despliegue con los pesos GGUF `q8_0` sobre `llama.cpp`, con un pico de RSS de 505 MB frente a 764 MB del modelo 0.6B, lo que lo hace adecuado para equipos sin GPU dedicada.
- Autocompletado contextual de frases: al condicionar la conversion al texto precedente, la precision de Top-1 sube de 80,8% a 86,1% con entrada con tonos, lo que resulta util en editores y formularios con campo de texto previo.
- Conversion de entrada sin tonos: aporta 57,5% de Top-1 sin contexto previo y 68,9% con contexto previo en entradas sin tonos, escenario habitual cuando el usuario teclea Zhuyin rapido sin marcar tonos.
- Correccion y desambiguacion de homofonos en texto taiwanes: el entrenamiento de confusion sets con margen de `<|commit|>` permite distinguir palabras completas de prefijos parciales en produccion, reduciendo candidatos erroneos.
- Aplicaciones locales con requisitos de privacidad: 505 MB de RSS y 0,4 GB de repositorio permiten ejecutar la conversion sin enviar pulsaciones de teclado a servicios en la nube.
- Prototipado de teclados o IME moviles y de escritorio: los pesos safetensors en bfloat16 sirven como punto de partida para cuantizar a otros formatos o reentrenar con GPL-3.0-or-later.

## Benchmarks y rendimiento

Evaluacion de entrada Zhuyin de frase completa en 知音 sobre 360 frases reservadas (6-28 caracteres; UD Chinese GSD, PTT, noticias taiwanesas y conversacion), ninguna compartiendo una secuencia de 8 caracteres con el texto de entrenamiento. Metrica: Top-1 plegado (primer candidato correcto).

| Condicion | Qwen3-0.6B-Base (4-bit) | Zhiyin 1 Motif 0.1B (8-bit) |
|---|---:|---:|
| Entrada con tonos, sin texto precedente | 76,7% | 80,8% |
| Entrada con tonos, con texto precedente | 83,3% | 86,1% |
| Entrada sin tonos, sin texto precedente | 50,0% | 57,5% |
| Entrada sin tonos, con texto precedente | 63,9% | 68,9% |
| Latencia de commit p50 / p95 (con tonos, sin texto precedente; Apple Silicon) | 244 / 613 ms | 94 / 226 ms |
| Pico de RSS del motor | 764 MB | 505 MB |

En frases de UD Chinese GSD (Wikipedia) escritas con tonos y sin texto precedente, el modelo queda por detras de Qwen3-0.6B-Base: 70,0% frente a 76,7%.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB en bfloat16 sin cuantizar (103M parametros x 2 bytes, mas overhead); en 8-bit, del orden de 0,1 GB de pesos.
- Memoria en CPU: pico de RSS del motor de 505 MB medido con los pesos 8-bit; el modelo cabe con holgura en cualquier equipo actual.
- GPU recomendadas: no es necesario GPU dedicada; funciona en CPU. Compatible con cualquier GPU que soporte `transformers` o `llama.cpp`; no se especifican requisitos minimos en la informacion disponible.
- Cabe en GPU consumer: si, en cualquier GPU consumer actual e incluso en Apple Silicon, donde se midieron las latencias de commit de 94 ms (p50) y 226 ms (p95).
- Opciones de despliegue: `transformers`, `mlx-lm` (macOS/Apple Silicon, pesos en `/mlx-8bit/`), `llama.cpp` via GGUF (`zhiyin-1-motif-0.1b-q8_0.gguf` en `/gguf/`), y `text-generation-inference` segun los tags del Hub.
- Latencia y throughput: latencias de commit de 94/226 ms (p50/p95) en Apple Silicon con entrada con tonos y sin texto precedente; no se publica throughput en tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea (Top-1, con tonos, sin contexto) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Zhiyin 1 Motif 0.1B (8-bit) | 103.044.864 | No disponible | 80,8% (70,0% en UD Chinese GSD) | GPL-3.0-or-later | Hugging Face, safetensors, MLX 8-bit, GGUF |
| Qwen3-0.6B-Base (4-bit) | ~596M | No disponible | 76,7% (76,7% en UD Chinese GSD) | Apache 2.0 | Hugging Face, ampliamente disponible |
| Qwen3-4B-Base (profesor de destilacion) | ~4B | No disponible | No evaluado en la model card | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria (rerankers Zhuyin en 0,1B) en la informacion disponible.

## Limitaciones y advertencias

- Licencia GPL-3.0-or-later sobre los pesos y el tokenizer podado: cualquier distribucion del modelo o de modelos derivados debe cumplir obligaciones de copyleft, incluida la puesta a disposicion del codigo fuente correspondiente. El codigo fuente del IME 知音 se distribuye aparte bajo MIT.
- El corpus `yuhuanstudio/PTT-pretrain-zhtw` empleado en el entrenamiento tienen una peticion de uso academico o personal no comercial por parte de su editor, y los derechos de cada entrada pertenecen a su autor; conviene revisar las implicaciones antes de un despliegue comercial.
- Rendimiento inferior al modelo 0.6B en dominio enciclopedico: en UD Chinese GSD (Wikipedia) con tonos y sin contexto previo obtiene 70,0% frente a 76,7% de Qwen3-0.6B-Base.
- Rendimiento inferior en entrada sin tonos: 50,0% de Top-1 sin texto precedente y 57,5%-68,9% con contexto, escenario que limita la utilidad en escribiendo rapido sin tonos.
- Idiomas: solo chino tradicional de Taiwan e ingles tecnico intercalado. El corpus se filtro contra formulaciones de China continental y cantonés, por lo que su comportamiento fuera de ese registro no esta documentado.
- No es un modelo de proposito general: esta especializado en reranking de Zhuyin; la generacion libre de texto, el razonamiento, las matematicas y el codigo no estan evaluados y probablemente sean debiles en 103M parametros.
- Riesgo de alucinacion en generacion libre no evaluado; en tarea de reranking el riesgo se acota a elegir un candidato incorrecto del conjunto de confusion.
- Longitud de contexto no disponible: no se debe asumir que el contexto de la arquitectura Qwen3 de 0,6B se conserve tras la poda y el reentrenamiento.
- El modelo se publico en 2026-12-24 con 0 descargas y 0 likes; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/mtmattqq/Zhiyin-1-Motif-0.1B
- Revision v0.2.1 de los pesos: https://huggingface.co/mtmattqq/Zhiyin-1-Motif-0.1B/tree/v0.2.1
- Repositorio del IME 知音 (Zhiyin): https://github.com/mtmatt/zhiyin
- Script de destilacion y reranking: https://github.com/mtmatt/zhiyin/blob/v0.2.1/colab/reranker_01b.py
- Script de promedio de checkpoints: https://github.com/mtmatt/zhiyin/blob/v0.2.1/tools/merge_checkpoints.py
- Script de cuantizacion MLX: https://github.com/mtmatt/zhiyin/blob/v0.2.1/tools/quantize_mlx.py
- Script de cuantizacion GGUF: https://github.com/mtmatt/zhiyin/blob/v0.2.1/tools/quantize_gguf.py
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Profesor de destilacion: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset PTT: https://huggingface.co/datasets/yuhuanstudio/PTT-pretrain-zhtw
- Dataset Taiwan Tongues ASR CE: https://huggingface.co/datasets/adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-zhtw-sample
- Dataset Dcard: https://huggingface.co/datasets/iddle/dcard_conversations
- Dataset TaiwanChat: https://huggingface.co/datasets/yentinglin/TaiwanChat
- Dataset adicional mencionado como truncado (`zetavg/zh...`): no disponible
