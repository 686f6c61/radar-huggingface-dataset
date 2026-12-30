# deerfieldgreen/psychic-doodle-spacy-risk-type-laya-0.1

## Resumen

Risk Type, Laya es un modelo de clasificación de texto en inglés afinado a partir de [Laya](https://huggingface.co/convaiinnovations/laya) (Convai Innovations, Apache 2.0) para asignar a un párrafo de factores de riesgo de un formulario 10-K (Item 1A) una de diez categorías de riesgo predefinidas (cadena de suministro, regulatorio, competencia, ciberseguridad, macro/FX, legal, personas clave, financiero, acciones y desastres/salud). Lo publica el usuario deerfieldgreen como proyecto de aprendizaje y ejemplo práctico de ajuste de un modelo de decisión; no es un pipeline de spaCy y no se carga con `spacy.load`.

El modelo parte de Laya, una arquitectura de 421 millones de parámetros totales que selecciona una respuesta de una lista; el afinado modifica las cuatro capas superiores del codificador y la cabeza de respuesta (76 millones de parámetros en total) junto con los parámetros de calibración de confianza, y añade un archivo `question.json`. El resultado en la evaluación publicada es inferior a alternativas más sencillas: macro-F1 de 0,616 frente a 0,746 de una regresión logística sobre recuentos de palabras o 0,719 de un modelo spaCy grande afinado, con un coste de 0,22 s por párrafo en CPU frente a 0,0039 s.

Es relevante porque documenta con datos un caso en el que un transformador afinado no supera a una línea base ligera en una tarea de clasificación con etiquetas ruidosas y pocos ejemplos, además de publicar umbrales de confianza calibrados para producción. Los datos de entrenamiento son 1.350 párrafos de EDGAR-CORPUS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal tipo Laya (modelo de selección de respuesta sobre codificador); se afinan las 4 capas superiores del codificador y la cabeza de respuesta |
| Parametros totales | 421.293.830 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `laya`) |

Datos adicionales del repositorio: tamaño de 0,8 GB, pipeline `text-classification`, etiquetas `laya`, `finance`, `sec`, `10-k`, `risk-factors`, modelo base `convaiinnovations/laya`, dataset `eloukas/edgar-corpus`.

## Arquitectura y entrenamiento

El punto de partida es Laya, un modelo de Convai Innovations (Apache 2.0) de 421 millones de parámetros que, dada una pregunta y un conjunto de respuestas candidatas, elige una. En este modelo, la "pregunta" es la instrucción de clasificación de tipo de riesgo y las respuestas candidatas son las diez etiquetas: `supply_chain`, `regulatory`, `competition`, `cyber`, `macro_fx`, `legal`, `key_people`, `finance`, `stock` y `disaster_health`. El afinado solo actualiza las cuatro capas superiores del codificador y la cabeza de respuesta, un total de 76 millones de parámetros, además de los parámetros de calibración de confianza; se añade `question.json` con la pregunta usada durante el ajuste.

El entrenamiento emplea 1.350 párrafos de factores de riesgo procedentes de EDGAR-CORPUS (formularios 10-K, Item 1A, de empresas estadounidenses entre 2012 y 2020), una cantidad notablemente inferior a la usada para el modelo spaCy comparable, según el autor, por la lentitud del entrenamiento de Laya en CPU. La partición se hace por empresa para evitar fuga de plantillas de redacción entre entrenamiento y prueba. No se informa de fases de RLHF, DPO ni de un número de tokens de entrenamiento; el modelo dispone de archivo `question.json` que documenta la formulación de la tarea.

## Capacidades

- Clasificación de un párrafo de texto financiero en una de diez categorías de riesgo de factores del 10-K.
- Salida basada en probabilidades por etiqueta (el código de ejemplo usa `probabilities` y toma la etiqueta de mayor valor), con umbral de confianza recomendado de 0,77.
- Evaluación sobre 1.000 párrafos de 499 empresas no vistas, usando como referencia la categoría del encabezado que la propia empresa sitúa sobre el párrafo.
- Funcionamiento en CPU (`device="cpu"` en el ejemplo), sin necesidad de GPU para los tamaños manejados.
- No se documentan capacidades de generación de texto libre, tool calling, agentes, visión, audio ni razonamiento multi-paso: la tarea es exclusivamente clasificatoria.
- Idiomas: únicamente inglés. No hay soporte multilingüe documentado.

## Casos de uso

- Análisis exploratorio de informes 10-K: clasificar automáticamente párrafos extraídos del Item 1A de cientos de empresas para elaborar resúmenes de exposición a riesgos por categoría. Es adecuado para triage y descubrimiento, no para decisión automática, dado su macro-F1 de 0,616.
- Detección de riesgos regulatorios o de cadena de suministro en contexto académico: el modelo sirve como punto de partida para experimentos de clasificación débilmente supervisada y para medir el efecto de etiquetas ruidosas derivadas de encabezados.
- Filtrado previo de párrafos antes de un modelo más costoso: aplicando el umbral de confianza 0,77 se conserva el 39 % de los párrafos con un 80 % de acierto, lo que permite enrutar solo esos casos a una revisión humana o a un clasificador de mayor tamaño.
- Benchmark de líneas base: por su bajo coste de carga (0,8 GB de repositorio y ejecución en CPU), es un ejemplo útil para comparar enfoques de clasificación en pipelines de datos financieros.
- Construcción de conjuntos etiquetados con revisión humana posterior: la salida de probabilidades permite ordenar por confianza y priorizar la revisión manual de los casos límite.
- Integración en un sistema de monitorización de riesgos de cartera propia: extraer párrafos de nuevos 10-K y etiquetarlos para generar alertas cuando aparezcan categorías como `cyber` o `supply_chain` con confianza alta; el rendimiento de 0,22 s por párrafo en CPU limita el volumen.

## Benchmarks y rendimiento

Evaluación sobre 1.000 párrafos de 499 empresas no vistas, con la categoría del encabezado como etiqueta de referencia:

| Modelo | Macro-F1 | Exactitud |
|---|---|---|
| Recuentos de palabras y regresión logística | 0,746 | 0,747 |
| Misma red, entrenada desde cero | 0,729 | 0,732 |
| spaCy grande, afinado | 0,719 | 0,721 |
| Laya, afinado (este modelo) | 0,616 | 0,615 |
| Laya, sin entrenar | 0,578 | 0,578 |
| Reglas por palabras clave | 0,536 | 0,469 |
| spaCy grande, congelado | 0,443 | 0,447 |

Rendimiento por tipo de riesgo (F1):

| Tipo de riesgo | Etiqueta | F1 |
|---|---|---|
| Proveedores y socios | `supply_chain` | 0,638 |
| Regulación | `regulatory` | 0,604 |
| Competencia | `competition` | 0,482 |
| Ciberseguridad y datos | `cyber` | 0,634 |
| Economía y exterior | `macro_fx` | 0,509 |
| Patentes y litigios | `legal` | 0,718 |
| Personas | `key_people` | 0,616 |
| Deuda y liquidez | `finance` | 0,654 |
| Acciones | `stock` | 0,725 |
| Desastres y enfermedades | `disaster_health` | 0,576 |

Frente al modelo spaCy de referencia, la diferencia es de -0,103 de macro-F1 (intervalo del 95 %: -0,137 a -0,069). El modelo supera la puerta de control frente a Laya sin entrenar (+0,038; intervalo del 95 %: +0,019 a +0,055). Con umbral de confianza 0,77 se conservan el 39 % de los párrafos y el 80 % son correctos. Latencia medida por el autor: 0,22 s por párrafo en CPU frente a 0,0039 s del modelo spaCy.

## Requisitos de hardware

- Inferencia en CPU viable: el ejemplo oficial carga el modelo con `device="cpu"` y el autor reporta 0,22 s por párrafo en su CPU.
- Peso de los parámetros: 421 millones, con un repositorio de 0,8 GB; en fp32 ocuparía aproximadamente 1,7 GB de memoria, en fp16 alrededor de 0,85 GB (estimación sobre el número de parámetros, no dato publicado).
- GPU: no se especifican GPU recomendadas; el modelo no necesita GPU para funcionar, y cabe sin problemas en cualquier GPU de consumo con al menos 2 GB de VRAM libres en fp16 (estimación).
- Despliegue: librería `laya` (rango `>=0.6,<0.7`) junto con `huggingface_hub`; no es compatible con `spacy.load`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Throughput: no disponible; solo se publica la latencia de 0,22 s por párrafo en CPU del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro-F1 (misma prueba) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Risk Type, Laya (este modelo) | 421 M (afinados 76 M) | No disponible | 0,616 | Apache 2.0 | Hugging Face, librería `laya` |
| spaCy grande, afinado (referencia del autor) | No disponible | No disponible | 0,719 | No disponible en la información | No disponible |
| Regresión logística sobre recuentos de palabras | No aplica | No aplica | 0,746 | No disponible en la información | No disponible |
| Laya sin entrenar (`convaiinnovations/laya`) | 421 M | No disponible | 0,578 | Apache 2.0 | Hugging Face |

Otros modelos comparables de la categoría (clasificadores de textos financieros SEC): no disponibles en la información proporcionada.

## Limitaciones y advertencias

- Exactitud inferior a las líneas base simples publicadas: macro-F1 de 0,616 frente a 0,746 de una regresión logística sobre recuentos de palabras. No se recomienda para uso directo en producción sin revisión humana.
- Una sola categoría por párrafo, aunque los riesgos reales se solapan; para etiquetas múltiples el autor remite a otros modelos de la colección.
- Etiquetas ruidosas: la categoría de referencia es el encabezado que la empresa coloca sobre el párrafo, y un párrafo sobre contratación puede aparecer bajo "Regulation".
- Corpus limitado a formularios en inglés de 2012 a 2020; los documentos de 2020 incluyen contenido específico de COVID-19, lo que condiciona la distribución de la categoría `disaster_health`.
- Entrenamiento con solo 1.350 párrafos; los modelos con menos datos que spaCy tienen margen de mejora, pero también menor generalización.
- Solo inglés; no hay soporte multilingüe.
- Aviso explícito del autor: no es asesoramiento de inversión; el modelo etiqueta texto y no dice nada sobre qué comprar o vender.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución, pero no se documenta garantía de calidad ni soporte.
- Riesgo de alucinación no aplicable a la tarea, pero sí riesgo de clasificación errónea con probabilidades mal calibradas en párrafos cortos o atípicos; el umbral de 0,77 es la única calibración publicada.
- Restricción de formato: no es un pipeline de spaCy; requiere la librería `laya` versión 0.6.x.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deerfieldgreen/psychic-doodle-spacy-risk-type-laya-0.1
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Dataset EDGAR-CORPUS: https://huggingface.co/datasets/eloukas/edgar-corpus
- Repositorio del modelo: no disponible
- Paper: no disponible
- Demo: no disponible
