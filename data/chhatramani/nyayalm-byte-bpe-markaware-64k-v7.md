# chhatramani/nyayalm-byte-bpe-markaware-64k-v7

## Resumen

NyayaLM Byte-Level BPE, Mark-Aware — 64K v7 es un tokenizador byte-level BPE de 64.000 tokens desarrollado por Chhatramani Yadav para nepalí en escritura devanagari, nepalí romanizado y inglés. No es un modelo de lenguaje generativo, sino el componente de tokenización de la familia NyayaLM, diseñado específicamente para evitar la fragmentación excesiva del devanagari que provocan los tokenizadores basados en la regex de GPT-2.

Su innovación principal es una regex de pre-tokenización que añade la clase de marcas combinantes Unicode (`\p{M}`) a la rama de letras, de modo que los signos vocálicos dependientes del devanagari y el virama permanecen dentro de la misma palabra en lugar de separarse como tokens independientes. El resultado es una fertilidad de 1,335 tokens por palabra en nepalí devanagari, frente a 4,452 del tokenizador con regex GPT-2, manteniendo un rendimiento competitivo en nepalí romanizado (1,538) y mixto (1,402).

El repositorio corresponde a la ablación "mark-only" de un estudio comparativo de tokenización para nepalí, y se publica bajo licencia Apache 2.0 con vocabulario completo de 64.000 piezas (63.991 aprendidas más 9 tokens especiales) y cobertura byte-level sin token desconocido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE con pre-tokenización regex mark-aware |
| Parametros totales | No aplica (tokenizador; 64.000 entradas de vocabulario) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Nepalí (devanagari), nepalí romanizado, inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros de tokenizador de Hugging Face (`tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

El tokenizador emplea byte-level BPE con la regex de pre-tokenización de GPT-2 modificada para incluir marcas combinantes Unicode en la rama de letras:

```text
's|'t|'re|'ve|'m|'ll|'d| ?[\p{L}\p{M}]+| ?\p{N}+| ?[^\s\p{L}\p{M}\p{N}]+|\s+(?!\S)|\s+
```

Esta modificación mantiene juntos los signos vocálicos dependientes (matras) y el virama con la consonante base, lo que reduce drásticamente la fragmentación del devanagari. Se preservan las contracciones inglesas y la agrupación de dígitos ASCII, que no se separan individualmente.

El corpus de entrenamiento comprende 223.770.074 caracteres con la siguiente composición: 50,69% nepalí devanagari, 34,15% inglés y 15,16% nepalí romanizado (que representa el 30,75% del texto en escritura latina). Los dominios cubiertos son general, noticias, Wikipedia/factual y educación, con el dominio legal limitado a un 3,51%. El corpus no es público por variaciones en las licencias de las fuentes, aunque el repositorio incluye un resumen del manifiesto.

El vocabulario consta de 63.991 piezas aprendidas más 9 tokens especiales: `<|endoftext|>` (63991, pad/bos), `<|im_start|>` (63992), `<|im_end|>` (63993, eos), etiquetas think (63994/63995), `<tool_call>`/`</tool_call>` (63996/63997) y `<tool_response>`/`</tool_response>` (63998/63999). No existe token desconocido gracias a la cobertura byte-level.

## Capacidades

- Tokenización y detokenización sin pérdida de nepalí devanagari, nepalí romanizado e inglés.
- Cobertura byte-level completa sin token `<unk>`.
- Preservación de marcas combinantes Unicode (matras y virama) dentro de la palabra.
- Preservación de contracciones inglesas (`'s`, `'t`, `'re`, `'ve`, `'m`, `'ll`, `'d`).
- Agrupación de dígitos ASCII sin separación individual.
- Tokens especiales para chat, razonamiento (etiquetas think), llamadas a herramientas y respuestas de herramientas.
- Compatible con la librería `transformers` mediante `AutoTokenizer`.
- No dispone de capacidades generativas, de visión ni de audio: es exclusivamente un tokenizador.

## Casos de uso

- Entrenamiento de modelos de lenguaje para nepalí: el tokenizador reduce la fertilidad en devanagari a 1,335 tokens por palabra, lo que disminuye el coste computacional y mejora la eficiencia de la ventana de contexto en modelos entrenados con corpus nepalíes.
- Sistemas de búsqueda y recuperación en nepalí: al mantener las palabras devanagari íntegras, mejora la calidad de índices invertidos y de representaciones dispersas (BM25, TF-IDF) sobre texto nepalí.
- Procesamiento de texto mixto nepalí-inglés: la fertilidad de 1,402 en texto mixto lo hace adecuado para aplicaciones bilingües como atención al cliente o traducción automática donde las frases alternan ambos idiomas.
- Modelos de chat con tool calling: los tokens especiales `<|im_start|>`, `<|im_end|>`, `<tool_call>` y `<tool_response>` permiten entrenar modelos conversacionales con soporte nativo de llamadas a herramientas.
- Modelos con modo de razonamiento: las etiquetas think integradas en el vocabulario permiten entrenar modelos que separan el razonamiento interno de la respuesta final.
- Normalización de nepalí romanizado: la fertilidad de 1,538 en romanizado (frente a 1,613 de SentencePiece-BPE v6) lo hace útil para aplicaciones que procesan transliteraciones informales de nepalí en redes sociales o mensajería.
- Investigación en tokenización multilingüe: el repositorio documenta la ablación mark-only con métricas comparativas frente a tres tokenizadores alternativos, lo que lo convierte en referencia reproducible para estudios de tokenización.

## Benchmarks y rendimiento

Fertilidad en conjunto de retención (tokens por palabra, menor es mejor; 5.000 frases retenidas por categoría):

| Tokenizador | Inglés | Nepalí | Romanizado | Mixto |
|---|---:|---:|---:|---:|
| Mark-aware byte BPE v7 (este repo) | 1,292 | 1,335 | 1,538 | 1,402 |
| SentencePiece-BPE v6 | 1,336 | 1,304 | 1,613 | 1,412 |
| Script-aware byte BPE v6 | 1,328 | 1,335 | 1,607 | 1,424 |
| GPT-2-regex byte BPE v6 | 1,237 | 4,452 | 1,443 | 3,116 |

El tratamiento de marcas explica prácticamente toda la mejora en devanagari frente a la regex de GPT-2 (de 4,452 a 1,335 tokens por palabra). La separación de dígitos ASCII (script-aware v6) penaliza la fertilidad en escritura latina sin aportar mejora en devanagari.

## Requisitos de hardware

- El tokenizador en sí no requiere GPU: se ejecuta en CPU con un coste de memoria mínimo (del orden de decenas de MB para el vocabulario de 64.000 entradas).
- No necesita VRAM para inferencia; la VRAM vendrá determinada por el modelo de lenguaje que use este tokenizador.
- Compatible con cualquier entorno que ejecute `transformers`, incluidos portátiles y contenedores sin GPU.
- Opciones de despliegue: `transformers` (`AutoTokenizer`), servidores de inferencia que carguen tokenizadores de Hugging Face (TGI, vLLM) y pipelines personalizados en Python.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un tokenizador BPE de 64.000 entradas, la codificación es de microsegundos a milisegundos por frase en CPU.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Nepalí (fertilidad) | Romanizado | Mixto | Licencia |
|---|---:|---:|---:|---:|---|
| Mark-aware byte BPE v7 (este repo) | 64.000 | 1,335 | 1,538 | 1,402 | Apache 2.0 |
| SentencePiece-BPE v6 (`chhatramani/nyayalm-sentencepiece-bpe-64k-v6`) | 64.000 | 1,304 | 1,613 | 1,412 | No disponible en la información |
| Script-aware byte BPE v6 (`chhatramani/nyayalm-byte-bpe-scriptaware-64k-v6`) | 64.000 | 1,335 | 1,607 | 1,424 | No disponible en la información |
| GPT-2-regex byte BPE v6 (`chhatramani/nyayalm-byte-bpe-gpt2-64k-v6`) | 64.000 | 4,452 | 1,443 | 3,116 | No disponible en la información |

La comparación muestra que este tokenizador es el mejor en romanizado y mixto, empatado en devanagari con el script-aware v6 y ligeramente por detrás de SentencePiece-BPE v6 en devanagari puro (1,335 frente a 1,304), a cambio de una mejora sustancial en escritura latina.

## Limitaciones y advertencias

- Es un tokenizador, no un modelo de lenguaje: no genera texto ni tiene capacidades de razonamiento por sí mismo.
- La fertilidad en devanagari puro es ligeramente superior a la de SentencePiece-BPE v6 (1,335 frente a 1,304); si el caso de uso es exclusivamente nepalí devanagari, el tokenizador SentencePiece puede ser preferible.
- El corpus de entrenamiento no es público por restricciones de licencias de las fuentes; la reproducibilidad del entrenamiento está limitada al resumen del manifiesto.
- La cobertura de dominios está sesgada hacia texto general, noticias, Wikipedia y educación; el dominio legal está limitado al 3,51%, por lo que el rendimiento en textos legales especializados puede ser inferior.
- No hay datos de sesgo ni de evaluación en dominios fuera del corpus (código, matemáticas, textos técnicos).
- La licencia Apache 2.0 permite uso comercial, pero el corpus subyacente tiene licencias variables que no se detallan.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación por terceros.
- El artículo asociado está pendiente de identificador arXiv, por lo que la revisión por pares no está confirmada.

## Enlaces

- Hugging Face: https://huggingface.co/chhatramani/nyayalm-byte-bpe-markaware-64k-v7
- Tokenizador relacionado (SentencePiece-BPE v6): https://huggingface.co/chhatramani/nyayalm-sentencepiece-bpe-64k-v6
- Tokenizador relacionado (Script-aware byte BPE v6): https://huggingface.co/chhatramani/nyayalm-byte-bpe-scriptaware-64k-v6
- Tokenizador relacionado (GPT-2-regex byte BPE v6): https://huggingface.co/chhatramani/nyayalm-byte-bpe-gpt2-64k-v6
- Artículo: *Tokenization Trade-offs for Nepali in Devanagari and Latin Scripts and for English at 64K*, Chhatramani Yadav, 2026 (identificador arXiv pendiente de publicación)
