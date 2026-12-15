# desert-ant-labs/clips

## Resumen

Clips es un modelo de selección y ranking de fragmentos de texto desarrollado por Desert Ant Labs, orientado a la creación automática de clips cortos y highlights a partir de transcripciones de audio o vídeo (pódcasts, entrevistas, reuniones). Recibe un guion con una frase por elemento y devuelve los momentos más destacados, ordenados de mejor a peor y sin solapamientos, listos para cortar en vídeos cortos. El modelo se ejecuta íntegramente en el dispositivo, sin subir datos a la nube.

Técnicamente es un sistema de dos funciones (selector y scorer) que comparten pesos en un único archivo Ant Kernels de 297 MB en int8. El selector lee frases en lotes de 16 con un grafo de 128 tokens de ancho, y el scorer evalúa cada clip candidato con un grafo de 256 tokens. La longitud de transcripción no está limitada: el modelo procesa frases por lotes, por lo que el coste crece linealmente con la duración del vídeo. El repositorio ocupa 1,2 GB e incluye el tokenizador Unigram.

Su relevancia radica en que traslada una tarea habitualmente resuelta con LLM en servidor (detección de highlights) a un modelo pequeño y cuantizado que corre en iPhone, macOS, Linux y Windows, con licencia source-available y soporte multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (sistema de dos funciones: selector de frases y scorer de clips candidatos; grafos de 128 y 256 tokens respectivamente) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | Sin límite de transcripción; selector en lotes de 16 frases, frases truncadas a 64 tokens; ventana de 128 tokens (selector) y 256 tokens (scorer) |
| Tipos de cuantizacion | int8 (weight-only) |
| Idiomas soportados | Multilingüe (corpus de evaluación mayoritariamente en alfabeto latino) |
| Licencia | desert-ant-labs-source-available (source-available, no open source) |
| Formato de pesos | Ant Kernels (`.antk`, int8); en Apple se compila a Core ML; tokenizador Unigram en binario compacto (`clip_tokenizer.bin`, 4 MB) |

## Arquitectura y entrenamiento

Clips no es un transformer generativo al uso, sino un pipeline de ranking de texto con dos funciones que comparten pesos. La función `select` recibe `ids`, `mask` y `disc` y devuelve `saliency`, `start_p` y `end_p`; la función `score` recibe `ids` y `mask` y devuelve una puntuación `score` entre 1 y 5. El selector construye clips candidatos alrededor de las `4 × limit` frases más salientes, y el scorer evalúa cada candidato de forma independiente. El resultado final es el conjunto de clips no solapados con mayor puntuación total, no necesariamente los primeros N de un ranking más largo.

El modelo se distribuye como un único archivo Ant Kernels de 297 MB en int8 que contiene ambas funciones con pesos compartidos para Apple, Linux y Windows x86_64. En plataformas Apple, el SDK Swift genera un paquete Core ML con dos funciones que comparten pesos. Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Selección de clips y highlights a partir de transcripciones de pódcasts, entrevistas y reuniones.
- Ranking de momentos por relevancia (puntuación 1-5) y percentil por vídeo.
- Garantía de no solapamiento entre clips devueltos.
- Control del número de clips mediante el parámetro `limit` (por defecto 10; `nil` lo ajusta automáticamente según la duración).
- Funcionamiento completamente en el dispositivo, sin envío de datos a la nube.
- Soporte multilingüe (evaluación sesgada a alfabeto latino).
- Integración con el modelo Title de Desert Ant Labs para generar títulos por clip.
- Ejecución multiplataforma: iOS, macOS, tvOS, visionOS, Linux y Windows.
- No es un modelo generativo: no produce texto, solo selecciona y puntúa fragmentos existentes.

## Casos de uso

- **Generación automática de highlights para pódcasts**: el modelo procesa la transcripción completa (sin límite de longitud; probado con 835 frases) y devuelve los momentos más destacados ordenados, que se cortan en vídeos cortos. Con un corte de percentil 0,8 se obtienen unos 5 clips por vídeo que cubren el 17 % del contenido.
- **Edición automática de reuniones**: con un corte de percentil 0,3 se generan unos 32 clips que cubren el 74 % del vídeo, útil para resúmenes extensos o auto-edición en herramientas internas.
- **Procesamiento de catálogos de contenido sin coste marginal**: al ejecutarse en local, recortar un catálogo histórico completo cuesta lo mismo que un solo vídeo, sin facturación por minuto de API.
- **Aplicaciones móviles de creación de clips en iOS**: el SDK Swift compila el modelo a Core ML y lo ejecuta con `.cpuAndNeuralEngine`; un vídeo de 25 minutos (404 frases) se procesa en 9,19 s en iPhone 17 Pro.
- **Pipelines de edición en escritorio (Linux/Windows)**: el archivo `.antk` funciona directamente en Linux y Windows x86_64, integrable en herramientas de postproducción locales.
- **Flujos con privacidad estricta**: entrevistas médicas, legales o internas donde no se permite subir transcripciones a servidores externos, ya que nada sale del dispositivo.
- **Preprocesado para generación de títulos**: combinado con el modelo Title, se obtienen tarjetas con título y metadatos (`start`, `end`, `score`, `sentenceIDs`, `estimatedDurationSec`, `percentile`) por clip.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, etc.) en la información disponible. Sí hay mediciones de latencia en dispositivo:

| Transcripción | iPhone 17 Pro | iPhone 15 Pro |
|---|---:|---:|
| 404 frases, 25 minutos de vídeo, 12 clips | 9,19 s | 10,22 s |
| 57 frases | 2,23 s | no disponible |
| Por candidato, solo encoder | 2,78 ms | 3,13 ms |

Medido en iPhone con lote de 16 y Core ML fijado a `.cpuAndNeuralEngine`. Las pasadas del scorer consumen entre el 60 % y el 85 % del tiempo de ejecución.

## Requisitos de hardware

- **VRAM/RAM estimada**: el build int8 weight-only alcanza un pico de 2136 MB residentes, medido sobre 6395 spans candidatos reales. Cabe en un móvil de gama alta, no en uno de gama media.
- **GPU recomendadas**: no hay requisitos de GPU dedicada; en Apple se ejecuta con Core ML sobre CPU y Neural Engine. En Linux y Windows x86_64 se usa el runtime de Ant Kernels.
- **Consumer GPU**: no aplica como requisito; el modelo está diseñado para ejecución en dispositivo (iPhone 15 Pro y 17 Pro medidos).
- **Opciones de despliegue**: SDK Swift de Desert Ant Labs (Core ML en Apple), runtime Ant Kernels en Linux y Windows x86_64. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 2,78-3,13 ms por candidato (encoder); 9,19 s para 12 clips sobre 25 minutos de vídeo en iPhone 17 Pro.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de selección de clips en dispositivo.

## Limitaciones y advertencias

- **Bordes de los clips**: los cortes pueden abrir con un pronombre cuyo referente estaba en la frase anterior, fusionar dos temas, cortar antes del remate o incluir una lectura de patrocinador.
- **Vídeos cortos**: una transcripción de dos minutos devuelve menos clips de los que cortaría un editor en servidor; con menos de tres frases devuelve una lista vacía.
- **El límite es un tope, no una cuota**: pedir 10 clips no garantiza recibir 10.
- **Sensibilidad a pequeños cambios de puntuación**: los spans candidatos alrededor de un mismo momento puntúan muy cerca, por lo que otro runtime, unidad de cómputo o cuantización devuelve un conjunto distinto pero comparable.
- **Escrituras no latinas poco probadas**: el corpus de evaluación es mayoritariamente en alfabeto latino.
- **La duración es un prior suave**: un clip puede salir más corto o más largo de lo típico en un Short.
- **Android necesita margen**: el pico de 2136 MB residentes no cabe en móviles de gama media.
- **Umbrales**: `Clip.score` (1-5) no está calibrado entre vídeos; hay que umbralizar por `percentile`. Un corte absoluto en 0,65 no devuelve nada en el 21 % de los vídeos y en 0,75 en la mitad; los percentiles 95 por vídeo van de 0,33 a 0,95.
- **Licencia**: source-available con restricciones; revisar los términos en https://license.desertant.com/ antes de uso comercial.
- **Riesgo de alucinación**: no aplica en el sentido generativo, pero la selección puede incluir contenido irrelevante o patrocinado por errores de puntuación.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/clips
- Pesos v0.2.1: https://huggingface.co/desert-ant-labs/clips/tree/v0.2.1
- Licencia: https://license.desertant.com/
- Repositorio SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Descargas y caché: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
- Modelo Title: https://desertant.com/docs/title/
