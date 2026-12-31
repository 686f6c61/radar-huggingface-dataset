# cstr/ichkil-GGUF

## Resumen

Ichkil 0.3.0 es un modelo de etiquetado de tokens (token classification) especializado en la diacritización del árabe, es decir, en restaurar las vocales breves y marcas de *tashkeel* ausentes en texto árabe sin puntuar. El modelo original fue desarrollado por Maaouia BenHamed y esta ficha corresponde a la conversión a formato GGUF publicada por el usuario cstr bajo el identificador `cstr/ichkil-GGUF`, pensada para ejecutarse sin Python ni ONNX Runtime mediante el runtime C++ CrispEmbed basado en ggml.

El modelo cuenta con 5.557.296 parámetros de pesos completos y se distribuye en tres precisiones (Q8_0, F16 y F32) con tamaños de 7,5 MB, 12,2 MB y 22,2 MB respectivamente. Su relevancia radica en que permite diacritizar texto árabe completamente offline en dispositivos con recursos mínimos, con licencia MIT y soporte para múltiples lenguajes de integración (Python, Rust, Dart y C).

Al tratarse de un modelo de clasificación por token de muy pequeño tamaño, no es un modelo generativo: su tarea es asignar marcas diacríticas a cada letra de una secuencia árabe dada, no producir texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de token classification; la model card se corta en la sección de arquitectura) |
| Parametros totales | 5.557.296 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, F16, F32 |
| Idiomas soportados | ar (árabe) |
| Licencia | MIT |
| Formato de pesos | GGUF (convertido desde el modelo base `ichkil/ichkil`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo: la model card se interrumpe en la sección "Architecture, training and attribution" (el texto proporcionado termina en "Ichkil has t"). Se sabe que el modelo trabaja como token classifier sobre texto árabe y que produce etiquetas diacríticas por letra. La conversión a GGUF utiliza el runtime CrispEmbed, basado en ggml, que ejecuta el modelo sin Python ni ONNX Runtime.

En cuanto a la fidelidad de la conversión, la model card reporta comprobaciones frente al modelo original: Q8_0 difiere en 3 palabras de 2.641; F16 coincide en las 2.641 palabras; F32 produce etiquetas idénticas en 24.276 letras con puntuaciones dentro de 0,00003. El autor original indica haber filtrado los textos de evaluación CATT, WikiNews y Fadel del conjunto de entrenamiento mediante coincidencias de secuencias de ocho palabras, si bien esta comprobación no ha sido verificada de forma independiente.

## Capacidades

- Diacritización de texto árabe: restauración de vocales breves y marcas de *tashkeel* letra a letra.
- Clasificación por token con preservación de las letras subyacentes y de las marcas ya presentes en la entrada.
- Ejecución completamente offline mediante runtime C++ con ggml, sin dependencias de Python ni ONNX Runtime.
- Integración multi-lenguaje: Python (`CrispDiacritizer`), Rust (`Diacritizer`), Dart (`CrispDiacritizer`) e interfaz C (`diacritizer.h`).
- Uso por línea de comandos: `crispembed --diacritize ichkil-q8_0.gguf '<texto>'`.
- No dispone de generación de texto libre, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente: es un modelo de etiquetado.

## Casos de uso

- Diacritización de corpus árabes clásicos: procesar ediciones sin puntuar de obras clásicas para obtener texto vocalizado, usando el archivo Q8_0 de 7,5 MB en pipelines por lotes.
- Normalización de texto para TTS en árabe: generar entradas vocalizadas antes de la síntesis de voz, ya que los motores TTS árabes requieren marcas diacríticas para una pronunciación correcta.
- Preparación de datos para entrenamiento de modelos de lenguaje: anotar automáticamente grandes volúmenes de texto árabe sin puntuar para construir datasets vocalizados.
- Aplicaciones de lectura asistida: integrar el modelo en lectores o visores de texto árabe que muestren vocales de apoyo a estudiantes o lectores no nativos, ejecutándose en el dispositivo sin conexión.
- Indexación y búsqueda en árabe: mejorar la recuperación de textos clásicos añadiendo diacríticos que desambiguan formas homógrafas antes de la indexación.
- Edición y corrección editorial: asistir en la vocalización de manuscritos o transcripciones, con revisión humana posterior dado que el modelo comete errores en una fracción no despreciable de palabras.
- Integración en aplicaciones móviles o embebidas: el tamaño de 7,5 MB del Q8_0 y la interfaz en C permiten desplegarlo en dispositivos con recursos muy limitados sin dependencias pesadas.

## Benchmarks y rendimiento

Evaluación con puntuación solo de las marcas suministradas (solo cuentan las posiciones que llevan signo en la referencia; el archivo evaluado es `ichkil-q8_0.gguf`):

| Texto | Palabras | Signos erróneos | Palabras correctas | Correctas sin terminaciones de caso |
|---|---:|---:|---:|---:|
| CATT benchmark (noticias) | 11.236 | 3,9 % | 88,9 % | 93,6 % |
| WikiNews | 17.001 | 4,0 % | 88,3 % | 94,3 % |
| Fadel test, primeras 600 líneas (clásico) | 29.205 | 1,7 % | 96,3 % | 97,9 % |
| Corán, 500 versículos en grafía uthmaní | 5.398 | 10,8 % | 79,0 % | 84,4 % |

Evaluación de vocalización con criterio estricto de palabra completa (todos los signos, posiciones sin marca y terminación deben coincidir con la edición de referencia) sobre ocho obras clásicas, comparando el Q8 de este repositorio con lectores experimentales de CrispNLP:

| Sistema | Ajustes fijos · 19.842 palabras | Calibración con la misma edición · 15.998 palabras |
|---|---:|---:|
| Dos Q8 independientes con contexto | 15.883 (80,05 %) | 13.580 (84,89 %) |
| Par independiente con pesos aprendidos | 15.888 (80,07 %) | 13.698 (85,62 %) |
| Par independiente con desplazamientos de letra | 15.690 (79,07 %) | 13.815 (86,35 %) |
| Par independiente con desplazamientos solo para elección de vocal | 15.835 (79,81 %) | 13.643 (85,28 %) |
| Ichkil Q8 de este repositorio | 16.682 (84,07 %) | 14.087 (88,05 %) |
| Lector adaptado con pesos de terminación separados | 16.895 (85,15 %) | 14.327 (89,55 %) |
| Lector adaptado con pesos aprendidos | 16.950 (85,42 %) | 14.270 (89,20 %) |
| Lector adaptado con desplazamientos de letra | 16.531 (83,31 %) | 14.423 (90,16 %) |
| Lector adaptado con desplazamientos solo para elección de vocal | 16.884 (85,09 %) | 14.337 (89,62 %) |

Los lectores adaptados parten de los pesos de Ichkil y corresponden a experimentos de investigación de CrispNLP cuyos pesos no están incluidos en esta descarga.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en cualquiera de las cuantizaciones; los archivos ocupan 7,5 MB (Q8_0), 12,2 MB (F16) y 22,2 MB (F32).
- GPU recomendadas: no requiere GPU; puede ejecutarse íntegramente en CPU, dado que el modelo tiene 5,55 millones de parámetros y el runtime es C++ sobre ggml.
- Cabe en cualquier GPU de consumo (y en GPU integradas) con enorme margen; también cabe en dispositivos embebidos y móviles.
- Opciones de despliegue: runtime CrispEmbed vía línea de comandos, Python (`CrispDiacritizer`), Rust, Dart y C; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Contexto | Licencia | Disponibilidad | Datos de rendimiento |
|---|---|---|---|---|---|---|
| cstr/ichkil-GGUF (este modelo) | Diacritización árabe | 5.557.296 | no disponible | MIT | Hugging Face (GGUF) | 84,07 % / 88,05 % palabra completa; 88,3–96,3 % con criterio de signos suministrados |
| ichkil/ichkil (modelo base) | Diacritización árabe | 5.557.296 (según metadatos Hub) | no disponible | MIT | Hugging Face | Mismo modelo que esta conversión; la conversión Q8 difiere en 3 palabras de 2.641 |
| Lectores CrispNLP adaptados | Diacritización árabe | no disponible | no disponible | no disponible | Pesos de investigación no incluidos en esta descarga | 85,15–90,16 % según configuración en los mismos conjuntos |
| Pares independientes CrispNLP | Diacritización árabe | no disponible | no disponible | no disponible | No disponible como descarga | 79,07–86,35 % en los mismos conjuntos |

No se dispone de información sobre otros modelos públicos comparables de diacritización árabe.

## Limitaciones y advertencias

- Ámbito restringido al árabe y a una única tarea (etiquetado diacrítico); no es un modelo de propósito general.
- Riesgo de error notable en árabe coránico: 10,8 % de signos erróneos y 79,0 % de palabras correctas en 500 versículos en grafía uthmaní; la model card recomienda tomar la lectura de una edición verificada para citas coránicas.
- Criterio de evaluación importante: la puntuación basada solo en signos suministrados puede aprobar una palabra que falla en la prueba estricta de palabra completa; en los mismos textos, la diferencia entre ambos criterios es de 4,7 a 6 puntos porcentuales.
- La longitud de contexto no está documentada en la información disponible.
- Los lectores experimentales CrispNLP que superan a Ichkil en los benchmarks requieren pesos de investigación no incluidos en esta descarga, y sus resultados son experimentos repetidos sobre fuentes no revisadas, con solapamiento parcial y posible inclusión de pasajes compartidos en el entrenamiento original.
- El filtrado de los textos de evaluación del entrenamiento original (CATT, WikiNews, Fadel) fue declarado por el autor pero no verificado de forma independiente.
- Licencia MIT: permite uso comercial, pero conviene conservar la atribución al modelo original de Maaouia BenHamed y la documentación de la conversión.
- El repositorio tiene 155 descargas y 0 "likes": se trata de una conversión reciente (creada el 24 de diciembre de 2026), con poca validación externa acumulada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cstr/ichkil-GGUF
- Modelo base: https://huggingface.co/ichkil/ichkil
- Proyecto CrispEmbed: https://github.com/CrispStrobe/CrispEmbed
- Interfaz C del runtime: https://github.com/CrispStrobe/CrispEmbed/blob/main/src/diacritizer.h
- Documentación del evaluador de diacríticos de CrispEmbed: https://github.com/CrispStrobe/CrispEmbed/blob/main/docs/diacritics.md
- Estudio de contexto de palabra de CrispNLP: https://github.com/CrispStrobe/CrispNLP/blob/9860e43928a9392fd11cdf570f5f920495cd266a/validation/sentence/standalone/README.md#word-sequence-context
- Experimentos de CrispNLP: https://github.com/CrispStrobe/CrispNLP/blob/87067f16292d6c10aaa84860b14165ba99866fab/experiments/README.md#calibrating-the-reader-scores
- Resultados emparejados de CrispNLP: https://github.com/CrispStrobe/CrispNLP/blob/87067f16292d6c10aaa84860b14165ba99866fab/validation/sentence/standalone/README.md#calibrating-the-reader-scores
