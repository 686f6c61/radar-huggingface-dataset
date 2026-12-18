# kurcontko/tokenizer-128k-pl-en-kod-v2

## Resumen

Indor Tokenizer 128K v2 es un tokenizador de tipo Unigram desarrollado por el usuario kurcontko, diseñado específicamente para polaco, inglés y código. No es un modelo de lenguaje completo, sino el componente de tokenización que convierte texto UTF-8 en secuencias de identificadores y viceversa, con un vocabulario de 131 072 entradas. Su relevancia radica en que el polaco, al ser una lengua morfológicamente rica y con caracteres diacríticos, suele verse penalizado por tokenizadores entrenados predominantemente en inglés; un vocabulario de este tamaño orientado a polaco, inglés y código busca reducir el número de tokens por palabra y preservar la fidelidad del texto original.

El tokenizador declara tres tokens especiales: `<|endoftext|>` (ID 0), `<|beginoftext|>` (ID 1) y `<|pad|>` (ID 2). Según la model card, codifica texto UTF-8 sin normalizar y conserva espacios, tabulaciones, sangrías y la forma Unicode original, de modo que la decodificación devuelve exactamente la cadena de entrada. Se distribuye bajo licencia Apache 2.0 y se integra con la librería `tokenizers` de Hugging Face y con `AutoTokenizer` de `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Unigram (no es un modelo neuronal) |
| Parametros totales | No aplica (vocabulario de 131 072 entradas) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (el tokenizador no define ventana de contexto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Polaco (pl) e inglés (en), más código |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` (librería `tokenizers`) |

## Arquitectura y entrenamiento

Se trata de un tokenizador Unigram, un esquema de segmentación probabilístico que selecciona la secuencia de subtokens más probable según un modelo de lenguaje unario sobre el vocabulario. El vocabulario contiene 131 072 entradas y está orientado a tres dominios declarados: polaco, inglés y código fuente. La model card indica que el tokenizador codifica texto UTF-8 crudo y preserva espacios, sangrías y la forma Unicode, lo que implica que no aplica normalización destructiva (por ejemplo, no pliega diacríticos ni colapsa espacios).

No se proporcionan en la información disponible datos sobre el corpus de entrenamiento, el número de tokens utilizados, la composición del dataset ni el procedimiento de poda o ajuste del vocabulario. Tampoco se documenta si hubo validación específica sobre código (lenguajes cubiertos, identificadores, operadores) más allá de la mención genérica a "código" en la descripción.

## Capacidades

- Tokenización y detokenización de texto UTF-8 en polaco e inglés, con preservación exacta de espacios, tabulaciones, sangrías y caracteres Unicode.
- Segmentación de código fuente mediante subtokens, según la declaración del autor.
- Vocabulario de 131 072 entradas, adecuado para reducir la fragmentación en polaco respecto a tokenizadores de vocabulario menor orientados al inglés.
- Tres tokens especiales definidos: `<|endoftext|>` (ID 0), `<|beginoftext|>` (ID 1) y `<|pad|>` (ID 2).
- Integración con `transformers.AutoTokenizer` y con `tokenizers.Tokenizer.from_file`.
- No es un modelo generativo: no produce texto, no razona, no ejecuta tool calling ni soporta agentes.

## Casos de uso

- Preprocesado de corpus en polaco para entrenamiento de modelos de lenguaje: el vocabulario de 131 072 entradas y la preservación de diacríticos reducen la fragmentación de palabras polacas y evitan pérdida de información ortográfica antes de la tokenización.
- Tokenización de código en pipelines de análisis estático: al segmentar código fuente en subtokens coherentes con identificadores y operadores, facilita tareas de conteo de tokens, indexación y búsqueda sobre repositorios.
- Estimación de costes y longitud de contexto en aplicaciones LLM: permite calcular con precisión cuántos tokens consume un texto mixto polaco-inglés-código antes de enviarlo a un modelo, útil para presupuestar llamadas a API.
- Construcción de datasets paralelos polaco-inglés: la preservación exacta de espacios y Unicode garantiza que la detokenización devuelva la cadena original, requisito para alinear corpus bilingües sin artefactos.
- Integración en servidores de inferencia personalizados: al cargarse como `tokenizer.json` mediante `tokenizers`, puede incrustarse en servicios propios de tokenización sin depender de un modelo completo.
- Validación de fidelidad de tokenizadores en investigación: el assert de la model card (`decode(encode(text)) == text`) sirve como prueba de regresión para verificar que un pipeline de tokenización no altera el texto de entrada.
- Análisis de cobertura léxica en polaco: con 131 072 entradas se puede medir la tasa de palabras OOV o el número medio de subtokens por palabra en corpus polacos frente a tokenizadores alternativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; un tokenizador Unigram con 131 072 entradas ocupa del orden de unos pocos megabytes en memoria (el archivo `tokenizer.json` es el único artefacto distribuido).
- GPU recomendadas: no requiere GPU; la tokenización se ejecuta en CPU.
- Cabe en cualquier equipo: portátil, contenedor o función serverless, sin requisitos de acelerador.
- Opciones de despliegue: `tokenizers` (`Tokenizer.from_file`), `transformers` (`AutoTokenizer.from_pretrained`), o empaquetado dentro de pipelines de inferencia (vLLM, TGI, llama.cpp) que acepten un `tokenizer.json` compatible.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del tamaño del texto y del hardware, pero al ser un tokenizador Unigram puro el coste es bajo en CPU.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas declarados | Licencia | Disponibilidad |
|---|---|---|---|---|
| Indor Tokenizer 128K v2 | 131 072 | pl, en, código | Apache 2.0 | Hugging Face (`kurcontko/tokenizer-128k-pl-en-kod-v2`) |
| Tokenizadores de modelos multilingües tipo Llama/Mistral | 32 000-128 000 | multilingüe genérico | según modelo base | Hugging Face |
| Tokenizadores SentencePiece orientados a polaco | variable | pl | variable | Hugging Face / repositorios académicos |

No se dispone de datos comparativos de rendimiento (tokens por palabra, cobertura léxica o fidelidad de decodificación) en la información proporcionada, por lo que la comparativa se limita a parámetros declarados.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona ni soporta tool calling; su uso se limita a tokenización y detokenización.
- Solo declara soporte para polaco e inglés (más código); el comportamiento con otros idiomas no está documentado.
- No se documentan datos de entrenamiento, tamaño del corpus ni método de construcción del vocabulario, lo que dificulta evaluar sesgos o cobertura real.
- El identificador del repositorio en Hugging Face (`kurcontko/tokenizer-128k-pl-en-kod-v2`) difiere del nombre usado en el ejemplo de la model card (`kurcontko/indor-tokenizer-128k-v2`); conviene verificar cuál es el repositorio activo antes de integrarlo.
- El repositorio registra 0 descargas y 2 likes en el momento de la consulta, por lo que no hay evidencia pública de uso en producción.
- Aunque la licencia es Apache 2.0 (permite uso comercial), no se ofrece garantía de idoneidad ni soporte del autor.
- La preservación exacta de espacios y Unicode es una ventaja para fidelidad, pero implica que textos con formato irregular consumirán más tokens que con tokenizadores que normalizan.

## Enlaces

- Hugging Face: https://huggingface.co/kurcontko/tokenizer-128k-pl-en-kod-v2
- Repositorio referenciado en la model card: https://huggingface.co/kurcontko/indor-tokenizer-128k-v2
- Librería `tokenizers`: https://github.com/huggingface/tokenizers
- Documentación de `AutoTokenizer`: https://huggingface.co/docs/transformers/main_classes/tokenizer
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
