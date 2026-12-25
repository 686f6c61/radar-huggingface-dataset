# almatkai/k5-kazakh-russian-stt-gguf

## Resumen

`almatkai/k5-kazakh-russian-stt-gguf` es la conversion no oficial a formato GGUF (cuantizacion Q8_0) del modelo de reconocimiento automatico del habla `alibiserikbay/k5-kazakh-russian-stt`, a su vez derivado de GigaAM Multilingual del equipo GigaChat. Resuelve la transcripcion de audio en kazajo (kk) y ruso (ru), con resultados adicionales en ingles, para su uso en inferencia local mediante transcribe.cpp.

El paquete incluye un unico fichero de pesos de 0,7 GB de repositorio y 585.330.119 parametros segun los metadatos del Hub. La relevancia practica es que reduce un modelo de STT de ~585 millones de parametros a un GGUF Q8_0 que cabe en maquinas modestas y en aceleracion Vulkan, sin depender de un stack Python de gran tamano.

Se trata de una conversion, no de un entrenamiento nuevo: solo se convirtio el modelo offline (`model.safetensors` en la revision `57c3dee1`) con el convertidor propio de transcribe.cpp y se cuantizo a Q8_0. No se incluyen el modelo streaming ni los ficheros KenLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo de reconocimiento del habla; base GigaAM Multilingual) |
| Parametros totales | 585.330.119 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado) |
| Idiomas soportados | kk (kazajo), ru (ruso); evaluado tambien en ingles (en) |
| Licencia | CC BY-SA 4.0 (pesos originales); modelo base GigaAM Multilingual con licencia MIT, Copyright (c) 2024 GigaChat Team |
| Formato de pesos | GGUF (`k5-kazakh-russian-stt-Q8_0.gguf`), no compatible con whisper.cpp ni llama.cpp |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna, el numero de tokens de entrenamiento ni la composicion del dataset. Lo unico verificable es que el modelo original es `alibiserikbay/k5-kazakh-russian-stt` y que su ascendencia declarada es GigaAM Multilingual (MIT, GigaChat Team, 2024). El proceso aplicado aqui es exclusivamente de conversion y cuantizacion: en la revision `57c3dee1` se tomo `model.safetensors` (modelo offline), se paso por el convertidor de transcribe.cpp y se cuantizo a Q8_0.

No consta informacion sobre RLHF, DPO, datos de audio empleados, horas de entrenamiento ni innovaciones tecnicas (decodificacion especulativa, atencion linear, etc.). Tampoco se incluyen en el repositorio el modelo en modo streaming ni los ficheros KenLM para rescoring lingüistico.

## Capacidades

- Transcripcion de voz a texto offline en kazajo y ruso, con soporte adicional de ingles evaluado.
- Inferencia con transcribe.cpp y aplicaciones construidas sobre esa libreria.
- Ejecucion con backend Vulkan en la medicion publicada de WER.
- Salida sin puntuacion y sin mayusculas (comportamiento declarado del modelo).
- Procesamiento de audio en clips; no consta capacidad de streaming en este GGUF.
- No consta soporte de tool calling, agentes, vision, audio generativo ni modo de razonamiento.
- Multilingue limitado al par kazajo-ruso (mas ingles medido).

## Casos de uso

- Transcripcion de reuniones y llamadas en entornos bilingues kazajo-ruso: el modelo cubre ambos idiomas con un WER de 7,8% en kazajo y 6,7% en ruso sobre FLEURS, adecuado para actas y notas internas con posterior normalizacion de puntuacion y mayusculas.
- Subtitulado de contenido audiovisual regional: se puede ejecutar en local con transcribe.cpp sin coste de API, procesando lotes de clips y anadiendo puntuacion con un postprocesado externo porque la salida bruta carece de ella.
- Integracion en aplicaciones de escritorio o moviles con Vulkan: el fichero Q8_0 de 0,7 GB permite desplegar STT en equipos sin GPU dedicada de gran VRAM, usando aceleracion grafica generica.
- Atencion al cliente por voz en Kazajistan: transcripcion de grabaciones de soporte en kazajo y ruso para busqueda, analitica y clasificacion posterior, dado que el modelo cubre las dos lenguas oficiales de uso real en la region.
- Digitalizacion de archivos de audio historicos o entrevistas: conversion offline por lotes con un modelo autocontenido, sin enviar material sensible a servicios externos.
- Pipeline de investigacion en linguistica computacional: generacion de transcripciones base para calcular WER y comparar con otros sistemas, ya que la propia ficha publica cifras FLEURS reproducibles (100 clips por idioma, Q8_0 sobre Vulkan).
- Prototipado de asistentes de voz: uso como capa ASR de bajo coste antes de conectar un LLM, aceptando la ausencia de puntuacion y la necesidad de trocear audios largos.

## Benchmarks y rendimiento

Word error rate (WER) en FLEURS, 100 clips por idioma, Q8_0 sobre Vulkan, medido con transcribe.cpp (menor es mejor):

| Kazajo (kk) | Ruso (ru) | Ingles (en) |
|---|---|---|
| 7,8% | 6,7% | 13,3% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,7 GB en Q8_0, por lo que la huella de pesos ronda ese orden; no disponible la cifra exacta de memoria pico en inferencia.
- GPU recomendadas: no disponible en la informacion proporcionada; la medicion publicada usa Vulkan, lo que sugiere compatibilidad con GPU de consumo con soporte Vulkan.
- Cabe en GPU de consumo: si, al tratarse de un fichero de 0,7 GB; no consta una lista de modelos verificados.
- Opciones de despliegue: transcribe.cpp y aplicaciones basadas en el; no es compatible con whisper.cpp ni llama.cpp. No consta soporte de vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue | WER publicado |
|---|---|---|---|---|---|---|
| almatkai/k5-kazakh-russian-stt-gguf (Q8_0) | 585.330.119 | no disponible | kk, ru (medido en) | CC BY-SA 4.0 | GGUF / transcribe.cpp | 7,8% kk, 6,7% ru, 13,3% en (FLEURS) |
| alibiserikbay/k5-kazakh-russian-stt (original) | no disponible | no disponible | kk, ru | CC BY-SA 4.0 | safetensors (modelo offline y streaming) | no disponible |
| GigaAM Multilingual (base declarada) | no disponible | no disponible | multilingue | MIT | no disponible | no disponible |

No se dispone de datos comparativos de terceros (por ejemplo, Whisper) en la informacion proporcionada, por lo que no se incluyen cifras de esos sistemas.

## Limitaciones y advertencias

- Es una conversion no oficial: todos los creditos del modelo corresponden a sus autores originales; no hay validacion independiente del proceso.
- La salida no incluye puntuacion ni mayusculas, lo que exige postprocesado para practicamente cualquier caso de produccion.
- Solo se publica cuantizacion Q8_0; no hay variantes menores (Q4, Q5) ni ficheros de menor peso.
- No incluye el modelo streaming ni los ficheros KenLM, de modo que no se puede hacer rescoring linguistico ni transcripcion continua con este paquete.
- Formato incompatible con whisper.cpp y llama.cpp: la integracion queda limitada al ecosistema transcribe.cpp.
- Cobertura linguistica restringida a kazajo y ruso; el ingles tiene un WER claramente peor (13,3% frente a 6,7% en ruso).
- Licencia CC BY-SA 4.0: uso comercial permitido con obligacion de atribucion y de compartir derivados bajo la misma licencia, lo que puede condicionar productos propietarios que modifiquen los pesos.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion disponible; en STT los errores tipicos se manifiestan como sustituciones y omisiones en audio ruidoso o con acentos no representados.
- El repositorio tiene 256 descargas y 0 likes, con lo que la adopcion y el mantenimiento son muy limitados.
- Requiere cumplir las atribuciones de datos y licencias listadas en el `LICENSES.md` del modelo original.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/almatkai/k5-kazakh-russian-stt-gguf
- Modelo base: https://huggingface.co/alibiserikbay/k5-kazakh-russian-stt
- Repositorio de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Otros enlaces (paper, blog, demo): no disponibles en la informacion proporcionada.
