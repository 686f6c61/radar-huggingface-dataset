# i4ds/AlemanicWikiPublishedTranslator

## Resumen

AlemannicWiki Published Translators es una familia de seis checkpoints basados en google-t5/t5-base, desarrollados por el Institute for Data Science (i4ds) de la FHNW (University of Applied Sciences and Arts Northwestern Switzerland). El modelo resuelve la traduccion automatica de aleman estandar a aleman suizo (gsw), incluyendo un subconjunto de variantes que verbalizan numeros escritos con digitos a su forma hablada en dialecto suizo. Es relevante porque aborda un par de lenguas con recursos limitados y una tradicion escrita escasa, y porque el tratamiento de numerales en dialectos es un problema practico poco cubierto por modelos multilingues generalistas.

El repositorio no es un unico modelo, sino un indice: cada subcarpeta contiene un checkpoint T5-base independiente con su propio tokenizador y pesos. Los seis checkpoints se diferencian en los datos de entrenamiento (SwissDial, AlemannicWiki o la union de ambos) y en el tipo de objetivo (numeros en su representacion original o verbalizados). La arquitectura es un transformer encoder-decoder estandar con unos 220 millones de parametros, sin innovaciones arquitectonicas propias.

La seleccion del checkpoint depende del caso de uso: para traduccion general con cobertura amplia conviene `sd_aw` o `aw`, mientras que para producir texto con numeros escritos en palabras hay que usar los variantes `_written` o `aw_numbers`. El modelo esta pensado para inferencia con prompts de traduccion en formato fijo y no aplica procesamiento de texto a nivel de aplicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5) |
| Parametros totales | Aproximadamente 220 millones (t5-base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; la evaluacion usa 256 tokens de entrada y 128 de salida como maximo |
| Tipos de cuantizacion | No disponible (pesos safetensors en precision completa; admite cuantizacion posterior con herramientas externas) |
| Idiomas soportados | Aleman (de) y aleman suizo (gsw) |
| Licencia | No se declara una licencia global para los checkpoints; el t5-base subyacente es Apache-2.0, el dataset AlemannicWiki es CC BY-SA 4.0 y SwissDial tiene terminos de uso solo para investigacion |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de google-t5/t5-base, un transformer encoder-decoder con atencion completa y alrededor de 220 millones de parametros. No incorpora mecanismos de atencion lineal, decodificacion especulativa ni modulos MoE; la innovacion esta en los datos y en el objetivo de entrenamiento, no en la arquitectura. El repositorio contiene seis checkpoints entrenados de forma independiente, cada uno con su tokenizador y seleccionado por validacion tras diez epocas completas.

Los datos de entrenamiento combinan SwissDial (30.080 pares para el checkpoint `sd`), AlemannicWiki (294.682 pares para `aw`) y su union (324.762 pares para `sd_aw`). Las variantes `_written` reentrenan sobre objetivos con numeros escritos en palabras (30.099 pares para `sd_written`, 292.907 para `aw_written`) y `aw_numbers` anade 295.000 pares sinteticos y de Commons de traduccion numerica, alcanzando 587.907 pares. Los checkpoints con objetivo original conservan la representacion numerica del corpus de origen. La evaluacion se realizo con cuatro haces, 256 tokens de origen y 128 tokens nuevos, y las metricas BLEU y chrF se calcularon con SacreBLEU 2.6.0.

## Capacidades

- Traduccion de aleman estandar a aleman suizo (gsw) en variantes regionales: Bern, Basel, Lucerne, St. Gallen, Zurich, ademas de Graubunden, Valais y Aargau y una forma generica.
- Verbalizacion de numeros: conversion de cifras a su forma escrita en dialecto suizo en los checkpoints `_written` y `aw_numbers`.
- Generacion de texto secuencia a secuencia mediante prompts con la forma exacta `translate German to <region> Swiss German: <text>`.
- Cobertura de dos datasets de referencia (SwissDial y AlemannicWiki) con estilos y ortografia dependientes del corpus de entrenamiento.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion de articulos de Wikipedia al aleman suizo: el checkpoint `aw` o `sd_aw` traduce entradas enciclopedicas manteniendo el registro formal y la terminologia, adecuado por su entrenamiento sobre el corpus AlemannicWiki.
- Localizacion de contenido editorial y divulgativo: util para medios o instituciones que publican en dialecto suizo y necesitan versiones regionales con la variante correcta mediante el prompt de region.
- Verbalizacion de cifras en textos hablados: el checkpoint `aw_numbers` convierte importes, fechas y cantidades a palabras en dialecto, util para subtitulado, audiolibros o lectura asistida.
- Generacion de material didactico para aprendizaje del aleman suizo: los pares aleman-dialecto permiten crear ejercicios y glosas con variantes regionales controladas por prompt.
- Investigacion en traduccion de lenguas de bajos recursos: los seis checkpoints y las metricas publicadas sirven como linea base reproducible para experimentos con dialectos alemanicos.
- Preprocesamiento para sintesis de voz en dialecto: la salida verbalizada de numeros reduce errores de pronunciacion en sistemas TTS que leen texto suizo.
- Normalizacion de textos para archivo o patrimonio digital: conversion de documentos con cifras a una forma escrita homogenea en dialecto para su conservacion.

## Benchmarks y rendimiento

Resultados publicados por el autor con predicciones en bruto, cuatro haces, 256 tokens de origen y 128 nuevos. WER en porcentaje tras normalizacion; BLEU y chrF con SacreBLEU 2.6.0.

Comparacion con referencia original:

| Modelo | SD chrF | SD BLEU | SD WER | AW chrF | AW BLEU | AW WER |
|---|---:|---:|---:|---:|---:|---:|
| SD | 83,94 | 58,92 | 24,01 | 66,58 | 28,14 | 48,93 |
| AW | 62,57 | 19,45 | 57,51 | 79,52 | 51,85 | 31,27 |
| SD+AW | 83,13 | 56,86 | 25,86 | 79,50 | 51,64 | 31,22 |

Comparacion con referencia escrita (solo modelos entrenados con objetivos verbalizados):

| Modelo | SD chrF | SD BLEU | SD WER | AW chrF | AW BLEU | AW WER |
|---|---:|---:|---:|---:|---:|---:|
| SD written | 84,23 | 59,03 | 23,99 | 61,48 | 22,90 | 54,16 |
| AW written | 62,93 | 19,47 | 57,01 | 78,20 | 49,60 | 33,49 |
| AW written + N | 62,75 | 19,18 | 57,29 | 78,80 | 50,65 | 32,48 |

El conjunto SD usa 316 ejemplos de SwissDial con referencias escritas en dialecto (22 entradas alemanas con digitos); AW usa 700 ejemplos fijos de AlemannicWiki. El modelo SD-written corregido produce salida sin digitos en 289 de 293 entradas de Wikipedia con cifras, frente a 293 de 293 de los modelos AW escritos; la ausencia de digitos no garantiza la preservacion del valor numerico.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB en fp32 para t5-base (aproximadamente 900 MB de pesos), y menos de 1 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU para volumenes bajos.
- Cabe en GPU consumer y en hardware integrado; no requiere A100 ni H100.
- Opciones de despliegue: transformers (AutoModelForSeq2SeqLM), vLLM, TGI, llama.cpp y Ollama no soportan T5 de forma nativa en todos los casos; la via documentada es transformers. El repositorio ocupa 6,2 GB porque contiene los seis checkpoints, pero cada subcarpeta es mucho menor.
- Latencia y throughput: no disponibles en la informacion proporcionada; con cuatro haces y 128 tokens de salida la generacion es secuencial y mas lenta que con decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlemannicWiki Published Translators | ~220 M (t5-base) | No disponible (evaluado a 256/128) | Traduccion de aleman a aleman suizo con verbalizacion numerica | No declarada globalmente | Hugging Face |
| google-t5/t5-base | ~220 M | 512 tokens | Modelo generico multilingue, sin especializacion en dialecto | Apache-2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-de-gsw | No disponible | No disponible | Traduccion neuronal aleman-gsw (OPUS-MT) | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con estos modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia de los checkpoints no se declara de forma global; el uso comercial requiere revisar los terminos de SwissDial (uso solo para investigacion) y del dataset AlemannicWiki (CC BY-SA 4.0), que pueden condicionar la distribucion derivada.
- La cobertura regional no es homogenea: el prompt admite varias regiones, pero el soporte de conversion numerica solo cubre cinco dialectos, con proxies y alternativas documentadas para el resto.
- La ortografia y el estilo de traduccion dependen del corpus de entrenamiento, por lo que la salida puede no coincidir con la convencion ortografica de una region concreta.
- La ausencia de digitos en la salida no garantiza que el valor numerico se haya preservado; el autor lo advierte explicitamente.
- Los resultados se obtuvieron con una sola semilla y presupuestos de pasos distintos entre checkpoints, lo que limita la comparacion directa entre ellos.
- SwissDial incluye reutilizacion de fuentes entre dialectos; el paper distingue el test completo de un diagnostico con fuentes no vistas.
- El modelo no aplica procesamiento de texto a nivel de aplicacion y espera un formato de prompt exacto; desviarse de el degrada la calidad.
- Riesgo de alucinacion en terminos y nombres propios no vistos en entrenamiento, propio de un modelo de 220 millones de parametros.
- No soporta tool calling, agentes ni razonamiento multi-paso; no es adecuado para tareas fuera de la traduccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/i4ds/AlemanicWikiPublishedTranslator
- Modelo base: https://huggingface.co/google-t5/t5-base
- Dataset AlemannicWikiPublished: https://huggingface.co/datasets/i4ds/AlemannicWikiPublished
- Dataset SwissDial: https://huggingface.co/datasets/i4ds/swissdial
- Pares de traduccion numerica: https://huggingface.co/datasets/i4ds/german_numbers_labeled_published
