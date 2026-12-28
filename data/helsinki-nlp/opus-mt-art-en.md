# Helsinki-NLP/opus-mt-art-en

## Resumen

`Helsinki-NLP/opus-mt-art-en` es un modelo de traducción automática neuronal del proyecto OPUS-MT, desarrollado por el grupo de investigación de la Universidad de Helsinki (Helsinki-NLP). Su tarea es traducir desde un conjunto heterogéneo de lenguas artificiales (esperanto, ido, interlingua, volapük, lojban, klingon, entre otras) hacia el inglés.

Forma parte de la colección Tatoeba-Challenge, con entrenamiento fechado el 31 de julio de 2020 y portado a la librería `transformers` en agosto de 2020. La arquitectura es un transformer seq2seq de tipo Marian, con normalización previa y tokenización mediante SentencePiece (vocabulario de 32k). Es un modelo multilingüe en el lado fuente (varias lenguas artificiales comparten el codificador) y monolingüe en el lado destino (inglés).

Su relevancia es acotada pero específica: cubre un par de traducción poco común dentro de la matriz OPUS-MT y sirve como referencia para tareas de traducción de lenguas construidas y de bajos recursos. Los resultados de benchmarks disponibles muestran un rendimiento muy desigual entre subidiomas, con el esperanto como única lengua artificial con calidad aprovechable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (Marian) |
| Parametros totales | No disponible (repo de 0,9 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados por el autor; la familia Marian suele exportarse a FP32/FP16/INT8 vía cuantización de `transformers` |
| Idiomas soportados | Fuente: lenguas artificiales (`art`: eo, io, ile, ina, ido, jbo, tlh y otras); destino: inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch / TensorFlow (`transformers`); repo también distribuye ZIP de pesos originales OPUS |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder estándar sin mecanismos experimentales (no MoE, no decodificación especulativa, no atención lineal). El preprocesado incluye normalización y tokenización con SentencePiece compartido de 32k tokens (spm32k). El codificador es multilingüe para todas las lenguas artificiales incluidas en el grupo `art`; el decodificador genera inglés.

Los datos provienen del corpus Tatoeba y de la traducción paralela usada en el benchmark Tatoeba-Challenge. El peso original corresponde al lote `opus2m-2020-07-31`, con fecha de entrenamiento 31 de julio de 2020. No la model card no detalla número de tokens de entrenamiento ni si hubo RLHF/DPO (en la familia OPUS-MT no se emplean). La composición del dataset es la del paquete OPUS-Tatoeba para el par art-eng.

## Capacidades

- Traducción automática de lenguas artificiales a inglés: esperanto, ido, interlingua, volapük, lojban, klingon, lojban, novial, lingua franca nova, quenya, entre otras.
- Generación de texto en inglés a partir del codificador compartido multilingüe.
- Compatibilidad directa con `transformers` (`MarianMTModel`) y pipeline `translation`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible` en tags).
- No soporta tool calling, agentes, modo razonamiento, visión ni audio.
- Soporte multilingüe únicamente en el lado fuente; el destino es exclusivamente inglés.

## Casos de uso

- Normalización y catalogación de corpus de lenguas construidas: traducir muestras de esperanto, ido o volapük a inglés para anotación en bases de datos lingüísticas.
- Investigación en traducción de bajos recursos: usar el par como línea base en estudios sobre lenguas artificiales y su transferencia a lenguas naturales de bajos recursos.
- Limpieza de datasets de Tatoeba: convertir automáticamente pares art-eng en inglés para revisión humana antes de publicar.
- Herramientas educativas de idiomas construidos: prototipar interfaces que muestren al usuario una traducción aproximada al inglés de frases en esperanto o ido.
- Soporte a proyectos comunitarios (Wikipedia en esperanto, foros en volapük): traducción auxiliar no crítica para moderación o búsqueda semántica.
- Traducción de consultas en sistemas de búsqueda sobre corpus históricos de lenguas artificiales hacia un pivote inglés, aprovechando que el modelo es liviano y desplegable en CPU.

## Benchmarks y rendimiento

Resultados publicados por el autor en Tatoeba-test (BLEU / chr-F):

| Test set | BLEU | chr-F |
|---|---|---|
| Tatoeba-test.epo-eng | 34,6 | 0,530 |
| Tatoeba-test.ido-eng | 12,7 | 0,310 |
| Tatoeba-test.ina-eng | 5,8 | 0,254 |
| Tatoeba-test.nov-eng | 5,1 | 0,215 |
| Tatoeba-test.ile-eng | 4,6 | 0,218 |
| Tatoeba-test.lfn-eng | 1,8 | 0,172 |
| Tatoeba-test.dws-eng | 1,6 | 0,076 |
| Tatoeba-test.tzl-eng | 1,4 | 0,109 |
| Tatoeba-test.afh-eng | 1,2 | 0,099 |
| Tatoeba-test.sjn-eng | 0,9 | 0,090 |
| Tatoeba-test.ldn-eng | 0,7 | 0,083 |
| Tatoeba-test.qya-eng | 0,7 | 0,113 |
| Tatoeba-test.vol-eng | 0,5 | 0,115 |
| Tatoeba-test.avk-eng | 0,4 | 0,105 |
| Tatoeba-test.jbo-eng | 0,2 | 0,115 |
| Tatoeba-test.tlh-eng | 0,2 | 0,124 |
| Tatoeba-test.multi.eng (agregado) | 11,6 | 0,287 |

El agregado `multi.eng` (BLEU 11,6, chr-F 0,287, longitud de referencia 73.037) es el dato de referencia general del modelo. Solo el esperanto alcanza calidad utilizable en traducción libre; el resto de lenguas artificiales está muy por debajo de BLEU 10.

## Requisitos de hardware

- Repo de 0,9 GB (incluye pesos PyTorch y TensorFlow); pesos FP32 de Marian suelen ocupar en el orden de varios cientos de MB.
- Inferencia en CPU viable: la familia OPUS-MT se ejecuta razonablemente en CPU para uso individual.
- GPU consumer (GTX 1060, RTX 2060/3060/4090) de sobra para inferencia y lote moderado.
- A100/H100 solo justificables para procesar lotes masivos o como parte de pipelines de traducción a gran escala.
- Despliegue: `transformers` (pipeline `translation`), `MarianMTModel`; exportación a ONNX o a `llama.cpp` no aplica directamente porque es un transformer seq2seq (requiere backend compatible con Marian).
- Throughput y latencia concretos: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Fuente→destino | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|
| Helsinki-NLP/opus-mt-art-en (este) | art→en (eo, io, ile, ina, ido, jbo, tlh, ...) | Marian transformer, spm32k | Apache-2.0 | HF / OPUS |
| Helsinki-NLP/opus-mt-eo-en | eo→en | Marian transformer | Apache-2.0 | HF / OPUS |
| Helsinki-NLP/opus-mt-mul-en | multi→en | Marian transformer | Apache-2.0 | HF / OPUS |

Comparación de alternativas del mismo autor dentro de la matriz OPUS-MT. No se conocen modelos de referencia publicado para el par art→en fuera de la familia OPUS; otras alternativas (NLLB-200 de Meta) no cubren lenguas artificiales de forma fiable y no están en la información proporcionada. No disponible comparativa cuantitativa con modelos externos.

## Limitaciones y advertencias

- Calidad muy desigual: solo el esperanto tiene BLEU aprovechable (>30); la mayoría de lenguas artificiales están por debajo de 5 BLEU y no son aptas para producción.
- Sesgos: los datos de entrenamiento vienen de Tatoeba, con dominios y estilos limitados (frases cortas, registros coloquiales); el modelo puede degradarse con frases largas o vocabulario técnico.
- Riesgo de alucinación: aunque el modelo es seq2seq y no genera texto libre, puede producir traducciones gramaticalmente plausibles pero semánticamente erróneas en lenguas con pocos datos (jbo, tlh, avk).
- La tokenización SentencePiece spm32k se comparte en el codificador para todas las lenguas artificiales; mezclar lenguas en la misma frase puede confundir al modelo.
- Licencia Apache-2.0 permite uso comercial, pero la calidad no garantiza fiabilidad en entornos de producción sin validación humana.
- Fecha de entrenamiento antigua (2020): puede tener peor rendimiento que modelos OPUS-MT posteriores con más datos.
- No cubre otros pares de traducción: no traduce hacia lenguas artificiales ni entre dos lenguas artificiales sin pivotar a través de inglés.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-art-en
- README del modelo en Tatoeba-Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/art-eng/README.md
- Pesos originales (OPUS): https://object.pouta.csc.fi/Tatoeba-MT-models/art-eng/opus2m-2020-07-31.zip
- Test set: https://object.pouta.csc.fi/Tatoeba-MT-models/art-eng/opus2m-2020-07-31.test.txt
- Puntuaciones de evaluación: https://object.pouta.csc.fi/Tatoeba-MT-models/art-eng/opus2m-2020-07-31.eval.txt
- Artículo OPUS-MT (LREC / Springer): https://doi.org/10.1007/s10579-023-09704-w
- Repositorio Tatoeba-Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
