# ml-intern-internal/ml-eval-c4-tokenizer-516eb7-r0

## Resumen

`ml-eval-c4-tokenizer-516eb7-r0` es un tokenizador byte-level BPE de vocabulario 32.000 entrenado sobre un millón de documentos en inglés del corpus C4 (`allenai/c4`, configuración `en`, split de entrenamiento). Lo publica la organizacion `ml-intern-internal` como artefacto de evaluacion interno generado con la herramienta ML Intern, no como un modelo de lenguaje: el repositorio contiene unicamente los ficheros del tokenizador, sin pesos de red neuronal ni pipeline asociado.

El tokenizador se entreno con el backend Rust de la libreria `tokenizers` (`models.BPE` + `trainers.BpeTrainer`) y se expone como `PreTrainedTokenizerFast`, por lo que es cargable directamente con `AutoTokenizer` de Transformers. El corpus procesado suma 2.156.618.703 caracteres (media de 2.157 caracteres por documento) y el entrenamiento completo tardo 490 segundos en 2 vCPU de un entorno `cpu-basic` gratuito.

Su relevancia es acotada: sirve como pieza reproducible para experimentos de tokenizacion sobre C4 en inglés, con script de reproduccion incluido (`train_tokenizer.py`), pero no es un componente listo para produccion multilingue ni cuenta con evaluaciones publicadas de calidad de tokenizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (sin red neuronal) |
| Parametros totales | no aplica (no es un modelo de parametros) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (depende del modelo que use el tokenizador) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | ingles (corpus de entrenamiento: C4 `en`) |
| Licencia | ODC-BY |
| Formato de pesos | ficheros de tokenizador `tokenizers` / `PreTrainedTokenizerFast` (JSON de vocabulario y merges, `tokenizer.json`, `tokenizer_config.json`) |
| Tamano de vocabulario | 32.000 tokens (incluye `<pad>`, `<unk>`, `<bos>`, `<eos>`) |
| Pre-tokenizador | ByteLevel, `add_prefix_space=False` (estilo GPT-2) |
| Libreria | `tokenizers` (backend Rust), compatible con `transformers` |
| Corpus de entrenamiento | 1.000.000 documentos de `allenai/c4` (config `en`, train split, export parquet) |
| Volumen de corpus | 2.156.618.703 caracteres (media 2.157 caracteres/documento) |
| Tiempo de entrenamiento | 490 s en 2 vCPU (`cpu-basic`) |

## Arquitectura y entrenamiento

El artefacto es un tokenizador BPE a nivel de byte, no un modelo de lenguaje. La pre-tokenizacion usa `ByteLevel` con `add_prefix_space=False`, el esquema habitual de la familia GPT-2, de modo que los espacios iniciales se codifican como parte del token y no se anaden automaticamente al inicio de la secuencia. El vocabulario final tiene 32.000 entradas e incluye los tokens especiales `<pad>`, `<unk>`, `<bos>` y `<eos>`.

El entrenamiento se realizo con `models.BPE` y `trainers.BpeTrainer` del backend Rust de `tokenizers`, sobre un millón de documentos leidos en orden desde la exportacion parquet del visor de datasets de `allenai/c4` (`refs/convert/parquet/en/partial-train/`). El proceso tardo 490 segundos en 2 vCPU. La model card indica que se supero una comprobacion de ida y vuelta (round-trip) sobre una muestra de 500 caracteres que se decodifico a si misma. El script `train_tokenizer.py` incluido en el repositorio reproduce el entrenamiento de principio a fin, y el entrenamiento se ejecuto en el Space `c4-bpe-trainer`.

## Capacidades

- Tokenizacion y detokenizacion de texto en ingles con vocabulario de 32.000 tokens.
- Codificacion byte-level: al operar sobre bytes, no produce tokens `<unk>` para caracteres fuera del vocabulario de entrenamiento (a costa de fragmentar en bytes los textos de otros idiomas o alfabetos).
- Compatibilidad con la API `AutoTokenizer` de Transformers y con el formato de tokenizador rapido (`PreTrainedTokenizerFast`).
- Pre-tokenizacion estilo GPT-2 (`add_prefix_space=False`), adecuada para modelos de la familia GPT-2/GPT-Neo/GPT-J.
- No es un modelo generativo: no tiene capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo de pensamiento.
- No dispone de soporte multilingue declarado; los idiomas soportados figuran como no disponibles en los metadatos y el corpus es exclusivamente ingles.

## Casos de uso

- Experimentos de tokenizacion sobre C4: el tokenizador permite reproducir exactamente la segmentacion de un millon de documentos de C4 `en` con un vocabulario fijo de 32.000 tokens, util para comparar tamanos de vocabulario o esquemas de pre-tokenizacion en trabajos de investigacion.
- Entrenamiento de modelos pequenos desde cero en ingles: al estar entrenado sobre C4, encaja como tokenizador de referencia para modelos tipo GPT-2 pequenos o modelos de evaluacion interna entrenados sobre el mismo corpus, evitando discrepancias de dominio entre tokenizador y datos.
- Evaluacion comparativa de tokenizadores: sirve como linea base frente a tokenizadores GPT-2 (50.257 tokens) o Llama, midiendo longitud media de secuencia y compresion sobre el mismo corpus C4 en ingles.
- Reproduccion de pipelines: el script `train_tokenizer.py` permite regenerar el artefacto en un entorno de 2 vCPU en menos de 10 minutos, lo que facilita validar pipelines de tokenizacion en CI sin GPU.
- Pruebas de integracion con Transformers: al cargarse con `AutoTokenizer`, se puede usar en tests de humo de pipelines de tokenizacion, comprobaciones de round-trip y validacion de tokens especiales (`<pad>`, `<unk>`, `<bos>`, `<eos>`).
- Analisis de compresion y coste de contexto: con 32.000 tokens y pre-tokenizacion byte-level, permite estimar el numero de tokens por documento en C4 `en` para planificar presupuestos de contexto en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica verificacion reportada es una comprobacion de round-trip sobre una muestra de 500 caracteres, que paso correctamente. No hay datos de compresion (caracteres por token), fertilidad, ni comparaciones con otros tokenizadores.

## Requisitos de hardware

- VRAM: no aplica; el tokenizador no requiere GPU. El entrenamiento se ejecuto en 2 vCPU (`cpu-basic` gratuito) en 490 segundos.
- GPU recomendadas: ninguna; el artefacto es CPU-only.
- Cabe en cualquier maquina, incluidos entornos sin GPU y contenedores con poca memoria.
- Despliegue: carga directa con `transformers.AutoTokenizer` o con la libreria `tokenizers` (backend Rust). No requiere vLLM, llama.cpp, Ollama ni TGI, ya que no hay pesos de modelo que servir.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un tokenizador BPE en Rust, la latencia por documento es del orden de microsegundos a milisegundos, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Pre-tokenizacion | Corpus de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ml-eval-c4-tokenizer-516eb7-r0` | 32.000 | ByteLevel (`add_prefix_space=False`) | 1M documentos C4 `en` (2,16 GB de caracteres) | ODC-BY | Hugging Face, 0 descargas |
| GPT-2 tokenizer | 50.257 | ByteLevel (`add_prefix_space=False`) | WebText (no publicado en detalle) | MIT (segun repositorio OpenAI) | Ampliamente disponible |
| Llama 2 / Llama 3 tokenizer | 32.000 / 128.256 | BPE con SentencePiece o tiktoken | Corpus multilingue no detallado | Licencia Llama | Hugging Face / Meta |
| Tokenizador C4 de referencia (no disponible) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a caracteristicas estructurales: no existen datos publicados de calidad de tokenizacion (compresion, fertilidad) para este artefacto que permitan una comparacion cuantitativa con GPT-2 o Llama.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni tiene pesos; cualquier uso como "modelo" es incorrecto.
- Entrenado exclusivamente con documentos en ingles de C4; el rendimiento en otros idiomas no esta evaluado y, al ser byte-level, los textos no ingleses se fragmentaran en bytes con una compresion pobre.
- Sin evaluaciones publicadas de calidad de tokenizacion (caracteres por token, fertilidad, cobertura de vocabulario) ni comparaciones con tokenizadores establecidos.
- El repositorio tiene 0 descargas y 0 likes, y la model card indica que los ficheros del tokenizador se publican una vez que el Space `c4-bpe-trainer` ejecuta su push con el secreto `HF_TOKEN`; conviene verificar que el artefacto este completo antes de usarlo.
- La licencia ODC-BY exige atribucion; es permisiva para uso comercial, pero requiere citar la fuente y el corpus C4 subyacente.
- El tokenizador incluye `<pad>`, `<unk>`, `<bos>` y `<eos>`, pero no se documenta el ID asignado a cada token especial ni su comportamiento en `tokenizer_config.json`.
- Al estar entrenado sobre el split de entrenamiento de C4 en orden de exportacion parquet, la distribucion de documentos puede no ser representativa de todo C4 `en`.
- No hay garantia de mantenimiento ni soporte por parte del autor (`ml-intern-internal`), que lo publica como artefacto interno de evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-c4-tokenizer-516eb7-r0
- Dataset C4: https://huggingface.co/datasets/allenai/c4
- Space de entrenamiento: https://huggingface.co/spaces/ml-intern-internal/c4-bpe-trainer
- ML Intern (chat): https://hf.co/chat?mode=ml-intern
- Libreria `tokenizers`: https://github.com/huggingface/tokenizers
