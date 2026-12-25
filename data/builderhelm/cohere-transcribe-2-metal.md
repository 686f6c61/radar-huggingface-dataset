# BuilderHelm/Cohere-Transcribe-2-Metal

## Resumen

Cohere-Transcribe-2-Metal es una cuantizacion del modelo de reconocimiento automatico del habla Cohere Transcribe 2.0 (2.000 millones de parametros) de Cohere Labs, preparada por BuilderHelm para su motor BuilderHelmMetal, que ejecuta la inferencia en la GPU de ordenadores Mac con Apple Silicon. El modelo transcribe audio en 14 idiomas de forma completamente offline, sin depender de servicios en la nube.

La particularidad de esta version es el esquema de cuantizacion mixto: el codificador conserva pesos en 8 bits y las capas del decodificador usan 4 bits, lo que reduce el peso de 4,29 GB a 2,09 GB. Segun los datos del autor, la perdida de precision es inapreciable: la tasa media de error sobre FLEURS es del 3,70% frente al 3,71% del modelo original de Cohere.

El proyecto es relevante porque demuestra que un sistema ASR multilingue de calidad competitiva puede ejecutarse integramente en el hardware de un portatil Mac, con una velocidad medida de 127 veces tiempo real en un chip M5. La licencia Apache 2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador y decodificador (no se detalla si es transformer puro u otra variante) |
| Parametros totales | 2.000 millones (modelo base Cohere Transcribe 2.0) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 en el codificador, INT4 en las capas del decodificador |
| Idiomas soportados | 14: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de BuilderHelmMetal (`tensors.bin` + `manifest.json`); no compatible con Transformers, Core ML ni MLX |

## Arquitectura y entrenamiento

Esta ficha corresponde a una conversion del modelo base CohereLabs/cohere-transcribe-2.0 (revision `e7a14c47621a`), por lo que los datos de entrenamiento originales no se documentan en la model card de la conversion. La arquitectura visible en el proceso de cuantizacion se divide en un codificador con pesos de 8 bits y un decodificador con pesos de 4 bits, con un total de 2.000 millones de parametros en el checkpoint original.

El proceso de conversion es reproducible mediante la herramienta `convert.py` del repositorio BuilderHelmMetal, que genera los mismos ficheros a partir del checkpoint de Cohere con `model.safetensors` de SHA-256 `fa297096a0ca09110b7d21c89a8987ed5e8bfbd377809221dd45f0da11319e30`. El tokenizador de Cohere se conserva sin cambios. El formato de pesos esta documentado en el repositorio.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas de forma offline.
- Deteccion automatica del idioma (con fiabilidad limitada en clips de menos de cuatro segundos).
- Estilos de salida: modo verbatim (el usado en las evaluaciones) y estilo `clean`.
- Procesamiento de grabaciones de cualquier duracion una vez finalizadas (un audio de una hora se transcribe en 28 segundos en M5).
- Uso mediante CLI (`bhmetal transcribe`) y como paquete Swift embebido en aplicaciones de macOS.
- API asincrona en Swift: `CohereTranscribe(modelFolder:)` y `recognizer.transcribe(samples, language:style:)`.
- No incluye marcas de tiempo a nivel de palabra ni streaming.

## Casos de uso

- Transcripcion de reuniones en macOS: el modelo procesa grabaciones completas de cualquier duracion a 127 veces tiempo real, por lo que una reunion de una hora se transcribe en menos de 30 segundos sin salir del Mac.
- Subtitulado de contenido audiovisual multilingue: con soporte para 14 idiomas y errores medios del 3,70% en FLEURS, resulta adecuado para generar subtitulos en espanol, frances, aleman, italiano o portugues antes de un proceso de revision manual.
- Aplicaciones de notas de voz en Mac: la integracion como paquete Swift permite anadir dictado o transcripcion a apps nativas con una API de dos llamadas, sin enviar audio a servidores externos.
- Cumplimiento y privacidad: al ejecutarse en local con macOS 26 o posterior, es apto para entornos sanitarios, legales o corporativos donde el audio no puede salir del dispositivo.
- Transcripcion de entrevistas y podcast: la combinacion de deteccion de idioma y modo verbatim permite obtener transcripciones literales de entrevistas en varios idiomas, aunque la deteccion automatica requiere clips de al menos cuatro segundos.
- Investigacion en ASR en Apple Silicon: el repositorio documenta el formato de pesos y la conversion, lo que facilita experimentos de cuantizacion y evaluacion en hardware de Apple.
- Accesibilidad: dictado y transcripcion en tiempo casi real (71 ms de mediana por clip) para personas con dificultades motoras en entornos macOS.

## Benchmarks y rendimiento

Tasas de error en el conjunto de prueba FLEURS (9.898 clips), en modo verbatim y con idioma indicado. Son WER en alfabetos latinos y CER en chino, japones y coreano. "Official" es la implementacion de Cohere en Transformers con los pesos originales. Menor es mejor.

| Idioma | Official | Este modelo |
|---|---:|---:|
| Arabe | 9,20% | 9,11% |
| Chino | 6,82% | 6,83% |
| Neerlandes | 3,54% | 3,57% |
| Ingles | 2,92% | 2,90% |
| Frances | 3,12% | 3,11% |
| Aleman | 2,71% | 2,71% |
| Griego | 4,38% | 4,41% |
| Italiano | 1,36% | 1,37% |
| Japones | 2,30% | 2,31% |
| Coreano | 4,00% | 3,98% |
| Polaco | 2,81% | 2,75% |
| Portugues | 2,87% | 2,90% |
| Espanol | 2,23% | 2,25% |
| Vietnamita | 3,65% | 3,63% |
| **Media** | 3,71% | 3,70% |

Otras pruebas en ingles:

| Prueba | Resultado |
|---|---:|
| Voz 10 dB por encima del ruido de fondo | 3,63% |
| Voz 5 dB por encima | 6,49% |
| Voz al mismo nivel que el ruido | 14,79% |
| 11 charlas TED (2,5 horas) | 1,95% |

Rendimiento medido en un Mac con chip M5, 24 GB de memoria y macOS 27:

| Metrica | Valor |
|---|---:|
| Velocidad (100 clips de FLEURS en ingles) | 127 veces tiempo real |
| Mediana por clip | 71 ms |
| Clip de 10 s tras una pausa, con `prepare()` | 87 ms |
| Una hora de audio | 28 s |
| Memoria de GPU | 2,18 GB |

No se han medido otros chips; el autor advierte que chips anteriores al M5, sin aceleradores matriciales en la GPU, seran mas lentos.

## Requisitos de hardware

- Requiere un Mac con Apple Silicon y macOS 26 o posterior; para compilar el motor, Xcode 26 o posterior.
- VRAM aproximada: 2,18 GB de memoria de GPU durante la inferencia (medido en M5); el repositorio ocupa 2,1 GB.
- No hay datos de consumo en chips M1, M2, M3, M4 ni en GPU de NVIDIA o AMD; el formato no funciona con Transformers, Core ML ni MLX.
- Despliegue: CLI `bhmetal transcribe` o paquete Swift BuilderHelmMetal embebido en aplicaciones macOS.
- Latencia: mediana de 71 ms por clip de FLEURS; 87 ms para un clip de 10 segundos tras una pausa usando `prepare()`; throughput de 127 veces tiempo real.
- El modelo Nano equivalente (Cohere-Transcribe-2-Nano-Metal) es casi tres veces mas rapido y ocupa una quinta parte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere-Transcribe-2-Metal (este) | 2.000 M, INT8/INT4 | No disponible | 14 | Apache 2.0 | BuilderHelmMetal (Mac Apple Silicon) |
| CohereLabs/cohere-transcribe-2.0 (base) | 2.000 M, pesos originales (4,29 GB) | No disponible | 14 | Apache 2.0 | Transformers |
| Cohere-Transcribe-2-Nano-Metal | No disponible | No disponible | No disponible | Apache 2.0 | BuilderHelmMetal (Mac Apple Silicon) |

No se dispone en la informacion proporcionada de datos de modelos ASR comparables de otros fabricantes (por ejemplo Whisper o equivalentes) que permitan una comparativa cuantitativa.

## Limitaciones y advertencias

- No incluye marcas de tiempo a nivel de palabra: esas partes del modelo original no se han incluido.
- No soporta streaming; solo transcribe grabaciones ya finalizadas.
- La deteccion automatica de idioma es poco fiable en clips de menos de cuatro segundos; conviene indicar el idioma manualmente.
- Los clips sin voz pueden producir texto: ruido alto o voces de fondo pueden generar transcripciones espurias.
- Dependencia exclusiva de Apple Silicon con macOS 26 o posterior; no ejecutable en Linux, Windows ni con CUDA, ni compatible con Transformers, Core ML o MLX.
- El rendimiento medido solo procede de un chip M5; en chips anteriores la velocidad sera menor.
- Las tasas de error sobre datos con ruido degradan notablemente (14,79% con voz al mismo nivel que el ruido).
- Licencia Apache 2.0, sin restricciones conocidas para uso comercial; BuilderHelm no esta afiliado a Cohere y las modificaciones se listan en `NOTICE.md`.
- Las metricas de evaluacion aplican normalizacion y eliminacion de corchetes antes de calcular el error; tasas calculadas con otros criterios no son comparables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BuilderHelm/Cohere-Transcribe-2-Metal
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Revision del checkpoint base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/tree/e7a14c47621a0b2f905fe22e42f601ac0e218201
- Modelo Nano para Metal: https://huggingface.co/BuilderHelm/Cohere-Transcribe-2-Nano-Metal
- Perfil de BuilderHelm en Hugging Face: https://huggingface.co/BuilderHelm
- Repositorio del motor: https://github.com/BuilderHelm/BuilderHelmMetal
- Documentacion del formato de pesos: https://github.com/BuilderHelm/BuilderHelmMetal/blob/main/Documentation/WeightFormat.md
- Script de conversion: https://github.com/BuilderHelm/BuilderHelmMetal/blob/main/Tools/convert.py
- Conjunto de datos FLEURS: google/fleurs (no se proporciona URL directa)
