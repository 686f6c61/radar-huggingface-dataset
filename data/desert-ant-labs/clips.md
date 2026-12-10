# desert-ant-labs/clips

## Resumen

Clips es un modelo de selección y ranking de fragmentos de texto desarrollado por Desert Ant Labs, orientado a la extracción automática de momentos destacados en transcripciones de audio y vídeo (pódcasts, entrevistas, reuniones). A diferencia de los modelos generativos, Clips no produce texto nuevo: recibe una transcripción segmentada en frases y devuelve un conjunto de clips no solapados, ordenados de mejor a peor según su relevancia, listos para cortarse como vídeos cortos.

El modelo se distribuye en dos formatos compilados para inferencia en dispositivo: un paquete multifunción Core ML de 284 MB con cuantización int8 por canal para plataformas Apple (iOS, macOS, tvOS, visionOS), y dos grafos LiteRT/TFLite de 283 MB cada uno (selector y scorer) para Linux, Windows y Android. La arquitectura interna es un transformer de dos etapas con grafos de 128 y 256 tokens de ancho respectivamente, operando a un batch fijo de 16 frases.

Su relevancia actual reside en el despliegue completamente local: no se sube nada a la nube, el coste de procesar un catálogo entero de vídeos equivale al de procesar uno solo, y el rendimiento medido en iPhone 17 Pro es de 9,19 segundos para una transcripción de 404 frases (25 minutos de vídeo, 12 clips). La licencia es source-available propia (desert-ant-labs-source-available), no open source pura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de dos etapas (selector + scorer) con cuantizacion int8 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | sin limite de transcripcion; grafos de 128 tokens (selector) y 256 tokens (scorer), batch fijo de 16 frases; frases de mas de 64 tokens truncadas en el selector |
| Tipos de cuantizacion | int8 per-channel (Core ML), int8 weight-only (LiteRT) |
| Idiomas soportados | multilingue |
| Licencia | desert-ant-labs-source-available (source-available, no open source) |
| Formato de pesos | Core ML compilado (.mlmodelc), LiteRT/TFLite (.tflite), tokenizer Unigram binario (.bin), metadatos JSON |

## Arquitectura y entrenamiento

Clips implementa un pipeline de dos grafos. El primero, el selector, lee las frases en lotes de 16 con un grafo de 128 tokens de ancho y produce una puntuacion de saliencia por frase; el modelo construye clips candidatos alrededor de las `4 × limit` frases mas salientes. El segundo, el scorer, evalua cada clip candidato de forma independiente con un grafo de 256 tokens de ancho y devuelve una puntuacion de 1 a 5. La seleccion final resuelve el conjunto de clips no solapados con la mayor puntuacion total, lo que implica que el resultado con `limit: 10` no es necesariamente el de `limit: 14` recortado.

En plataformas Apple ambos grafos se empaquetan en un unico paquete Core ML multifuncion (`select` y `score`) que comparte los pesos una sola vez; en LiteRT no existe empaquetado equivalente y se distribuyen dos ficheros separados. La tokenizacion es Unigram, con un fichero binario compacto de 4 MB. Los pesos se descargan desde Hugging Face en el primer uso y se cachean. No se han publicado en la informacion disponible datos sobre el volumen de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Seleccion y ranking de fragmentos destacados en transcripciones de audio y video (podcasts, entrevistas, reuniones).
- Garantia de no solapamiento entre clips devueltos.
- Ranking por puntuacion con percentil por video, para umbralizar de forma robusta.
- Procesamiento de transcripciones sin limite de longitud: lectura por lotes de 16 frases y scoring independiente por candidato.
- Funcionamiento completamente en dispositivo, sin subida de datos a la nube.
- Soporte multilingue declarado.
- Integracion con el modelo Title del mismo autor para generar titulos por clip.
- API en Swift para plataformas Apple y binding de entradas para LiteRT en Linux y Windows.

## Casos de uso

- Extraccion de highlights de podcasts: se pasa la transcripcion completa (se han probado hasta 835 frases) y el modelo devuelve los momentos mas relevantes sin solapamiento, listos para publicar como clips cortos en redes.
- Clipping de entrevistas y reuniones: a partir de la transcripcion de una reunion, se generan automaticamente los fragmentos con mayor interes para actas o resumenes en video.
- Procesamiento de catalogos historicos: al ejecutarse en local, el coste de procesar un catalogo entero de episodios equivale al de procesar uno solo, sin coste marginal por minuto de audio.
- Aplicaciones iOS y macOS de edicion: integracion via Swift Package con el SDK de Desert Ant, con inferencia en Neural Engine y tiempos de 2,23 s para 57 frases en iPhone 17 Pro.
- Automatizacion en servidores Linux o Windows: los dos grafos LiteRT permiten ejecutar el pipeline en pipelines de backend sin GPU dedicada, con binding de entradas resuelto por el SDK.
- Generacion de tarjetas de contenido: combinado con el modelo Title, produce clips con titulo para publicacion directa.
- Filtrado por umbral de percentil: con corte en 0,8 se obtienen unas 5 clips por video cubriendo el 17 % del metraje (highlights); con corte en 0,3, unas 32 clips cubriendo el 74 % (resumen extenso).

## Benchmarks y rendimiento

Rendimiento medido por el autor en iPhone, batch 16, Core ML fijado a `.cpuAndNeuralEngine`:

| Transcripcion | iPhone 17 Pro | iPhone 15 Pro |
|---|---:|---:|
| 404 frases, 25 min de video, 12 clips | 9,19 s | 10,22 s |
| 57 frases | 2,23 s | no disponible |
| Por candidato, solo encoder | 2,78 ms | 3,13 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que Clips no es un modelo generativo sino un ranker especializado.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo pesa 284 MB (Core ML) o 566 MB en total (dos ficheros LiteRT de 283 MB).
- Plataformas soportadas: iOS, macOS, tvOS, visionOS (Core ML), Linux, Windows y Android (LiteRT).
- Cabe en cualquier dispositivo consumer moderno: el rendimiento medido en iPhone 15 Pro y iPhone 17 Pro confirma viabilidad en movil.
- Despliegue: Core ML en Apple con `MLModelConfiguration.functionName` para seleccionar `select` o `score`; LiteRT en el resto de plataformas.
- Latencia: 2,78 ms por candidato (solo encoder) en iPhone 17 Pro; las pasadas del scorer consumen entre el 60 % y el 85 % del tiempo de ejecucion total.
- Throughput: no disponible de forma agregada; depende del numero de frases y del parametro `limit`, que controla cuantos candidatos se evaluan.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de seleccion de clips on-device con las mismas caracteristicas de empaquetado (Core ML multifuncion y LiteRT) y licencia source-available.

## Limitaciones y advertencias

- La licencia desert-ant-labs-source-available no es open source; es necesario revisar los terminos en el enlace de licencia antes de un uso comercial.
- `Clip.score` va de 1 a 5 y no esta calibrado entre videos: umbralizar por valor absoluto es fragil (un corte en 0,65 no devuelve nada en el 21 % de los videos y en 0,75 en la mitad). Debe umbralizarse por `percentile`.
- Los percentiles del percentil 95 por video varian entre 0,33 y 0,95, lo que exige ajuste por video.
- Con transcripciones de menos de tres frases el modelo devuelve una lista vacia.
- Las frases de mas de 64 tokens se truncan antes de llegar al selector, lo que puede perder informacion en segmentaciones largas.
- El resultado depende del parametro `limit`: el conjunto optimo de 10 clips no es el de 14 clips con cuatro eliminados.
- En LiteRT, si se alimentan las entradas `ids` y `mask` en orden incorrecto, el grafo devuelve numeros finitos y plausibles pero el pipeline construye un pool erroneo de forma silenciosa; es imprescindible usar `clips_meta.json` o el binding del SDK.
- En Core ML, si no se fija `functionName`, el paquete carga la funcion por defecto sin error y ambas mitades del pipeline ejecutan el selector.
- No se han publicado datos sobre sesgos, composicion del dataset de entrenamiento ni evaluacion de alucinacion (el modelo no genera texto, por lo que el riesgo de alucinacion se limita a la seleccion de fragmentos irrelevantes).
- El modelo no genera titulos por si mismo; requiere el modelo Title del mismo autor.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/clips
- Pesos v0.1.0: https://huggingface.co/desert-ant-labs/clips/tree/v0.1.0
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentacion fuente del modelo: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/clips.md
- Documentacion del modelo Title: https://desertant.com/docs/title/
- Descargas y cache de modelos: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
