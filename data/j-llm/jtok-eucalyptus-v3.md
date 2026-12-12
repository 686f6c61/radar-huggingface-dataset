# j-llm/jtok-eucalyptus-v3

## Resumen

jtok-eucalyptus-v3 es un tokenizador BPE (Byte Pair Encoding) disenado especificamente para japones, desarrollado por el usuario j-llm. No es un modelo de lenguaje, sino el componente de tokenizacion que se situa antes de cualquier LLM: convierte texto japones en secuencias de IDs que un transformer puede procesar. Su vocabulario es de 49.280 tokens, de los cuales 49.152 son la base BPE y 128 son tokens reservados anadidos en la version de noviembre de 2026. Emplea byte fallback, lo que garantiza la reconstruccion exacta del texto original mediante `decode(encode(text)) == text`.

La relevancia de esta pieza radica en su corpus de entrenamiento: aproximadamente 3.000 millones de caracteres con un sesgo marcado hacia narrativa (un 56,6% entre novela general y novela para adultos), complementado con no ficcion, textos clasicos, documentos tecnicos y transcripciones parlamentarias. Esto lo orienta a proyectos de generacion creativa y modelado de ficcion en japones, un nicho donde los tokenizadores genericos entrenados en corpus web equilibrados suelen fragmentar de forma ineficiente el vocabulario literario y los registros clasicos.

La version v3 anade 128 tokens reservados (`<|reserved_0|>` a `<|reserved_127|>`, IDs 49152-49279) sin alterar los IDs 0-49151, las reglas de merge, el preprocesado ni el decoder, lo que permite actualizar desde la version base sin reentrenar el modelo. Es incompatible a nivel de IDs con las familias v1 y v2 del mismo autor, que usaban SentencePiece Unigram.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BPE (Byte Pair Encoding) con byte fallback |
| Parametros totales | no disponible (es un tokenizador, no un modelo neuronal) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; depende del modelo que lo use) |
| Tipos de cuantizacion | no disponible (no aplica a tokenizadores) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` (formato Hugging Face `tokenizers`), `tokenizer_config.json`, `special_tokens_map.json`, `tokenizer.sha256` |
| Vocabulario | 49.280 tokens (49.152 base + 128 reservados); 39.176 merges |
| Longitud maxima de token | 15 caracteres |
| Normalizacion | ninguna |
| Pre-tokenizer | separacion de secuencias de espacios (`\n`, `\t`, espacio, `U+3000`); digitos divididos uno a uno |
| Decoder | ByteFallback + Fuse (sin sustitucion por `▁`) |
| Post-processor | ninguno (no anade BOS/EOS) |
| SHA-256 de `tokenizer.json` | `eac49fc1d4986a00abb09f0c447b31ff848e259b76d33315b802399719d1f8d4` |

## Arquitectura y entrenamiento

El tokenizador sigue el esquema BPE clasico implementado en la libreria `tokenizers` de Hugging Face, con byte fallback para garantizar cobertura total de cualquier cadena Unicode y reconstruccion exacta. No aplica normalizacion Unicode, de modo que las variantes de forma (ancho completo, half-width, etc.) se preservan tal cual. El pre-tokenizer trata las secuencias de espacios como separadores y aisla cada digito, lo que evita que numeros y espacios se fusionen con el texto adyacente. El decoder combina ByteFallback y Fuse, sin el caracter `▁` tipico de los esquemas tipo SentencePiece o Metaspace.

El corpus de entrenamiento suma 3.000.051.617 caracteres tras deduplicacion y eliminacion de fugas desde los conjuntos de evaluacion. La composicion por caracteres es: novela 46,5%, novela para adultos 10,1%, general 13,5% (FineWeb-2 Edu japones y otros), no ficcion 8,4% (Wikipedia japonesa), textos de dificultad alta 7,5% (registro literario clasico, libros academicos, japones antiguo, lectura de kanji clasico), documentos tecnicos 6,9% (PDF de WARP, llm-jp-corpus v4), clasicos 4,4% (material de dominio publico de la Biblioteca Nacional de Dieta y de Pleias) y conversacion 2,7% (actas parlamentarias). En los dominios con poca oferta (novela para adultos y textos de dificultad alta) se reutilizaron documentos hasta dos veces, sumando 50,03 millones de caracteres duplicados.

La validacion cubre 11.196 documentos (datos de evaluacion de cada dominio, ingles y codigo fuente) y 32 textos de estres. Se comprobo la ida y vuelta exacta con y sin `skip_special_tokens`, la no fusion de espacios y digitos a traves de fronteras de pre-token, la no generacion de IDs 0-7 a partir de cadenas de control presentes en el texto, la coincidencia de IDs con `PreTrainedTokenizerFast` de `transformers` y la coincidencia tras conversion a GGUF en llama.cpp. La tasa de compresion media en los datos de evaluacion es de 1,96 caracteres por token.

## Capacidades

- Tokenizacion y detokenizacion exactas de texto japones: `decode(encode(text)) == text` con y sin `skip_special_tokens`.
- Cobertura total de Unicode mediante byte fallback (IDs 33-288 para `<0x00>`-`<0xFF>`).
- Tokens especiales de chat: `<|system|>`, `<|user|>`, `<|assistant|>`, `<|turn_end|>` (IDs 4-7).
- Tokens de estructura narrativa: `<|cast|>`, `<|outline|>`, `<|scene|>`, `<|story|>` (IDs 8-11) para encabezados de personajes, sinopsis, escenas y cuerpo de texto.
- 16 ranuras de personaje: `<character0>` a `<character15>` (IDs 12-27), marcadas como `special=False`, por lo que se activan tambien si la cadena aparece literalmente en el texto.
- Tokens de espacio como unidades propias: `\n\n`, `\n`, `\t`, espacio y `U+3000` (IDs 28-32).
- 128 tokens reservados para extensiones futuras (IDs 49152-49279).
- No incluye capacidades de generacion, razonamiento, codigo, vision ni tool calling: es exclusivamente un componente de tokenizacion.

## Casos de uso

- Entrenamiento de modelos de lenguaje en japones orientados a ficcion: el sesgo del corpus hacia novela (56,6% del total) hace que el vocabulario cubra de forma compacta nombres propios, onomatopeyas y registro literario, reduciendo la longitud media de secuencia frente a tokenizadores equilibrados.
- Modelado de narrativa interactiva y novelas visuales: los tokens `<|cast|>`, `<|outline|>`, `<|scene|>`, `<|story|>` y `<character0>`-`<character15>` permiten estructurar prompts con roles de personaje y secciones de escena sin recurrir a convenciones ad hoc en texto plano.
- Fine-tuning de modelos de chat en japones: los tokens `<|system|>`, `<|user|>`, `<|assistant|>` y `<|turn_end|>` (IDs 4-7) formalizan el formato de conversacion multi-turno directamente en el vocabulario.
- Procesamiento de corpus clasicos y academicos japoneses: el 7,5% de textos de dificultad alta (japones antiguo, lectura de kanji clasico, libros academicos) y el 4,4% de clasicos de dominio publico mejoran la tokenizacion de registros que los tokenizadores web genericos fragmentan en exceso.
- Ingesta de documentos tecnicos japoneses en pipelines RAG: el 6,9% de documentos tecnicos (PDF de WARP, llm-jp-corpus v4) aporta vocabulario especializado para indexar y trocear documentacion de ingenieria.
- Analisis de transcripciones parlamentarias y conversacion formal: el 2,7% de actas parlamentarias cubre formulas de cortesia y registro formal que aparecen en atencion al cliente institucional o en analisis de debates.
- Extension controlada del vocabulario: los 128 IDs reservados permiten anadir tokens de dominio (por ejemplo, terminologia medica o juridica) sin reasignar IDs existentes, siempre que se amplien las matrices de embedding del modelo a 49.280 o mas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de rendimiento es la tasa de compresion media de 1,96 caracteres por token medida sobre los datos de evaluacion (11.196 documentos de todos los dominios, ingles y codigo fuente).

## Requisitos de hardware

- VRAM para inferencia: no aplica; el tokenizador se ejecuta en CPU y su huella en memoria es de unos pocos megabytes (vocabulario de 49.280 entradas y 39.176 merges).
- GPU recomendadas: no aplica. El coste de GPU lo determina el modelo de lenguaje que consuma este tokenizador, no el tokenizador en si.
- Cabe en cualquier maquina, incluidos entornos sin GPU y dispositivos de borde.
- Opciones de despliegue: `transformers` (`AutoTokenizer`), libreria `tokenizers` directamente, y conversion a GGUF para su uso con llama.cpp (verificada la coincidencia de IDs).
- Latencia y throughput: no disponibles de forma explicita; al ser BPE puro sobre CPU, el coste por documento es despreciable frente a la inferencia del modelo.

## Comparativa con modelos similares

| Tokenizador | Autor | Metodo | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| jtok-eucalyptus-v3 | j-llm | BPE + byte fallback | 49.280 | ja | Apache 2.0 | Corpus con 56,6% de ficcion; tokens narrativos y de chat |
| jtok v1 (`j-llm/j72-tokenizer`) | j-llm | SentencePiece Unigram | no disponible en la informacion | ja | no disponible en la informacion | Incompatible a nivel de IDs con v3 |
| jtok v2 (`j-llm/j48-tokenizer-v2`) | j-llm | SentencePiece Unigram | no disponible en la informacion | ja | no disponible en la informacion | Incompatible a nivel de IDs con v3 |
| Tokenizadores de modelos japoneses de proposito general | varios | BPE o Unigram | no disponible | multi/ja | variable | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni tiene parametros neuronales; debe combinarse con un LLM cuyo vocabulario coincida.
- Incompatibilidad total con las familias v1 y v2 del mismo autor: los IDs y las segmentaciones no son intercambiables, por lo que migrar requiere reentrenar o reajustar el modelo consumidor.
- Los pesos de modelos entrenados con el vocabulario base de 49.152 no soportan los IDs 49152-49279; para usarlos hay que ampliar las embeddings de entrada y salida a 49.280 o mas.
- En texto con muchos espacios (ingles, codigo fuente) produce mas tokens que los esquemas Metaspace, ya que los espacios no se fusionan con la palabra anterior.
- Los IDs 8-27 son tokens adicionales con `special=False`: si la cadena literal `<|cast|>` o `<character0>` aparece en el texto, se convierte a su ID. Esto puede ser un riesgo de inyeccion si el texto de entrada no es de confianza.
- Los IDs 0-7 solo permanecen como texto plano si se usa la configuracion incluida (`split_special_tokens: true` en `AutoTokenizer`) o `encode_special_tokens = True` en `tokenizers`; en caso contrario, cadenas como `</s>` en el texto se interpretarian como tokens de control.
- La version 0.23.3 de `tokenizers` ignora `encode_special_tokens`; si `tok.encode("</s>").ids` devuelve `[2]`, hay que eliminar los elementos `special=True` de `added_tokens` al cargar. La validacion se realizo con `tokenizers` 0.22.2 y `transformers` 4.57.6.
- `encode` no anade BOS/EOS; el llamante debe insertar los IDs 1 y 2 si el modelo los requiere.
- El corpus esta fuertemente sesgado hacia ficcion (incluido un 10,1% de novela para adultos), lo que puede infrarepresentar vocabulario cientifico, legal o de ingenieria fuera de los dominios cubiertos.
- El soporte linguistico declarado es solo japones; el comportamiento sobre otros idiomas no esta validado mas alla de la prueba de ida y vuelta sobre documentos en ingles.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el corpus incluye material de fuentes web y de dominio publico cuya trazabilidad individual no se detalla en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j-llm/jtok-eucalyptus-v3
- Tokenizador v1 (incompatible): https://huggingface.co/j-llm/j72-tokenizer
- Tokenizador v2 (incompatible): https://huggingface.co/j-llm/j48-tokenizer-v2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
