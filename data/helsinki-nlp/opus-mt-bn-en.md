# Helsinki-NLP/opus-mt-bn-en

## Resumen

Helsinki-NLP/opus-mt-bn-en es un modelo de traducción automática neuronal del proyecto OPUS-MT, desarrollado por el grupo de investigación en NLP de la Universidad de Helsinki. Traduce texto en bengalí (bn) a inglés (en) y se distribuye a través de Hugging Face dentro de la colección Tatoeba-Challenge, con fecha de publicación original en junio de 2020 y subida al repositorio en marzo de 2022.

El modelo emplea una arquitectura transformer-align (seq2seq encoder-decoder con alineamiento de atención) con preprocesado de normalización y tokenización SentencePiece de 32.000 tokens (spm32k) tanto en origen como en destino. Es un modelo bilingüe y unidireccional, pensado para integrarse en pipelines de traducción mediante la librería Transformers con la tarea text2text-generation.

Su relevancia radica en que ofrece una alternativa ligera, de licencia Apache 2.0 y con pesos abiertos para el par bengalí-inglés, un idioma con relativamente pocos recursos en comparación con los pares europeos. En el conjunto de evaluación Tatoeba alcanza 49,7 BLEU y 0,641 chrF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer-align (seq2seq encoder-decoder, Marian) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de traducción por frases; sin ventana larga documentada) |
| Tipos de cuantización | no disponible en la model card (pesos compatibles con cuantización estándar de PyTorch/Transformers) |
| Idiomas soportados | bengalí (bn) → inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors / PyTorch (librería transformers); también disponible en TensorFlow; pesos originales en opus-2020-06-17.zip |

## Arquitectura y entrenamiento

El modelo es un transformer-align, es decir, un transformer seq2seq con mecanismo de atención con alineamiento, característico de la familia Marian. El preprocesado incluye normalización y SentencePiece (spm32k, spm32k): un vocabulario de 32.000 tokens compartido conceptualmente entre origen y destino. El modelo es estrictamente bilingüe y unidireccional (ben → eng), con `src_multilingual: False` y `tgt_multilingual: False`.

El entrenamiento se realizó en el marco del proyecto Tatoeba-Challenge de Helsinki-NLP, con datos de OPUS, y los pesos originales se publicaron el 17 de junio de 2020. No se indica en la model card el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de técnicas de RLHF o DPO. El modelo se portó a Hugging Face el 21 de agosto de 2020 (port_machine: brutasse).

## Capacidades

- Traducción de texto de bengalí a inglés a nivel de frase y párrafo corto.
- Generación condicionada texto-a-texto (text2text-generation) compatible con la API de Transformers.
- Preprocesado integrado mediante SentencePiece (spm32k).
- Uso con los endpoints de Hugging Face (tag `endpoints_compatible`).
- Capacidad multilingüe limitada: únicamente el par bn→en; no admite otras direcciones ni idiomas adicionales.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Traducción de contenido web en bengalí: integrar el modelo en un pipeline que reciba artículos o páginas en bengalí y produzca versiones en inglés, útil para medios de comunicación y agregadores.
- Localización de documentación técnica: traducir manuales y fichas de producto redactados en bengalí hacia inglés para su publicación en plataformas internacionales.
- Atención al cliente: preprocesar consultas de usuarios en bengalí traduciéndolas al inglés antes de pasarlas a un sistema de clasificación o a un modelo conversacional mayor, mediante una llamada a la API de Transformers.
- Subtitulado y transcripción: traducir transcripciones en bengalí (procedentes de ASR) al inglés como paso intermedio en una cadena de generación de subtítulos.
- Investigación en traducción automática: usar el modelo como línea base bilingüe bn→en para comparar con sistemas más recientes en experimentos académicos.
- Enriquecimiento de datasets multilingües: generar pares bn-en para entrenar o evaluar modelos de recuperación, clasificación o traducción en proyectos de NLP para idiomas de bajos recursos.
- Moderación de contenido: traducir automáticamente comentarios en bengalí a inglés para aplicar clasificadores de toxicidad entrenados en inglés.

## Benchmarks y rendimiento

| Testset | BLEU | chr-F |
|---|---|---|
| Tatoeba-test.ben.eng | 49,7 | 0,641 |

Datos adicionales de la model card: brevity_penalty 0,976; ref_len 13.978. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; el tamaño del repositorio es de 0,9 GB, lo que sugiere que el modelo cabe holgadamente en GPU de consumo (estimación orientativa, no confirmada por datos publicados).
- GPU recomendadas: no disponibles de forma explícita; por tamaño del repo, cabría en GPUs consumer como RTX 3060/4090 y en A100/H100 sin restricciones.
- Opciones de despliegue: inferencia directa con Transformers (PyTorch o TensorFlow); compatible con los endpoints de Hugging Face; también puede usarse con bibliotecas de inferencia estándar compatibles con Marian/Transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Helsinki-NLP/opus-mt-bn-en | bn → en | no disponible | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-en-bn | en → bn | no disponible | Apache 2.0 | Hugging Face |
| otros modelos OPUS-MT bengalí | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de comparativas cuantitativas con modelos de terceros en el par bn→en.

## Limitaciones y advertencias

- Modelo unidireccional (bn → en); no traduce en sentido inverso ni pares distintos.
- Solo admite dos idiomas, bengalí e inglés.
- No hay documentación sobre sesgos, calidad de dominio (legal, médico, técnico) ni riesgos de alucinación específicos.
- Longitud de contexto no documentada; es razonable esperar limitaciones con frases muy largas o documentos completos, aunque no hay datos oficiales.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de los términos de la licencia.
- El modelo data de 2020 y no incorpora técnicas recientes de entrenamiento (RLHF/DPO no documentados).
- La calidad de traducción puede degradarse fuera de los dominios representados en OPUS/Tatoeba.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-bn-en
- README Tatoeba-Challenge ben-eng: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/ben-eng/README.md
- Pesos originales: https://object.pouta.csc.fi/Tatoeba-MT-models/ben-eng/opus-2020-06-17.zip
- Test set translations: https://object.pouta.csc.fi/Tatoeba-MT-models/ben-eng/opus-2020-06-17.test.txt
- Test set scores: https://object.pouta.csc.fi/Tatoeba-MT-models/ben-eng/opus-2020-06-17.eval.txt
- Artículo OPUS-MT: https://doi.org/10.1007/s10579-023-09704-w
