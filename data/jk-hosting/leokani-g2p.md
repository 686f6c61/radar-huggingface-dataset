# jk-hosting/leokani-g2p

## Resumen

Leokani G2P es un fonemizador (grapheme-to-phoneme, G2P) especializado en ingles americano que convierte texto en los codigos foneticos compatibles con espeak que consumen los modelos TTS de la familia Kokoro y misaki. Lo desarrolla Milliwatt Labs y se distribuye como modelo ONNX de muy pequeno tamano (unos 10 MB de archivos, 2,22 M de parametros en la variante por defecto), disenado para ejecutarse en CPU en menos de un milisegundo por linea con un solo hilo. Su propuesta de valor es sustituir la dependencia de espeak-ng en el front end de texto de un pipeline TTS sin sacrificar compatibilidad de codigos.

El modelo resuelve un problema concreto de ingenieria: integrar un fonemizador ligero, sin binarios nativos ni ficheros de datos de espeak-ng, que solo requiere `numpy` y `onnxruntime`. Se ofrece en dos variantes, `micro` (2,22 M de parametros, la predeterminada) y `mini` (2,94 M), esta ultima algo mejor en nombres propios y palabras raras. Es el front end de texto de Leokani-tts 7M, que lo incluye de serie.

Es relevante para quienes despliegan TTS en entornos restringidos (contenedores minimos, edge, CPU sin acelerador) y necesitan un componente de fonemizacion determinista, reproducible (incluye ficheros `goldens.json`) y con licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal en ONNX: modelo de contexto (1,34 M parametros) mas encoder/decoder letter-to-sound para palabras fuera del lexico; lexico estadistico auxiliar |
| Parametros totales | 2,22 M (variante `micro`); 2,94 M (variante `mini`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa por clausulas y chunks) |
| Tipos de cuantizacion | no disponible; pesos ONNX; compresion Brotli de los ficheros (4,9 MB micro, 6,0 MB mini) |
| Idiomas soportados | ingles americano (en) |
| Licencia | pesos, lexico y goldens: CC BY 4.0; codigo: MIT |
| Formato de pesos | ONNX (`context.onnx`, `oov-encoder.onnx`, `oov-decoder.onnx`), datos en `.data` y `goldens.json` |

## Arquitectura y entrenamiento

El modelo se compone de varios modulos ONNX: un modelo de contexto (1,34 M de parametros) que decide como se pronuncia cada palabra en funcion de su clausula, y un par encoder/decoder (2,22 M de parametros) que aplica reglas letter-to-sound a las palabras que no estan en el lexico. A esto se anaden dos ficheros de datos: uno pequeno (0,48 MB) con formas debiles, palabras numericas y las palabras mas comunes, y otro mayor (5,9 MB) con el resto del lexico. La salida son codigos foneticos estilo Kokoro/misaki, no IPA nativo de espeak-ng.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset, aunque la model card indica que las referencias de frases son la salida de espeak-ng (commit 8269af04, mapeada via misaki 0.9.4) y que las filas de letras y homografos usan referencias propias. Incluye normalizacion de texto previa: numeros, importes, fechas, horas, unidades, telefonos, correos, direcciones web y versiones se expanden a palabras antes de la fonemizacion. Los ficheros `goldens.json` permiten verificar que un port reproduce exactamente las salidas esperadas.

## Capacidades

- Conversion de texto a fonemas compatibles con Kokoro/misaki y espeak (codigos, no IPA nativo de espeak-ng).
- Normalizacion de texto: importes ("$4.99" se lee "4 dollars and 99 cents"), fechas, horas, unidades, telefonos, correos, URLs y versiones.
- Segmentacion por clausulas mediante `phonemize_chunks`, devolviendo una cadena por chunk.
- Seleccion de pronunciacion de homografos ("read", "lead", "wind", "lives") a partir del contexto cercano.
- Letter-to-sound para palabras fuera del lexico (nombres propios y palabras raras).
- Dos variantes (`micro` y `mini`) seleccionables en tiempo de carga.
- Ejecucion en CPU pura con `numpy` y `onnxruntime`, sin dependencias nativas.
- Integracion directa con Kokoro (`generate_from_tokens`) y con Leokani-tts.
- No incluye sintesis de audio: es unicamente el front end de texto.

## Casos de uso

- Pipeline TTS en produccion con Kokoro: sustituir el front end de texto de Kokoro por Leokani G2P para eliminar la dependencia de espeak-ng, manteniendo los mismos codigos foneticos y la misma voz.
- Despliegue en edge o contenedores minimos: al requerir solo `numpy` y `onnxruntime` y ocupar unos 10 MB, encaja en imagenes Docker pequenas, dispositivos embebidos o funciones serverless con CPU limitada.
- Lectura de documentos con cifras y formatos: la normalizacion integrada de importes, fechas, horas y unidades lo hace adecuado para narrar facturas, informes financieros o agendas sin preprocesado adicional.
- Asistentes de voz de baja latencia: con 0,42-0,92 ms por linea en un hilo de CPU, permite fonemizar en tiempo real conversaciones multi-turno sin cuello de botella perceptible.
- Accesibilidad y lectores de pantalla: conversion rapida de texto a fonemas para sistemas de lectura por voz en entornos con recursos de computo escasos.
- Generacion de audiolibros o podcasts con Leokani-tts 7M: usar la CLI `leokani_onnx.py --g2p leokani` para procesar parrafos largos por clausulas y encadenar el audio resultante.
- Pruebas de regresion de TTS: emplear `goldens.json` para validar que un port o una actualizacion reproduce exactamente las salidas esperadas antes de desplegar.

## Benchmarks y rendimiento

Precision frente a la referencia (ingles americano, codigos Kokoro; frases de referencia de espeak-ng via misaki 0.9.4):

| Test | 1.2 micro | 1.3 micro (defecto) | 1.2 mini | 1.3 mini |
|---|---:|---:|---:|---:|
| Frases reservadas, cinco conjuntos (1.940) | 99,38 % | 99,43 % | 99,38 % | 99,43 % |
| Frases con nombres no vistos (577) | 91,33 % | 91,51 % | 93,07 % | 93,07 % |
| Mas frases con nombres no vistos (600) | 85,0 % | 85,5 % | 87,5 % | 87,5 % |
| Palabras raras no vistas (2.871) | 80,4 % | 80,7 % | 81,6 % | 81,6 % |
| Tipos de palabra reservados (30.387) | 86,21 % | 86,21 % | 87,26 % | 87,30 % |
| Numeros, unidades, URLs, abreviaturas (165) | 78,2 % | 78,2 % | 78,2 % | 78,2 % |
| Letras deletreadas e iniciales (148) | 88,5 % | 88,5 % | 88,5 % | 88,5 % |
| Homografos (213) | 87,3 % | 87,3 % | 87,3 % | 87,3 % |

Velocidad medida en un hilo de CPU (nucleos Arm de NVIDIA GB10): 0,42 ms por linea cuando cada palabra ya se ha visto y 0,92 ms la primera vez (version 1.2: 0,38 y 0,40 ms), porque la palabra que resuelve el modelo letter-to-sound se decodifica en el primer uso.

## Requisitos de hardware

- VRAM: no aplica; el modelo corre en CPU. Huella en disco de unos 10,2 MB (`micro`) o 10,8 MB (`mini`), o 4,9/6,0 MB con Brotli.
- GPU: no necesaria; opcionalmente puede ejecutarse con `onnxruntime` sobre GPU, aunque el diseno apunta a CPU.
- Cabe en cualquier equipo consumer, Raspberry Pi o contenedor con CPU basica; no requiere GPU dedicada.
- Despliegue: paquete pip `leokani-g2p` (CLI y API Python), uso directo del repositorio con `numpy` y `onnxruntime`, o integracion como front end de Kokoro y Leokani-tts.
- Latencia: por debajo de 1 ms por linea en un solo hilo de CPU; throughput proporcional al numero de hilos disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Idiomas | Licencia | Notas |
|---|---|---:|---|---|---|
| Leokani G2P | G2P ONNX (CPU) | 2,22-2,94 M | en (americano) | CC BY 4.0 / MIT (codigo) | Sin espeak-ng; salida Kokoro/misaki |
| espeak-ng | Fonemizador basado en reglas | no disponible | Multiples | GPLv3 | Referencia de comparacion; requiere binario nativo y datos |
| misaki | G2P para Kokoro | no disponible | en y otros | no disponible en la informacion | Depende de espeak-ng para parte del mapeo |
| g2p-en (CMUdict + neural) | G2P hibrido | no disponible | en | no disponible en la informacion | Enfoque distinto basado en lexico CMU y red neuronal |

No se dispone de datos publicados que comparen directamente la precision de Leokani G2P con espeak-ng o misaki mas alla de las cifras de la propia model card, que usan espeak-ng como referencia.

## Limitaciones y advertencias

- Solo ingles americano; no soporta otros idiomas ni variantes regionales.
- La salida son codigos foneticos estilo Kokoro/misaki, no IPA nativo de espeak-ng; no es intercambiable con pipelines que esperen IPA puro.
- No genera audio: es unicamente el front end de texto.
- Nombres propios y palabras raras fuera del lexico pueden leerse mal (precision del 80-87 % en esos conjuntos); la variante `mini` mejora ligeramente en nombres.
- Algunas lecturas difieren a proposito de espeak-ng: importes, unidades, correos y versiones se dicen como palabras, y el pronombre "I" siempre se acentua.
- Los homografos se desambiguan por contexto cercano y la eleccion puede fallar.
- Licencia CC BY 4.0 en pesos, lexico y goldens: permite uso comercial con atribucion; el codigo es MIT.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; conviene validar con `goldens.json` antes de adoptarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/jk-hosting/leokani-g2p
- Repositorio original en Hugging Face: https://huggingface.co/milliwattlabs/leokani-g2p
- Codigo fuente: https://github.com/Milliwatt-Labs/leokani-g2p
- Leokani-tts 7M: https://huggingface.co/milliwattlabs/leokani-tts-7M
- Demo en navegador: https://huggingface.co/spaces/milliwattlabs/leokani-tts-7M-demo
- Milliwatt Labs: https://milliwattlabs.com
- Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
