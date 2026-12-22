# getwavery/parakeet

## Resumen

Parakeet TDT 0.6b v3 en formato GGUF para transcribe.cpp es una redistribucion sin modificaciones del modelo de reconocimiento automatico del habla (ASR) desarrollado por NVIDIA. Se trata de un modelo de la familia Parakeet basado en arquitectura TDT (Token-and-Duration Transducer), con 627 millones de parametros, cuantizado a 4 bits (Q4_K_M) para su uso en inferencia local mediante transcribe.cpp, la libreria empleada por Wavery Studio.

El modelo resuelve la transcripcion de voz a texto en 25 idiomas europeos (incluido el espanol) con deteccion automatica del idioma hablado. Su relevancia actual radica en que ofrece una alternativa ligera y ejecutable en hardware de consumo para transcripcion multilingue, con un unico fichero GGUF de aproximadamente 485 MB que reduce drasticamente los requisitos de memoria frente a los pesos originales en punto flotante.

El fichero redistribuido es una copia exacta del publicado por handy-computer, convertido desde los pesos originales de NVIDIA (commit `6d590f7`). Wavery no realizo la conversion ni la cuantizacion, y ni NVIDIA ni handy-computer respaldan Wavery Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer) |
| Parametros totales | 627.052.166 (~0,63 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits) |
| Idiomas soportados | 25 idiomas europeos: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (transcribe.cpp) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura TDT (Token-and-Duration Transducer) de NVIDIA, un tipo de modelo transducer para ASR que predice conjuntamente tokens y su duracion, lo que permite emitir varios tokens por paso de decodificacion y mejorar la eficiencia frente a transducers clasicos. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO.

La version redistribuida fue convertida a GGUF y cuantizada a 4 bits (Q4_K_M) por el proyecto transcribe.cpp (handy-computer). Los pesos cuantizados no fueron reentrenados y pueden transcribir de forma distinta a los originales. El fichero `NOTICE` del repositorio registra las modificaciones realizadas.

## Capacidades

- Transcripcion de voz a texto (ASR) en 25 idiomas europeos, incluido el espanol.
- Deteccion automatica del idioma hablado.
- Decodificacion TDT con prediccion conjunta de token y duracion.
- Ejecucion local mediante transcribe.cpp sobre un unico fichero GGUF cuantizado a 4 bits.
- No se dispone de informacion sobre soporte de tool calling, agentes, vision, audio adicional o modo de razonamiento, por lo que se consideran no disponibles.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el modelo procesa audio en cualquiera de los 25 idiomas soportados sin requerir conexion a servicios en la nube, gracias a su formato GGUF de ~485 MB ejecutable en equipos de consumo.
- Subtitulado multilingue de contenido audiovisual: la deteccion automatica de idioma permite generar subtitulos en espanol u otras lenguas europeas sin configuracion manual del idioma de entrada.
- Integracion en aplicaciones de escritorio de dictado: transcribe.cpp esta disenado para incrustarse en aplicaciones nativas, y el modelo cabe en memoria de forma holgada en portatiles modernos.
- Atencion al cliente con transcripcion de llamadas: permite convertir grabaciones de llamadas en texto para su analisis posterior, con soporte para clientes que hablan distintas lenguas europeas.
- Archivado y busqueda de audio: la transcripcion de grandes volumenes de audio permite indexar y buscar contenido hablado en 25 idiomas sin depender de APIs externas.
- Pipelines de accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en entornos con requisitos de privacidad, al no enviar el audio a terceros.
- Prototipado e investigacion en ASR: el modelo cuantizado sirve como punto de partida para experimentar con transcripcion multilingue en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB para el fichero Q4_K_M (~485 MB), mas el overhead de runtime de transcribe.cpp.
- GPU recomendadas: al tratarse de un modelo de 0,63 B de parametros cuantizado a 4 bits, es viable en GPUs de consumo como RTX 3060, RTX 4060 o superiores; tambien puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con al menos 1 GB de VRAM libre, y tambien en CPU.
- Opciones de despliegue: transcribe.cpp (libreria nativa para la que esta empaquetado); no se indica soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| getwavery/parakeet (Q4_K_M) | ~0,63 B | no disponible | 25 europeos | CC-BY-4.0 | GGUF (transcribe.cpp) |
| nvidia/parakeet-tdt-0.6b-v3 | ~0,63 B | no disponible | 25 europeos | CC-BY-4.0 | pesos originales NVIDIA |
| handy-computer/parakeet-tdt-0.6b-v3-gguf | ~0,63 B | no disponible | 25 europeos | CC-BY-4.0 | GGUF |

El modelo redistribuido por Wavery es identico al de handy-computer y cuantizado desde el original de NVIDIA; la diferencia principal es el canal de distribucion y el respaldo del proyecto. No se dispone de datos de rendimiento comparativo entre las tres versiones.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede degradar la precision de transcripcion respecto a los pesos originales de NVIDIA; los pesos no fueron reentrenados.
- No se dispone de informacion sobre sesgos conocidos del modelo.
- Riesgo de alucinacion en transcripciones: no se han publicado evaluaciones especificas en la informacion disponible.
- La longitud de contexto (duracion maxima de audio por inferencia) no esta documentada en la informacion proporcionada.
- La licencia CC-BY-4.0 permite uso comercial con atribucion obligatoria a NVIDIA Corporation; es necesario conservar el aviso de licencia y el `NOTICE` de modificaciones.
- Ni NVIDIA ni handy-computer respaldan Wavery Studio; el usuario debe evaluar la idoneidad del canal de distribucion.
- El modelo esta empaquetado especificamente para transcribe.cpp; su uso en otros runtimes no esta garantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/getwavery/parakeet
- Modelo base original: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Conversion GGUF de referencia: https://huggingface.co/handy-computer/parakeet-tdt-0.6b-v3-gguf
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
