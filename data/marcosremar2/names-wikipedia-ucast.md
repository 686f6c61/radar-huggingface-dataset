# marcosremar2/names-wikipedia-ucast

## Resumen

`marcosremar2/names-wikipedia-ucast` es un recurso léxico derivado de Wikipedia para la corrección de nombres propios en transcripciones de reconocimiento automático del habla (ASR). No es un modelo de red neuronal ni un checkpoint entrenado, sino un fichero de datos (`names-<lang>.bin`) de aproximadamente 0,1 GB que contiene unos 320.000 nombres por idioma, cada uno con su frecuencia de aparición en artículos de Wikipedia (en escala logarítmica), una representación aproximada de su pronunciación y hasta 24 palabras de contexto habituales. Solo incluye recuentos y listas de palabras: no contiene ninguna frase de ningún artículo.

Lo desarrolla `marcosremar2` como complemento de `ucast-engine`, una herramienta que emplea este léxico para sustituir nombres escritos "por oído" por el nombre real existente más plausible (por ejemplo, "Nigata" → "Niigata"). El fichero se ubica en la carpeta del modelo Parakeet Ultra, y solo se necesita el idioma hablado. Cubre portugués, español, francés e inglés.

Su relevancia radica en que ofrece una mejora medible en la exactitud de nombres propios sin necesidad de reentrenar el ASR: en 3.431 enunciados leídos no usados para ajuste (FLEURS, CoVoST 2) corrigió 144 nombres y estropeó 2, elevando la tasa de aciertos del 77,7 % al 82,4 %. En 1.200 enunciados espontáneos (VoxPopuli) corrigió 7 sin introducir errores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal: es un léxico/fichero de datos para post-procesado de ASR (herramienta `ucast-engine` sobre Parakeet Ultra) |
| Parametros totales | No disponible (no es un modelo de parámetros) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica; el motor usa hasta 24 palabras de contexto por nombre) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | Portugués (pt), español (es), francés (fr), inglés (en) |
| Licencia | CC BY-SA 3.0 |
| Formato de pesos | Fichero binario propietario del motor: `names-<lang>.bin` (sin safetensors ni GGUF) |

## Arquitectura y entrenamiento

No se trata de un modelo con arquitectura transformer, MoE ni SSM. Es un recurso generado a partir de Wikipedia mediante el conjunto `wikimedia/wikipedia` en la revisión `b04c8d1ceb2f5cd4588862100d08de323dccfbaa`. El proceso consistió en contar, filtrar y empaquetar la información: para cada nombre se almacena su frecuencia en artículos (log), una representación fonética aproximada y hasta 24 palabras que suelen aparecer a su alrededor.

El procedimiento de construcción está en `bench/stt/names/` de `ucast-engine`. Para evitar contaminación con las pruebas, se excluyesen las frases que compartan cinco palabras consecutivas con los conjuntos de test. La corrección se realiza mediante `ucast-engine`, que coloca el nombre real en lugar del transcrito erróneamente por el reconocedor. No consta entrenamiento con RLHF/DPO ni afinamiento neural, al no ser un modelo de aprendizaje automático en el sentido habitual.

## Capacidades

- Corrección de nombres propios mal transcritos por ASR ("Nigata" → "Niigata").
- Léxico multilingüe con alrededor de 320.000 nombres por idioma (pt, es, fr, en).
- Uso de pronunciación aproximada y contexto de hasta 24 palabras para desambiguar.
- Integración directa con Parakeet Ultra; requiere solo el idioma hablado.
- No realiza generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- No es un modelo conversacional ni una API de inferencia.

## Casos de uso

- Transcripción de noticias y boletines: corrige nombres de personas, lugares y entidades que el ASR escribe fonéticamente, usando el contexto de 24 palabras y la frecuencia en Wikipedia para elegir la forma canónica.
- Subtitulado y archivado de vídeo en varias lenguas: al ser multilingüe (pt, es, fr, en), permite aplicar el mismo mecanismo a contenidos localizados sin reentrenar el reconocedor.
- Investigación lingüística y de ASR: útil como baseline reproducible para estudiar el impacto de la corrección léxica sobre la exactitud de entidades nombradas.
- Preprocesado para indexación de audio: mejora la calidad de transcripciones destinadas a búsqueda por texto evitando errores en nombres propios.
- Atención al cliente por voz: reduce el impacto de nombres mal transcritos en registros de conversación, si bien no se ha medido en teléfono (ver limitaciones).
- Evaluación y benchmarking de ASR: el diseño y las métricas publicadas (FLEURS, CoVoST 2, VoxPopuli) sirven como plantilla de medición de aciertos en nombres propios.

## Benchmarks y rendimiento

Resultados de corrección de nombres propios en transcripciones de ASR:

| Conjunto | Tamaño | Nombres corregidos | Nombres estropeados | Acierto de nombres |
|---|---|---|---|---|
| FLEURS + CoVoST 2 (leídos, no usados para ajuste) | 3.431 enunciados | 144 | 2 | 77,7 % → 82,4 % |
| VoxPopuli (espontáneos) | 1.200 enunciados | 7 | 0 | No disponible |

No se han publicado resultados de benchmarks sobre ruido, campo lejano o uso telefónico.

## Requisitos de hardware

- No requiere GPU: es un fichero de datos de unos 0,1 GB que se usa como post-procesado.
- No aplican requisitos de VRAM para inferencia ni cuantización.
- Se aplica en la carpeta del modelo Parakeet Ultra; el coste de cómputo depende del ASR subyacente.
- Latencia y throughput: no disponibles; la operación descrita es una sustitución léxica en post-procesado.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; forma parte de `ucast-engine`.

## Comparativa con modelos similares

No disponible: no se identifican en la información proporcionada modelos comparables de léxico de nombres para corrección de ASR.

| Recurso | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| `marcosremar2/names-wikipedia-ucast` | Léxico/corrector de nombres ASR | pt, es, fr, en | CC BY-SA 3.0 | Hugging Face (0 descargas) |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Rendimiento no medido en condiciones de ruido, campo lejano ni teléfono.
- Riesgo de introducir nombres erróneos en casos límite: en las pruebas se estropearon 2 nombres de 3.431.
- Depende de Wikipedia como fuente; posibles sesgos necesariamente derivados de esa fuente (cobertura, prominencia).
- Enunciados con cinco palabras consecutivas compartidas con los test sets fueron excluidos; los resultados pueden no trasladarse a otros dominios.
- Licencia CC BY-SA 3.0: requiere atribución y compartir bajo la misma licencia; conviene revisar las obligaciones legales para uso producción y comercial.
- No es un modelo generativo ni ofrece API de inferencia en Hugging Face; el pipeline figura como no disponible.
- Fechas de creación/actualización (2027-01-02) y 0 descargas: recurso muy reciente, sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/marcosremar2/names-wikipedia-ucast
- Repositorio `ucast-engine`: https://github.com/marcosremar/ucast-engine
- Conjunto de datos `wikimedia/wikipedia`: no disponible (referencia en la model card, sin URL directa)
