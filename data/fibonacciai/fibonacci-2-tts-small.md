# fibonacciai/fibonacci-2-tts-small

## Resumen

Fibonacci-2-TTS-Small es un modelo de sintesis de voz (text-to-speech) especializado exclusivamente en persa (farsi), desarrollado por Fibonacci AI en colaboracion con RealRobot y publicado en Hugging Face bajo licencia MIT. Se distribuye como un unico fichero ONNX de 63,1 MB acompanado de un JSON de configuracion, y esta pensado para ejecutarse localmente mediante el motor Piper, sin dependencia de APIs en la nube.

El modelo resuelve un nicho concreto: la generacion de audio en persa de calidad media en entornos offline, integrable en aplicaciones Python, asistentes de voz y sistemas de produccion de contenido sonoro. Frente a soluciones cloud, ofrece privacidad, coste cero por inferencia y latencia controlada por el hardware local, a cambio de una unica voz y una calidad declarada como "medium".

Se trata de un modelo compacto orientado a inferencia ligera, con salida a 22050 Hz, un solo hablante y fonemizacion basada en eSpeak. La version 2.0 se publico en noviembre de 2026 y, con 80 descargas, es un modelo de nicho con documentacion limitada fuera de su model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS basado en ONNX, motor Piper; el autor no detalla la topologia interna) |
| Parametros totales | No disponible (peso del fichero ONNX: 63,1 MB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo TTS, no procesa contexto conversacional) |
| Tipos de cuantizacion | No disponible (se distribuye unicamente el ONNX preconvertido) |
| Idiomas soportados | Persa (fa) |
| Licencia | MIT |
| Formato de pesos | ONNX (fichero `.onnx` + `.onnx.json` de configuracion) |

Otros datos declarados por el autor: version 2.0, frecuencia de muestreo 22050 Hz, calidad "medium", un unico hablante, tipo de fonema eSpeak, tamano del repositorio 0,1 GB.

## Arquitectura y entrenamiento

El autor no publica detalles de la arquitectura interna (tipo de red, capas, atencion o decodificador acustico). Lo unico verificable es el formato de despliegue: un grafo ONNX compatible con el motor Piper, que realiza la sintesis a partir de texto fonemizado con eSpeak y produce audio a 22050 Hz. Piper es un motor de TTS ligero basado en VITS y variantes, habitual en despliegues de bajo consumo, aunque la model card no confirma explicitamente la familia arquitectonica.

Tampoco se documentan el volumen de datos de entrenamiento, la composicion del corpus, el numero de horas de audio en persa utilizadas, ni si hubo etapas de ajuste fino o preferencia (RLHF/DPO), algo poco habitual en modelos TTS. No hay informacion sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal; el unico rasgo destacable es la conversion a ONNX para inferencia local.

## Capacidades

- Sintesis de voz a partir de texto en persa (farsi), con salida WAV a 22050 Hz.
- Ejecucion local y offline una vez descargados el modelo y las dependencias, sin llamadas a API en la nube.
- Voz unica (un solo hablante), sin control de emocion, prosodia avanzada ni clonacion de voz documentada.
- Fonemizacion mediante eSpeak, lo que condiciona la pronunciacion al diccionario y reglas de ese motor.
- Integracion en Python mediante la CLI de Piper o subprocess, y en entornos web a traves de un runtime compatible con ONNX.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de agente: es exclusivamente un modelo TTS.
- No ofrece vision, audio de entrada, modo de razonamiento ni generacion de texto.
- Capacidad multilingue limitada al persa; no se declaran otros idiomas soportados.

## Casos de uso

- Lectura de articulos y noticias en persa: el modelo convierte texto en audio para portales informativos o blogs, permitiendo generar versiones sonoras de contenidos sin coste por caracter ni dependencia de servicios cloud.
- Asistentes de voz locales en persa: integrado en un asistente domestico o de escritorio, permite respuestas habladas sin enviar texto del usuario a servidores externos, lo que resulta adecuado por privacidad y por funcionamiento sin conexion.
- Accesibilidad para personas con discapacidad visual: narracion de interfaces, documentos y mensajes en persa dentro de aplicaciones de escritorio o moviles con recursos limitados, gracias al reducido tamano de 63,1 MB del fichero ONNX.
- Produccion de contenido audiovisual: generacion de locuciones para videos, podcasts o material educativo en persa, con la ventaja de poder regenerar fragmentos de forma gratuita e ilimitada durante la edicion.
- Sistemas de megafonia y avisos automatizados: integracion en paneles de informacion, transporte o comercio para anuncios hablados en persa, donde se prioriza la fiabilidad offline sobre la naturalidad de la voz.
- Prototipado rapido de productos de voz: al instalarse con `pip install piper-tts` y dos ficheros, permite validar flujos de TTS en persa en fases tempranas de desarrollo sin contratos con proveedores de voz.
- Automatizacion de audiolibros o transcripciones habladas: conversion por lotes de textos largos a WAV mediante scripts, aprovechando que la inferencia es local y el coste marginal por hora de audio es practicamente nulo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del modelo (63,1 MB en ONNX) es esperable que quepa en cualquier GPU consumer moderna e incluso funcione en CPU.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime; no se especifican modelos concretos (A100, H100, RTX 4090) en la documentacion.
- GPU consumer: previsiblemente cabe en GTX 1050 o superiores y en iGPU recientes, aunque el autor no lo confirma.
- CPU: viable como opcion principal dada la naturaleza ligera de Piper; no se publican cifras de rendimiento.
- Opciones de despliegue: Piper (CLI y libreria `piper-tts`), ONNX Runtime en Python, e integracion web con un runtime compatible con ONNX.
- Latencia y throughput: no disponibles; no se han publicado mediciones de tiempo real ni de factor de tiempo real (RTF).

## Comparativa con modelos similares

| Modelo | Idioma | Formato | Tamano | Voces | Licencia | Notas |
|---|---|---|---|---|---|---|
| Fibonacci-2-TTS-Small | Persa | ONNX (Piper) | 63,1 MB | 1 | MIT | Local, offline, calidad media |
| Piper (voces oficiales) | Multiples idiomas | ONNX (Piper) | Decenas de MB | Variable | MIT/GPL segun voz | Mismo motor; dispone de voces en varios idiomas, incluido persa en funcion del catalogo |
| Coqui TTS | Multiples idiomas | PyTorch | Cientos de MB | Variable | MPL 2.0 | Framework completo, mas pesado, requiere GPU para latencia baja |
| Modelos TTS cloud (p. ej. ElevenLabs, Azure) | Multiples | API | No aplica | Muchas | Comercial | Mayor naturalidad y control, pero dependencia de red y coste por uso |

La comparativa se basa en caracteristicas publicas generales; no se dispone de datos de benchmarks que permitan comparar calidad objetiva entre estos sistemas.

## Limitaciones y advertencias

- Calidad declarada como "medium" por el propio autor: la naturalidad y prosodia seran inferiores a modelos TTS neuronales de mayor tamano.
- Voz unica y sin control de estilo, emocion, velocidad o tono documentado; no hay clonacion de voz.
- Dependencia de eSpeak para la fonemizacion: errores en la conversion texto-fonema afectaran directamente a la pronunciacion, especialmente con nombres propios, siglas y prestamos linguisticos.
- Solo persa: no es utilizable para castellano ni otros idiomas sin reentrenamiento.
- Riesgo de alucinacion acustica: como todo TTS, puede producir pronunciaciones incorrectas o artefactos en textos con caracteres no soportados, numeros o puntuacion atipica.
- Sin datos publicados sobre sesgos de genero, acento o dialecto dentro del persa; la unica voz disponible puede no representar la diversidad linguistica de Iran.
- Licencia MIT: permite uso comercial y modificacion, pero conviene revisar las licencias de las dependencias (Piper, eSpeak, ONNX Runtime) antes de distribuir un producto.
- Documentacion escasa: no hay informacion sobre datos de entrenamiento, evaluacion objetiva ni limitaciones conocidas mas alla de la model card; para produccion se recomienda validar la calidad con muestras propias.
- Fecha de publicacion futura en los metadatos (noviembre de 2026): conviene verificar la vigencia y el soporte del repositorio antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fibonacciai/fibonacci-2-tts-small
- Descarga directa del ONNX: https://huggingface.co/fibonacciai/fibonacci-2-tts-small/resolve/main/fibonacci-2-tts-small.onnx
- Descarga de la configuracion JSON: https://huggingface.co/fibonacciai/fibonacci-2-tts-small/resolve/main/fibonacci-2-tts-small.onnx.json
- Demo online de TTS persa: https://my.fibonacci.monster/user/tools/persian-tts
- Perfil del autor en Hugging Face: https://huggingface.co/fibonacciai
