# monydochev/bgmstress

## Resumen

bgmstress es un modelo neuronal de colocacion de acentos (stress marks) para bulgaro, desarrollado por monydochev y publicado en Hugging Face bajo licencia MIT. A diferencia de los enfoques clasicos basados en diccionario, este modelo decide la vocal acentuada de cada palabra a partir del contexto completo de la frase, lo que le permite resolver homografos que solo el contexto desambigua (por ejemplo, *ча̀са* frente a *часа̀*, o *Бо̀рис* frente a *Борѝс*) y palabras que no ha visto durante el entrenamiento. El modelo se distribuye en formato ONNX y esta disenado para ejecutarse en CPU convencional con onnxruntime, con una latencia declarada de aproximadamente 2 ms por frase en la variante pequena sobre un portatil.

La tarea se formula como token-classification sobre las vocales de cada palabra: para cada palabra de dos o mas silabas el modelo asigna una probabilidad a cada vocal y marca la mas probable. Antes de la inferencia, un normalizador convierte numeros, fechas, horas, unidades y abreviaturas a palabras escritas (con acento fijo en las palabras que genera el propio normalizador), de modo que la salida es texto listo para lectura con acentos. La model card declara una precision del 99,2 % (modelo `small`) y del 99,3 % (modelo `large`) sobre un conjunto de frases bulgaras leidas no visto durante el entrenamiento.

El modelo es relevante para pipelines de sintesis de voz (TTS) en bulgaro, normalizacion de texto y herramientas linguisticas donde la colocacion manual de acentos es costosa. Se ofrece en tres tamanos (`small` de 18 MB, `base` de 100 MB y `large` de 240 MB), con un espacio de demostracion en el navegador y una integracion declarada en el proyecto bgmtts del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo neuronal de token-classification; la model card no detalla la topologia interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX por tamano: `small` 18 MB, `base` 100 MB, `large` 240 MB) |
| Idiomas soportados | bulgaro (bg) |
| Licencia | MIT |
| Formato de pesos | ONNX (`stress_small.onnx`, `stress_base.onnx`, `stress_large.onnx`) |
| Tarea (pipeline) | token-classification |
| Entrada | texto en bulgaro (frase completa) |
| Salida | texto con marcas de acento; JSON por palabra con indice de vocal acentuada y probabilidades |
| Estilos de marca | acento grave (U+0300, por defecto), acento agudo (U+0301), prefijo `+` |
| Ejecucion | onnxruntime en CPU; tambien en navegador (demo en Hugging Face Spaces) |
| Tamano del repositorio | 0,4 GB |
| Descargas / likes | 0 descargas, 2 likes |

## Arquitectura y entrenamiento

La model card no especifica la topologia concreta del modelo (tipo de transformer, numero de capas, dimensiones ocultas ni numero de parametros). Lo que si describe es el planteamiento funcional: el modelo recibe la frase completa y, ademas, procesa cada palabra letra a letra, de modo que la representacion combina informacion local (las letras de la palabra) con informacion contextual (las palabras vecinas). Sobre esa representacion se realiza una clasificacion a nivel de vocal: para cada palabra de dos o mas silabas se emite una distribucion de probabilidad sobre sus vocales y se selecciona la de mayor probabilidad. El metodo `analyze()` expone esas probabilidades por vocal, lo que permite auditar la decision del modelo.

El pipeline incluye una etapa de normalizacion de texto previa a la inferencia que convierte numeros, fechas, horas, unidades y abreviaturas a su forma hablada en palabras; las palabras generadas por el normalizador llevan acento fijo y se marcan con `source: fixed`. Las marcas introducidas por el usuario (mediante `+` antes de la vocal o un acento tras ella) tienen prioridad y no se modifican (`source: yours`). No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que el entrenamiento se realizo en BRAIN++, la fabrica de IA bulgara integrada en la red de fabricas de IA de EuroHPC.

## Capacidades

- Colocacion automatica de acento en palabras bulgaras a partir del contexto de la frase completa, sin diccionario.
- Resolucion de homografos dependientes de contexto (por ejemplo, *ча̀са* / *часа̀*, *Бо̀рис* / *Борѝс*).
- Acentuacion de palabras no vistas durante el entrenamiento.
- Normalizacion de texto: expansion de numeros, fechas, horas, unidades y abreviaturas a palabras (incluye telefonos por grupos, simbolos como `= # @`, y tratamiento de `+` como signo de acento ante vocal o como "plus" en otro caso).
- Tres estilos de salida: acento grave (por defecto), acento agudo y prefijo `+`.
- Salida analitica por palabra: indice de la vocal acentuada, origen de la marca (`model`, `yours`, `fixed`) y probabilidades por vocal.
- Respeto de las marcas manuales del usuario.
- Ejecucion en CPU con onnxruntime y en navegador; soporte offline mediante `model_dir`.
- Interfaz de linea de comandos (`bgmstress`) y API de Python (`from bgmstress import Stress`).
- No se mencionan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, audio, tool calling ni comportamiento agentico.

## Casos de uso

- Sintesis de voz en bulgaro (TTS): el modelo inserta las marcas de acento antes de pasar el texto al sintetizador, lo que permite una pronunciacion correcta de homografos y palabras poco frecuentes; el autor lo integra en su proyecto bgmtts.
- Normalizacion de texto para lectura automatica: conversion de fechas, horas, importes, telefonos y unidades a palabras acentuadas, adecuada para sistemas de lectura de documentos o locucion automatica.
- Herramientas de apoyo a la edicion y correccion en bulgaro: generacion de texto acentuado para materiales didacticos, libros de texto o subtitulos, con la posibilidad de que el editor sobrescriba marcas concretas.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse en CPU con onnxruntime y una latencia declarada de unos 2 ms por frase en la variante `small`, encaja en pipelines de alto volumen donde no se dispone de aceleradores.
- Aplicaciones web en el navegador: el modelo ONNX `small` (18 MB) puede ejecutarse en el cliente, como demuestra el Space del autor, lo que permite acentuar texto sin enviar datos a un servidor.
- Preprocesado para otros sistemas de PLN en bulgaro: la salida por palabra con probabilidades por vocal puede usarse como caracteristica en correctores ortograficos, sistemas de transliteracion o analisis morfologico.
- Investigacion linguistica sobre el acento en bulgaro: el desglose de probabilidades por vocal y el origen de cada marca facilitan el analisis de casos ambiguos y la comparacion entre los tres tamanos del modelo.

## Benchmarks y rendimiento

| Metrica | `small` | `base` | `large` |
|---|---|---|---|
| Precision de vocal acentuada correcta (conjunto de frases leidas no visto) | 99,2 % | no disponible | 99,3 % |
| Tamano del fichero ONNX | 18 MB | 100 MB | 240 MB |
| Latencia declarada | ~2 ms por frase (portatil) | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros); el unico dato de evaluacion es la precision de acentuacion sobre el conjunto retenido indicado por el autor.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para onnxruntime sobre CPU convencional; la variante `small` ocupa 18 MB en disco y se declara en torno a 2 ms por frase en un portatil.
- VRAM: no aplica para ejecucion en CPU; no se proporcionan estimaciones de VRAM para GPU.
- GPU recomendadas: no disponibles; el autor no documenta despliegue en GPU.
- GPU de consumo: no se indica soporte ni requisitos; el enfasis esta en CPU y navegador.
- Despliegue: paquete Python instalable desde la wheel del repositorio, CLI `bgmstress`, API `Stress` con seleccion de tamano (`small`, `base`, `large`) y modo offline con `model_dir`; ejecucion en navegador mediante ONNX.
- No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Throughput y latencia: solo se documenta la latencia aproximada de la variante `small` (~2 ms por frase); no hay datos de throughput ni de latencia para `base` y `large`.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bgmstress (monydochev) | token-classification neuronal en ONNX | bulgaro | Acento por contexto, sin diccionario; tres tamanos (18/100/240 MB) | MIT | Hugging Face, wheel de Python, demo en Spaces |
| Acentuadores basados en diccionario | reglas + lexico | bulgaro y otras lenguas eslavas | Consulta de lexico; falla en homografos y palabras desconocidas | variable | variable |
| bgmtts (monydochev) | sistema TTS | bulgaro | Sintesis de voz que integra el acentuador `small` | no disponible en la informacion proporcionada | Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos alternativos comparables de la misma categoria, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Nombres propios raros y palabras cuyo acento depende de informacion externa a la frase pueden acentuarse de forma incorrecta; el autor recomienda marcarlas manualmente con `+`.
- Las palabras en alfabeto latino se dejan sin marca de acento.
- Las palabras de una sola silaba no reciben marca.
- El modelo solo cubre el bulgaro; no hay soporte multilingue declarado.
- No se detallan sesgos conocidos, tasas de alucinacion (la tarea es de clasificacion, no generativa) ni evaluaciones de robustez fuera del conjunto retenido.
- La licencia MIT permite uso comercial, pero el usuario debe verificar las dependencias del paquete y el normalizador incluido.
- El repositorio registra 0 descargas y 2 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion externa.
- No se documentan la arquitectura interna, el volumen de entrenamiento ni el proceso de evaluacion, lo que dificulta la reproducibilidad.
- La fecha de creacion del repositorio indicada en los metadatos (2026-11-30) debe tomarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/monydochev/bgmstress
- Demo en el navegador: https://huggingface.co/spaces/monydochev/bgmstress-demo
- Proyecto bgmtts (TTS en bulgaro que integra el modelo): https://huggingface.co/monydochev/bgmtts
- BRAIN++ (fabrica de IA bulgara, infraestructura de entrenamiento): https://brainplusplus.bg/
- EuroHPC AI Factories: https://eurohpc-ju.europa.eu/ai-factories_en
- Instalacion de la wheel: https://huggingface.co/monydochev/bgmstress/resolve/main/bgmstress-0.2.0-py3-none-any.whl
