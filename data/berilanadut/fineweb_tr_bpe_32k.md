# berilanadut/fineweb_tr_bpe_32k

## Resumen

`berilanadut/fineweb_tr_bpe_32k` es un tokenizer de tipo Byte-Level BPE entrenado especificamente sobre texto en turco. No es un modelo de lenguaje: el propio autor aclara en la model card que el trabajo se limita al entrenamiento del tokenizer y que el repositorio no contiene pesos de ningun modelo. Lo publica el usuario `berilanadut` bajo el ecosistema `transformers` y con la libreria de tokenizers de Hugging Face.

Resuelve un problema concreto de la tokenizacion multilingue: los tokenizers genericos de vocabulario grande dedican una fraccion importante del diccionario a idiomas de alta representacion, lo que degrada la eficiencia de compresion en idiomas morfologicamente ricos y de bajos recursos como el turco. Este tokenizer fija un vocabulario de 32.000 tokens entrenado solo con texto turco de FineWeb-2, configuracion `tur_Latn`, y reporta una fertility de 1,6503 tokens por palabra sobre un conjunto de evaluacion de 2.000 documentos (770.088 palabras separadas por espacios) y una media de 4,64 caracteres por token.

Es relevante ahora porque sirve como pieza base reproducible para quien entrene modelos turcos desde cero o quiera evaluar el impacto del diseno del tokenizer en la eficiencia de entrenamiento e inferencia, con los notebooks y la comparativa de 18 tokenizers publicados junto al proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer Byte-Level BPE (no es un modelo de lenguaje; sin pesos) |
| Parametros totales | No disponible (no aplica: no hay pesos de modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (no aplica a un tokenizer) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Turco (`tr`) |
| Licencia | No disponible |
| Formato de pesos | Ficheros de tokenizer de `transformers` (vocabulario y merges; no se detalla el formato exacto) |
| Vocabulario objetivo | 32.000 tokens |
| Frecuencia minima de merge BPE | 2 |
| Libreria | transformers |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El tokenizer emplea Byte-Level BPE, una variante de BPE que opera sobre bytes en lugar de caracteres Unicode, lo que garantiza cobertura de cualquier secuencia de entrada sin tokens de desconocimiento. El vocabulario objetivo es de 32.000 tokens y se aplico un umbral de frecuencia minima de merge de 2, de modo que solo se fusionan pares que aparecen al menos dos veces en el corpus.

El corpus de entrenamiento procede de `HuggingFaceFW/fineweb-2`, configuracion `tur_Latn`, split `train`, columna `text`, con 50.000 documentos. La evaluacion se realizo sobre los 2.000 registros siguientes del mismo conjunto, reservados para validacion, lo que da un total de 52.000 documentos consumidos. El conjunto de evaluacion contiene 770.088 palabras separadas por espacios. El autor advierte de que la evaluacion sobre FineWeb-2 no representa por si sola el rendimiento en otros tipos de texto y que no se midieron copias cercanas (near-duplicates).

## Capacidades

- Tokenizacion y detokenizacion de texto en turco con Byte-Level BPE, con cobertura total de bytes.
- Segmentacion eficiente de texto turco: fertility de 1,6503 tokens por palabra y 4,64 caracteres por token sobre el conjunto de evaluacion indicado.
- Integracion directa con `AutoTokenizer` de `transformers` y, por los tags del repositorio, compatibilidad con endpoints.
- Uso como componente de pipelines de preprocesado para entrenar o ajustar modelos de lenguaje en turco.
- Comparacion reproducible frente a otros 18 tokenizers mediante los notebooks publicados por el autor.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente: no hay modelo de pesos asociado.

## Casos de uso

- Entrenamiento de modelos de lenguaje en turco desde cero: el tokenizer define el vocabulario y la segmentacion del corpus, y su fertility medida permite estimar el numero de tokens de entrenamiento necesarios para un presupuesto de documentos dado.
- Ajuste fino de modelos multilingues existentes: sustituir el tokenizer original por uno especializado en turco puede reducir la longitud en tokens de los textos turcos y, con ello, el coste de atencion y de memoria de activaciones.
- Analisis comparativo de tokenizers: el repositorio incluye resultados de 18 tokenizers y un notebook final de comparativa con corpus de 200K, util para justificar decisiones de vocabulario en un articulo tecnico o en una memoria de proyecto.
- Preprocesado de datasets turcos en pipelines de datos: tokenizar y filtrar documentos de FineWeb-2 u otras fuentes antes de entrenar, midiendo la eficiencia de compresion por documento.
- Investigacion sobre morfologia aglutinante: el turco encadena sufijos, y un tokenizer especializado permite estudiar como se fragmentan las palabras y hasta que punto las raices y los afijos quedan representados en el vocabulario.
- Construccion de pipelines de evaluacion reproductibles: el autor documenta el splits de 50.000 documentos de entrenamiento y 2.000 de evaluacion, lo que permite replicar la medicion de fertility en trabajos posteriores.
- Prototipado de sistemas de recuperacion o clasificacion de texto turco: usar el tokenizer como base para embeddings o para contar tokens en la ventana de un modelo que lo adopte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, porque el repositorio no contiene pesos de modelo. La unica metrica publicada es de tokenizacion:

| Metrica | Valor |
|---|---:|
| Fertility (tokens por palabra) | 1,6503 |
| Tokens por cada 1.000 palabras | 1650 |
| Caracteres por token | 4,64 |
| Documentos de evaluacion | 2.000 |
| Palabras separadas por espacios en evaluacion | 770.088 |

## Requisitos de hardware

- No requiere GPU ni VRAM para su uso: es un tokenizer, su inferencia es CPU y el coste es de milisegundos por documento.
- El footprint en disco corresponde a los ficheros de vocabulario y merges de 32.000 tokens, del orden de unos pocos megabytes; el dato exacto no esta disponible.
- GPU recomendadas: no aplica al tokenizer. Si se usa para entrenar modelos sobre este vocabulario, la eleccion de GPU dependera del modelo, no del tokenizer.
- Cabe en cualquier maquina, incluidos entornos consumer y contenedores pequenos.
- Opciones de despliegue: `transformers` mediante `AutoTokenizer.from_pretrained("berilanadut/fineweb_tr_bpe_32k")`; los tags del repositorio indican compatibilidad con endpoints. No se detallan despliegues con llama.cpp, vLLM u Ollama, que no aplican a un tokenizer aislado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Aspecto | fineweb_tr_bpe_32k | Tokenizers multilingues de vocabulario grande (p. ej. tiktoken o SentencePiece de modelos multilingues) | Tokenizer de otro proyecto turco |
|---|---|---|---|
| Tipo | Byte-Level BPE | BPE o SentencePiece | No disponible |
| Vocabulario | 32.000 | Habitualmente 100.000 o mas | No disponible |
| Idioma principal | Turco | Decenas de idiomas | No disponible |
| Fertility reportada en turco | 1,6503 | No disponible en la informacion proporcionada | No disponible |
| Licencia | No disponible | No disponible | No disponible |
| Pesos de modelo | No incluye | No aplica | No disponible |

La model card menciona una comparativa propia frente a 18 tokenizers en el repositorio `berilanadut/turkce-bpe-tokenizer-deneyleri`, pero los resultados concretos de esa comparativa no figuran en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni resuelve tareas; solo tokeniza. Cualquiera que lo despliegue esperando un modelo funcional se equivocara.
- La licencia no esta declarada en la informacion disponible, lo que impide confirmar si el uso comercial esta permitido; conviene comprobarlo antes de integrarlo en produccion.
- La evaluacion se hizo exclusivamente sobre FineWeb-2 `tur_Latn`; el propio autor advierte de que no representa el rendimiento en otros dominios (turco informal, redes sociales, textos tecnicos, ortografia con caracteres especiales).
- No se midieron copias cercanas en el conjunto de evaluacion, por lo que la fertility reportada podria estar optimistamente sesgada si existen duplicados entre entrenamiento y evaluacion.
- El corpus de entrenamiento es reducido (50.000 documentos), por lo que la cobertura del vocabulario en dominios especializados puede ser limitada.
- El umbral de merge de 2 es bajo y puede favorecer la inclusion de fragmentos poco frecuentes o ruidosos en el vocabulario.
- Ambos idiomas no soportados se tokenizan a nivel de byte, lo que aumenta mucho la longitud en tokens en textos no turcos.
- El repositorio tiene 0 descargas y 0 likes y se creo el 23 de diciembre de 2026, sin validacion comunitaria ni revision independiente.
- No hay informacion sobre sesgos: no aplica en el sentido habitual de un modelo de lenguaje, pero si afecta a la representacion que el vocabulario hace de variantes dialectales o de genero.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/berilanadut/fineweb_tr_bpe_32k
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Repositorio de experimentos y comparativa de 18 tokenizers: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Notebook final (corpus de 200K, comparativa de 18 tokenizers): https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/11_beril_karma_200k_64k_128k_final.ipynb
- Metadata de experimentos: https://huggingface.co/berilanadut/fineweb_tr_bpe_32k/blob/main/metadata.json
