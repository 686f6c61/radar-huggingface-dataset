# Helsinki-NLP/opus-mt-eo-caenes_tiny

## Resumen

`Helsinki-NLP/opus-mt-eo-caenes_tiny` es un modelo de traduccion automatica neuronal multilingue desarrollado por el grupo Helsinki-NLP (Universidad de Helsinki, proyecto OPUS-MT). Traduce desde esperanto hacia tres idiomas de destino, ingles, espanol y catalan, seleccionando el idioma destino mediante prefijos especiales en la frase de entrada. Pertenece a la familia MarianMT, los modelos de traduccion encoder-decoder del ecosistema OPUS, en su variante de arquitectura reducida ("tiny").

El modelo es relevante por su papel en la cobertura de pares de traduccion de bajos recursos: el esperanto es una lengua construida con muy poca representacion en los grandes modelos comerciales, y este checkpoint ofrece una via reproducible y ligera (repositorio de 0,1 GB) para integrar traduccion desde esperanto hacia tres de las lenguas mas habladas de la Peninsula Iberica y del ambito anglofono.

No esta pensado para invocarse mediante la libreria `transformers` de Hugging Face: la inferencia se realiza con el motor Marian (`marian-decoder`) junto a los ficheros de configuracion y vocabulario incluidos en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianMT) con atencion seq2seq; variante "tiny" |
| Parametros totales | No disponible (la model card no publica el recuento; el repositorio ocupa 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (inferencia via pesos Marian `.npz`, no cuantizados) |
| Idiomas soportados | Origen: esperanto (`eo`). Destino: ingles (`en`), espanol (`es`), catalan (`ca`) |
| Licencia | Apache 2.0 (licencia principal) OR CC-BY 4.0 |
| Formato de pesos | `model.npz.best-chrf.npz` (Marian); vocabulario `vocab.spm` (SentencePiece); `tiny.decoder.yml` |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de tipo MarianMT, una arquitectura seq2seq con atencion. La configuracion "tiny" reduce el numero de capas y dimensiones ocultas respecto a los Marian estandares, lo que reduce el coste computacional a la vez que el repositorio se mantiene en torno a 0,1 GB. El vocabulario es compartido y se gestiona con SentencePiece (`vocab.spm`). El control del idioma destino se realiza mediante etiquetas de prefijo: `>>eng<<`, `>>spa<<` y `>>cat<<`.

El entrenamiento combino datos paralelos de Tatoeba para los tres pares, con un conjunto de desarrollo extraido de FLORES-200. Los recuentos de pares de frases de entrenamiento indicados por el autor son: `ca-eo` con 672,931 pares, `es-eo` con 4,677,945 pares y `eo-en` con 5,000,000 pares. No se menciona el uso de RLHF, DPO ni ninguna innovacion tecnica adicional como decodificacion especulativa; el checkpoint entrenado se identifica por su mejor chrf (`model.npz.best-chrf.npz`).

## Capacidades

- Traduccion multilingue con origen fijo en esperanto y destino seleccionable entre ingles, espanol y catalan.
- Seleccion de idioma destino expresada explicitamente con etiquetas de prefijo en el texto de entrada.
- Tokenizacion con SentencePiece, lo que permite normalizar y segmentar el texto de entrada.
- Decodificacion con normalizacion y registro de errores mediante el motor Marian (`--normalize`, `--log`).
- No soporta tool calling, capacidades de agente ni razonamiento multi-paso: es estrictamente un modelo de traduccion.
- Sin capacidad multimodal: solo texto.

## Casos de uso

- Traduccion de entradas historicamente redactadas en esperanto: un editor o archivista puede convertir articulos de Wikipedia en esperanto o revistas de la comunidad esperantista a espanol o catalan con `>>spa<<` o `>>cat<<` en una pasada.
- Localizacion de contenido de la comunidad esperantista: foros, correos y boletines de asociaciones que escriben en esperanto se pueden poner a disposicion en ingles, espanol o catalan de forma reproducible y con una huella de memoria pequena.
- Construccion de corpus paralelos: el modelo puede usarse como traductor inicial para alinear textos esperanto-espanol o esperanto-catalan antes de revision humana.
- Traduccion en entornos con recursos limitados: al tratarse de una variante "tiny" con repositorio de 0,1 GB, puede desplegarse en CPU o GPU modesta mediante Marian sin depender de la pila de `transformers`.
- Documentacion y articulos academicos sobre el esperanto: Investigadores pueden traducir resumenes o textos de estudio al ingles para su difusion.
- Servicios web de traduccion especializada para el esperanto: la seleccion de idioma destino por etiqueta facilita exponer una API con un solo modelo para tres pares de traduccion.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona que la metrica usada para seleccionar el checkpoint es chrF (el nombre del fichero es `model.npz.best-chrf.npz`) y que FLORES-200 se utilizo como conjunto de desarrollo, pero no se aportan valores concretos de BLEU o chrF, ni comparaciones con otros modelos.

| Modelo | BLEU | chrF | Notas |
|---|---|---|---|
| opus-mt-eo-caenes_tiny | No disponible | No disponible (checkpoint seleccionado por chrF) | FLORES-200 como dev set |

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamano del repositorio (0,1 GB) y la arquitectura "tiny" cabe con holgura en memorias muy reducidas, incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte de Marian es suficiente, y no se requiere hardware de gama alta.
- Uso en GPU de consumo: si, el modelo es apto para GPU de consumo e incluso para inferencia en CPU.
- Opciones de despliegue: motor Marian (`marian-decoder` y `marian-server`), con los ficheros `model.npz.best-chrf.npz`, `tiny.decoder.yml` y `vocab.spm`. No se recomienda su uso directo con `transformers`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-eo-caenes_tiny | No disponible (repo 0,1 GB, variante tiny) | No disponible | eo → en, es, ca | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| Otros modelos OPUS-MT Marian de Helsinki-NLP | No disponible | No disponible | Segun par | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| Modelos multilingues genericos de traduccion (p. ej. MT basados en LLM) | No disponible | Mayor | Muchos idiomas | Varía segun modelo | Hugging Face o APIs |

No se dispone de datos de rendimiento comparativos entre este modelo y alternativas de la misma categoria; el recuento de parametros y la longitud de contexto de los modelos comparables no constan en la informacion proporcionada.

## Limitaciones y advertencias

- La direccion es unica: solo traduce desde esperanto; no soporta traduccion hacia esperanto.
- No debe usarse con la libreria `transformers` de Hugging Face; la inferencia ha de realizarse con el motor Marian.
- El modelo es de tipo "tiny", por lo que su calidad esperable es limitada en frases largas o dominios muy tecnicos.
- La cobertura del catalan es la menor de las tres (672,931 pares frente a millones para espanol e ingles), lo que puede reflejar calidad inferior en ese par.
- No hay publicados datos de benchmarks numericos ni sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de traduccion, sin medicion documentada; deberia validarse con revision humana antes de uso critico.
- Licencia doble: Apache 2.0 o CC-BY 4.0; se puede elegir cualquiera de las dos, pero conviene conservar los avisos de atribucion correspondientes.
- No hay informacion sobre longitud maxima de secuencia ni restricciones de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-eo-caenes_tiny
- Documentacion del motor Marian: https://marian-nmt.github.io/docs/
