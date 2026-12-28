# getwavery/parakeet

## Resumen

Parakeet es un modelo de reconocimiento automatico del habla (ASR) de NVIDIA, aqui distribuido en el repositorio `getwavery/parakeet` como copia sin modificar de una conversion a formato GGUF. El modelo original es `nvidia/parakeet-tdt-0.6b-v3`, con 627.052.166 parametros, y esta pensado para transcribir audio a texto y detectar el idioma hablado en 25 lenguas europeas.

La version que ocupa este repositorio ha sido convertida y cuantizada a 4 bits (esquema Q4_K_M) por el proyecto transcribe.cpp (handy-computer) para su uso en Wavery Studio. El fichero principal ocupa aproximadamente 485 MB, frente a los 1,5 GB del repositorio completo, lo que facilita su ejecucion en equipos con recursos limitados.

Su relevancia ahora es practica: permite desplegar un modelo ASR multilingue de NVIDIA en entornos de consumo o en aplicaciones de escritorio mediante el runtime transcribe.cpp, sin necesidad de GPU de datacenter. No obstante, se trata de una cuantizacion de 4 bits no reentrenada, por lo que puede transcribir de forma distinta a los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Transducer con decodificador TDT, segun el nombre del modelo base) |
| Parametros totales | 627.052.166 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits); tambien disponible una variante Core ML en el repositorio |
| Idiomas soportados | 25 lenguas europeas: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk, con deteccion del idioma hablado |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (transcribe.cpp); variante Core ML en tar.gz |

## Arquitectura y entrenamiento

El modelo base es `nvidia/parakeet-tdt-0.6b-v3`, un modelo de reconocimiento automatico del habla de NVIDIA cuya denominacion indica una arquitectura Transducer con decodificacion TDT. El dato disponible sobre arquitectura se limita al nombre y a la etiqueta de pipeline (`automatic-speech-recognition`); no se detallan en la informacion proporcionada el numero de capas, la dimension de los estados ocultos ni el mecanismo exacto de atencion.

La version de este repositorio no ha sido reentrenada. Handy-computer convirtio los pesos originales a GGUF y los cuantizo a 4 bits con el esquema Q4_K_M. El autor de este repositorio, Wavery, redistribuye el fichero sin cambios respecto a la version de handy-computer (commit `d8d8c32cb2017c57e5307767343e97870f8a7f53`), derivada de `nvidia/parakeet-tdt-0.6b-v3` en el commit `6d590f7`. No consta informacion sobre el corpus de entrenamiento, el numero de tokens de audio procesados ni si hubo fases de ajuste fino con RLHF o DPO.

## Capacidades

- Transcripcion de voz a texto en 25 lenguas europeas (bulgaro, croata, checo, danes, neerlandes, ingles, estonio, finlandes, frances, aleman, griego, hungaro, italiano, leton, lituano, maltes, polaco, portugues, rumano, ruso, eslovaco, esloveno, espanol, sueco y ucraniano).
- Deteccion automatica del idioma hablado.
- Ejecucion mediante el runtime transcribe.cpp en formato GGUF.
- Variante Core ML disponible para despliegue en plataformas Apple.
- No consta soporte de tool calling, agentes, vision, audio generativo ni modo de razonamiento; el modelo es exclusivamente de reconocimiento del habla.

## Casos de uso

- Subtitulado y transcripcion de contenido en 25 lenguas europeas: el modelo transcribe audio y detecta el idioma hablado, lo que permite procesar material multilingue sin segmentar previamente por idioma.
- Aplicaciones de escritorio de dictado: al estar distribuido en GGUF con 485 MB para Q4_K_M y ejecutarse en transcribe.cpp, puede integrarse en herramientas de escritorio con requisitos de memoria moderados.
- Transcipcion de reuniones y notas de voz en entornos corporativos europeos: la cobertura de 25 idiomas reduce la necesidad de desplegar un modelo distinto por idioma.
- Procesamiento por lotes de archivos de audio en servidores sin GPU de datacenter: el peso reducido de la cuantizacion permite ejecutar la inferencia en CPU o en GPU de consumo.
- Generacion de subtitulos para plataformas de video o podcasts con audiencia en varios paises europeos, aprovechando la deteccion de idioma.
- Integracion en aplicaciones moviles o de escritorio para macOS mediante la variante Core ML incluida en el repositorio.
- Pipelines de accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en contenido en varias lenguas europeas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 485.425.504 bytes (unos 485 MB); la huella en memoria sera ligeramente superior por el estado del runtime, pero no se proporcionan cifras concretas. La variante Core ML (tar.gz de 553.862.744 bytes) requiere descompresion previa.
- GPU recomendadas: no disponible.
- Capacidad en GPU de consumo: no disponible de forma explicita; por el tamano (627 millones de parametros y fichero de 485 MB) es plausible su ejecucion en GPU de consumo, pero la informacion no lo confirma.
- Opciones de despliegue: transcribe.cpp (runtime nativo del formato), Core ML (variante empaquetada), y cualquier runtime compatible con GGUF que soporte esta arquitectura; no se indica compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se ha proporcionado informacion sobre modelos comparables en la busqueda disponible. Se indica exclusivamente el modelo base: `nvidia/parakeet-tdt-0.6b-v3`, con los mismos 627.052.166 parametros, licencia CC-BY-4.0 y cobertura de 25 idiomas, pero en pesos originales (no cuantizados). La diferencia practica frente al modelo base es el formato (GGUF Q4_K_M frente a los pesos de NVIDIA) y el tamano en disco.

## Limitaciones y advertencias

- La cuantizacion a 4 bits no ha sido reentrenada; el autor advierte explicitamente que los pesos cuantizados pueden transcribir de forma diferente a los originales.
- No se han publicado benchmarks en la informacion disponible, por lo que no es posible cuantificar la perdida de precision frente al modelo base.
- La licencia CC-BY-4.0 exige atribucion a NVIDIA Corporation y el cumplimiento de los terminos de la licencia; el uso comercial esta permitido, pero requiere conservar la atribucion.
- Ni NVIDIA ni handy-computer respaldan Wavery Studio, segun la propia model card.
- No consta informacion sobre sesgos, riesgo de alucinacion, latencia, requisitos exactos de memoria ni comportamiento en audio con ruido o acentos no cubiertos.
- La longitud de contexto no esta especificada en la informacion disponible; conviene validar el comportamiento en audios largos antes de usarlo en produccion.
- El repositorio tiene un uso muy bajo (262 descargas, 0 likes) y se actualizo por ultima vez el 2026-12-28, lo que no implica por si mismo problemas, pero reduce la evidencia de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/getwavery/parakeet
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Conversion GGUF original: https://huggingface.co/handy-computer/parakeet-tdt-0.6b-v3-gguf
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Ficheros LICENSE y NOTICE dentro del repositorio de Hugging Face (no se proporcionan URLs directas en la informacion disponible).
