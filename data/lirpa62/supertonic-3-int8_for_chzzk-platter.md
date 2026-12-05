# lirpa62/Supertonic-3-int8_for_Chzzk-Platter

## Resumen

Supertonic-3-int8_for_Chzzk-Platter es una copia cuantizada a int8 del modelo de sintesis de voz Supertonic 3, desarrollado originalmente por Supertone Inc. y publicado bajo el repositorio archivado `supertone-oss-archive/supertonic-3`. La modificacion la firma el usuario lirpa62 y su unico proposito es servir como voz integrada de la funcion de lectura en voz alta de la extension de navegador Chzzk Platter. No se ha reentrenado ni ajustado nada: solo se han reducido los pesos.

El cambio tecnico consiste en almacenar los pesos float32 como int8 simetrico por canal, con nodos `DequantizeLinear` delante de cada tensor. La computacion sigue ejecutandose en float32, de modo que el ahorro es de almacenamiento y ancho de banda, no de velocidad de calculo. El tamano total pasa de unos 400 MB a unos 102 MB, lo que facilita su descarga y ejecucion local en el navegador mediante ONNX Runtime Web.

Es relevante por dos motivos: demuestra un flujo de cuantizacion int8 aplicado a un TTS neural completo (predictor de duracion, codificador de texto, estimador de vectores y vocoder) y ofrece un ejemplo de despliegue en el cliente con WebGPU o WASM como fallback, sin enviar texto ni audio a ningun servidor. El modelo cubre 31 idiomas, entre ellos el espanol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neural por etapas: predictor de duracion, codificador de texto, estimador de vectores y vocoder (detalle interno no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 simetrico por canal con `DequantizeLinear`; computo en float32 |
| Idiomas soportados | 31: ko, en, ja, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, tr, uk, vi |
| Licencia | BigScience OpenRAIL-M (etiqueta `openrail`) |
| Formato de pesos | ONNX (cuatro ficheros int8) mas un JSON de voces y ajustes |

## Arquitectura y entrenamiento

El pipeline se compone de cuatro grafos ONNX independientes: `duration-predictor` (1,2 MB), `text-encoder` (9,7 MB), `vector-estimator` (65,7 MB) y `vocoder` (25,8 MB). El fichero `supertonic3-voices.json` (1,5 MB) agrupa los ajustes `tts.json` originales, el `unicode_indexer.json` y los diez estilos de voz predefinidos (F1–F5 y M1–M5). La arquitectura interna concreta (tipo de transformer, difusion o flow matching en el estimador de vectores) no se detalla en la informacion disponible.

No hubo entrenamiento ni ajuste fino en esta version: es una cuantizacion post-entrenamiento. Los pesos float32 se convierten a int8 simetrico por canal y se intercalan nodos de desquantizacion, manteniendo el calculo en float32. La verificacion de calidad se hizo escuchando solo frases en coreano, con resultado indistinguible del original segun el autor; no se aportan pruebas objetivas (MOS, PESQ) ni evaluacion en otros idiomas. Se desconoce el volumen de datos de entrenamiento del modelo base y si hubo RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en 31 idiomas, incluido el espanol.
- Diez estilos de voz predefinidos: cinco femeninos (F1–F5) y cinco masculinos (M1–M5).
- Prediccion de duracion explicita, lo que permite controlar el ritmo de la locucion.
- Inferencia local en el navegador con ONNX Runtime Web (WebGPU con WASM como fallback).
- Verificacion de integridad por tamano y SHA-256 de cada fichero antes de almacenarlo.
- No soporta tool calling, function calling, razonamiento multi-paso ni vision: es exclusivamente un modelo de voz.
- No se documentan modos especiales como clonacion de voz, control emocional o etiquetas think.

## Casos de uso

- Lectura en voz alta en extensiones de navegador: es el caso original; el modelo se descarga tras el consentimiento del usuario y sintetiza el texto del chat en local, sin enviar datos a servidores.
- Accesibilidad web: conversion de articulos o mensajes a audio para personas con discapacidad visual, con la ventaja de que el procesamiento ocurre en el dispositivo.
- Aplicaciones de escritorio o moviles offline: al pesar unos 102 MB en int8, puede empaquetarse en un cliente Electron, Tauri o una app movil con ONNX Runtime.
- Prototipado rapido de interfaces de voz: los diez estilos predefinidos permiten probar voces distintas sin entrenar ni clonar.
- Sistemas de notificacion por voz en local: lectura de alertas o resumenes en 31 idiomas dentro de un panel de control sin dependencia de APIs externas.
- Investigacion sobre cuantizacion de TTS: sirve como referencia para medir el impacto de int8 por canal en un pipeline de cuatro etapas con computo en float32.
- Generacion de audio para entornos con requisitos de privacidad: al no salir el texto del dispositivo, encaja en escenarios con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo menciona una comprobacion subjetiva por escucha de frases en coreano, sin metricas objetivas ni comparacion con el modelo original en otros idiomas.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el conjunto de pesos ocupa unos 102 MB en disco, por lo que la huella en memoria durante la inferencia sera del orden de cientos de MB al desquantizar a float32.
- GPU recomendadas: no se especifican; el destino principal es WebGPU en el navegador, con WASM como alternativa en CPU.
- Cabe en cualquier GPU de consumo moderna y en muchos equipos sin GPU dedicada mediante WASM.
- Opciones de despliegue: ONNX Runtime Web (WebGPU/WASM) es el objetivo declarado; tambien es viable ONNX Runtime nativo en Python, C++ o C#, y potencialmente conversiones a otros runtimes, aunque no se documentan.
- Latencia y throughput: no disponibles. La cuantizacion int8 no acelera el calculo porque la computacion sigue en float32; el beneficio es de tamano y de tiempo de descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Supertonic-3-int8_for_Chzzk-Platter | no disponible | no disponible | 31 | OpenRAIL-M | ONNX int8 |
| supertonic-3 (original) | no disponible | no disponible | 31 | OpenRAIL-M | float32 (formato no detallado) |
| Alternativas TTS open source (p. ej. Piper, Coqui XTTS) | no disponible en esta ficha | no disponible | variable | variable | variable |

La comparacion con Piper o XTTS no puede cuantificarse con la informacion proporcionada; se citan solo como categorias de referencia. Frente al Supertonic 3 original, la diferencia medible es el tamano: aproximadamente 102 MB frente a unos 400 MB, con computo identico en float32.

## Limitaciones y advertencias

- Solo se valido la calidad en coreano; no hay evidencia objetiva de que la cuantizacion int8 preserve la calidad en el resto de idiomas, incluido el espanol.
- La licencia OpenRAIL-M impone restricciones de uso de Attachment A: prohibe suplantar personas reales, acosar o generar desinformacion. Revisar el texto completo antes de uso comercial.
- El modelo base esta archivado; no cabe esperar mantenimiento ni correcciones por parte de Supertone.
- Es un modelo unicamente de sintesis de voz: no razona, no genera codigo ni admite herramientas.
- No se documentan sesgos de voz, cobertura dialectal ni comportamiento ante texto con ruido, abreviaturas o code-switching.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta; no hay comunidad que haya validado su uso en produccion.
- La inferencia en navegador depende de WebGPU o WASM; el rendimiento real variara segun el dispositivo y no se han publicado cifras.
- Al ser una modificacion de terceros, conviene verificar los SHA-256 publicados antes de desplegarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lirpa62/Supertonic-3-int8_for_Chzzk-Platter
- Modelo base: https://huggingface.co/supertone-oss-archive/supertonic-3
- Codigo fuente del modelo base: https://github.com/supertone-oss-archive/supertonic
- Texto de la licencia OpenRAIL-M: fichero `LICENSE-Supertonic3-OpenRAIL-M.txt` dentro del repositorio
