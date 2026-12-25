# BuilderHelm/Cohere-Transcribe-2-Nano-Metal

## Resumen

Cohere-Transcribe-2-Nano-Metal es una conversion cuantizada del modelo de reconocimiento automatico del habla Cohere Transcribe 2 Nano (450 millones de parametros) de Cohere Labs, realizada por BuilderHelm para su motor BuilderHelmMetal, que ejecuta la inferencia sobre la GPU de equipos Mac con Apple Silicon. El modelo transcribe audio en 14 idiomas de forma totalmente offline, con pesos en INT8 para el codificador e INT4 para las capas del decodificador, reduciendo el peso de 0,91 GB a 427 MB sin una perdida medible de precision.

Su relevancia actual radica en que permite transcripcion multilingue de calidad cercana al modelo original directamente en un portatil Mac, sin conexion a red y sin depender de infraestructura en la nube. Segun las mediciones del autor en un M5 con 24 GB, procesa audio a 360 veces el tiempo real (26 ms por clip de FLEURS en ingles, unos 10 segundos por hora de audio) con un consumo de GPU de 0,49 GB, lo que lo situa como una opcion practica para aplicaciones de escritorio con requisitos de privacidad.

Es importante senalar que estos ficheros no son compatibles con Transformers, Core ML ni MLX: solo funcionan con el motor BuilderHelmMetal, construido en Swift y disponible como paquete Swift con requisitos de macOS 26 o posterior y Xcode 26 o posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de reconocimiento automatico del habla con codificador y decodificador (detalles internos no disponibles) |
| Parametros totales | 450 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Codificador en INT8, capas del decodificador en INT4 |
| Idiomas soportados | 14: arabe, chino, neerlandes, ingles, frances, aleman, griego, italiano, japones, coreano, polaco, portugues, espanol y vietnamita |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propio BuilderHelmMetal (`tensors.bin` + `manifest.json`), no compatible con safetensors estandar, Transformers, Core ML ni MLX |

## Arquitectura y entrenamiento

El modelo base, Cohere Transcribe 2 Nano, es un modelo de 450 millones de parametros desarrollado por Cohere Labs para transcripcion automatica del habla multilingue. La informacion disponible no detalla la arquitectura interna (tipo de codificador, mecanismo de atencion o diseno del decodificador), ni los datos de entrenamiento, numero de tokens o tecnicas de alineacion como RLHF o DPO. El conjunto de datos citado en los metadatos es `google/fleurs`, empleado para la evaluacion y posiblemente para el ajuste.

La innovacion de esta version es la conversion realizada por BuilderHelm: el codificador se cuantiza a 8 bits y las capas del decodificador a 4 bits, con lo que el modelo ocupa 427 MB frente a los 0,91 GB del checkpoint original. La conversion es reproducible: mediante `convert.py` se obtienen los mismos ficheros a partir del checkpoint de Cohere en la revision `d99838e26128` (cuyo `model.safetensors` tiene SHA-256 `4b59b6cec716eb988ac7e2e519293d42c5ddd6c615f58914849508f6d2bedc14`). El tokenizador de Cohere se incluye sin cambios.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas, con deteccion automatica del idioma o idioma especificado manualmente.
- Procesamiento de grabaciones completas de cualquier duracion, con estilos de salida como modo verbatim o estilo limpio (`style: .clean`).
- Funcionamiento completamente offline sobre la GPU de equipos Mac con Apple Silicon.
- Modo de preparacion (`prepare()`) para reducir la latencia en la primera transcripcion tras una pausa.
- Recuperacion de bucles de repeticion: segun el autor, el motor supera un caso en el que la implementacion oficial repite una palabra mas de 150 veces.
- Integracion como paquete Swift en aplicaciones macOS, con API asincrona (`CohereTranscribe(modelFolder:)` y `transcribe(samples, language:, style:)`).
- Herramienta de linea de comandos (`swift run -c release bhmetal transcribe`) para transcribir ficheros de audio.
- No soporta marcas de tiempo por palabra ni transcripcion en streaming.

## Casos de uso

- Aplicaciones de notas de voz en macOS: integracion del paquete Swift en una app de escritorio para transcribir grabaciones en local, con privacidad total al no enviar audio a servidores, gracias al funcionamiento offline del motor.
- Actas de reuniones y conferencias: transcripcion de grabaciones de una hora en unos 10 segundos en un M5, con un tasa de error del 2,05% en 11 charlas TED (2,5 horas) segun las pruebas del autor, lo que lo hace adecuado para generar borradores de actas.
- Subtitulado de contenido audiovisual multilingue: procesado de material en cualquiera de los 14 idiomas soportados para generar transcripciones que alimenten pipelines de traduccion o creacion de subtitulos.
- Herramientas de accesibilidad: dictado y transcripcion para usuarios con discapacidades auditivas o motoras dentro de aplicaciones nativas de macOS, con consumo de GPU inferior a 0,5 GB.
- Investigacion en procesamiento del habla: uso del modelo cuantizado como linea base reproducible (conversion verificable por checksums) para experimentos de ASR en espanol y otros idiomas, sin necesidad de GPU dedicada.
- Digitalizacion de archivos de audio historicos: transcripcion por lotes de horas de audio en equipos portatiles, aprovechando el throughput de 360 veces el tiempo real y el bajo uso de memoria.
- Asistentes de voz locales en aplicaciones empresariales: reconocimiento de comandos y dictado en entornos sin conexion o con requisitos de confidencialidad, usando el idioma explicito para clips cortos.

## Benchmarks y rendimiento

Tasas de error (WER; CER para chino, japones y coreano) sobre el conjunto de test de FLEURS (9.898 clips), en modo verbatim y con el idioma indicado. Menor es mejor. "Oficial" corresponde a la implementacion de Cohere en Transformers con los pesos originales.

| Idioma | Oficial | Este modelo |
|---|---:|---:|
| Arabe | 10,34% | 10,37% |
| Chino | 8,81% | 8,87% |
| Neerlandes | 5,11% | 5,13% |
| Ingles | 3,93% | 3,95% |
| Frances | 4,73% | 4,73% |
| Aleman | 4,10% | 4,06% |
| Griego | 7,72% | 7,73% |
| Italiano | 1,92% | 1,89% |
| Japones | 4,25% | 4,22% |
| Coreano | 4,71% | 4,64% |
| Polaco | 5,79% | 5,82% |
| Portugues | 3,72% | 3,79% |
| Espanol | 2,92% | 2,92% |
| Vietnamita | 6,40% | 5,73% |
| Media | 5,32% | 5,28% |

Pruebas adicionales en ingles:

| Prueba | Este modelo |
|---|---:|
| Voz 10 dB mas alta que el ruido de fondo | 5,26% |
| Voz 5 dB mas alta | 9,04% |
| Voz al mismo nivel que el ruido | 19,91% |
| 11 charlas TED, 2,5 horas | 2,05% |

Rendimiento en un Mac con M5 y 24 GB de memoria, con macOS 27:

| Metrica | Valor |
|---|---:|
| Velocidad, 100 clips FLEURS en ingles | 360 veces el tiempo real |
| Tiempo mediano por clip | 26 ms |
| Clip de 10 segundos tras una pausa, con `prepare()` | 42 ms |
| Una hora de audio | 10 s |
| Memoria de GPU | 0,49 GB |

## Requisitos de hardware

- Requiere un Mac con Apple Silicon (no se ha medido en ningun otro chip) y macOS 26 o posterior; para compilar el motor, Xcode 26 o posterior.
- Memoria de GPU medida: 0,49 GB en un M5 con 24 GB; el modelo pesa 427 MB en disco.
- Cabe en cualquier Mac con Apple Silicon por su reducido consumo de memoria, aunque el autor advierte que los chips anteriores al M5 carecen de aceleradores de matrices en la GPU y seran mas lentos (no se han publicado mediciones).
- Despliegue exclusivamente mediante el motor BuilderHelmMetal (paquete Swift) o su CLI `bhmetal`; no es compatible con vLLM, llama.cpp, Ollama, TGI, Transformers, Core ML ni MLX.
- Throughput medido en M5: 360 veces el tiempo real, 26 ms por clip de FLEURS, 10 segundos por hora de audio.
- Latencia tras pausa reducida a 42 ms para un clip de 10 segundos usando `prepare()`.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato / motor | Licencia | Estado |
|---|---|---|---|---|---|
| Cohere-Transcribe-2-Nano-Metal (este) | 450 M (INT8/INT4) | 14 | BuilderHelmMetal, solo Apple Silicon | Apache 2.0 | Publicado |
| Cohere Transcribe 2 Nano (original) | 450 M | 14 | Safetensors, Transformers | Apache 2.0 | Publicado (modelo base) |
| Cohere Transcribe 2 Metal | No disponible | No disponible | BuilderHelmMetal | Apache 2.0 | Publicado; segun el autor, mayor y mas preciso |

No se dispone de datos comparativos con otros motores de ASR en local (por ejemplo, Whisper) en la informacion proporcionada.

## Limitaciones y advertencias

- Incompatible con Transformers, Core ML y MLX: solo funciona con BuilderHelmMetal, lo que ata su uso a macOS 26 o posterior y Apple Silicon.
- No incluye marcas de tiempo por palabra, porque esas partes del modelo original no se han portado.
- No soporta transcripcion en streaming: procesa grabaciones ya finalizadas de cualquier duracion.
- La deteccion automatica del idioma no es fiable en clips de menos de cuatro segundos; se recomienda indicar el idioma explicitamente.
- En clips sin voz (ruido fuerte o voces de fondo) puede generar texto espurio.
- En grabaciones largas puede omitir alguna frase: segun el autor, ocho palabras en 2,5 horas de charlas TED.
- El rendimiento solo se ha medido en un M5; en chips anteriores se espera una velocidad menor no cuantificada.
- Licencia Apache 2.0, que permite uso comercial y modificacion; BuilderHelm no esta afiliado a Cohere. El fichero NOTICE.md documenta los cambios realizados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/BuilderHelm/Cohere-Transcribe-2-Nano-Metal
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Revision del checkpoint base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/d99838e261282b5198596c33d7a106ca66230ff0
- Repositorio del motor BuilderHelmMetal: https://github.com/BuilderHelm/BuilderHelmMetal
- Documentacion del formato de pesos: https://github.com/BuilderHelm/BuilderHelmMetal/blob/main/Documentation/WeightFormat.md
- Script de conversion: https://github.com/BuilderHelm/BuilderHelmMetal/blob/main/Tools/convert.py
- Perfil del autor: https://huggingface.co/BuilderHelm
- Version mayor del modelo: https://huggingface.co/BuilderHelm/Cohere-Transcribe-2-Metal
