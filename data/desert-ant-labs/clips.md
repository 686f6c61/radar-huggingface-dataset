# desert-ant-labs/clips

## Resumen

Clips es un modelo de ranking de texto desarrollado por Desert Ant Labs, diseñado específicamente para la selección de momentos destacados en transcripciones de vídeo y audio (pódcasts, entrevistas, reuniones). Recibe una transcripción dividida en frases y devuelve un conjunto de clips no solapados, ordenados de mejor a peor puntuación, listos para cortarse como vídeos cortos. El modelo se ejecuta íntegramente en el dispositivo, sin subir contenido a servidores, lo que permite procesar catálogos completos con el mismo coste que un único vídeo.

La arquitectura combina dos funciones empaquetadas en un único fichero de pesos de 297 MB en formato Ant Kernels con cuantización int8: un selector que lee las frases en lotes de 16 y produce puntuaciones de saliencia y probabilidades de inicio y fin, y un scorer que evalúa cada clip candidato de forma individual. El selector opera con una ventana de 128 tokens y el scorer con 256, ambos con batch fijo de 16 frases. El modelo es multilingüe y se distribuye con licencia source-available propia de Desert Ant Labs.

Su relevancia radica en que resuelve una tarea de edición de vídeo que tradicionalmente requiere modelos grandes en servidor: la detección de momentos destacados en transcripciones largas (hasta 835 frases en las pruebas del autor) con latencias de segundos en hardware móvil Apple.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (dos funciones: selector y scorer, grafos de 128 y 256 tokens) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Sin límite en la transcripción; ventana del selector de 128 tokens, del scorer de 256 tokens; frases de más de 64 tokens se truncan antes del selector |
| Tipos de cuantización | int8 (weight-only) |
| Idiomas soportados | Multilingüe (corpus de evaluación mayoritariamente en alfabeto latino) |
| Licencia | desert-ant-labs-source-available |
| Formato de pesos | Ant Kernels (`.antk`, int8, 297 MB) y tokenizador Unigram binario (`clip_tokenizer.bin`, 4 MB); en Apple se compila a Core ML |

## Arquitectura y entrenamiento

El modelo se organiza en dos funciones que comparten pesos dentro de un único fichero `ant/clips.antk` de 297 MB en int8. La función `select` recibe `ids`, `mask` y `disc` y devuelve `saliency`, `start_p` y `end_p`; procesa las frases en lotes de 16 y tiene un grafo de 128 tokens de ancho. La función `score` recibe `ids` y `mask` y devuelve `score`; evalúa cada clip candidato de forma aislada con un grafo de 256 tokens de ancho. Las frases de más de 64 tokens se truncan antes de llegar al selector. El tokenizador es Unigram y se distribuye en un formato binario compacto de 4 MB.

El proceso de selección construye clips candidatos alrededor de las `4 × limit` frases más salientes, de modo que un `limit` menor implica menos pasadas del scorer (que consumen entre el 60 % y el 85 % del tiempo de ejecución). El resultado es el conjunto de clips no solapados con mayor puntuación total, por lo que el resultado con `limit: 10` no es necesariamente el prefijo del resultado con `limit: 14`. No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Selección de clips destacados a partir de transcripciones: devuelve texto, inicio, fin, puntuación, identificadores de frases abarcadas, duración estimada y percentil.
- Garantía de no solapamiento entre los clips devueltos y ordenación de mejor a peor puntuación.
- Procesamiento de transcripciones sin límite de longitud: el selector lee en lotes de 16 frases y el scorer evalúa cada candidato por separado.
- Ejecución en el dispositivo (on-device) en iOS, macOS, tvOS, visionOS, Linux y Windows; en Apple se compila a Core ML mediante el SDK de Swift.
- Control del esfuerzo de cómputo mediante el parámetro `limit` (por defecto 10; `nil` calcula el límite a partir de la duración).
- Soporte multilingüe declarado, aunque con evaluación sesgada hacia alfabeto latino.
- No genera títulos para los clips: para ello debe combinarse con el modelo Title de Desert Ant Labs.
- No es un modelo generativo de texto ni un modelo de visión; su pipeline es `text-ranking`.

## Casos de uso

- Creación automática de clips para redes sociales a partir de pódcasts: se pasa la transcripción completa y el modelo devuelve los momentos no solapados mejor puntuados, listos para cortar; con un corte de percentil 0,8 se obtienen de media 5 clips que cubren el 17 % del vídeo.
- Edición automática de vídeos largos: con un corte de percentil 0,3 el modelo devuelve de media 32,1 clips que cubren el 74 % del vídeo, adecuado para generar un montaje automático sin intervención manual.
- Procesamiento de reuniones y entrevistas en dispositivos móviles: al ejecutarse en el dispositivo con Core ML, permite extraer resúmenes en vídeo de reuniones sin enviar audio ni transcripciones a la nube, lo que es relevante por privacidad y coste.
- Indexación de catálogos de audio o vídeo: como el coste de procesar un catálogo completo equivale al de procesar un solo vídeo (todo ocurre localmente), es viable aplicar Clips a archivos históricos de pódcasts para localizar momentos reutilizables.
- Integración en pipelines de edición con títulos: combinando Clips con el modelo Title se obtienen tarjetas de clip con título indexadas de forma alineada con los momentos devueltos.
- Filtrado previo en herramientas de curación de contenido: usar el percentil (no la puntuación absoluta) como umbral permite ajustar la agresividad del corte por vídeo, ya que los percentiles del 95 por vídeo varían entre 0,33 y 0,95.
- Aplicaciones de accesibilidad o resumen en vídeo: generar clips cortos de los momentos más relevantes de una transcripción larga para consumo rápido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones de latencia en iPhone con Core ML fijado a `.cpuAndNeuralEngine` y batch 16:

| Transcripción | iPhone 17 Pro | iPhone 15 Pro |
|---|---:|---:|
| 404 frases, 25 minutos de vídeo, 12 clips | 9,19 s | 10,22 s |
| 57 frases | 2,23 s | no disponible |
| Por candidato (solo encoder) | 2,78 ms | 3,13 ms |

La transcripción más larga probada por el autor es un pódcast de 835 frases.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el build int8 weight-only alcanza un pico de 2136 MB residentes, medido sobre 6395 spans candidatos reales. Cabe en un teléfono de gama alta, no en uno de gama media.
- GPU recomendadas: no se especifican GPU de escritorio; en Apple se usa Core ML con `.cpuAndNeuralEngine` (CPU y Neural Engine).
- Cabe en GPU de consumo: no hay datos para GPU de consumo; el despliegue objetivo son dispositivos Apple (iPhone 17 Pro, iPhone 15 Pro) y plataformas Linux/Windows con el runtime Ant Kernels.
- Opciones de despliegue: SDK de Swift de `desert-ant-core` (versión 7.0.1 o superior) que descarga los pesos de Hugging Face y los cachea; en Apple compila un programa Core ML con dos funciones que comparten pesos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 9,19 s para 404 frases y 12 clips en iPhone 17 Pro; 2,78 ms por candidato en el encoder. El scorer consume entre el 60 % y el 85 % del tiempo de ejecución.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Clips es un modelo de ranking de texto especializado en selección de clips, con pipeline `text-ranking` y ejecución on-device, y no se han identificado alternativas equivalentes en la información disponible.

## Limitaciones y advertencias

- Los bordes de los clips son el punto débil: un clip puede empezar en un pronombre cuyo referente estaba en la frase anterior, fusionar dos temas en uno, cortar antes del desenlace o incluir una lectura de patrocinador.
- Los vídeos cortos devuelven pocos clips: una transcripción de dos minutos produce menos clips que un editor en servidor, y una transcripción de menos de tres frases devuelve una lista vacía.
- El límite de clips es un tope, no una cuota: pedir 10 no garantiza recibir 10.
- La selección es sensible a pequeños cambios de puntuación: distintos runtimes, unidades de cómputo o cuantizaciones devuelven conjuntos diferentes pero comparables.
- Los alfabetos no latinos están poco probados: el corpus de evaluación es mayoritariamente latino.
- La duración es un prior suave: un clip puede salir más corto o más largo que un Short típico.
- La puntuación `Clip.score` va de 1 a 5 y no está calibrada entre vídeos; debe umbralizarse por percentil. Un corte absoluto en 0,65 no devuelve nada en el 21 % de los vídeos y en 0,75 en la mitad; los percentiles 95 por vídeo varían entre 0,33 y 0,95.
- Android necesita margen: el build int8 weight-only alcanza 2136 MB residentes, lo que cabe en un teléfono de gama alta pero no en uno de gama media.
- Restricciones de licencia: licencia source-available propia de Desert Ant Labs (`desert-ant-labs-source-available`), con enlace a https://license.desertant.com/; deben revisarse los términos antes de uso comercial.
- El modelo no genera títulos para los clips; requiere el modelo Title para esa función.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/clips
- Pesos v0.2.1: https://huggingface.co/desert-ant-labs/clips/tree/v0.2.1
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentación del modelo Title: https://desertant.com/docs/title/
- Requisitos de Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Descargas y caché de modelos: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
