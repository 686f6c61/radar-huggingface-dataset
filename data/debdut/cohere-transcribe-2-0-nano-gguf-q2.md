# debdut/cohere-transcribe-2.0-nano-gguf-q2

## Resumen

`debdut/cohere-transcribe-2.0-nano-gguf-q2` es una conversion a formato GGUF del modelo de reconocimiento automatico del habla (ASR) `CohereLabs/cohere-transcribe-2.0-nano`, publicada por el usuario `debdut` en Hugging Face. Se trata de un modelo de transcripcion de audio a texto con arquitectura `cohere_v2`, disenado para ejecutarse en runtimes GGML/`transcribe.cpp` en lugar de en frameworks de inferencia convencionales.

El modelo original pesa aproximadamente 442,5 millones de parametros y esta pensado para transcripcion multilingue ligera: cubre 14 idiomas (arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino) mas deteccion automatica de idioma. La version GGUF aqui descrita aplica cuantizacion `q2` (Q2_K en 335 de sus 834 tensores), reduciendo el fichero a 141,7 MB, lo que la hace apta para entornos con recursos muy limitados.

Su relevancia radica en que permite ejecutar ASR local sin GPU dedicada ni dependencias de nube, integrando el frontend de extraccion de caracteristicas (log-mel de 16 kHz, 128 bins) dentro del propio modelo. No obstante, al ser una cuantizacion de 2 bits de un modelo pequeno, cabe esperar degradacion de precision frente al modelo original en `safetensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `cohere_v2` (transformer encoder-decoder para ASR) |
| Parametros totales | 442.533.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K (335 tensores) + F32 (499 tensores); fichero de 141,7 MB |
| Idiomas soportados | 14 + auto-deteccion: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | no disponible |
| Formato de pesos | GGUF (`cohere_v2`), 834 tensores |

## Arquitectura y entrenamiento

La model card indica que el modelo emplea la arquitectura `cohere_v2` y que integra un frontend de audio propio: extraccion de caracteristicas log-mel a 16 kHz con 128 bins, `n_fft=512`, ventana de 400 muestras, salto de 160 y pre-enfasis de 0,97. El tokenizador es un vocabulario BPE de 16.384 tokens embebido en el modelo, con tokens especiales de control `<|verbatim|>`, `<|clean|>`, `<|pnc|>` y `<|unklang|>` (este ultimo para deteccion automatica de idioma). Los tokens `<|verbatim|>` y `<|clean|>` sugieren modos de transcripcion literal frente a transcripcion limpia o normalizada, y `<|pnc|>` indica control de puntuacion y mayusculas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La conversion a GGUF ha sido realizada por un tercero (`debdut`), no por CohereLabs, y no se documentan detalles sobre la calibracion o el proceso de cuantizacion Q2_K mas alla del recuento de tensores.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas con deteccion automatica de idioma (`unklang`).
- Control de estilo de transcripcion mediante tokens especiales: modo literal (`verbatim`), modo limpio (`clean`) y control de punturacion y mayusculas (`pnc`).
- Extraccion de caracteristicas de audio integrada (log-mel 128 bins, 16 kHz), sin necesidad de preprocesado externo.
- Ejecucion local en CPU mediante runtimes GGML/`transcribe.cpp`, sin dependencia de GPU ni de servicios en la nube.
- Tokenizacion BPE multilingue embebida de 16.384 tokens.
- No se documentan capacidades de traduccion, diarizacion de hablantes, tool calling, agentes ni vision.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el modelo procesa audio a 16 kHz con su propio frontend log-mel y genera texto en cualquiera de los 14 idiomas, sin enviar datos a servidores externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado de video y podcasts: con el modo `pnc` se obtiene puntuacion y mayusculas, y con `verbatim` se conserva la literalidad de lo dicho; el fichero de 141,7 MB permite embeberlo en pipelines de procesado por lotes en CPU.
- Asistentes de voz en dispositivos de borde (edge): al caber en menos de 150 MB de almacenamiento y ejecutarse con `transcribe.cpp`, puede integrarse en Raspberry Pi o dispositivos embebidos para comandos de voz multilingues.
- Indexacion y busqueda de archivos de audio: transcripcion masiva de grabaciones para generar texto buscable en archivos historicos, con deteccion automatica de idioma para corpus mixtos.
- Accesibilidad: generacion de transcripciones en tiempo casi real para personas con discapacidad auditiva en aplicaciones de escritorio o moviles sin conexion.
- Analisis de llamadas de atencion al cliente: transcripcion de conversaciones telefonicas en espanol, portugues, frances o italiano para extraer metricas y alimentar sistemas de analitica, siempre que la degradacion de la cuantizacion Q2_K sea aceptable para el caso de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un fichero GGUF de 141,7 MB con 499 tensores en F32 y 335 en Q2_K, la huella en memoria es inferior a 1 GB, ejecutable en CPU.
- GPU recomendadas: no es necesaria GPU; cualquier GPU consumer (GTX 1060 o superior) puede acelerar la inferencia, pero el modelo esta orientado a ejecucion en CPU.
- Cabe en cualquier GPU consumer, incluso en placas integradas, y en dispositivos de borde con 1-2 GB de RAM disponible.
- Opciones de despliegue: runtimes GGML/`transcribe.cpp` compatibles con la arquitectura `cohere_v2`; inspeccion de tensores mediante la libreria `gguf` de Python. No se documenta soporte en vLLM, TGI, Ollama o llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-nano (GGUF Q2_K, este) | 442,5 M | no disponible | 14 + auto | no disponible | GGUF |
| CohereLabs/cohere-transcribe-2.0-nano (original) | 442,5 M | no disponible | 14 + auto | no disponible | safetensors (presumible) |
| Whisper large-v3 (referencia ASR) | ~1.550 M | 30 s audio | ~99 | MIT | safetensors, GGUF |
| Whisper small (referencia ASR) | ~244 M | 30 s audio | ~99 | MIT | safetensors, GGUF |

La comparativa con Whisper se ofrece como referencia de categoria ASR; no se dispone de datos de rendimiento del modelo Cohere que permitan una comparacion cuantitativa. La licencia del modelo original y de esta conversion no esta documentada en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion Q2_K de 2 bits sobre un modelo de 442 M de parametros puede degradar notablemente la precision de la transcripcion (errores en palabras, puntuacion y nombres propios); se recomienda validar frente al modelo original antes de usar en produccion.
- La licencia no esta disponible, por lo que no se puede confirmar si se permite uso comercial; es imprescindible consultar la licencia del modelo original `CohereLabs/cohere-transcribe-2.0-nano` antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia; no hay evidencia de validacion por parte de la comunidad.
- No se documenta el soporte en runtimes ampliamente usados (llama.cpp, Ollama, vLLM); depende de un runtime `cohere_v2`-compatible (`transcribe.cpp`), lo que limita las opciones de despliegue.
- No hay informacion sobre sesgos, robustez frente a ruido, acentos o audio de baja calidad.
- La deteccion automatica de idioma (`unklang`) puede fallar en audios cortos o con mezcla de idiomas.
- El modelo es solo de transcripcion: no realiza traduccion, diarizacion ni comprension semantica del audio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/debdut/cohere-transcribe-2.0-nano-gguf-q2
- Modelo original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Libreria `gguf` para inspeccion de tensores: no disponible (referencia generica a la libreria `gguf` de Python)
