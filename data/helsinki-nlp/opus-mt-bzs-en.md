# Helsinki-NLP/opus-mt-bzs-en

## Resumen

`Helsinki-NLP/opus-mt-bzs-en` es un modelo de traduccion automatica neuronal del proyecto OPUS-MT, desarrollado por el grupo de investigacion Helsinki-NLP de la Universidad de Helsinki. Traduce de `bzs` (lengua de signos brasilena) a ingles (`en`) y se distribuye bajo licencia Apache 2.0. Forma parte de la familia OPUS-MT, una coleccion de modelos de traduccion entrenados sobre el corpus paralelo OPUS.

El modelo utiliza una arquitectura transformer-align con preprocesamiento consistente en normalizacion de texto y tokenizacion SentencePiece. El repositorio ocupa 0.8 GB y se publico en marzo de 2022, con soporte para las librerias `transformers`, PyTorch y TensorFlow. Su relevancia practica es limitada pero concreta: cubre un par linguistico poco frecuente (lengua de signos a ingles) que la mayoria de los modelos de traduccion generalistas no contemplan, y lo hace con un modelo ligero, ejecutable en hardware modesto y con puntuacion BLEU de 44.5 sobre el conjunto de evaluacion JW300.

El modelo esta orientado exclusivamente a la tarea `translation`, no es un modelo conversacional ni generativo de proposito general: no incorpora modo de razonamiento, tool calling ni capacidad multilingue mas alla del par bzs-en.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-align (seq2seq, encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos PyTorch/TensorFlow; se puede convertir a GGUF con herramientas externas) |
| Idiomas soportados | bzs (origen), en (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch y TensorFlow (`transformers`); pesos originales en `opus-2019-12-18.zip` |

## Arquitectura y entrenamiento

Se trata de un modelo transformer-align de tipo encoder-decoder, el estandar de la familia OPUS-MT para traduccion automatica neuronal. El preprocesamiento combina normalizacion de texto y segmentacion con SentencePiece, lo que permite manejar vocabularios abiertos sin depender de tokenizadores especificos del par linguistico.

El entrenamiento utilizo el corpus paralelo OPUS, en concreto el conjunto `bzs-en` del proyecto. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO; en modelos de esta familia no es habitual. El paquete de pesos originales y los ficheros de evaluacion estan publicados en el servidor de CSC (enlaces en la seccion final).

## Capacidades

- Traduccion de texto de `bzs` a ingles.
- Procesamiento por lotes mediante la pipeline `translation` de `transformers`.
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- No incorpora soporte de tool calling ni function calling.
- No esta orientado a agentes ni a razonamiento multi-paso.
- No ofrece capacidades multilingues: unicamente el par bzs-en.
- No dispone de modo de pensamiento ni etiquetas think.
- No tiene capacidades de vision ni audio.

## Casos de uso

- Traduccion de documentacion accesible: conversion de textos o transcripciones en lengua de signos brasilena a ingles para publicacion en entornos internacionales.
- Subtitulado y transcripcion de contenido audiovisual: integrado en un pipeline que primero reconozca la lengua de signos y luego traduzca la glosa resultante al ingles.
- Investigacion en linguistica de lenguas de signos: generacion de traducciones de referencia para comparar con sistemas propios o para ampliar corpus paralelos.
- Servicios de atencion al publico con diversidad linguistica: traduccion de mensajes cortos en tiempo real desde un modelo de 0.8 GB desplegable en CPU.
- Evaluacion comparativa de MT: linea base ligera y de licencia permisiva frente a modelos multilingues de mayor tamano.
- Procesamiento por lotes en entornos con recursos limitados: al ser un modelo pequeno, permite traducir grandes volumenes de texto en CPU sin GPU dedicada.
- Integracion en aplicaciones web mediante la API de `transformers` o un endpoint HTTP propio.

## Benchmarks y rendimiento

| Testset | BLEU | chr-F |
|---|---|---|
| JW300.bzs.en | 44.5 | 0.605 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general, ya que el modelo solo realiza traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0.8 GB, por lo que en FP32 la inferencia cabe holgadamente en menos de 2 GB de memoria.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM; tambien es viable en CPU.
- Opciones de despliegue: `transformers` (PyTorch o TensorFlow), servidores de inferencia compatibles con `text2text-generation`, y conversion a GGUF mediante herramientas externas si se desea usar `llama.cpp`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Helsinki-NLP/opus-mt-bzs-en | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos OPUS-MT del par bzs-en | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Modelos de traduccion multilingues (p. ej. NLLB) | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables especificos para el par bzs-en con los que establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Riesgo de alucinacion y de traducciones incorrectas, especialmente en frases largas o fuera de dominio; el modelo no genera avisos de incertidumbre.
- Sesgos conocidos: no disponibles en la informacion proporcionada, aunque cualquier modelo entrenado sobre OPUS hereda los sesgos de sus corpus.
- Limitaciones de idioma: solo cubre el par bzs-en; no traduce al reves ni a otros idiomas.
- Limitacion de contexto: no se especifica la longitud maxima de secuencia; en modelos de esta familia suele ser de 512 tokens, pero debe verificarse antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; consultar los terminos del proyecto OPUS para detalles de citacion.
- No es un modelo conversacional: no responde a instrucciones generales, solo traduce.
- La calidad BLEU de 44.5 se ha medido sobre JW300, un corpus concreto; el rendimiento fuera de ese dominio puede degradarse.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-bzs-en
- README de OPUS-MT-train para bzs-en: https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/bzs-en/README.md
- Pesos originales: https://object.pouta.csc.fi/OPUS-MT-models/bzs-en/opus-2019-12-18.zip
- Traducciones del test set: https://object.pouta.csc.fi/OPUS-MT-models/bzs-en/opus-2019-12-18.test.txt
- Puntuaciones del test set: https://object.pouta.csc.fi/OPUS-MT-models/bzs-en/opus-2019-12-18.eval.txt
- Articulo de OPUS-MT: https://doi.org/10.1007/s10579-023-09704-w
