# amih/scoutreader-2

## Resumen

ScoutReader 2 es un adaptador LoRA sobre Qwen3-VL-2B-Instruct especializado en una tarea muy concreta: leer el lomo de un libro a partir de una fotografía y devolver una única línea con el formato `TITULO | AUTOR`, o `NONE` cuando no puede leerlo. Lo desarrolla Ami Heines en el marco del proyecto Seferehov, un mapa colaborativo de bibliotecas callejeras donde los lectores fotografían una estantería y modelos locales identifican cada libro. El adaptador está entrenado para lomos en hebreo y en alfabeto latino.

El modelo no pretende ser un OCR general: es un lector de lomos de altísima especialización, pensado como primer lector rápido dentro de un pipeline en cascada. Sobre el Qwen3-VL-2B-Instruct base, añade un LoRA de rango 64 en las proyecciones de atención y MLP del modelo de lenguaje, y entrena por completo el merger visión-lenguaje, manteniendo congelado el codificador visual. El resultado es un adaptador de 0,4 GB que se ejecuta en una GTX 1080 de 2016 a unos 0,8 segundos por lomo.

Su relevancia práctica está en la relación coste/precisión: resuelve el 45,1% de los lomos de forma autónoma con un 98,9% de acierto entre los resueltos, lo que reduce las llamadas al modelo grande (Qwen3-VL-8B) sin degradar la precisión global del sistema. Está publicado con licencia Apache-2.0 y ya se usa en producción en seferehov.com.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 64) sobre Qwen3-VL-2B-Instruct (transformer multimodal visión-lenguaje) |
| Parametros totales | No disponible (el adaptador ocupa 0,4 GB; el modelo base es de 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-VL-2B-Instruct) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; cuantización del base no especificada) |
| Idiomas soportados | Hebreo (he) e inglés/latino (en); entrenado también con lomos en alfabeto latino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

ScoutReader 2 es un adaptador PEFT de tipo LoRA sobre Qwen3-VL-2B-Instruct, un transformer multimodal que combina un codificador visual con un modelo de lenguaje. El adaptador se aplica con rango 64, alpha 128 y dropout 0,05 sobre las proyecciones q, k, v, o, gate, up y down del modelo de lenguaje. Además, el merger visión-lenguaje se entrena por completo, mientras que el codificador visual permanece congelado. El entrenamiento se realizó en 2 pasadas, 6.466 pasos con batch efectivo de 8, en una única GTX 1080 de 8 GB durante unas 11 horas, con un pico de memoria de 6,6 GB.

Los datos de entrenamiento combinan 18.000 tiras sintéticas de lomos en hebreo y 5.995 en alfabeto latino (texto renderizado), junto con lomos reales extraídos de fotos públicas de bibliotecas callejeras tomadas por los usuarios de la aplicación (175 en hebreo y 39 en latino, solo la mitad de entrenamiento) y 43 lomos latinos de las estanterías del propio autor, cada lomo real mostrado 4 veces. La model card documenta también los enfoques que no funcionaron: una CRNN pequeña desde cero (0,5% de acierto por falta de punto de partida en hebreo), entrenar solo con datos reales (15% en hebreo con 175 lomos) y un "corrector" de 2B sobre las lecturas del modelo grande (rompió 41 títulos correctos).

## Capacidades

- Lectura de lomos de libros: devuelve una línea `TITULO | AUTOR` a partir de una imagen de un lomo nivelado, o `NONE` si no puede leerlo.
- Detección de lomos invertidos: se entrenó explícitamente para responder `NONE` ante un lomo boca abajo.
- Lectura bilingüe de lomos: hebreo (su punto fuerte) y alfabeto latino (inglés y otras lenguas con escritura latina).
- Lectura de cubiertas: la model card indica que también lee cubiertas, no solo lomos.
- Modo de respuesta único y acotado: no mantiene conversación ni genera texto libre; su salida es una línea estructurada.
- Integración en pipelines de visión: pensado para recibir recortes de lomos producidos por otra herramienta (StairsCutter) y encadenarse con OCR clásico (PaddleOCR) y con un modelo mayor.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades generales del modelo base más allá de lo aquí descrito.

## Casos de uso

- Catalogación automática de bibliotecas callejeras: es su caso de producción real en Seferehov; el lector fotografía una estantería, la aplicación recorta cada lomo y ScoutReader 2 lee cada uno en menos de un segundo, permitiendo inventariar una balda completa en una GPU de consumo.
- Primer lector en una cascada de modelos: cuando el catálogo conoce la lectura y PaddleOCR encuentra al menos la mitad del texto en la imagen, el lomo se da por resuelto y no se invoca al modelo grande; esto reduce las llamadas al 8B en torno a un 8% por libro encontrado en el benchmark fixed-9.
- Digitalización de catálogos de bibliotecas personales o pequeñas: con una sola GPU antigua se pueden procesar lotes de fotografías de estanterías a un ritmo de aproximadamente un lomo por segundo, suficiente para digitalizar una colección doméstica en minutos.
- Verificación cruzada de lecturas OCR: al devolver una línea estructurada y ser muy conservador (responde `NONE` cuando duda), sirve como comprobación barata frente a un OCR genérico antes de aceptar un título.
- Aplicaciones móviles o de borde con presupuesto de cómputo limitado: el adaptador de 0,4 GB sobre un base de 2B cabe en GPUs de 8 GB, lo que permite desplegarlo en estaciones locales o servidores modestos sin depender de la nube.
- Filtrado previo en sistemas de recomendación de libros: leer lomos de fotos de usuarios para identificar títulos y cruzarlos con un catálogo, usando el modelo grande solo para los casos que el lector rápido no resuelve.
- Investigación en adaptación de VLMs a dominios estrechos: el repositorio documenta con detalle la receta (LoRA rango 64, merger completo, datos sintéticos más reales) y los fracasos, lo que lo convierte en una referencia útil para experimentos similares.

## Benchmarks y rendimiento

Evaluación sobre 198 lomos reales extraídos de fotos de estanterías, revisados por una persona (answer key v3) y nunca usados en entrenamiento:

| Lector | Títulos hebreo correctos | Títulos latino correctos | Títulos exactos | Segundos por lomo |
|---|---|---|---|---|
| Qwen3-VL 2B, sin adaptar (lab 056) | ~36% global | — | — | — |
| ScoutReader (rango 32, solo datos hebreos) | 85,2% | 53,1% | 39,9% | 0,75 |
| **ScoutReader 2** | **85,9%** | **77,6%** | **50,5%** | **0,79** |
| Qwen3-VL 8B, sin adaptar | 90,6% | 93,9% | 52,0% | 5,71 |

Resultados como primer lector en cascada:

| Configuración | Métrica | Valor |
|---|---|---|
| ScoutReader 2 como primer lector | Lomos resueltos | 45,1% |
| ScoutReader 2 como primer lector | Precisión entre los resueltos | 98,9% (1 error) |
| ScoutReader 2 + Qwen3-VL 8B para el resto | Precisión global | 94,4% |
| Qwen3-VL 8B solo | Precisión global | 92,8% |
| Benchmark público fixed-9 (9 fotos, 58 libros) | Libros encontrados | 50 de 58, 0 libros erróneos resueltos |

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,4 GB y el modelo base es de 2B; el entrenamiento se hizo con pico de 6,6 GB en una GTX 1080 de 8 GB, por lo que la inferencia cabe holgadamente en 8 GB.
- GPU recomendadas: cualquier GPU con 8 GB o más; la model card cita una GTX 1080 (2016) como hardware de referencia, con unos 0,8 s por lomo.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB como la GTX 1080, RTX 3060/4060 y superiores.
- Opciones de despliegue: el repositorio incluye `read_spine.py` con el prompt, tamaño de imagen y decodificación propios de la aplicación, que la model card pide mantener tal cual; al ser un adaptador PEFT sobre Qwen3-VL, puede cargarse con las librerías de transformers y PEFT, y servirse con vLLM u otros servidores compatibles con el modelo base (no verificado en la información disponible).
- Latencia y throughput: aproximadamente 0,79 s por lomo en GTX 1080, frente a 5,71 s del Qwen3-VL 8B sin adaptar en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hebreo (lomos) | Latino (lomos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ScoutReader 2 | 2B + LoRA rango 64 | No disponible | 85,9% | 77,6% | Apache-2.0 | Hugging Face (adaptador) |
| Qwen3-VL 2B Instruct (base) | 2B | No disponible | ~36% global | — | Apache-2.0 | Hugging Face |
| ScoutReader (versión 1) | 2B + LoRA rango 32 | No disponible | 85,2% | 53,1% | Apache-2.0 | Hugging Face |
| Qwen3-VL 8B Instruct | 8B | No disponible | 90,6% | 93,9% | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un OCR general: solo lee lomos y cubiertas y devuelve una única línea; no sirve para otros documentos ni para texto libre.
- El latino queda por debajo del Qwen3-VL 8B (77,6% frente a 93,9%); el hebreo es su punto fuerte.
- Los títulos exactos son difíciles: solo aproximadamente la mitad son letra por letra correctos (50,5%).
- Riesgo de alucinación en imágenes ilegibles o en blanco: puede inventar un título verosímil; en una prueba de laboratorio del 30 de noviembre de 2026, sin la comprobación con PaddleOCR, resolvió erróneamente 3 libros sobre recortes en blanco.
- La aplicación mitiga ese riesgo con una comprobación con PaddleOCR (exigir que encuentre al menos la mitad de la lectura en la imagen) y con la coincidencia contra catálogo; fuera de ese pipeline conviene replicar salvaguardas equivalentes.
- Requiere lomos nivelados y recortados; el flujo de producción usa StairsCutter para el recorte y lee cada lomo en ambas orientaciones.
- El prompt, el tamaño de imagen y la decodificación de `read_spine.py` son los de la aplicación y deben mantenerse tal cual para reproducir los resultados.
- Sesgos específicos de dominio no documentados; el entrenamiento usa datos sintéticos renderizados y fotos reales de bibliotecas callejeras, lo que puede limitar la generalización a otros estilos tipográficos o condiciones de iluminación.
- Licencia Apache-2.0, compatible con uso comercial; el modelo base Qwen3-VL-2B-Instruct también es Apache-2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amih/scoutreader-2
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Repositorio del proyecto Seferehov: https://github.com/amih/seferehov
- Aplicación en producción: https://seferehov.com
- Herramienta de recorte StairsCutter: https://huggingface.co/amih/stairscutter
- Dataset de lomos Seferehov spines: https://huggingface.co/datasets/amih/seferehov-spines
- Benchmark fixed-9: https://github.com/amih/seferehov/tree/master/bench/fixed-9
- Discusiones y resultados: https://github.com/amih/seferehov/discussions
