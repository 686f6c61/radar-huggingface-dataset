# iatagun/DizgeBERT-G2PTTS

## Resumen

DizgeBERT-G2PTTS es un modelo experimental de procesamiento del turco diseñado como front-end completo para sistemas de síntesis de voz (TTS). Desarrollado por el autor independiente iatagun, no es un generador de texto ni un modelo conversacional: es un extractor de características y etiquetador de tokens que, a partir de texto turco en bruto, produce por cada palabra tres salidas combinadas en una única secuencia de fonemas lista para TTS: la representación fonémica, la posición del acento léxico y el tipo de pausa prosódica posterior.

La arquitectura es una ELECTRA base turca (110 millones de parámetros) con la cabeza de embeddings y las seis capas inferiores congeladas, sobre la que se añaden dos cabezas lineales para acento y frontera prosódica. El modelo no funciona de forma aislada: es un pipeline híbrido en el que un módulo de reglas deterministas con diccionarios léxicos resuelve los casos inequívocos y solo recurre a la red neuronal cuando las reglas no deciden. Es relevante porque aborda una carencia concreta del ecosistema TTS turco: la ausencia de un front-end abierto que integre fonemización, acentuación y segmentación prosódica en una sola salida.

Se publica como versión de investigación v1, con límites explícitamente declarados por el autor, y no está pensado para producción sin validación adicional. Su licencia CC-BY-SA-4.0 permite uso comercial con atribución y compartir-al-igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA base turca (discriminador `dbmdz/electra-base-turkish-cased-discriminator`), embeddings y 6 capas inferiores congeladas, dos cabezas lineales (acento y frontera prosódica) |
| Parametros totales | 110.032.904 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 254 subtokens por fragmento; el texto largo se segmenta en fronteras de oración |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (repo de 0,4 GB) |
| Pipeline | token-classification / feature-extraction |
| Modelo base | iatagun/DizgeBERT-Dep |
| Dependencia externa | `dizge==0.1.6` para la generación de fonemas |
| Carga | `trust_remote_code=True` requerido (custom_code) |

## Arquitectura y entrenamiento

El modelo parte de DizgeBERT-Dep, un ELECTRA base turco con revision fija. Durante el ajuste se congelan los embeddings y las seis capas inferiores, y se entrenan las capas superiores junto con dos cabezas lineales: una para predecir la posicion del acento (distancia desde el final de la palabra, o ausencia de acento) y otra para predecir la frontera prosódica posterior a cada palabra (`0`, `ip`, `IP` o fin de oracion). La generacion de fonemas no la produce la red: la realizan reglas del paquete `dizge` mas diccionarios de pronunciacion en texto plano incluidos en `resources/`.

El entrenamiento usa etiquetas de acento destiladas del modulo de reglas sobre los treebanks turcos de Universal Dependencies (BOUN, IMST, Kenet) y sobre el corpus Antalia; no son etiquetas humanas. Las etiquetas de frontera se obtienen exclusivamente de Antalia (CC-BY-4.0, un solo hablante, unas 4,2 horas de lectura), midiendo el silencio entre palabras: menos de 60 ms se etiqueta como `0`, entre 60 y 250 ms como `ip`, y 250 ms o mas como `IP`. Se entrenan 4 epocas con tasa de aprendizaje 3e-5 para el cuerpo y 1e-3 para las cabezas, con Antalia duplicado. La seleccion de epoca prioriza la F1 de frontera y, entre las cercanas, la mejor concordancia de acento con UD; el umbral de decision es `tau=0,25`, fijado en validacion.

La innovacion principal es el diseno hibrido: la decision de acento es diccionario-primero, de modo que las reglas resuelven raices irregulares, cliticos, palabras sin vocal y refuerzos adjetivales, y solo los casos ambiguos pasan por la red. El autor advierte que la cabeza neuronal por si sola es insuficiente para el acento.

## Capacidades

- Fonemizacion de texto turco en una secuencia lista para TTS, con espacio entre palabras y marcas de acento (`ˈ`) y de frontera (`|` para `ip`, `‖` para `IP`).
- Prediccion del acento lexico como posicion desde el final de la silaba acentuada (`0` = ultima silaba, `None` = sin acento), con trazabilidad del origen (`kural:<etiqueta>` o `model`).
- Prediccion de frontera prosodica por palabra, combinada con la puntuacion (`;` fuerza al menos `IP`, `,` al menos `ip`).
- Normalizacion de entrada: expansion de numeros, abreviaturas y fechas, y separacion de puntuacion.
- Segmentacion de textos largos en fragmentos de hasta 254 subtokens respetando fronteras de oracion.
- Dos registros de pronunciacion configurables: `özenli` (cuidado, por defecto) y `gündelik` (coloquial).
- Reglas especificas para prestamos arabes, persas y occidentales, vocal larga, circunflejo (`â`, `î`) y armonia vocalica en `k/g/l`.
- Modo reducido sin fonemas (`phonemes=False`) para obtener solo acento y frontera.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Front-end de un sistema TTS turco: el modelo entrega directamente la secuencia de fonemas con acento y pausas que consume un sintetizador neuronal, eliminando la necesidad de encadenar modulos separados de fonemizacion y prosodia.
- Ajuste de prosodia en locucion sintetica: la prediccion de frontera (`0`/`ip`/`IP`) permite insertar pausas realistas en la sintesis y mejorar la naturalidad en frases largas.
- Preprocesado de corpus de voz para entrenamiento TTS: el modelo puede anotar audiolibros o transcripciones con fonemas y acentos de forma automatica, aunque el autor advierte que las etiquetas de acento son destiladas y requieren revision.
- Herramienta de investigacion linguistica: la salida por palabra incluye `stress_from_end`, `stress_src`, `boundary` y `p_break`, lo que permite analizar el comportamiento del acento turco y auditar que decisiones toma la regla frente al modelo.
- Sistemas de lectura asistida o accesibilidad: conversion de texto turco a una representacion fonetica con marcas de acento util para usuarios con dificultades lectoras o para entrenamiento de pronunciacion.
- Integracion en pipelines de diccionarios editables: los recursos `resources/*.tsv` y `*.txt` son texto plano y el autor acepta correcciones, de modo que un equipo puede adaptar el lexicon a un dominio concreto (medico, legal, nombres propios) sin reentrenar.
- Evaluacion comparativa de front-ends TTS: sirve como referencia abierta para medir la calidad de fonemizacion y acentuacion frente a reglas puras o modelos propietarios.

## Benchmarks y rendimiento

Los unicos resultados publicados corresponden a una prueba ciega de acento sobre 97 palabras aisladas, sin contexto de oracion y con un unico anotador (el propio autor):

| Sistema | Precision |
|---|---|
| DizgeBERT-G2PTTS (hibrido) | 90/97 = 92,8 % (IC 95 %: 87,6-97,9) |
| Heuristica "siempre ultima silaba" | 81/97 = 83,5 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, y no serian aplicables dado que el modelo no es generativo. Tampoco hay cifras publicadas de F1 de frontera ni de calidad de fonemizacion mas alla de la mencion a una prueba de ida y vuelta sobre 263 oraciones con coincidencia exacta.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 110 millones de parametros; en fp32 ocupa aproximadamente 0,44 GB de pesos y en fp16 unos 0,22 GB. Con overhead de activaciones, la inferencia cabe holgadamente en 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`; requiere el paquete `dizge==0.1.6` instalado. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y por su naturaleza de clasificador de tokens no son el marco natural.
- Latencia y throughput: no disponible. El procesamiento se hace por fragmentos de hasta 254 subtokens, lo que acota el coste por llamada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencias conceptuales de la misma categoria (front-ends TTS para turco), existirian fonemizadores basados en reglas como el propio paquete `dizge` y los modulos de pronunciacion de sistemas TTS comerciales, pero no se han aportado datos de parametros, contexto ni rendimiento que permitan una comparacion rigurosa. Se indica, por tanto, "no disponible".

## Limitaciones y advertencias

- Version experimental v1: el autor declara explicitamente que no esta disenada para produccion.
- Las etiquetas de acento son destiladas del modulo de reglas, no anotadas por humanos, lo que introduce circularidad en la evaluacion y riesgo de heredar los errores de las reglas.
- La cabeza neuronal por si sola es insuficiente para el acento; el modelo depende de los diccionarios de `resources/` y del paquete `dizge`, lo que complica el despliegue y la reproducibilidad.
- La cobertura de pronunciacion esta limitada al lexicon: los prestamos no incluidos reciben la lectura por defecto de `dizge`.
- Las fronteras prosodicas se entrenaron con un unico hablante y unas 4,2 horas de audio, por lo que pueden no generalizar a otros estilos, velocidades o variedades del turco.
- La prueba de acento es pequena (97 palabras), sin contexto, con un solo anotador; el intervalo de confianza es amplio y no debe extrapolarse a texto continuo.
- Riesgo de alucinacion en el sentido de predicciones de acento o frontera incorrectas en palabras fuera de vocabulario o en estructuras morfologicas no vistas.
- Solo soporta turco; no hay capacidades multilingues.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribucion, pero obliga a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios que no quieran liberar sus adaptaciones.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de usarlo en entornos sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iatagun/DizgeBERT-G2PTTS
- Modelo base: https://huggingface.co/iatagun/DizgeBERT-Dep
- Paquete `dizge` en PyPI: https://pypi.org/project/dizge/
- Corpus Antalia: https://huggingface.co/datasets/cloud0day3/antalia-voice-corpus
- Modelo ELECTRA base turco: https://huggingface.co/dbmdz/electra-base-turkish-cased-discriminator
- Universal Dependencies (treebanks turcos BOUN, IMST, Kenet): https://universal-dependencies.org/
