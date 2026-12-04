# buddhist-nlp/mmbert-tibetan-wylie-tagger

## Resumen

mmBERT-Tibetan-Wylie tagger es un modelo encoder especializado en el procesamiento del tibetano clásico, desarrollado por buddhist-nlp. Resuelve una tarea concreta y poco cubierta: la segmentación de palabras, el etiquetado gramatical (POS) con 14 categorías, la separación de partículas fusionadas (como el genitivo `'i` en `pa'i`) y la detección de límites de oración en textos budistas tibetanos. Está construido sobre el modelo base mmbert-tibetan-wylie-base (136M de parámetros) y etiqueta cada sílaba en una única pasada directa.

El modelo es relevante porque produce los campos `full_analysis` de los textos tibetanos de DharmaNexus, una infraestructura de referencia para la investigación budista digital. Su entrada debe estar en Wylie (EWTS), no en Unicode tibetano, lo que lo vincula a flujos de trabajo filológicos concretos. Con 306.939.648 parámetros totales y una arquitectura ModernBERT con cuatro cabezas lineales, ofrece un rendimiento de unas 2.000 oraciones por segundo en una GPU con lotes de 64.

La licencia MIT y su tamaño contenido (2,5 GB de repositorio) lo hacen accesible tanto para investigación como para despliegue en producción. No obstante, su alcance es deliberadamente estrecho: no es un modelo generativo ni conversacional, sino una herramienta de etiquetado determinista para un dominio lingüístico específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder) con cuatro cabezas lineales para etiquetado por sílaba |
| Parametros totales | 306.939.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (aproximadamente 400-500 sílabas); entradas más largas devuelven vacío |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bo (tibetano clásico, en transcripción Wylie/EWTS) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | buddhist-nlp/mmbert-tibetan-wylie-base (136M parámetros) |
| Pipeline | token-classification |
| Tarea | Segmentación de palabras, POS tagging, separación de partículas, límites de oración |
| Etiquetas POS | 14 categorías (N, P, V, G, J, A, M, R, D, X, C, K, L, I) más puntuación (p) |
| Repositorio | 2,5 GB |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 136M de parámetros en su base, con cuatro cabezas lineales añadidas para producir cuatro etiquetas por sílaba: `seg` (inicio, continuación o partícula libre), `pos` (categoría gramatical de la palabra que inicia la sílaba), `aff` (partícula separada del final de la sílaba, con su etiqueta) y `gap` (puntuación y corte de oración tras la sílaba). Las etiquetas `seg` y `pos` se leen en el primer sub-token de cada sílaba, y `aff` y `gap` en el último. La decodificación es determinista, de modo que la salida cubre exactamente las sílabas de entrada sin pérdidas ni invenciones.

El entrenamiento se realizó en tres fases. La fase plateada consistió en una época sobre 2,4 millones de oraciones tibetanas (118M tokens) anotadas por un decoder Qwen3.5-9B afinado, con learning rate 5e-5, lote de 256 y 2 GPUs durante 47 minutos; se eliminaron previamente las oraciones que compartían un tramo de 8 sílabas con textos de evaluación. La fase dorada fue una época sobre los aproximadamente 4.800 elementos de entrenamiento del dataset jointseg-terse, anotados por Gemini. La fase de división de oraciones (2026-12-03) redecidió únicamente los cortes de línea de cada elemento dorado con Gemini 3.8 Flash, aplicando reglas explícitas: un shad solo nunca termina oración, no hay corte tras continuativos, partículas de caso, citativos ni un `ji ltar … de bzhin` abierto, y los mantras nunca se dividen. Además, se aplica una normalización determinista de conectivos mediante `tibseg_conventions.py` para corregir inconsistencias en las etiquetas de expresiones fijas como `zhe na` o `gal te`.

## Capacidades

- Segmentación de palabras en tibetano clásico a nivel de sílaba, con cobertura exacta de la entrada.
- Etiquetado gramatical con 14 categorías POS: sustantivo, pronombre, nombre propio, determinante, verbo, negación, nombre verbal, partícula de caso, adjetivo, partícula de cláusula, adverbio, partícula final/clítica, numeral e interjección.
- Separación de partículas fusionadas al final de sílaba, como el genitivo `'i` en `pa'i` o `+s`.
- Detección de límites de oración y marcado de puntuación (shad simple `|` y shad doble `||`).
- Normalización determinista de conectivos y expresiones fijas mediante tabla de convenciones.
- Salida en dos formatos: `tag_terse` (cadena compacta con palabras unidas por `_` y etiquetas tras `/`) y `tag` (lista de oraciones con diccionarios por token).
- Acceso a las etiquetas crudas por sílaba mediante `labels`.
- Ejecución en GPU y CPU; soporte opcional de Flash Attention 2.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Digitalización de canon budista: el modelo convierte textos tibetanos en Wylie en corpus segmentados y etiquetados, lo que permite indexar y buscar términos en colecciones como DharmaNexus, donde ya genera los campos `full_analysis`.
- Investigación filológica: los investigadores pueden analizar la distribución de partículas de caso, nombres verbales o conectivos en un corpus completo, usando la salida POS para estudios cuantitativos de sintaxis tibetana.
- Construcción de léxicos y diccionarios: la separación de partículas fusionadas (`'i/C`, `+s`) y la identificación de palabras permite extraer lemas y frecuencias para diccionarios tibetanos, como los de MITRA.
- Preprocesamiento para modelos generativos: al segmentar y etiquetar el texto antes de pasarlo a un modelo de lenguaje, se mejora la calidad de tareas posteriores como traducción automática o resumen de textos budistas.
- Enseñanza del tibetano clásico: la salida `tag_terse` con etiquetas explícitas por palabra sirve como herramienta didáctica para estudiantes que necesitan ver la estructura gramatical de una oración.
- Análisis de verso y mantra: el modelo agrupa versos por estamento o estrofa y nunca divide mantras, lo que facilita el procesamiento de textos litúrgicos sin romper unidades rituales.
- Pipelines de búsqueda y recuperación: al normalizar conectivos y segmentar de forma determinista, se pueden construir índices invertidos consistentes sobre corpus tibetanos de gran tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 306,9M de parámetros, en FP16 requeriría aproximadamente 0,6 GB de pesos, más overhead de activaciones y lote.
- GPU recomendadas: cualquier GPU moderna con suficiente VRAM para lotes de 64; el modelo se ejecuta en GPU si está disponible, con soporte opcional de Flash Attention 2.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4 GB o más de VRAM en FP16, aunque el dato exacto no está disponible.
- Opciones de despliegue: clase propia `TibetanTagger` incluida en el repositorio, que requiere `transformers`, `torch` y `safetensors`; también puede ejecutarse en CPU.
- Latencia y throughput: aproximadamente 2.000 oraciones por segundo en una GPU con lotes de 64.
- Limitación operativa: las entradas de más de 1.024 tokens (aproximadamente 400-500 sílabas) devuelven vacío, por lo que los textos largos deben dividirse en los shads.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| buddhist-nlp/mmbert-tibetan-wylie-tagger | 306,9M | 1.024 tokens | Segmentación y POS tibetano clásico | MIT | Hugging Face |
| buddhist-nlp/mmbert-tibetan-wylie-base | 136M | no disponible | Modelo base encoder tibetano | no disponible | Hugging Face |
| Modelos de segmentación tibetana genéricos | no disponible | no disponible | Segmentación | variable | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La entrada debe estar en Wylie (EWTS), no en Unicode tibetano; es necesario convertir previamente con herramientas como `pyewts`.
- Las entradas de más de 1.024 tokens (aproximadamente 400-500 sílabas) devuelven resultados vacíos; es imprescindible dividir textos largos en los shads.
- El modelo está entrenado exclusivamente para tibetano clásico; no cubre tibetano moderno ni otros idiomas.
- Las etiquetas de entrenamiento presentaban inconsistencias en algunas expresiones fijas (por ejemplo, `zhe na` aparecía como V, C, K y L); la normalización por defecto (`conventions=True`) corrige parte de esto, pero la salida cruda (`conventions=False`) puede reflejar esas inconsistencias.
- La fase de división de oraciones se apoya en anotaciones de Gemini, con aproximadamente un 10% de cortes tras `dang` en las etiquetas originales, lo que puede introducir sesgos residuales en los límites de oración.
- Riesgo de alucinación estructural: aunque la decodificación es determinista y no inventa sílabas, la asignación de etiquetas POS puede ser incorrecta en construcciones ambiguas o poco representadas.
- No es un modelo generativo: no produce texto, no responde preguntas ni mantiene conversaciones.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento subyacentes (anotaciones de Gemini y dataset jointseg-terse) si se redistribuye el modelo.
- El tamaño del repositorio (2,5 GB) y la dependencia de una clase de inferencia propia (`tibetan_tagger.py`) añaden complejidad de integración frente a pipelines estándar de `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/buddhist-nlp/mmbert-tibetan-wylie-tagger
- Modelo base: https://huggingface.co/buddhist-nlp/mmbert-tibetan-wylie-base
- DharmaNexus: https://dharmamitra.org
- Segmentador de referencia Intellexus: https://github.com/Intellexus-DSI/parallels-detection
- Conversor EWTS `pyewts`: no disponible en la información proporcionada
