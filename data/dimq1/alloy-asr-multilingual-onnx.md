# DimQ1/alloy-asr-multilingual-onnx

## Resumen
`alloy-asr-multilingual-onnx` es un reconocedor de voz (ASR) en streaming desarrollado por DimQ1 que combina, sin entrenamiento adicional, dos familias de modelos: Parakeet (nvidia/parakeet-tdt-0.6b-v3 y moondream/parakeet-ultra) y GigaAM-v4. Un unico encoder compartido alimenta una rama superior de Parakeet para la mayoria de idiomas europeos y una rama GigaAM para ruso, seleccionadas por un clasificador de idioma integrado en el propio grafo ONNX.

El modelo se distribuye en formato ONNX para ejecutarse con ONNX Runtime en CPU, orientado al reconocedor `ParakeetTdtRecognizer` del proyecto de codigo abierto VoiceType / SpeechLib, con streaming en vivo y texto revisable. La revision 3 (`int4-int8-v3`, 2026-12-24) anade contexto izquierdo cacheado de hasta 250 frames (20 s), pesos Parakeet en INT4 calibrados, un segundo clasificador LDA de 22 clases y un vector opcional de idiomas del usuario (`language_vector`, 26 posiciones).

La relevancia actual estriba en que consigue un unico paquete de 724 MB que cubre 12 idiomas con puntuacion y mayusculas, reduce el WER en ingles continuo del 10,09 % al 2,62 % frente a la revision 2 y aproximadamente la mitad de carga de CPU, todo mediante pasos de forma cerrada sin reentrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder compartido + rama superior Parakeet (TDT) y rama superior GigaAM-v4 con clasificador de idioma interno; grafo ONNX |
| Parametros totales | No disponible (paquete de 724 MB en `int4-int8-v3`; repo de 2,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de cache de 250 frames = 20 s de contexto izquierdo; 640 muestras por frame de salida |
| Tipos de cuantizacion | INT4 calibrado (capas Parakeet) + INT8 |
| Idiomas soportados | en, ru, de, es, fr, it, nl, pt, pl, el, uk, bg (12 en la model card; tags listan 10) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (`encoder-model.onnx` y `config.json` entre los cinco ficheros del subdirectorio) |

## Arquitectura y entrenamiento
El modelo es un hibrido construido por fusion de modelos sin entrenamiento ("model merging"): un tronco encoder compartido procesa las caracteristicas de audio y un pequeno identificador de idioma dentro del grafo enruta el ruso hacia una pila superior GigaAM-v4 (con su cabeza e2e) y el resto de idiomas, ingles incluido, hacia las capas superiores y cabeza de Parakeet Ultra. En la revision 3 cada capa mantiene claves, valores y entradas de convolucion de hasta 250 frames ya reconocidos (`cache_*`, `top_cache_*`, `ru_cache_*` de entrada; `new_*`, `top_new_*`, `ru_new_*` de salida), de modo que cada paso solo codifica los frames nuevos. Las capas Parakeet usan INT4 calibrado con codigos, escalas y sesgos ajustados sobre 520 clips de validacion de Common Voice 17. Un segundo clasificador LDA (22 lenguas mas silencio) puede recuperar una ventana de la rama rusa unicamente para ucraniano o bulgaro, y el vector opcional `language_vector` (0 = automatico, 26 posiciones) controla si ese segundo clasificador permanece activo.

No se realizo entrenamiento adicional: todos los cambios de la revision 3 son pasos de forma cerrada (cacheado, calibracion de cuantizacion y clasificadores). La referencia de implementacion es `ParakeetEncoderCache` en el repositorio VoiceType, y el grafo se construye con `tools/converters/ParakeetTdt/cached_encoder.py`.

## Capacidades
- Reconocimiento de voz en streaming en tiempo real (paso fijo de 0,32 s, look-ahead de 0,96 s en el reconocedor de VoiceType).
- Salida con puntuacion y mayusculas en todos los idiomas.
- Deteccion automatica de idioma mediante clasificador interno; admite lista explicita de idiomas del usuario.
- Rama especifica para ruso con cabeza e2e (escribe "ё" donde las referencias suelen usar "е").
- Recuperacion dedicada para ucraniano y bulgaro frente a la rama rusa.
- Ejecucion en CPU via ONNX Runtime, con caches opcionales de contexto izquierdo.
- Texto revisable en streaming (el reconocedor puede corregir frames previos).
- No dispone de capacidades de vision, audio generativo ni tool calling.

## Casos de uso
- Dictado en vivo en escritorio: integrar el grafo en `ParakeetTdtRecognizer` para transcripcion con puntuacion en CPU; el REAL-TIME FACTOR de 0,24 en ingles permite dictado fluido con 2,1 nucleos ocupados.
- Subtitulado de reuniones multilingues en servidores sin GPU: el paquete de 724 MB y el cacheo de 20 s evitan re-codificar ventanas, reduciendo picos de memoria a ~825-839 MB.
- Atencion al cliente en centros de contacto con mezcla de ingles, espanol, aleman y frances: un unico modelo cubre los 12 idiomas con WER de 4,43 % en espanol y 5,30 % en aleman sobre Common Voice 17 TEST.
- Transcripcion de contenido en ucraniano y bulgaro: con `language_vector` indicando esos idiomas, el segundo clasificador recupera ventanas mal enrutadas (WER 9,1 % en ucraniano y 16,8 % en bulgaro frente al 75 % de la revision 2).
- Despliegue en dispositivos de borde o portatiles sin GPU: la inferencia ONNX Runtime en CPU con INT4/INT8 encaja en entornos de memoria reducida y baja carga de nucleos.
- Pipeline de analitica de llamadas en lote: procesar grabaciones con contexto cacheado de 20 s para frases largas continuas (WER 2,62 % en ingles continuo), con texto revisable para correccion posterior.

## Benchmarks y rendimiento
Resultados de la revision 3 (WER con "ё" contado como "е", streaming en CPU con paso 0,32 s y look-ahead 0,96 s):

| Prueba | Palabras | Revision 2 | Revision 3 |
|---|---:|---:|---:|
| Ingles continuo (LibriSpeech test-clean, 26 grabaciones de 77-90 s) | 5.988 | 10,09 % | 2,62 % |
| Ruso continuo (20 grabaciones de 8-60 s) | 1.547 | 5,37 % | 4,85 % |
| Frases cortas en ingles (Common Voice 17 TEST) | 2.230 | 11,26 % | 11,17 % |
| Frases cortas en ruso (Common Voice 17 TEST) | 2.068 | 3,19 % | 3,24 % |
| Ucraniano (CV17 validacion, 40 frases fuera del ajuste) | 264 | 75 % | 9,1 % |
| Bulgaro (las mismas 40 frases) | 374 | 75 % | 16,8 % |

| Carga (medianas de tres ejecuciones) | Revision 2 | Revision 3 |
|---|---:|---:|
| REAL-TIME FACTOR, ingles / ruso | 0,47 / 0,65 | 0,24 / 0,35 |
| Nucleos CPU ocupados a velocidad real, ingles / ruso | 4,8 / 5,3 | 2,1 / 2,8 |
| Memoria privada pico, ingles / ruso | 938 / 861 MB | 825 / 839 MB |

Otros siete idiomas (Common Voice 17 TEST, 250 clips cada uno, WER y numero de errores):

| Idioma | Palabras | Revision 2 | Revision 3 |
|---|---:|---:|---:|
| Aleman | 2.357 | 5,60 % (132) | 5,30 % (125) |
| Espanol | 2.391 | 4,89 % (117) | 4,43 % (106) |
| Frances | 2.619 | 7,29 % (191) | 7,22 % (189) |
| Italiano | 2.531 | 4,19 % (106) | 4,15 % (105) |
| Neerlandes | 2.142 | 8,68 % (186) | 8,22 % (176) |
| Portugues | 1.577 | 8,94 % (141) | 8,56 % (135) |
| Polaco | 1.835 | 5,01 % (92) | 4,85 % (89) |
| Conjunto | 15.452 | 6,25 % (965) | 5,99 % (925) |

Ningun idioma muestra diferencias significativas por prueba de signos por clip (p >= 0,17).

## Requisitos de hardware
- VRAM: no se requiere GPU; el modelo esta disenado para CPU con ONNX Runtime. Memoria privada pico ~825 MB (ingles) y ~839 MB (ruso) en la revision 3.
- GPU recomendadas: no disponibles/no especificadas por el autor; el flujo documentado es CPU.
- Consumer: ejecutable en CPU de consumo; REAL-TIME FACTOR 0,24 (ingles) y 0,35 (ruso) con 2,1-2,8 nucleos ocupados.
- Despliegue: ONNX Runtime con `ParakeetTdtRecognizer` de VoiceType / SpeechLib; cada subdirectorio (`int4-int8-v3`, `int4-int8-v2`, `int4-int8`) se descarga y usa tal cual.
- Latencia y throughput: paso de 0,32 s, look-ahead de 0,96 s; throughput/latencia absoluta no disponibles.
- Almacenamiento: 724 MB en `int4-int8-v3`, 2,1 GB el repo completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alloy-asr-multilingual-onnx (rev. 3) | No disponible (724 MB INT4/INT8) | 20 s de cache izquierda | WER ingles continuo 2,62 %; ruso 4,85 %; 12 idiomas | cc-by-4.0 | HF ONNX, CPU |
| nvidia/parakeet-tdt-0.6b-v3 (base) | 0,6 B | No disponible | Parakeet de referencia; el paquete declara ruso con 40 % menos errores y resto de idiomas a nivel de INT4 Parakeet Ultra | No disponible | HF |
| moondream/parakeet-ultra (base) | No disponible | No disponible | Parakeet Ultra en INT4, referencia comparativa del autor | No disponible | HF |

## Limitaciones y advertencias
- Aproximadamente una ventana de cada diez de ucraniano (11 %) sigue enrutandose a la rama rusa; un 3 % en bulgaro.
- Los conjuntos de ucraniano y bulgaro son pequenos (40 frases cada uno); el discurso continuo solo se midio en ingles y ruso.
- En el ruso, la cabeza e2e escribe "ё" donde las referencias de Common Voice escriben "е": con comparacion estricta de palabras el resultado queda al nivel de Parakeet.
- Si ni ucraniano ni bulgaro estan en `language_vector`, el segundo clasificador se desactiva y esas lenguas se transcriben como ruso.
- Dependencia del formato de grafo y del reconocedor `ParakeetTdtRecognizer` de VoiceType; no es un modelo transformers estandar.
- Mitigacion de sesgos: no disponible.
- Riesgo de alucinacion/inserciones: no disponible.
- La licencia cc-by-4.0 exige atribucion; verificar los terminos de los modelos base al uso comercial.
- Modelo sin descargas ni likes publicados en el momento de la ficha (0/0); proyecto independiente sin validacion externa conocida.

## Enlaces
- Hugging Face: https://huggingface.co/DimQ1/alloy-asr-multilingual-onnx
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Modelo base: https://huggingface.co/moondream/parakeet-ultra
- Repositorio VoiceType / SpeechLib (referencia `ParakeetEncoderCache`): no disponible (citado en la model card sin URL)
- Paper, blog y demo: no disponibles en la informacion proporcionada.
