# desert-ant-labs/clips

## Resumen

Clips es un modelo de selección y ranking de fragmentos de vídeo desarrollado por Desert Ant Labs. Su función es recibir una transcripción (una frase por elemento, en orden de locución) y devolver los momentos más destacados de un vídeo hablado —pódcast, entrevista o reunión— ordenados de mejor a peor y sin solaparse entre sí. El resultado es directamente utilizable para cortar clips cortos sin necesidad de subir contenido a la nube: todo el procesamiento ocurre en el dispositivo.

El modelo se distribuye en formato compilado para Apple (Core ML, int8 por canal, 284 MB como paquete multifunción) y en dos ficheros LiteRT/TFLite (int8 weight-only, 283 MB cada uno) para Android, Linux y Windows. Internamente consta de dos grafos: un selector que lee frases en lotes de 16 y un scorer que puntúa cada clip candidato de forma individual. La arquitectura concreta de red no se detalla en la información disponible.

Su relevancia actual radica en el despliegue on-device: no requiere GPU de servidor ni conexión, escala a transcripciones largas (el autor reporta una transcripción de 835 frases) y el coste de procesar un catálogo completo es el mismo que el de un solo vídeo. La licencia es source-available propietaria, no open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de dos grafos (selector y scorer); arquitectura interna no detallada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Sin límite de longitud de transcripción; selector con ancho de 128 tokens, scorer con ancho de 256 tokens, lote fijo de 16 frases; frases de más de 64 tokens se truncan en el selector |
| Tipos de cuantizacion | int8 per-channel (Core ML); int8 weight-only (LiteRT) |
| Idiomas soportados | Multilingüe (sin lista de idiomas detallada) |
| Licencia | desert-ant-labs-source-available (propietaria, source-available) |
| Formato de pesos | Core ML compilado (.mlmodelc), LiteRT/TFLite (.tflite), tokenizador Unigram binario (.bin), metadatos JSON |
| Tamano | 284 MB (Core ML empaquetado); 2 x 283 MB (LiteRT) + 4 MB tokenizador |
| Plataformas | iOS, macOS, tvOS, visionOS, Linux, Windows |
| Pipeline | text-ranking |

## Arquitectura y entrenamiento

Clips se compone de dos grafos encadenados. El selector procesa las frases de la transcripción en lotes de 16, con un ancho de 128 tokens, y produce una puntuación de saliencia por frase junto con probabilidades de inicio y fin (`start_p`, `end_p`). El scorer evalúa cada clip candidato de forma independiente con un ancho de 256 tokens y devuelve una puntuación de 1 a 5. El pipeline construye los candidatos alrededor de las `4 × limit` frases más salientes, de modo que el parámetro `limit` controla tanto el número de clips devueltos como el coste computacional. Las pasadas del scorer consumen entre el 60 % y el 85 % del tiempo de ejecución.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El tokenizador es de tipo Unigram y se distribuye en un formato binario compacto de 4 MB. En Apple, ambos grafos comparten pesos dentro de un único paquete Core ML; en LiteRT, al no existir empaquetado equivalente, se distribuyen como dos ficheros separados.

## Capacidades

- Selección de momentos destacados a partir de transcripciones: devuelve clips no solapados, ordenados por puntuación.
- Ranking con puntuación de 1 a 5 por clip y percentil por vídeo para umbralización relativa.
- Metadatos por clip: texto, marcas de inicio y fin, identificadores de frases abarcadas y duración estimada.
- Procesamiento de transcripciones de longitud arbitraria mediante lectura por lotes.
- Funcionamiento completamente on-device, sin subida de contenido.
- Soporte multilingüe declarado.
- Integración con un modelo complementario (Title) para generar títulos de los clips.
- No incluye tool calling, agentes ni capacidades de visión o audio directas: opera exclusivamente sobre texto transcrito.

## Casos de uso

- Producción de clips para pódcasts: se pasa la transcripción completa y el modelo devuelve los mejores momentos para cortar, con umbral de percentil 0.8 se obtienen unas 5 piezas por vídeo que cubren el 17 % de la duración, adecuado para destacados.
- Reuniones y actas resumidas en vídeo: con un umbral de percentil 0.3 se generan unas 32 piezas que cubren el 74 % del contenido, útil para localizar segmentos relevantes sin revisar la grabación entera.
- Edición en movilidad: al ejecutarse en iPhone (9,19 s para 404 frases y 25 minutos de vídeo en un iPhone 17 Pro), permite previsualizar y seleccionar clips en el propio dispositivo sin infraestructura de servidor.
- Procesamiento por lotes de catálogos: al no subir nada a la nube, recortar un archivo histórico completo tiene el mismo coste marginal que un solo vídeo, lo que lo hace adecuado para digitalizar fondos de entrevistas.
- Aplicaciones de escritorio en Linux y Windows: mediante los ficheros LiteRT se puede integrar en herramientas de edición o pipelines de postproducción locales.
- Generación automática de tarjetas sociales: combinado con el modelo Title, se obtienen clips con título para publicar en redes sin intervención manual.
- Filtrado previo en plataformas de contenido: seleccionar candidatos antes de un paso de revisión humana, reduciendo el volumen de vídeo que un editor debe visionar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí reporta métricas de latencia en dispositivo:

| Transcripción | iPhone 17 Pro | iPhone 15 Pro |
|---|---:|---:|
| 404 frases, 25 min de vídeo, 12 clips | 9,19 s | 10,22 s |
| 57 frases | 2,23 s | no disponible |
| Por candidato, solo encoder | 2,78 ms | 3,13 ms |

Medido en iPhone con lote de 16 y Core ML fijado a `.cpuAndNeuralEngine`. La transcripción más larga probada por el autor es de 835 frases.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo está diseñado para ejecución en CPU y Neural Engine. El paquete Core ML ocupa 284 MB en disco y los ficheros LiteRT 283 MB cada uno.
- GPU recomendadas: no requiere GPU dedicada; en Apple se apoya en el Neural Engine y en CPU. No se documentan requisitos para GPU de servidor (A100, H100, RTX 4090).
- GPU de consumo: irrelevante para el diseño del modelo; el objetivo es ejecución en dispositivo móvil y de escritorio.
- Opciones de despliegue: SDK propio de Desert Ant Labs (Swift Package, versión 6.0.1 o superior), Core ML en plataformas Apple y LiteRT en Android, Linux y Windows. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: según la tabla anterior, entre 2,23 s y 10,22 s por transcripción en iPhone; 2,78-3,13 ms por candidato en la fase de encoder.
- Los pesos se descargan desde Hugging Face en el primer uso y se cachean localmente.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de selección de clips on-device en la documentación proporcionada. Los modelos habituales de ranking de texto (rerankers tipo cross-encoder) no cubren la misma tarea ni el mismo formato de salida (clips no solapados con marcas temporales), por lo que la comparación directa no está disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Clips (Desert Ant Labs) | no disponible | sin límite de transcripción | source-available propietaria | Hugging Face + SDK |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La puntuación `Clip.score` (1 a 5) no está calibrada entre vídeos: un corte absoluto en 0.65 no devuelve nada en el 21 % de los vídeos y en 0.75 falla en la mitad. Debe umbralizarse sobre `percentile`, cuyos valores por vídeo oscilan entre 0.33 y 0.95 en el percentil 95.
- El resultado con `limit: 10` no es el prefijo del resultado con `limit: 14`: el modelo devuelve el conjunto no solapado de mayor puntuación total, por lo que cambiar el límite altera la selección.
- Con transcripciones de menos de tres frases devuelve una lista vacía.
- Las frases de más de 64 tokens se truncan antes del selector, lo que puede degradar la selección en transcripciones con frases muy largas.
- En LiteRT, si se alimentan `ids` y `mask` en orden incorrecto, el grafo devuelve números finitos y aparentemente plausibles pero el pipeline construye un pool erróneo; es imprescindible respetar el orden indicado en `clips_meta.json`.
- En Core ML, si no se configura `MLModelConfiguration.functionName` con `select` o `score`, se carga la función por defecto sin error y ambas mitades del pipeline ejecutan el selector.
- No genera títulos: requiere el modelo Title para esa función.
- Licencia propietaria source-available: es necesario revisar los términos en el enlace de licencia antes de un uso comercial.
- No se documentan sesgos, tasas de alucinación ni cobertura idiomática concreta; el etiquetado "multilingual" no viene acompañado de lista de idiomas ni de evaluaciones por idioma.
- El modelo opera sobre transcripciones ya existentes; la calidad del resultado depende de la calidad de la transcripción de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/clips
- Pesos v0.1.0: https://huggingface.co/desert-ant-labs/clips/tree/v0.1.0
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentación del modelo Clips: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/clips.md
- Documentación del modelo Title: https://desertant.com/docs/title/
- Requisitos del SDK en Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Descargas y caché de modelos: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
