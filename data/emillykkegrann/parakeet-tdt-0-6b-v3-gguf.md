# emillykkegrann/parakeet-tdt-0.6b-v3-GGUF

## Resumen

Parakeet TDT 0.6B v3 es un modelo de reconocimiento automático del habla (ASR) desarrollado por NVIDIA, basado en la arquitectura FastConformer con decodificación TDT (Token-and-Duration Transducer). Este repositorio concreto, publicado por el usuario emillykkegrann, es un espejo sin modificaciones del archivo cuantizado en formato GGUF (q4_k) generado por el proyecto parakeet.cpp a partir del checkpoint original de NVIDIA. No se ha reentrenado ni reconvertido nada: es una copia byte a byte renombrada.

El modelo resuelve transcripción de voz multilingüe en 25 idiomas europeos, con 627 millones de parámetros totales y un peso de fichero de aproximadamente 675 MB tras la cuantización q4_k. Su relevancia radica en que permite ejecutar un modelo ASR de calidad de producción en entornos sin GPU dedicada o con recursos limitados, gracias al formato GGUF y a la implementación parakeet.cpp.

El propósito declarado de este espejo es servir de dependencia estable para la aplicación Codictate, evitando que el proyecto dependa de que el repositorio upstream permanezca inalterado. La licencia es CC BY 4.0, atribuida a NVIDIA Corporation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | 627.090.582 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4_k (unico fichero publicado) |
| Idiomas soportados | bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk (25 idiomas) |
| Licencia | CC BY 4.0 (NVIDIA Corporation) |
| Formato de pesos | GGUF |
| Tamano del fichero | 675.200.864 bytes (~675 MB) |
| SHA256 | 993d73feb4206dadda865ab25bd64b50c48dc4d013c3bf6126a721f28b1d5ee8 |
| Modelo base | nvidia/parakeet-tdt-0.6b-v3 |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo subyacente de NVIDIA emplea una arquitectura FastConformer, una variante eficiente del Conformer con atención por bloques que reduce el coste computacional en secuencias de audio largas, combinada con un decodificador TDT. La decodificación TDT predice conjuntamente el token de salida y su duración, lo que permite emitir varios tokens por paso y mejora la eficiencia frente a transductores clásicos. El modelo está diseñado para ASR multilingüe sobre 25 idiomas europeos.

No se dispone en la información proporcionada de detalles sobre el número de horas de audio de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste fino supervisado o preferencias. El repositorio aquí descrito no contiene el checkpoint original de NeMo, sino únicamente la conversión cuantizada a GGUF realizada por el proyecto parakeet.cpp; no se ha producido ningún reentrenamiento ni conversión adicional en este espejo.

## Capacidades

- Transcripción automática de voz a texto (ASR) en 25 idiomas europeos.
- Reconocimiento multilingüe dentro del mismo modelo, con cobertura de lenguas germánicas, eslavas, románicas, bálticas, urálicas y griego.
- Decodificación TDT con emisión conjunta de token y duración, orientada a transcripción eficiente.
- Ejecución en CPU y entornos ligeros mediante el formato GGUF y la implementación parakeet.cpp.
- Integración como dependencia de aplicaciones de dictado (caso de uso declarado: Codictate).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Dictado por voz en aplicaciones de escritorio: el modelo puede transcribir audio en tiempo real o por lotes dentro de herramientas como Codictate, al estar empaquetado en GGUF y ejecutarse con parakeet.cpp sin necesidad de GPU.
- Subtitulado y transcripción de reuniones multilingües: con soporte para 25 idiomas europeos, permite generar actas o subtítulos de sesiones en las que participan hablantes de distintas lenguas.
- Transcripción en el borde (edge) o en servidores sin GPU: el fichero de ~675 MB en q4_k cabe en memoria de sistemas modestos, lo que lo hace apto para dispositivos locales o contenedores ligeros.
- Procesamiento por lotes de archivos de audio de archivo histórico: la arquitectura FastConformer está pensada para manejar secuencias largas de forma eficiente, adecuada para digitalizar y transcribir grandes volúmenes de grabaciones.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos de audio y vídeo producidos en cualquiera de los idiomas cubiertos.
- Integración en pipelines de CI o herramientas de desarrollo: al ser un artefacto GGUF con hash verificado, puede fijarse como dependencia reproducible en flujos de trabajo que requieran transcripción (por ejemplo, notas de voz en herramientas de productividad).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el fichero q4_k ocupa ~675 MB, por lo que la huella de memoria del modelo es del orden de esa cifra más el estado de decodificación.
- GPU recomendadas: no disponibles en la información proporcionada; al ser un formato GGUF orientado a parakeet.cpp, el modelo está pensado para ejecutarse también en CPU.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de fichero, aunque no se confirma en la documentación disponible.
- Opciones de despliegue: parakeet.cpp (implementación de referencia para este GGUF); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Parakeet TDT 0.6B v3 (este GGUF) | 627 M | no disponible | 25 | CC BY 4.0 | GGUF q4_k |
| nvidia/parakeet-tdt-0.6b-v3 (original) | 627 M | no disponible | 25 | CC BY 4.0 | NeMo (.nemo) |
| Whisper large-v3 | no disponible en la informacion | no disponible | ~99 | MIT (segun conocimiento general, no verificado aqui) | safetensors / GGUF |
| Whisper small | no disponible en la informacion | no disponible | multilingue | MIT (segun conocimiento general, no verificado aqui) | safetensors / GGUF |

No se dispone en la información proporcionada de datos comparativos de rendimiento (WER, latencia) frente a alternativas, por lo que la comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Este repositorio es un espejo no oficial de un artefacto de terceros; la autoría del modelo corresponde a NVIDIA y la conversión al proyecto parakeet.cpp. No debe tratarse como el checkpoint canónico.
- Solo se publica un tipo de cuantización (q4_k); no hay variantes q8, f16 ni otras que permitan ajustar precisión frente a tamaño.
- La cuantización q4_k puede introducir degradación en la tasa de error de palabra (WER) respecto al modelo original en NeMo, aunque no se cuantifica en la información disponible.
- Cobertura limitada a 25 idiomas europeos; no se documentan idiomas fuera de ese conjunto.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos para este artefacto; como todo sistema ASR, puede producir transcripciones incorrectas en audio ruidoso, acentos no representados o solapamiento de hablantes.
- Licencia CC BY 4.0: permite uso comercial con atribución a NVIDIA Corporation; es necesario conservar la atribución y el aviso de licencia.
- La fecha de creación del repositorio (2026-12-07) y la ausencia de descargas o likes sugieren un artefacto reciente y poco validado por la comunidad; conviene verificar el hash SHA256 antes de usarlo en producción.
- El despliegue depende de parakeet.cpp; no hay soporte documentado en los runners de inferencia más habituales (vLLM, TGI, llama.cpp).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/emillykkegrann/parakeet-tdt-0.6b-v3-GGUF
- Modelo base original: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio de conversión GGUF upstream: https://huggingface.co/mudler/parakeet-cpp-gguf
- Proyecto parakeet.cpp: https://github.com/mudler/parakeet.cpp
- Aplicación Codictate: https://github.com/EmilLykke/codictate
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
