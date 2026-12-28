# k0ta0uchi/Drama-3-Japanese-v2-GGUF

## Resumen
Drama-3-Japanese-v2-GGUF es una conversion no oficial al formato GGUF, con cuantizacion Q4_K, del modelo Aratako/Drama-3-Japanese-v2, un modelo de sintesis de voz (TTS) en japones desarrollado sobre la tecnologia de Fish Audio. La conversio la firma el usuario k0ta0uchi y esta pensada para ejecutarse en speech.cpp y en la interfaz grafica IrodoriGUI.

El modelo base cuenta con unos 35.774.376.977 parametros de pesos completos segun los metadatos del Hub, lo que lo situa en la categorÃ­a de modelos de voz de gran tamano. La version cuantizada Q4_K ocupa 20,79 GB (19,36 GiB), reduciendo el peso original para su despliegue en entornos locales con herramientas en C++.

Su relevancia radica en que permite ejecutar un TTS japones de alta capacidad y con clonacion de voz via referencia de audio fuera de la nube, combinando la cuantizacion y el runner speech.cpp. La licencia Fish Audio Community License v1.0 introduce restricciones de uso comercial que conviene revisar antes de integrarlo en produccion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de TTS; no se detalla en la informacion disponible) |
| Parametros totales | 35.774.376.977 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K |
| Idiomas soportados | ja (japones) |
| Licencia | Fish Audio Community License v1.0 (etiqueta Hub: other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
No se ha detallado la arquitectura interna en la informacion disponible. El modelo pertenece a la categoria de sintesis de voz (TTS) y su generacion se asocia con Fish Audio, segun la propia model card. Los metadatos indican un total de 35.774.376.977 parametros en los pesos completos del modelo base, cifra que debe interpretarse junto con que el artefacto publicado es una cuantizacion derivada.

La conversion GGUF fue realizada por k0ta0uchi sobre la revision `32612a380cceede02ef940b89c48e32336ac5d40` de Aratako/Drama-3-Japanese-v2, con el objetivo de habilitar inferencia en speech.cpp y en IrodoriGUI. No se informa del volumen de tokens de entrenamiento, de la composicion del dataset ni si se utilizaron tecnicas de RLHF o DPO.

## Capacidades
- Sintesis de voz (TTS) en japones a partir de texto.
- Clonacion de voz mediante audio de referencia y transcripcion del mismo (`speech voice` + `--voice`).
- Generacion de ficheros WAV mediante la CLI de speech.cpp.
- Integracion con IrodoriGUI: seleccion del modelo `drama-3-ja-v2` y descarga automatica del GGUF.
- Ejecucion local mediante herramientas C++ (speech.cpp) sin depender de APIs en la nube.
- No se informa de soporte de tool calling, agentes ni otras capacidades multimodales.

## Casos de uso
- Narracion de contenido en japones: generar locuciones a partir de guiones de texto en formato WAV con la CLI de speech.cpp, adecuado por tratarse de un modelo TTS nativo de japones.
- Clonacion de voz para doblaje o audiolibros: usando un audio de referencia y su transcripcion se crea un perfil de voz reutilizable (`ref.voice`) que permite mantener la misma voz en varias piezas.
- Prototipado local en escritorio: integrar IrodoriGUI con el modelo `drama-3-ja-v2`, que descarga el GGUF automaticamente, para pruebas de sintesis sin infraestructura en la nube.
- Generacion de audios de accesibilidad en japones: conversio de articulos o documentacion a voz para lectura asistida en entornos con GPU de consumo.
- Pruebas de producto y demos: sintetizar frases de prueba japonesas en pipelines de desarrollo para validar interfaces de asistente vocal o IVR.
- Investigacion en TTS japones: servir de base cuantizada para experimentos de generacion de voz y comparativa de calidad frente a otros TTS en japones, siempre bajo los terminos de la licencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El unico artefacto pesa 20,79 GB (19,36 GiB), por lo que la VRAM necesaria estimada para cargarlo completo es de al menos unos 20-21 GB.
- GPU recomendadas: tarjetas con 24 GB o mas de VRAM, como NVIDIA RTX 3090, RTX 4090, A10, L4 ampliados, A100 o H100, si bien no se han publicado pruebas especificas con estos aceleradores en la informacion disponible.
- En GPUs de consumo: con 24 GB (RTX 3090/4090) cabria en principio una carga cercana al limite; en tarjetas de 8-16 GB no cabe en memoria sin opciones adicionales no documentadas.
- Opciones de despliegue: speech.cpp (CLI), IrodoriGUI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| k0ta0uchi/Drama-3-Japanese-v2-GGUF | 35.774.376.977 (pesos base) | no disponible | no disponible | Fish Audio Community License v1.0 | GGUF Q4_K, 20,79 GB |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado otros modelos TTS japoneses directamente comparables en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo trabaja solo con japones (`language: ja`); no consta soporte de otros idiomas.
- La cuantizacion Q4_K es una compression con perdida: la calidad de la voz puede diferir del modelo base en precision completa, aunque no se documentan mediciones.
- Los sesgos del modelo no estan documentados en la informacion disponible; la sintesis puede heredar sesgos del dataset original de Fish Audio o del modelo base.
- Riesgo de alucinacion o artefactos de voz: no se documenta la tasa ni el comportamiento ante entradas fuera de dominio (texto muy largo, caracteres especiales, mezcla de idiomas).
- La licencia Fish Audio Community License v1.0 (asi como el archivo `Notice`) puede restringir el uso comercial; debe revisarse antes de desplegar en produccion.
- Es una conversion no oficial y no esta afiliada ni respaldada por Fish Audio ni por el autor del modelo original.
- No se informa de longitud de contexto maxima, lo que dificulta planificar sintesis de textos largos por trozos.
- No se documentan requisitos de revisión de seguridad ni comportamiento con referencias de voz de terceros: la clonacion de voz exige consentimiento y consideraciones legales.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/k0ta0uchi/Drama-3-Japanese-v2-GGUF
- Modelo base: https://huggingface.co/Aratako/Drama-3-Japanese-v2
- speech.cpp: https://github.com/nyosegawa/speech.cpp
- IrodoriGUI: https://github.com/k0ta0uchi/IrodoriGUI
- Licencia (archivo LICENSE en el repositorio Hugging Face)
- Aviso (archivo Notice en el repositorio Hugging Face)
