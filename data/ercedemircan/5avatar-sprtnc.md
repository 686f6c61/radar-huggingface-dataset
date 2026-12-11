# ercedemircan/5avatar-sprtnc

## Resumen

Supertonic 3 TTS assets for the Vera Skinner iOS app es un repositorio de artefactos de sintesis de voz (text-to-speech) derivados del modelo Supertonic 3 de Supertone Inc. No se trata de un modelo entrenado por el autor del repositorio, sino de una redistribucion de los pesos originales en formato ONNX optimizado, junto con un conjunto de estilos de voz y un manifiesto de integridad, empaquetados para su descarga bajo demanda desde una aplicacion iOS.

El repositorio resuelve un problema de distribucion: en lugar de incluir los aproximadamente 179 MB de artefactos dentro del binario de la app, esta los descarga en el primer arranque y verifica cada fichero contra un manifiesto con tamanos y hashes SHA-256. Los grafos incluyen un codificador de texto, un predictor de duracion, un estimador de vector en int8 y un vocoder tambien en int8, lo que reduce el coste computacional en dispositivos moviles.

La relevancia es acotada: es un paquete de despliegue, no una publicacion de investigacion. No hay informacion sobre arquitectura interna, datos de entrenamiento ni evaluaciones. La licencia efectiva es la OpenRAIL del modelo upstream, y sus restricciones de uso se aplican a todos los ficheros redistribuidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (grafo ONNX de TTS con codificador de texto, predictor de duracion, estimador de vector y vocoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 en el estimador de vector y en el vocoder; resto de grafos sin especificar |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | openrail (OpenRAIL de Supertonic 3, Supertone Inc.) |
| Formato de pesos | ONNX (directorio `onnx-optimized/`), estilos de voz en JSON |
| Version del modelo | tts_version v1.7.3 |
| Tamano del repo | 0,2 GB (descarga en app de ~179 MB) |
| Estilos de voz | 22 ficheros JSON (presets F1-F6, M1-M6 y variantes, mas voces de avatar de la app) |
| Integridad | `manifest.json` con ruta, tamano y SHA-256 por fichero |
| Libreria | supertonic |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura interna del modelo original en la documentacion disponible. El repositorio solo describe los componentes del grafo ONNX exportado: un codificador de texto, un predictor de duracion, un estimador de vector cuantizado a int8 y un vocoder cuantizado a int8, acompanados de `tts.json` y `unicode_indexer.json`. Esta descomposicion es tipica de los sistemas TTS no autorregresivos con prediccion explicita de duracion, pero no se confirma en la informacion proporcionada.

Tampoco se detallan los datos de entrenamiento, el numero de tokens, la composicion del corpus ni si hubo ajuste por RLHF o preferencias. El autor del repositorio no ha entrenado el modelo: redistribuye los pesos de Supertonic 3 de Supertone Inc. y anade estilos de voz propios para la app Vera Skinner. La unica innovacion documentada es de empaquetado y despliegue: cuantizacion int8 de los componentes mas costosos y verificacion criptografica de cada descarga.

## Capacidades

- Sintesis de voz a partir de texto (text-to-speech) mediante grafos ONNX.
- Control de estilo de voz mediante ficheros JSON: 22 estilos disponibles, incluidos los presets F1-F6 y M1-M6 y variantes de avatar de la app (italian_guy, teyze, afro_american_baritone, blonde, redhead).
- Prediccion de duracion explicita, lo que permite controlar la temporizacion de la locucion.
- Inferencia en dispositivo con componentes cuantizados a int8 para el estimador de vector y el vocoder.
- Descarga diferida con verificacion de integridad SHA-256 contra `manifest.json`.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: no disponibles; no se declara lista de idiomas.
- Modo thinking, vision o audio de entrada: no disponible.

## Casos de uso

- Sintesis de voz en una app iOS: la app Vera Skinner descarga los grafos en el primer arranque y los ejecuta en el dispositivo, evitando incluir 179 MB en el binario y permitiendo actualizar voces sin publicar una nueva version en la App Store.
- Lectura de contenido dinamico: articulos, noticias o mensajes se convierten a voz con el predictor de duracion para ajustar el ritmo; los grafos int8 reducen el coste por inferencia en movil.
- Seleccion de personaje o avatar con voz propia: los 22 estilos JSON permiten asignar una voz distinta a cada avatar de la app sin reentrenar el modelo, solo cambiando el fichero de estilo cargado.
- Accesibilidad: conversion de texto a voz para usuarios con discapacidad visual o dificultades de lectura, con verificacion de integridad de los ficheros descargados para evitar artefactos corruptos.
- Integracion en pipelines de CI para empaquetado de artefactos: el `manifest.json` con hashes SHA-256 permite validar automaticamente que los ficheros descargados coinciden con los esperados antes de desplegarlos.
- Prototipado de interfaces de voz en local: al ser ONNX, los grafos pueden ejecutarse con runtimes ONNX en escritorio para probar estilos y duraciones antes de integrarlos en la app.
- Distribucion de modelos bajo demanda: el patron de descarga diferida con manifiesto es reutilizable para otros modelos de la app que superen el limite de tamano del binario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad de sintesis (MOS, WER, similitud de hablante), latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible. El paquete esta pensado para inferencia en dispositivo (iOS) con grafos ONNX e int8, no para GPU de servidor.
- GPU recomendadas: no disponibles. No se documenta soporte CUDA ni requisitos de GPU.
- Compatibilidad con GPU de consumo: no confirmada; el objetivo declarado es ejecucion en movil.
- Opciones de despliegue: runtime ONNX en la app iOS; en escritorio, cualquier runtime compatible con ONNX (por ejemplo, ONNX Runtime) para pruebas, aunque no se documenta oficialmente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Supertonic 3 (upstream, Supertone) | no disponible | no disponible | OpenRAIL | no disponible | Modelo original del que derivan estos artefactos |
| Este repositorio (5avatar-sprtnc) | no disponible | no disponible | OpenRAIL | ONNX int8 + JSON | Redistribucion con 22 estilos y manifiesto SHA-256 |
| Alternativas TTS open source (p. ej. Piper, Coqui TTS) | no disponible en esta ficha | no disponible | varian | ONNX, otros | No se dispone de datos verificados para comparar en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones del modelo upstream que permitan una comparacion cuantitativa fiable. Cualquier cifra adicional seria inventada.

## Limitaciones y advertencias

- No es un modelo original: es una redistribucion de pesos de terceros; los meritos tecnicos corresponden a Supertone Inc.
- La licencia OpenRAIL impone restricciones de uso (uso aceptable) que se aplican a todos los ficheros; es obligatorio revisar el fichero LICENSE del repositorio upstream antes de cualquier uso comercial.
- No se declara lista de idiomas soportados, por lo que no se puede garantizar la calidad en castellano ni en otros idiomas.
- No hay informacion sobre sesgos, alucinacion (en TTS, artefactos o pronunciacion incorrecta) ni robustez ante texto fuera de dominio.
- Sin benchmarks: no hay evidencia publicada de calidad de sintesis, inteligencia o naturalidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validacion por parte de la comunidad.
- El modelo esta disenado para ejecucion en movil; no se documenta su comportamiento en GPU de servidor ni su escalabilidad.
- La fecha de creacion indicada (2026-12-11) es futura respecto a la mayoria de referencias, lo que conviene verificar antes de citar el repositorio.
- Dependencia de la app: los estilos de voz incluyen nombres especificos de la aplicacion Vera Skinner; su reutilizacion fuera de ese contexto no esta documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ercedemircan/5avatar-sprtnc
- Modelo upstream Supertonic 3: https://huggingface.co/Supertone/supertonic-3
- Licencia OpenRAIL del modelo upstream: https://huggingface.co/Supertone/supertonic-3/blob/main/LICENSE
