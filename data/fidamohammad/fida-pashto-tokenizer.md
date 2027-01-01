# Fidamohammad/Fida-Pashto-Tokenizer

## Resumen

Fida Pashto Tokenizer 32K es un tokenizador BPE (Byte Pair Encoding) a nivel de bytes, entrenado específicamente para pastún (código ISO `ps`) y cadenas con scripts mixtos. Lo desarrolla Fida Mohammad Safi (usuario Fidamohammad en Hugging Face) y se publica como recurso independiente, no como un modelo de lenguaje completo: no incluye pesos de red neuronal ni cabecera de generación, solo el fichero de vocabulario y las reglas de segmentación.

El tokenizador se entrenó sobre 1.923.662 prompts filtrados del corpus FPTC v0.3, derivado de Mozilla Common Voice 27 Pashto a través del conjunto de datos de nassimjp (licencia CC0). El vocabulario contiene 32.000 entradas e incluye los 256 valores de byte, lo que garantiza cobertura total de cualquier cadena UTF-8 y permite codificar y decodificar sin pérdida (round-trip exacto).

Es relevante porque el pastún es un idioma de bajos recursos con escasa representación en los tokenizadores multilingües habituales, donde el texto pastún tiende a fragmentarse en muchos más tokens de los necesarios. Un tokenizador dedicado como este sirve de base para entrenar modelos de lenguaje desde cero o para evaluar la eficiencia de segmentación en pastún, aunque no es directamente intercambiable con los modelos existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE a nivel de bytes (byte-level BPE) |
| Parametros totales | No aplica (no es un modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Pastún (`ps`); cobertura de cualquier cadena UTF-8 por inclusión de los 256 bytes |
| Licencia | no disponible |
| Formato de pesos | `tokenizer.json` (biblioteca `tokenizers`) |
| Tamaño de vocabulario | 32.000 entradas, incluyendo los 256 valores de byte |
| Tokens especiales reservados | Ninguno |
| Normalizacion automatica | Ninguna |
| Corpus de entrenamiento | 1.923.662 prompts filtrados de FPTC v0.3 (Mozilla Common Voice 27 Pashto vía nassimjp, CC0) |
| Version publicada | 0.1 |
| Dependencias de reconstruccion | `tokenizers` 0.21.4, `pyarrow` 25.0.1 |

## Arquitectura y entrenamiento

Se trata de un tokenizador byte-level BPE. Al incluir los 256 valores de byte en el vocabulario, cualquier secuencia UTF-8 es representable y la decodificación es reversible. El autor indica que no se reservan tokens especiales ni se aplica normalización automática, de modo que la segmentación depende únicamente del merges aprendidos y del texto de entrada tal cual llega.

El entrenamiento se realizó sobre 1.923.662 prompts filtrados del corpus FPTC v0.3, procedente de Mozilla Common Voice 27 Pashto a través del conjunto de datos de nassimjp (CC0). Se excluyeron las coincidencias normalizadas exactas con las frases de UD Pashto-Sikaram para evitar solapamiento con el conjunto de evaluación. La reconstrucción es reproducible: desde el snapshot de FPTC v0.2 con hash `e22d2e921564d50b4e8e1b3fbffb00c78a02b6ce`, el autor indica ejecutar `python train.py data/train-00000-of-00001.parquet sikaram.jsonl`, que lee la configuración original y aplica los filtros en memoria; se recomienda usar el JSON suministrado para mantener los identificadores estables.

Como medida interna de segmentación, sobre 235 frases limpias de UD Pashto-Sikaram (Ján Faryad y Daniel Zeman, CC BY-SA 4.0), 5.915 palabras separadas por espacios produjeron 7.356 tokens, es decir, 1,244 tokens por palabra. Todas las cadenas limpias completaron el round-trip. El propio autor advierte que esta cifra mide segmentación, no comprensión del idioma.

## Capacidades

- Codificación y decodificación exacta (round-trip) de texto pastún en UTF-8, incluyendo cadenas con scripts mixtos.
- Cobertura garantizada de cualquier secuencia de bytes gracias a la inclusión de los 256 valores de byte en el vocabulario.
- Segmentación eficaz en pastún con aproximadamente 1,244 tokens por palabra sobre el conjunto de evaluación UD Pashto-Sikaram.
- Integración con la biblioteca `tokenizers` mediante `Tokenizer.from_file("tokenizer.json")`.
- No incluye capacidades de generación de texto, razonamiento, código, matemáticas, visión ni tool calling, al no ser un modelo de lenguaje.
- No dispone de tokens especiales reservados (`[CLS]`, `[SEP]`, `[MASK]`, tokens de chat, etc.) ni de normalización automática.
- La licencia no está declarada, por lo que no puede afirmarse el alcance de uso comercial.

## Casos de uso

- Preprocesado de corpus pastún para entrenamiento de modelos de lenguaje desde cero: usar el tokenizador para convertir millones de frases de Common Voice y otros corpus pastún a secuencias de IDs con una ratio de compresión conocida (1,244 tokens/palabra en el conjunto de referencia), reduciendo la longitud de las secuencias frente a tokenizadores multilingües genéricos.
- Construcción de tuberías de evaluación lingüística en pastún: servir de base para medir perplejidad, cobertura de vocabulario y fragmentación (fertility) de otros tokenizadores multilingües comparando sus ratios frente a esta referencia.
- Sistemas de búsqueda y recuperación documental en pastún: tokenizar consultas y documentos con un vocabulario adaptado al idioma, de modo que las inversiones de índice no dependan de la segmentación de modelos genéricos y se preserven mejor las flexiones propias del pastún.
- Análisis exploratorio de texto en investigaciones sobre idiomas de bajos recursos: aplicar el tokenizador a conjuntos como UD Pashto-Sikaram para estudiar la distribución de subpalabras, la proporción de tokens por oración y la cobertura de los 256 bytes.
- Normalización y detección de problemas de codificación en ingestiones de texto pastún: como el tokenizador es reversible byte a byte, sirve para verificar que una cadena no se ha corrompido durante el transporte o el almacenamiento (round-trip completo).
- Entrenamiento de embeddings específicos del pastún: como indica el autor, el tokenizador es autónomo y requiere embeddings compatibles, por lo que encaja en la fase de diseño de un vocabulario y una matriz de embeddings nuevos para un modelo pastún propio.
- Evaluación de calidad de texto generado en pastún en pipelines de anotación: usar la ratio de tokens por palabra como señal aproximada de naturalidad y de mezcla de scripts (por ejemplo, detectar texto mezclado con caracteres latinos o árabes no pastunes).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento disponible es la medida de segmentación del autor: sobre 235 frases limpias de UD Pashto-Sikaram, 5.915 palabras separadas por espacios generaron 7.356 tokens (1,244 tokens por palabra), con round-trip completo en todas las cadenas.

| Metrica | Valor | Conjunto |
|---|---|---|
| Tokens por palabra | 1,244 | UD Pashto-Sikaram (235 frases limpias) |
| Palabras separadas por espacios | 5.915 | UD Pashto-Sikaram |
| Tokens generados | 7.356 | UD Pashto-Sikaram |
| Round-trip exacto | 100 % de las cadenas limpias | UD Pashto-Sikaram |
| Tamaño de vocabulario | 32.000 entradas | FPTC v0.3 (1.923.662 prompts) |

El propio autor señala que esta métrica mide segmentación y no comprensión del idioma.

## Requisitos de hardware

- No requiere GPU: es un tokenizador, no un modelo neuronal. La inferencia es puramente algorítmica y puede ejecutarse en CPU.
- VRAM estimada: 0 (sin necesidad de memoria de vídeo).
- GPU recomendadas: no aplica; cualquier CPU es suficiente.
- Consumo de memoria: el fichero `tokenizer.json` con 32.000 entradas es de tamaño reducido (decenas de kilobytes a unos pocos megabytes), aunque el dato exacto no está disponible en la información proporcionada.
- Opciones de despliegue: biblioteca `tokenizers` de Hugging Face (uso directo con `Tokenizer.from_file`); puede integrarse en marcos como transformers para preparar datos de entrenamiento. No es cargable en vLLM, llama.cpp, Ollama ni TGI como modelo, al no existir pesos de red.
- Latencia y throughput: no se han publicado cifras. La carga del vocabulario es instantánea y la codificación se ejecuta en microsegundos por frase, pero no hay mediciones oficiales disponibles.

## Comparativa con modelos similares

| Tokenizador | Tamaño de vocabulario | Tipo | Idiomas | Contexto | Rendimiento en pastún | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Fida Pashto Tokenizer 32K | 32.000 | Byte-level BPE, sin tokens especiales | Pastún (`ps`) | No aplica | 1,244 tokens/palabra en UD Pashto-Sikaram | no disponible | Hugging Face |
| Tokenizadores multilingües de modelos abiertos (por ejemplo, familias tipo Llama, Mistral o Qwen) | Entre 32.000 y 150.000+ | BPE o byte-level BPE | Decenas de idiomas | No aplica | No disponible | Varía según el modelo | Hugging Face |
| Tokenizadores específicos de idiomas de bajos recursos publicados por la comunidad | Habitualmente entre 8.000 y 32.000 | BPE o SentencePiece | Un idioma | No aplica | no disponible | Habitualmente no declarada | Hugging Face |

No se han encontrado en la información proporcionada comparativas numéricas directas con otros tokenizadores de pastún. Dado que el autor recomienda embeddings compatibles y describe el recurso como autónomo, la comparación natural es con el tokenizador que utilice el modelo base que se vaya a reentrenar.

## Limitaciones y advertencias

- Licencia no declarada: no es posible determinar las condiciones de uso comercial, redistribución ni atribución; conviene contactar con el autor antes de usarlo en producción.
- Al ser un tokenizador no reservado, no incluye tokens especiales ni normalización automática; los pipelines que esperen tokens como `[CLS]`, `[SEP]` o tokens de chat deberán añadirlos por su cuenta.
- No es intercambiable con modelos ya entrenados: el autor advierte que los modelos existentes necesitan embeddings compatibles, por lo que sustituirlo en un modelo preentrenado invalidaría su matriz de embeddings.
- Sesgos en el corpus de entrenamiento: procede de Mozilla Common Voice 27 Pashto, con la distribución de temas y hablantes propia de un corpus de voz; los dominios de texto formal escrito, técnico o especializado pueden estar peor cubiertos.
- La métrica de 1,244 tokens por palabra se calcula sobre un único conjunto (UD Pashto-Sikaram) y no debe generalizarse sin medir otros dominios.
- Round-trip exacto: no se documentan resultados sobre cadenas no limpias (control characters, flujos binarios, normalizaciones Unicode ambiguas), más allá de que el vocabulario incluye los 256 bytes.
- No proporciona comprensión del idioma ni capacidades semánticas; cualquier afirmación de calidad linguística debe validarse río abajo con un modelo entrenado sobre este vocabulario.
- El ID del modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni de incidencias reportadas.
- Requiere versiones concretas (`tokenizers` 0.21.4, `pyarrow` 25.0.1) para reconstruir el entrenamiento de forma fiel; usar otras versiones puede alterar los IDs de los merges.

## Enlaces

- Hugging Face del tokenizador: https://huggingface.co/Fidamohammad/Fida-Pashto-Tokenizer
- Conjunto de datos FPTC (Fida-Pashto-Text-Corpus-FPTC): https://huggingface.co/datasets/Fidamohammad/Fida-Pashto-Text-Corpus-FPTC
- Corpus de texto pashtún de Common Voice 27 en Hugging Face (nassimjp): https://huggingface.co/datasets/nassimjp/common-voice-27-pashto-text
- UD Pashto-Sikaram (Universal Dependencies): https://github.com/UniversalDependencies/UD_Pashto-Sikaram
- Proyecto Universal Dependencies: https://universaldependencies.org
- Mozilla Common Voice: https://commonvoice.mozilla.org
- Cita solicitada por el autor: Fida Mohammad Safi (2027), Fida Pashto Tokenizer, versión 0.1, Hugging Face.
