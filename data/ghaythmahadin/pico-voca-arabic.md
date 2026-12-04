# GhaythMahadin/pico-voca-arabic

## Resumen

pico-voca-arabic es un modelo de sintesis de voz (text-to-speech) para arabe estandar moderno (fusha) desarrollado por GhaythMahadin, publicado bajo el identificador `GhaythMahadin/pico-voca-arabic`. Se trata de la variante de un octavo de tamano de la familia tiny-voca-arabic, con tan solo 563.419 parametros, y esta disenado especificamente para inferencia en CPU. El modelo convierte texto en audio a 24 kHz y alcanza una velocidad de aproximadamente 370 veces tiempo real sobre cuatro hilos de CPU usando ONNX Runtime.

El modelo entrena desde cero sobre el dataset `oddadmix/tiny-voca-arabic-v2.1-dataset` y reutiliza la arquitectura y el codigo de entrenamiento originales de tiny-voca, creados por Muhammed Nazeem, sin reutilizar ningun peso del modelo original. Ofrece ocho voces en cuatro estilos de habla (asistente, noticias, relato y promocional), con una voz femenina y otra masculina por estilo. Su relevancia actual radica en que permite desplegar TTS de calidad aceptable en entornos con recursos muy limitados, sin GPU y con un peso de apenas 5,5 MB en formato ONNX.

La licencia Apache 2.0 y su naturaleza de modelo diminuto lo hacen especialmente atractivo para aplicaciones embebidas, sistemas de respuesta por voz de baja latencia y prototipos donde el coste computacional es un factor critico. No obstante, su alcance se limita al arabe estandar moderno y a un conjunto cerrado de ocho voces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red tiny-voca (predictor de duraciones, pausas, tono, sonoridad y energia con sintetizador fuente-filtro; sin vocoder neuronal separado) |
| Parametros totales | 563.419 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Arabe (arabe estandar moderno, fusha) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2,3 MB en PyTorch) y ONNX (5,5 MB) |

## Arquitectura y entrenamiento

pico-voca-arabic emplea la arquitectura tiny-voca con capas mas estrechas que la version completa: 64 canales, 240 en la capa feed-forward y 48 en el predictor, frente a los 192/640/128 de tiny-voca-arabic v2.1. El numero de capas se mantiene identico. El modelo predice duraciones, pausas, tono, sonoridad y energia, y un sintetizador fuente-filtro genera la forma de onda final, sin vocoder neuronal independiente. El front-end procesa los numeros como palabras en arabe estandar moderno, aplica diacritizacion mediante CATT y utiliza un fonemizador basado en reglas de 49 simbolos (`code/arabic_frontend.py`).

El entrenamiento se realizo desde cero sobre el dataset `oddadmix/tiny-voca-arabic-v2.1-dataset`, con la misma receta que la version completa v2.1, pero sin reutilizar ningun peso del modelo original. No se documenta en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO, algo esperable en un modelo TTS. La innovacion principal es la reduccion extrema de parametros manteniendo una calidad cercana a la version completa, con una velocidad de inferencia superior en CPU.

## Capacidades

- Sintesis de voz a partir de texto en arabe estandar moderno, con salida de audio a 24 kHz.
- Ocho voces diferenciadas en cuatro estilos: asistente (`a000` femenina, `am6` masculina), noticias (`nf2` femenina, `nm2` masculina), relato (`sf1` femenina, `sm3` masculina) y promocional (`pf4` femenina, `pm2` masculina).
- Conversion de numeros a palabras en arabe estandar moderno.
- Diacritizacion automatica mediante CATT y fonemizacion basada en reglas.
- Inferencia en CPU con ONNX Runtime, sin necesidad de GPU.
- Compatibilidad drop-in con tiny-voca-arabic v2.1: mismas entradas, salidas y orden de voces.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz embebidos en dispositivos de bajos recursos: el modelo cabe en 5,5 MB en ONNX y funciona en CPU, por lo que puede integrarse en routers, Raspberry Pi o sistemas empotrados para leer respuestas en arabe sin conexion a GPU.
- Lectura de noticias y boletines automatizados: las voces de estilo noticias (`nf2`, `nm2`) permiten generar audio de boletines periodisticos en arabe estandar con una tasa de error de caracteres baja (0,5%-2,9% en test).
- Audiolibros y narracion de relatos: las voces de estilo relato (`sf1`, `sm3`) estan optimizadas para narracion y mantienen duraciones cercanas a las grabaciones originales (dentro del 5%).
- Anuncios y mensajes promocionales: las voces promocionales (`pf4`, `pm2`) permiten generar locuciones publicitarias breves en arabe con calidad aceptable (CER de 0,0%-1,6% en frases nuevas).
- Sistemas de atencion al cliente por voz: el modelo puede sintetizar respuestas de un asistente virtual en arabe estandar, con la voz de estilo asistente (`a000`, `am6`), en entornos donde no hay GPU disponible.
- Prototipado rapido de interfaces de voz en arabe: al ser un modelo diminuto y con licencia Apache 2.0, permite iterar en demos y pruebas de concepto sin coste de infraestructura.
- Accesibilidad: conversion de texto a voz para personas con discapacidad visual en aplicaciones arabes, con despliegue local y bajo consumo.

## Benchmarks y rendimiento

Los datos disponibles son la tasa de error de caracteres (CER) medida con transcripciones de Whisper large-v3 sobre el audio generado, comparando con el texto de entrada. Se evaluaron 25 frases de validacion, 25 de test y 8 frases nuevas por voz.

| Voz | Validacion | Test | Frases nuevas |
|---|---|---|---|
| `a000` asistente F | 0,4% | 1,5% | 0,3% |
| `am6` asistente M | 0,4% | 0,1% | 0,3% |
| `nf2` noticias F | 0,8% | 2,9% | 0,3% |
| `nm2` noticias M | 0,5% | 0,5% | 1,1% |
| `sf1` relato F | 0,4% | 0,4% | 0,3% |
| `sm3` relato M | 0,3% | 0,2% | 1,1% |
| `pf4` promocional F | 2,3% | 1,6% | 0,0% |
| `pm2` promocional M | 0,9% | 1,3% | 0,0% |

Ademas, la puntuacion de calidad DNSMOS P.808 sobre las 40 muestras evaluadas es de 3,66, frente a 3,76 de tiny-voca-arabic v2.1. La velocidad de inferencia es de aproximadamente 370 veces tiempo real en cuatro hilos de CPU con ONNX, frente a 200 veces de la version completa. No se han publicado resultados de benchmarks estandar como MMLU o HumanEval, ya que no aplican a un modelo TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo pesa 5,5 MB en ONNX y 2,3 MB en PyTorch, por lo que cabe en memoria RAM de cualquier sistema.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU. Cualquier GPU moderna podria ejecutarlo, pero no es su objetivo.
- Cabe en cualquier GPU de consumo y en practicamente cualquier CPU moderna, incluidos dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime (libreria principal), con dependencias de numpy, soundfile y tqdm. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: aproximadamente 370 veces tiempo real sobre cuatro hilos de CPU, lo que implica que generar un segundo de audio requiere unos 2,7 milisegundos de computo en esas condiciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (test) | DNSMOS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pico-voca-arabic | 563.419 | No disponible | 0,1%-2,9% segun voz | 3,66 | Apache 2.0 | Hugging Face |
| tiny-voca-arabic v2.1 | 4.534.411 | No disponible | 0,2%-3,5% segun voz | 3,76 | Apache 2.0 | Hugging Face |
| nano-voca-arabic | 1,2 M (aprox.) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| micro-voca-arabic | 2,3 M (aprox.) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |

La familia tiny-voca incluye tambien variantes femto (0,28 M) y atto (0,14 M), asi como la version completa de 4,5 M. pico-voca-arabic se situa como la opcion de un octavo de tamano, con una calidad ligeramente inferior a la version completa (DNSMOS 3,66 frente a 3,76) pero con una velocidad casi el doble en CPU.

## Limitaciones y advertencias

- Solo soporta arabe estandar moderno; no cubre dialectos arabes regionales ni otros idiomas.
- El conjunto de voces es cerrado: ocho voces en cuatro estilos, sin capacidad de clonacion ni sintesis de voces nuevas.
- Riesgo de errores de pronunciacion en textos con numeros complejos, simbolos o palabras fuera del vocabulario de entrenamiento, aunque el front-end convierte numeros a palabras.
- La calidad es inferior a la de modelos TTS neuronales de mayor tamano; el DNSMOS de 3,66 indica una calidad aceptable pero no alta fidelidad.
- No se documentan sesgos especificos, pero al entrenarse sobre un dataset concreto puede reflejar caracteristicas de las grabaciones originales (estilos y hablantes limitados).
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del dataset de entrenamiento (`oddadmix/tiny-voca-arabic-v2.1-dataset`) para produccion.
- No dispone de contexto conversacional ni de memoria; cada sintesis es independiente.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que su validacion por la comunidad es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GhaythMahadin/pico-voca-arabic
- Demo: https://huggingface.co/spaces/oddadmix/pico-voca-arabic
- Dataset: https://huggingface.co/datasets/oddadmix/tiny-voca-arabic-v2.1-dataset
- Version completa (4,5 M): https://huggingface.co/oddadmix/tiny-voca-arabic-v2.1
- Version de un cuarto (1,2 M): https://huggingface.co/oddadmix/nano-voca-arabic
- Version de medio tamano (2,3 M): https://huggingface.co/oddadmix/micro-voca-arabic
- Version de un dieciseisavo (0,28 M): https://huggingface.co/oddadmix/femto-voca-arabic
- Version de 1/32 (0,14 M): https://huggingface.co/oddadmix/atto-voca-arabic
- Modelo original tiny-voca: https://huggingface.co/n4ze3m/tiny-voca
- Repositorio de codigo tiny-voca: https://github.com/n4ze3m/tiny-voca
- Herramienta CATT de diacritizacion: https://github.com/abjadai/catt
