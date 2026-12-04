# Algimantas/kirtis-v1

## Resumen

`Algimantas/kirtis-v1` es un clasificador de tokens basado en XLM-RoBERTa-large especializado en la acentuación del lituano (*kirčiavimas*). Para cada palabra del texto predice la sílaba tónica y su marca acentual, distribuidas en 37 clases posibles. Lo desarrolla el autor Algimantas como parte del conjunto de herramientas `Algiras/kirtis`, y se presenta como un afinamiento del checkpoint `kristijonas/banano-kirtis-v2`, también bajo licencia CC-BY-4.0.

El modelo resuelve un problema muy concreto y poco cubierto por los grandes modelos generativos: la reconstrucción automática de la acentuación lituana en textos planos, una tarea relevante para edición, docencia del idioma, lexicografía y procesamiento de voz (síntesis y reconocimiento con marcas de tono). Frente a enfoques basados en léxico, el modelo generaliza a palabras fuera de diccionario, homógrafos y formas no vistas, con una tasa de acierto a nivel de token muy alta en los conjuntos de evaluación publicados.

Arquitectónicamente es un transformer encoder de tipo XLM-RoBERTa-large con 558,9 millones de parámetros totales, de los cuales solo 100,8 millones se reentrenaron (las capas inferiores permanecieron congeladas). El contexto efectivo es el propio de XLM-RoBERTa (512 tokens), suficiente para párrafos y oraciones del corpus de entrenamiento. La relevancia actual radica en que demuestra que un ajuste fino selectivo sobre un backbone multilingüe grande puede superar a sistemas léxicos y a modelos específicos en una tarea morfofonológica de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-large) con cabeza de clasificación de tokens |
| Parametros totales | 558.878.757 |
| Parametros activos | No aplica (no es MoE); 100,8 M reentrenados, resto congelado |
| Longitud de contexto | No disponible de forma explícita; arquitectura XLM-RoBERTa (habitualmente 512 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin variantes cuantizadas publicadas) |
| Idiomas soportados | Lituano (lt) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `kristijonas/banano-kirtis-v2` (CC-BY-4.0), un XLM-RoBERTa-large adaptado previamente a la acentuación lituana. En este ajuste se entrenaron 100,8 de los 558,9 millones de parámetros, manteniendo congeladas las capas inferiores; la cabeza de clasificación emite 37 etiquetas que codifican sílaba tónica y marca acentual. El esquema de entrenamiento cubrió 2.250 pasos durante 2 épocas, conservándose el checkpoint del paso 2.000, seleccionado por precisión de tokens sobre el conjunto de desarrollo de frases.

Los datos proceden de `meldynamics/lt-stressed-corpus`: 35.986 frases deduplicadas de las filas por debajo de 98.000 (1.057 convertidas a mayúsculas sostenidas) y 1.500 frases de desarrollo de las filas 98.000 a 99.999. La capa de acentuación del corpus se generó de forma automática y no está verificada manualmente; 302 de 414.195 palabras acentuadas se descartaron por no poder mapearse a una etiqueta legal. Las filas a partir de 100.000 y la referencia acentuada a mano se reservaron para evaluación. El script de entrenamiento está publicado en el repositorio `Algiras/kirtis`.

## Capacidades

- Predicción de la sílaba tónica y la marca acentual para cada palabra de un texto lituano, con 37 clases de etiqueta.
- Clasificación de tokens a nivel de palabra (token classification), no generación de texto.
- Manejo de palabras fuera de léxico y de homógrafos, con tasas de acierto del 93,36 % y 99,62 % respectivamente en el conjunto de evaluación Suite 2.
- Procesamiento de texto en mayúsculas sostenidas (aunque con rendimiento degradado: 0,00 % en el conjunto de evaluación, frente al 93-95 % del ensemble con léxico).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo discriminativo de etiquetado.
- No dispone de modo thinking, visión, audio ni capacidades generativas.
- Multilingüismo limitado al lituano; el backbone XLM-RoBERTa es multilingüe, pero el ajuste fino está orientado exclusivamente a esta lengua.

## Casos de uso

- Edición y corrección de textos lituanos: el modelo marca automáticamente la acentuación de cada palabra, lo que permite a correctores y editores revisar y aplicar las marcas con una tasa de acierto superior al 99 % a nivel de token en textos parlamentarios.
- Enseñanza del lituano como lengua extranjera: genera material didáctico con acentuación correcta a partir de textos planos, útil para ejercicios de pronunciación y para ilustrar patrones de sílaba tónica.
- Lexicografía y elaboración de diccionarios: permite anotar automáticamente entradas y ejemplos con marcas acentuales, reduciendo el trabajo manual en corpus y glosarios.
- Síntesis de voz y prosodia: la predicción de la sílaba tónica y su marca sirve como entrada para sistemas TTS que necesitan información de acento léxico para generar entonación natural en lituano.
- Procesamiento de transcripciones parlamentarias y administrativas: el modelo se evaluó específicamente sobre documentos de este género (7.138 frases, 80.222 tokens), por lo que encaja en pipelines de normalización de actas y boletines oficiales.
- Investigación en morfofonología computacional: proporciona una línea base reproducible para estudiar la acentuación lituana y comparar enfoques léxicos, neuronales y ensembles, con intervalos de confianza y pruebas de McNemar publicadas.
- Preprocesado para reconocimiento de voz: la anotación acentual puede emplearse para enriquecer transcripciones y mejorar modelos acústicos que se beneficien de información de acento.

## Benchmarks y rendimiento

Los resultados publicados comparan el modelo con sistemas léxicos, LitLat-BERT ONNX, el checkpoint base y el ensemble de la herramienta. Las métricas son de concordancia con la capa automática del corpus (Suite 2) y de exactitud frente a acentuación manual (Suite 3).

Suite 2 (7.138 frases, 80.222 tokens, documentos parlamentarios, referencia automática):

| Sistema | Concordancia por token | Frases completas | ECE |
|---|---|---|---|
| Lexicon-Only | 97,30 % | 75,74 % | 0,0514 |
| LitLat-BERT ONNX | 89,49 % | 36,55 % | 0,0701 |
| Banano-kirtis-v2 | 98,01 % | 80,41 % | 0,0169 |
| kirtis-v1 (standalone) | 99,61 % | 95,83 % | 0,0020 |
| kirtis-v2 (standalone) | 99,61 % | 95,80 % | 0,0019 |
| kirtis Ensemble | 99,58 % | 95,46 % | 0,0061 |
| kirtis Ensemble (kirtis-v1) | 99,66 % | 96,27 % | 0,0045 |

Desglose por estrato (Suite 2, % de concordancia):

| Sistema | Palabras regulares (79.031) | Mayúsculas (87) | Sin marca (1.104) | Homógrafos (6.650) | Fuera de léxico (2.500) |
|---|---|---|---|---|---|
| Lexicon-Only | 97,38 | 88,51 | 92,66 | 88,71 | 51,92 |
| LitLat-BERT ONNX | 89,80 | 0,00 | 74,18 | 85,85 | 73,56 |
| Banano-kirtis-v2 | 98,10 | 0,00 | 99,55 | 99,55 | 93,12 |
| kirtis-v1 (standalone) | 99,72 | 0,00 | 99,55 | 99,62 | 93,36 |
| kirtis-v2 (standalone) | 99,72 | 0,00 | 99,46 | 99,59 | 93,48 |
| kirtis Ensemble | 99,64 | 93,10 | 95,83 | 99,43 | 93,56 |

Suite 3 (3.619 frases, 42.793 tokens de ficción y poesía con acentuación manual):

| Sistema | Exactitud por token | Frases completas | Letra correcta, cualquier marca | ECE |
|---|---|---|---|---|
| Lexicon-Only | 91,40 % | 45,57 % | 92,97 % | 0,0732 |
| LitLat-BERT ONNX | 90,99 % | no disponible en el extracto | no disponible | no disponible |

Comparaciones pareadas destacadas (Suite 2): kirtis-v2 frente a kirtis-v1 no muestra diferencia significativa (19 aciertos exclusivos frente a 19, p = 1,000); el ensemble con kirtis-v2 frente a kirtis-v1 standalone arroja +0,05 pp (p = 0,015). No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval o GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 2,2 GB solo de pesos (558,9 M de parámetros); en fp16, alrededor de 1,1 GB; en int8, unos 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100 o RTX 4090 no son necesarias, pero ofrecen mayor throughput en lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 2070 o superiores; también en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` con `AutoModelForTokenClassification`, ONNX Runtime (el ecosistema incluye variantes ONNX de modelos comparables), y servidores de inferencia tipo TGI o vLLM si se adapta la cabeza de clasificación.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kirtis-v1 | 558,9 M (100,8 M entrenados) | XLM-RoBERTa (512 típico) | Acentuación lituana (37 clases) | CC-BY-4.0 | Hugging Face |
| banano-kirtis-v2 | 558,9 M (checkpoint base) | XLM-RoBERTa | Acentuación lituana | CC-BY-4.0 | Hugging Face |
| LitLat-BERT ONNX | No disponible | No disponible | Acentuación lituana | No disponible | ONNX |
| Lexicon-Only (kirtis) | No aplica (léxico) | No aplica | Acentuación por diccionario | No disponible | Repositorio Algiras/kirtis |

En Suite 2, kirtis-v1 supera a banano-kirtis-v2 en concordancia por token (99,61 % frente a 98,01 %) y en frases completas (95,83 % frente a 80,41 %), y a LitLat-BERT ONNX de forma amplia (89,49 %). Frente al enfoque léxico, la mejora es de más de dos puntos en tokens y de veinte puntos en frases completas, especialmente en palabras fuera de léxico (93,36 % frente a 51,92 %).

## Limitaciones y advertencias

- La referencia de entrenamiento y de la Suite 2 es una capa de acentuación automática no verificada manualmente; los resultados miden concordancia con esa anotación, no exactitud absoluta.
- El rendimiento cae a 0,00 % en palabras en mayúsculas sostenidas cuando se evalúa de forma aislada, aunque el ensemble con léxico lo recupera hasta el 93-95 %.
- En la Suite 3 (ficción y poesía con acentuación manual), el modelo no aparece con resultados propios en el extracto disponible; el mejor sistema listado es el léxico con 91,40 %, lo que sugiere que la generalización a géneros literarios y vocabulario fuera del corpus parlamentario es más limitada.
- Riesgo de sesgo de género y de dominio: el corpus de entrenamiento son transcripciones parlamentarias, por lo que la distribución léxica y estilística está sesgada hacia ese registro.
- Riesgo de alucinación en el sentido de asignar una marca acentual incorrecta a palabras desconocidas o ambiguas; el ECE de 0,0020 en Suite 2 indica buena calibración en ese dominio, pero no se ha medido en otros.
- Licencia CC-BY-4.0: permite uso comercial con atribución; no se especifican restricciones adicionales, pero conviene revisar los términos del corpus de entrenamiento y del checkpoint base.
- El modelo solo cubre lituano; no debe usarse para otras lenguas aunque el backbone sea multilingüe.
- No es un modelo generativo: no puede emplearse para chat, resumen ni generación de código.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Algimantas/kirtis-v1
- Checkpoint base: https://huggingface.co/kristijonas/banano-kirtis-v2
- Corpus de entrenamiento: https://huggingface.co/datasets/meldynamics/lt-stressed-corpus
- Repositorio de la herramienta: https://github.com/Algiras/kirtis
- Script de entrenamiento: https://github.com/Algiras/kirtis/blob/main/training/train_kirtis_v1.py
- Runner de benchmarks: https://github.com/Algiras/kirtis/blob/main/benchmarks/runner.py
