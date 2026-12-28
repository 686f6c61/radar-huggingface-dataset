# mynlp/enju3

## Resumen

Enju 3 es una reimplementación del parser HPSG (Head-driven Phrase Structure Grammar) para inglés, desarrollada por Yusuke Miyao bajo la organización mynlp. El repositorio `mynlp/enju3` en Hugging Face distribuye modelos entrenados que analizan texto en inglés en estructuras de frase y relaciones de predicado-argumento (sujeto lógico, objeto, etc.) con una gramática de amplia cobertura. El modelo base es `FacebookAI/roberta-base`, afinado como supertagger con clasificadores para entradas léxicas y etiquetas POS, y combinado con un modelo de desambiguación log-lineal sobre el bosque de análisis.

La relevancia actual del modelo reside en que sustituye a Enju 2 y simplifica el despliegue del parser, manteniendo la precisión del analizador HPSG original. Con cuatro variantes según el treebank de entrenamiento (WSJ, GENIA, Brown y combinada), el repositorio ofrece F1 por encima de 94 en WSJ y de 90 en GENIA para relaciones de predicado-argumento, con velocidades cercanas a las 450 frases por segundo en una A100.

El modelo es de uso gratuito bajo licencia Apache 2.0, pero el contenido del repositorio (unos 1,0 GB) incluye supertagger, modelo de desambiguación y gramática con plantillas léxicas, no los treebanks originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Supertagger basado en RoBERTa-base con clasificadores de entradas léxicas y POS, más modelo de desambiguación log-lineal sobre bosque de análisis y gramática HPSG |
| Parametros totales | No disponible (el modelo base es RoBERTa-base; el repositorio pesa 1,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (para el supertagger); el resto de componentes del directorio en formatos propios del proyecto Enju 3 |

## Arquitectura y entrenamiento

El modelo combina un supertagger neural —un `roberta-base` afinado con clasificadores de entradas léxicas y etiquetas POS— con un modelo de desambiguación log-lineal que puntúa el bosque de análisis generado por la gramática HPSG. La gramática y las plantillas léxicas provienen de Enju 2 y se extraen de los treebanks convertidos mediante `enju3-devel`, con los mismos particionados de Enju 2.

El entrenamiento se realizó sobre tres treebanks convertidos: la parte WSJ del Penn Treebank 3 (secciones 02-21 para entrenamiento, 22 para desarrollo, 23 para test), el GENIA treebank (abstracts 1-1600, 1601-1800 y 1801-1999) y la parte Brown del Penn Treebank 3 (árboles con N mod 10 = 1..8, 9 y 0). Los cuatro modelos distribuidos (`wsj`, `wsj-genia`, `wsj-brown` y `wsj-genia-brown`) difieren en el subconjunto de datos de entrenamiento utilizado. No se indica en la información disponible el uso de RLHF, DPO ni otras técnicas de entrenamiento por preferencias.

## Capacidades

- Análisis sintáctico completo en inglés con estructuras de frase HPSG.
- Extracción de relaciones de predicado-argumento (sujeto lógico, objeto y otros argumentos del verbo).
- Etiquetado POS y supertagging como componentes del análisis.
- Tokenización y segmentación oracional en estilo Penn Treebank.
- Salida en TSV, XML, stand-off y JSON (`-xml`, `-so`, `-json`).
- Uso de GPU CUDA o MPS si está disponible.
- Capacidades multilingües: no (solo inglés).

## Casos de uso

- Extracción de estructura de predicado-argumento en corpus de noticias: los modelos basados en WSJ permiten poblar bases de conocimiento con sujetos, objetos y otros argumentos de los verbos a partir de artículos periodísticos en inglés.
- Análisis de literatura biomédica: la variante `wsj-genia` obtiene F1 de 90,53 en GENIA, por lo que sirve para extraer relaciones de predicado-argumento de abstracts y textos biomédicos.
- Procesamiento de ficción y texto general: `wsj-brown` y la variante combinada atienden géneros con vocabulario y construcciones distintas a las de noticias, con F1 cercano a 91,7 en Brown.
- Análisis lingüístico y corpus paralelos: la salida en JSON o XML permite integrar las anotaciones HPSG en pipelines de investigación lingüística o en sistemas de anotación de corpus.
- Preprocesado para sistemas de extracción de información: al disponer de sujeto y objeto lógicos por verbo, el parser sirve como paso previo para sistemas de question answering y desambiguación de entidades.
- Procesamiento de alto rendimiento: con unas 467 frases por segundo en una A100 (modelo combinado), es viable analizar corpus de gran volumen en modo batch con `--one-per-line`.

## Benchmarks y rendimiento

| Modelo | WSJ 23 | GENIA | Brown | Velocidad (frases/s) |
|---|---|---|---|---|
| `wsj` | 94,31 | 87,29 | 89,79 | 434 |
| `wsj-genia` | 94,34 | 90,32 | 89,61 | 461 |
| `wsj-brown` | 94,45 | 87,40 | 91,64 | 440 |
| `wsj-genia-brown` | 94,51 | 90,53 | 91,69 | 467 |

Los valores indican F1 etiquetado en relaciones de predicado-argumento sobre la partición de test final de cada treebank (WSJ sección 23, GENIA abstracts 1801-1999, Brown N mod 10 = 0). Las velocidades se midieron sobre las tres partes conjuntas en una NVIDIA A100 de 40 GB con un Intel Xeon Platinum 8360Y y dos hilos de análisis.

## Requisitos de hardware

- Repositorio de aproximadamente 1,0 GB, con cada directorio de modelo en torno a 260 MB.
- GPU recomendada en los benchmarks: NVIDIA A100 de 40 GB; el autor indica que se usa GPU CUDA o Apple MPS si está disponible, pero no especifica requisitos mínimos de VRAM.
- No se indica si cabe en GPU de consumo (RTX 4090, etc.).
- Opciones de despliegue: ejecución desde el repositorio `mynlp/enju3` mediante `uv run enju parse --model ...`, descargando el modelo con `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Velocidad observada: entre 434 y 467 frases por segundo con A100 y dos hilos de análisis; la latencia por frase no se publica.

## Comparativa con modelos similares

No se han incluido modelos comparables en la información disponible.

## Limitaciones y advertencias

- Solo inglés; la tokenización de las frases es obligatoria y en estilo Penn Treebank, de modo que los errores de tokenización se convierten en errores de análisis.
- La gramática se extrae de los treebanks, por lo que construcciones raras o vocabulario de otros géneros pueden analizarse con menor precisión.
- La salida es la de la gramática de Enju 2, con los formatos documentados en el repositorio.
- La licencia Apache 2.0 permite uso comercial, pero la gramática deriva de Enju 2 con copyright de la Universidad de Tokio bajo la misma licencia.
- El repositorio no incluye los treebanks originales de Penn ni GENIA, por lo que no se puede reevaluar ni reentrenar sin disponer de ellos por separado.
- No se han publicado datos sobre sesgos o tasas de alucinación en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mynlp/enju3
- Repositorio Enju 3: https://github.com/mynlp/enju3
- Repositorio de desarrollo y conversión de treebanks: https://github.com/mynlp/enju3-devel
- Documentación de formatos de salida: https://github.com/mynlp/enju3/blob/main/docs/output-formats.md
- Referencia del asistente usado en el desarrollo: https://claude.com/claude-code
