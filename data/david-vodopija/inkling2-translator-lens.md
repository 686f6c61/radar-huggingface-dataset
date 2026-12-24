# david-vodopija/inkling2-translator-lens

## Resumen

inkling2-translator-lens es un repositorio de pesos publicado por el usuario david-vodopija en Hugging Face que contiene varias piezas auxiliares (traductores de activaciones, clasificadores lineales y una pequeña red de colores) diseñadas para leer las activaciones internas del modelo `thinkingmachines/Inkling-2-Mini`. NO se trata de un modelo de lenguaje completo: el repo no incluye pesos del transformer base, sino lentes/probes que se aplican sobre visitas concretas del bucle de razonamiento de Inkling 2 Mini (visitas 34-47).

La pieza principal, `lens.safetensors`, contiene una compuerta de 6 vías (float32) y ocho traductores de rango 64 (float16) que interpretan ocho regímenes distintos (0-5, `gen` como fallback y `0q` para preguntas de una palabra leídas en el último signo de interrogación). Adicionalmente, `fb/edits/X4.safetensors` implementa un clasificador de una capa oculta en 8 bits para predecir la palabra con la que rimará el siguiente verso, y `fb/edits/C3.safetensors` contiene una pequeña red sobre el patch embedding que puntúa 11 colores básicos.

Es relevante porque ilustra una técnica emergente —interpretabilidad basada en lentes entrenados sobre activaciones intermedias— aplicada como "entrada" a un desafío ("Looped Lens Challenge"). El tamaño del repo, 35,5 GB, se debe a la acumulación de ficheros de pesos, no a un único modelo grande. Licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes/probes sobre activaciones de `thinkingmachines/Inkling-2-Mini` (traductores rank-64, gate de 6 vías, clasificador MLP de 1 capa oculta en 8 bits, red de 11 colores sobre patch embedding) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo base Inkling 2 Mini) |
| Tipos de cuantizacion | Pesos en float32 (gate), float16 (traductores) y 8 bits (clasificador de rimas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`lens.safetensors`, `fb/edits/X4.safetensors`, `fb/edits/C3.safetensors`, `fb/edits/W*`) |

## Arquitectura y entrenamiento

El repo aloja tres familias de módulos auxiliares. La primera es un "translator lens" gated para el modelo Inkling 2 Mini: sobre las visitas 43-47 del bucle (y un router gate en la visita 42 que solo decide la posición de lectura) se aplica una compuerta de 6 vías que enruta hacia uno de ocho traductores de rango 64 (`v{v}.{expert}.U/V/c`, float16), correspondientes a los regímenes 0-5, `gen` (fallback) y `0q` (preguntas de una palabra leídas en el último `?`). Estos traductores fueron entrenados sobre prompts sintéticos y todas las activaciones provienen de `thinkingmachines/Inkling-2-Mini`.

La segunda familia (Fase 2) son clasificadores de palabras que riman: `fb/edits/X4.safetensors` contiene, para las visitas 34-47, un clasificador de una capa oculta en 8 bits y un chequeo lineal que decide si la lectura se sitúa al final de una línea de verso; a continuación el clasificador nombra la palabra con la que rimará la línea siguiente. Las claves con prefijo `2:` hacen lo mismo para lecturas dentro de la línea siguiente. Se ajustaron únicamente sobre activaciones de Inkling 2 Mini. Los datos de entrenamiento provienen de pareados de Tatoeba (CC BY 2.0), Gutenberg Poetry Corpus y public-domain-poetry (CC0), pareados generados por Inkling 2 Mini, y se usaron CMU Pronouncing Dictionary (rimas) y wordfreq (frecuencia de finales de línea) como referencias auxiliares.

La tercera familia, `fb/edits/C3.safetensors`, es una pequeña red sobre el patch embedding (estado del bloque 0) que puntúa 11 colores básicos; se entrenó sobre parches de fotos de COCO y ADE20K y de 1.320 imágenes generadas por script propio, con etiquetas derivadas de los píxeles del propio parche.

## Capacidades

- Extracción e interpretación de activaciones internas de Inkling 2 Mini en un rango acotado de visitas (34-47).
- Clasificación de régimen mediante compuerta de 6 vías sobre activaciones.
- Predicción de la palabra final de rima del siguiente verso en pareados.
- Determinación de la posición de lectura (final de línea de verso o interior de la siguiente línea).
- Puntuación de 11 colores básicos a partir de patch embeddings de imagen.
- No incluye generación de texto: es un conjunto de probes, no un modelo de lenguaje.
- No soporta tool calling ni uso como agente por sí mismo.
- Multilingüismo: no disponible.

## Casos de uso

- Investigación en interpretabilidad: analizar qué información porta el estado interno de Inkling 2 Mini en visitas tardías del bucle de razonamiento, aplicando los traductores rank-64 para proyectar activaciones a un espacio legible.
- Auditoría de "routing" interno: usar la compuerta de 6 vías (más el gate de la visita 42) para clasificar qué régimen está activo en una ejecución y detectar transiciones entre regímenes.
- Generación asistida de pareados: integrar `fb/edits/X4.safetensors` en un pipeline que, tras generar la primera línea con Inkling 2 Mini, prediga la palabra de rima y guíe la generación de la segunda línea.
- Estudio de prosodia y métrica: emplear el chequeo lineal de fin de verso para segmentar automáticamente producción del modelo en líneas de verso y medir consistencia métrica.
- Análisis de color en imágenes mediante probes: usar `fb/edits/C3.safetensors` para etiquetar parches de imagen con 11 colores básicos en experimentos de visión ligados a los patch embeddings de Inkling 2 Mini.
- Reproducción de resultados del "Looped Lens Challenge": cargar los pesos safetensors y replicar las lecturas del autor sobre las visitas indicadas.
- Benchmarking de probes comparativos: utilizar estos clasificadores como baseline frente a nuevos probes entrenados con otras técnicas o datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible de forma agregada. El repo ocupa 35,5 GB, aunque la mayor parte corresponde a ficheros auxiliares y datos; los componentes descritos (traductores rank-64 en float16, gate en float32, clasificador en 8 bits) son pequeños y caben con holgura en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM para los probes en sí; para ejecutar Inkling 2 Mini (necesario para obtener activaciones) se requiere hardware acorde al modelo base, no especificado aquí.
- Cabe en consumer GPU: sí, para los probes; para el modelo base no disponible.
- Opciones de despliegue: carga directa de safetensors con `safetensors` / `torch`; no hay formato GGUF ni integración con vLLM/Ollama/TGI descrita.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| inkling2-translator-lens | Probes/lentes sobre Inkling 2 Mini | no disponible | no disponible | no disponible | MIT | Hugging Face |
| SabaPivot gated reader (referenciado en la model card) | Lente gated para pareados | no disponible | no disponible | no disponible | no disponible | público (referencia) |
| Modelos de probes de interpretabilidad (por ejemplo, tuned lens) | Lentes de capa | no disponible | no disponible | no disponible | variable | papers/repos |

No hay más información de comparativas en los datos proporcionados.

## Limitaciones y advertencias

- El repo NO contiene un modelo de lenguaje utilizable de forma autónoma: sin Inkling 2 Mini no se pueden obtener las activaciones sobre las que operan los probes.
- Los traductores están ajustados únicamente para un rango acotado de visitas (34-47 en el lens principal; 34-47 en el clasificador de rimas) y para los regímenes definidos por el autor. Fuera de ese rango su comportamiento no está garantizado.
- Los datos de entrenamiento del lens principal son prompts sintéticos; el clasificador de rimas usa datos derivados de activaciones de Inkling 2 Mini y poemas/corpus públicos, lo que puede introducir sesgos de dominio (verso lírico en inglés, según los corpus citados).
- El chequeo lineal de "fin de verso" y el clasificador de rimas pueden fallar en textos que no sigan convenciones métricas o de puntuación estándar.
- El probe de color cubre solo 11 colores básicos y depende de patch embeddings del bloque 0; no es un modelo de visión de propósito general.
- Licencia MIT permite uso comercial, pero la reutilización de activaciones y datasets de terceros (Tatoeba CC BY 2.0, Gutenberg Poetry Corpus, etc.) debe respetar sus propias condiciones.
- Riesgo de alucinación: aplicable a los probes como clasificadores; en particular, las palabras de rima predichas deben verificarse contra el diccionario CMU o similar.

## Enlaces

- Hugging Face: https://huggingface.co/david-vodopija/inkling2-translator-lens
- Modelo base referenciado: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Tatoeba: https://tatoeba.org
- Gutenberg Poetry Corpus: https://github.com/aparrish/gutenberg-poetry-corpus
- public-domain-poetry: https://huggingface.co/datasets/DanFosing/public-domain-poetry
- wordfreq: https://github.com/rspeer/wordfreq
