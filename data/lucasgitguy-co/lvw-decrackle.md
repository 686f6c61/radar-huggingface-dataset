# Lucasgitguy-co/LvW-DeCrackle

## Resumen

LvW-DeCrackle es un modelo de restauracion de audio de tipo audio-to-audio desarrollado por Lucasgitguy-co, disenado para eliminar clics, crujidos, ruido de superficie, retumbe y siseo de grabaciones digitalizadas de discos de vinilo, discos de shellac y cintas magneticas. Con unicamente 313.505 parametros, es un modelo de dimension muy reducida pensado para ejecutarse en tiempo real dentro de un AudioWorklet de Web Audio, con una latencia de 10,7 ms a 48 kHz, distribuido como un unico archivo JavaScript que incrusta los pesos y un kernel WebAssembly escrito a mano.

El modelo se integra en proyectos del mismo autor como el reproductor de vinilo ultrarrealista, la platina de casete y el efecto de pista "Clean vinyl/tape" en bumva. No es un modelo de proposito general: su tarea es especifica, el streaming de restauracion de audio con una huella minima y ejecucion en navegador. Se publica en formato ONNX y safetensors bajo licencia Apache 2.0.

Es relevante ahora porque demuestra que la restauracion de audio con aprendizaje automatico puede ejecutarse en el cliente, sin servidor, con un coste computacional minimo (1,55% de un nucleo Apple M4 en estereo a 48 kHz). No obstante, el propio autor documenta que el modelo no supero su criterio de calidad: obtuvo +5,35 dB de mejora SI-SDR frente al objetivo de 6 dB en su conjunto sintetico, y fallo en la prueba de paso de musica limpia. Es, por tanto, un modelo experimental con resultados honestamente documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de streaming (arquitectura especifica no disponible; disenada para procesamiento por bloques de 384 + 128 muestras) |
| Parametros totales | 313.505 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio en streaming por tramas) |
| Tipos de cuantizacion | fp16 (pesos finales publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (el modelo procesa audio, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX; distribucion adicional como archivo JavaScript con pesos y kernel WebAssembly incrustados |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red (tipo de capas, funcion de activacion, etc.). El modelo opera en streaming por bloques: procesa tramas de 384 muestras mas 128 muestras de solapamiento, lo que produce una latencia de 10,7 ms a 48 kHz. Esta disenado para ejecutarse dentro de un AudioWorklet de Web Audio mediante un kernel WebAssembly escrito a mano, con una carga de CPU del 1,55% de un nucleo Apple M4 en estereo a 48 kHz.

Respecto al entrenamiento, la model card menciona una correccion conocida como "v2 fix": el modelo se entreno con ejemplos de audio limpio al que se aplico un filtro paso bajo despues de anadir el dano, lo que se decidio tras observer los resultados por archivo de la version v1 en el conjunto de test. El conjunto de evaluacion sintetico se compone de 200 clips de musica con licencia CC a los que se anadio dano sintetico y dano real de dominio publico (CC0). No se detallan numero de tokens, composicion del dataset de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo de audio de este tipo).

## Capacidades

- Restauracion de audio: eliminacion de clics y crujidos (declicking), ruido de superficie, retumbe y siseo en grabaciones digitalizadas de vinilo, shellac y cinta.
- Procesamiento en streaming con latencia de 10,7 ms a 48 kHz, apto para efectos en tiempo real.
- Ejecucion en navegador mediante AudioWorklet y WebAssembly, sin necesidad de servidor.
- Filtro de retumbe conmutable: el autor advierte que debe activarse solo en grabaciones que lo necesiten, ya que en el peor caso de prueba se activo bajo contenido de bajos en musica limpia.
- Procesamiento de audio estereo a 48 kHz con consumo minimo de CPU (1,55% de un nucleo M4).
- No soporta tool calling ni funciones de agente (no es un modelo de lenguaje).
- No dispone de capacidades multilingues, de vision ni de audio a texto; su entrada y salida es exclusivamente audio.

## Casos de uso

- Restauracion de transferencias de 78 rpm: el modelo reduce la tasa de clics de 29,7 a 20,2 clics por minuto en 20 archivos reales de solo de shellac, mejorando el baseline de filtro mediano (86,7 clics/min). Es adecuado para archivos historicos con dano por superficie.
- Efecto "Clean vinyl/tape" en reproductores web: integrado como efecto de pista en bumva y en reproductores de vinilo y casete, permitiendo limpiar grabaciones en tiempo real dentro del navegador gracias a su ejecucion en AudioWorklet con 10,7 ms de latencia.
- Limpieza de ruido de fondo (hiss) en cintas: reduce el piso de siseo en la banda 4-16 kHz de -85,9 dB a -90,3 dB en los archivos reales de prueba, superando al filtro mediano (-85,0 dB).
- Procesamiento en el cliente sin servidor: aplicaciones de edicion o reproduccion de audio en el navegador que requieran restaurar grabaciones sin enviar datos a la nube, gracias al paquete unico de JavaScript con pesos y kernel WebAssembly incrustados.
- Punto de partida para modelos de restauracion ultraligeros: con 313.505 parametros y consumo de CPU inferior al 2% de un nucleo, sirve como referencia para investigacion en restauracion de audio con recursos extremadamente limitados.
- Restauracion de archivos de dominio publico de Wikimedia Commons: la evaluacion del modelo se realizo sobre grabaciones reales de 1902-1920 (shellac y cilindros) de Wikidata/Wikimedia, un escenario comun en digitalizacion de archivos historicos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (model-index) y tabla de gates de la model card:

| Metrica / Gate | Objetivo | Resultado | Estado |
|---|---|---|---|
| SI-SDR improvement en dano sintetico sobre musica CC (200 clips) | 6 dB o mas | +5,35 dB (de 12,68 a 18,04) | fail |
| Clics por minuto en 20 archivos reales | menor que el baseline de filtro mediano | 20,2 (baseline 86,7; entrada 29,7) | pass |
| Piso de siseo 4-16 kHz en archivos reales | menor que el baseline de filtro mediano | -90,3 dB (baseline -85,0; entrada -85,9) | pass |
| Prueba de escucha ciega (12 clips reales) | modelo preferido en 9 o mas | no realizada | pending |
| Paso de musica limpia (60 clips de 10 s) | 30 dB SI-SDR o mas | media 49,2 dB, mediana 54,1 dB; 8 clips por debajo de 30, peor 12,5 dB | fail |
| CPU en AudioWorklet de Chromium, estereo 48 kHz | menos del 15% de un nucleo M4 | 1,55% | pass |
| Latencia | 20 ms o menos | 384 + 128 muestras, 10,7 ms a 48 kHz | pass |

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo tiene 313.505 parametros y se ejecuta en CPU. Los pesos en fp16 ocupan aproximadamente 0,6 MB (313.505 x 2 bytes), coherente con un repositorio de tamano 0,0 GB.
- GPU recomendadas: no requiere GPU. El autor evalua el rendimiento en CPU con un nucleo Apple M4.
- Cabe en cualquier dispositivo: el modelo se diseno para ejecutarse en navegador mediante AudioWorklet y WebAssembly, con un 1,55% de carga de un nucleo M4 en estereo a 48 kHz.
- Opciones de despliegue: ONNX, safetensors, y el paquete de JavaScript con kernel WebAssembly incrustado que usa el AudioWorklet de Web Audio. No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de audio de este tipo).
- Latencia y rendimiento: 10,7 ms de latencia a 48 kHz (bloques de 384 + 128 muestras); 1,55% de CPU en un nucleo M4.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LvW-DeCrackle | 313.505 | Restauracion de audio en streaming (clics, ruido, siseo) | Streaming por bloques, 10,7 ms de latencia | Apache 2.0 | Hugging Face, ONNX y safetensors; integrado en proyectos web |
| Filtro mediano (baseline del autor) | 0 (algoritmico) | Declicking | No aplica | no disponible | Referencia en los scripts del repositorio |
| Otros modelos de restauracion de audio (DEMUCS, AudioSR, etc.) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

El unico comparador documentado por el autor es el baseline de filtro mediano, calibrado en 19 archivos reales de desarrollo (`scripts/calib_baseline.py`). En esos archivos el modelo lo supera en reduccion de clics y de siseo, pero no se dispone de comparativas con otros modelos de restauracion de audio en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no supero su gate de calidad: obtuvo +5,35 dB de mejora SI-SDR frente a un objetivo de 6 dB en su conjunto sintetico de 200 clips.
- Falla en el paso de musica limpia: de 60 clips limpios de 10 s, 8 resultaron modificados por debajo del umbral de 30 dB SI-SDR (peor caso 12,5 dB). Los clips que fallan son aquellos con agudos tenues; el modelo confunde parte de esos agudos con siseo.
- El filtro de retumbe se activo bajo contenido de bajos en el peor clip limpio; el autor recomienda activarlo solo en grabaciones que lo necesiten.
- La prueba de escucha ciega (12 clips reales) no se ha realizado todavia, por lo que no hay validacion perceptual.
- El conjunto de test real no es completamente ciego: la correccion v2 se eligio tras observar una vez los resultados por archivo de v1 en ese conjunto.
- Parte de la reduccion del piso de siseo en archivos reales podria deberse a que el modelo elimina agudos genuinos confundidos con siseo, segun el propio autor.
- La tasa de clics en archivos reales (20,2 clics/min) apenas mejora la entrada sin procesar (29,7 clics/min), aunque si mejoran el baseline de filtro mediano (86,7).
- No se documentan sesgos, idiomas ni riesgos de alucinacion (no es un modelo de lenguaje).
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con las obligaciones de atribucion y aviso de licencia estandar.
- El repositorio tiene un tamano de 0,0 GB y el modelo no supera las 313.505 parametros, por lo que su calidad esta acotada por la capacidad de la red.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-DeCrackle
- Repositorio GitHub del modelo (codigo, scripts y log de evaluacion): https://github.com/Gitguy268/lvw-decrackle
- Reproductor de vinilo ultrarrealista: https://github.com/Gitguy268/ultra-realistic-vinyl-player
- Platina de casete: https://github.com/Gitguy268/ultra-realistic-cassette-deck
- Aplicacion bumva: https://github.com/Gitguy268/bumva
- Grabaciones de referencia en Wikimedia Commons (enlazadas en la model card):
  - "Margie" (1920), Max Fells' Della Robbia Orchestra: https://commons.wikimedia.org/wiki/File:%22Margie%22_(1920),_performed_by_Max_Fells%27_Della_Robbia_Orchestra.oga
  - Going Some by Mabel G. Harrison (1907): https://commons.wikimedia.org/wiki/File:Going_Some_by_Mabel_G._Harrison_(1907).opus
  - Marechiare (1902), voz Ferdinando De Lucia: https://commons.wikimedia.org/wiki/File:Marechiare_(1902)_-_Words_S._Di_Giacomo_-_Voice_Ferdinando_De_Lucia.ogg
  - Musica della R. Marina Italiana, Aida (Verdi): https://commons.wikimedia.org/wiki/File:Musica_della_R._Marina_Italiana_Aida_(Verdi)_Gran_Marcia_trionfale.mp3
  - Spencer - I am the Edison Phonograph: https://commons.wikimedia.org/wiki/File:Spencer_-_I_am_the_Edison_Phonograph.ogg
  - That Funny Jas Band from Dixieland (1916): https://commons.wikimedia.org/wiki/File:That_Funny_Jas_Band_from_Dixieland_(1916).ogg
  - 卖对联: https://commons.wikimedia.org/wiki/File:%E5%8D%96%E5%AF%B9%E8%81%94.ogg
  - Maha Chai (Traditional rendition), RTAF Pi Phat Band: https://commons.wikimedia.org/wiki/File:Maha_Chai_(Traditional_rendition)_-_RTAF_Pi_Phat_Band_-_Rabbit_Gramop
