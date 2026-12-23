# ml-intern-internal/ml-eval-c4-tokenizer-35b7f2-r0

## Resumen

`ml-intern-internal/ml-eval-c4-tokenizer-35b7f2-r0` es un tokenizador byte-level BPE de 32.000 tokens entrenado sobre el primer millón de documentos en inglés del corpus `allenai/c4` (configuración `en`, split `train`, en streaming y en orden del dataset). Lo publica la cuenta `ml-intern-internal` como artefacto interno de evaluación, no como modelo de lenguaje: no contiene pesos de red neuronal ni cabecera de generación, solo el vocabulario y las reglas de segmentación.

Su relevancia práctica es acotada pero concreta: sirve como referencia reproducible para comparar tasas de compresión, cobertura de bytes y comportamiento de segmentación frente a otros tokenizadores (GPT-2, Llama, etc.) en el mismo corpus, y como pieza base para entrenar modelos pequeños desde cero. La licencia ODC-BY 1.0 heredada del corpus C4 permite uso y redistribución con atribución, lo que facilita su empleo en experimentos internos y publicaciones.

El pipeline sigue el esquema clásico de GPT-2: normalizador nulo, pre-tokenizador `ByteLevel(add_prefix_space=False, use_regex=True)` y decodificador `ByteLevel`. Al ser byte-level no existe token `UNK` real: cualquier cadena de bytes es codificable, con los 256 bytes garantizados en el vocabulario mediante `initial_alphabet`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (no es un modelo neuronal; sin pesos) |
| Parametros totales | no disponible (no aplica: tokenizador) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | en (entrenado sobre C4 `en`; byte-level, por lo que cualquier UTF-8 es codificable) |
| Licencia | odc-by (ODC-BY 1.0, heredada de `allenai/c4`) |
| Formato de pesos | `tokenizer.json` + `tokenizer_config.json` (carga con `AutoTokenizer`) |
| Tamano de vocabulario | 32.000 tokens, incluidos 4 especiales: `<\|bos\|>`, `<\|eos\|>`, `<\|pad\|>`, `<\|unk\|>` (ids 0-3) |
| Pre-tokenizador | `ByteLevel(add_prefix_space=False, use_regex=True)` (estilo GPT-2) |
| Normalizador / decodificador | ninguno / `ByteLevel` |
| Ajustes de entrenamiento | `min_frequency=2`, lotes de 1.000 documentos, conteo paralelo con Rayon |
| Version de `tokenizers` | entrenado con `tokenizers>=0.21,<0.24` (0.23.x); compatible con v1 al cargar |

## Arquitectura y entrenamiento

El tokenizador es un BPE de nivel de byte, sin normalizador previo, con pre-tokenización regex al estilo GPT-2 y decodificador `ByteLevel`. El vocabulario final tiene 32.000 entradas: 4 tokens especiales en los ids 0-3 (`<|bos|>`, `<|eos|>`, `<|pad|>`, `<|unk|>`) y el resto tokens aprendidos, con los 256 caracteres de byte forzados en el vocabulario inicial para garantizar cobertura total sin `UNK`.

El entrenamiento se realizó con `Tokenizer.train_from_iterator` sobre el primer millón de documentos del split `train` de `allenai/c4` en configuración `en`, en streaming y respetando el orden del dataset. Se usó `min_frequency=2` y lotes de 1.000 documentos para el conteo de palabras en paralelo con Rayon. No hubo fases de RLHF, DPO ni ajuste supervisado, al no tratarse de un modelo generativo. El script de entrenamiento (`train_tokenizer.py`) está publicado en el repositorio, lo que permite reproducir el proceso.

## Capacidades

- Segmentación y codificación de texto en inglés con vocabulario de 32.000 tokens.
- Codificación sin pérdida de cualquier secuencia de bytes UTF-8 (sin token `UNK` efectivo).
- Decodificación exacta de vuelta a bytes mediante el decodificador `ByteLevel`.
- Gestión de tokens especiales de control (`bos`, `eos`, `pad`, `unk`) con ids fijos.
- Compatibilidad directa con `AutoTokenizer.from_pretrained` de `transformers`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes: no es un modelo de lenguaje.
- Capacidad multilingüe: no entrenado para otros idiomas; al ser byte-level puede codificar cualquier texto, pero la eficiencia de compresión fuera del inglés no está garantizada ni medida.

## Casos de uso

- Evaluación comparativa de tokenizadores: usar este tokenizador como línea base para medir tokens por documento, tokens por palabra y cobertura de bytes frente a otros tokenizadores (GPT-2, Llama, etc.) sobre el mismo subconjunto de C4, aprovechando que el corpus de entrenamiento está fijado y es reproducible.
- Entrenamiento de modelos pequeños desde cero: emplearlo como vocabulario inicial en experimentos de preentrenamiento de modelos de decenas o cientos de millones de parámetros en inglés, donde un vocabulario de 32.000 tokens equilibra tamaño de embedding y eficiencia de compresión.
- Análisis de sesgo de corpus: estudiar qué subpalabras aprende un BPE entrenado sobre el primer millón de documentos de C4 permite caracterizar la distribución temática y lingüística de ese corte del dataset.
- Docencia y prototipado de pipelines BPE: el repositorio incluye `train_tokenizer.py`, útil como ejemplo mínimo de entrenamiento de tokenizadores con `tokenizers` y `datasets` en streaming.
- Depuración de pipelines de tokenización: validar que un pipeline de preprocesado (limpieza, normalización Unicode, truncado) se comporta de forma esperada con un tokenizador byte-level sin normalizador.
- Pruebas de compatibilidad de versiones: verificar la carga y actualización automática de `tokenizer.json` entre `tokenizers` 0.23.x y la rama v1 en entornos de integración continua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de compresión (tokens por palabra, tokens por byte), cobertura de vocabulario ni comparativas cuantitativas con otros tokenizadores.

## Requisitos de hardware

- VRAM para inferencia: no aplica; es un tokenizador, no un modelo neuronal. El uso de memoria es el del proceso Python que carga `tokenizer.json` (unos pocos MB) y el texto que se procese.
- GPU recomendadas: no aplica; la tokenización se ejecuta en CPU.
- GPU de consumo: no aplica.
- Opciones de despliegue: carga directa con `transformers` (`AutoTokenizer.from_pretrained`) o con la librería `tokenizers` (`Tokenizer.from_file("tokenizer.json")`). No requiere vLLM, llama.cpp, Ollama ni TGI, que son servidores de inferencia para modelos con pesos.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y del volumen de texto. El entrenamiento usó conteo paralelo con Rayon, pero no se publican cifras de rendimiento en inferencia.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Tipo | Corpus de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ml-intern-internal/ml-eval-c4-tokenizer-35b7f2-r0` | 32.000 | Byte-level BPE, sin normalizador | Primer 1M de documentos de C4 `en` | ODC-BY 1.0 | Hugging Face (0 descargas, 0 likes) |
| GPT-2 tokenizer | 50.257 | Byte-level BPE, estilo GPT-2 | WebText (no público) | MIT (código y pesos de OpenAI) | Hugging Face (`openai-community/gpt2`) |
| Llama 3 tokenizer | 128.256 | BPE con pre-tokenización regex | Corpus multilingüe no detallado | Llama 3 Community License | Hugging Face (repositorios de Meta) |
| SentencePiece BPE (p. ej. T5) | 32.000 | BPE con normalizador SentencePiece | C4 (en el caso de T5) | Apache 2.0 (T5) | Hugging Face (`google-t5/t5-base`) |

La comparativa se limita a características estructurales; no hay datos publicados de tasas de compresión ni de cobertura que permitan ordenar estos tokenizadores por rendimiento en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni realiza tareas de razonamiento, código o matemáticas. Cualquier expectativa de inferencia generativa es incorrecta.
- Entrenado exclusivamente con el primer millón de documentos de C4 `en` en orden del dataset; la distribución temática de ese corte condiciona el vocabulario y puede no representar el inglés general ni dominios técnicos.
- Sin normalizador Unicode: textos con formas de normalización distintas (NFC/NFD) pueden tokenizarse de forma diferente; conviene normalizar aguas arriba si se busca consistencia.
- Al ser byte-level, la compresión en idiomas distintos del inglés o en alfabetos no latinos será previsiblemente peor, aunque no se han publicado mediciones.
- Licencia ODC-BY 1.0: permite uso comercial y redistribución con atribución al corpus C4; es obligatorio conservar la atribución y la referencia a la licencia.
- Repositorio interno de evaluación (`ml-intern-internal`) con 0 descargas y 0 likes en el momento de la consulta; no hay garantía de mantenimiento ni de soporte a largo plazo.
- Compatibilidad declarada con `tokenizers` 0.23.x para entrenamiento y con v1 para carga; versiones intermedias no están verificadas en la información disponible.
- No se han publicado evaluaciones de sesgo, robustez ni comportamiento frente a texto adversarial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-c4-tokenizer-35b7f2-r0
- Script de entrenamiento: https://huggingface.co/ml-intern-internal/ml-eval-c4-tokenizer-35b7f2-r0/blob/main/train_tokenizer.py
- Dataset `allenai/c4`: https://huggingface.co/datasets/allenai/c4
- Licencia del corpus C4 (ODC-BY 1.0): https://huggingface.co/datasets/allenai/c4/blob/main/LICENSE
- ML Intern (entorno de construcción): https://hf.co/chat?mode=ml-intern
