# kevinhermawan/whisper-base-CoreAI

## Resumen

Whisper base Core AI es una conversion del modelo de reconocimiento automatico del habla (ASR) Whisper base de OpenAI al formato Core AI de Apple, pensada para ejecucion en dispositivo (on-device). El autor de la conversion es Kevin Hermawan, que mantiene el repositorio bajo licencia MIT y sin vinculo oficial con Apple ni con OpenAI. El modelo resuelve el problema de transcribir audio a texto en 99 idiomas directamente en hardware Apple, sin depender de servicios en la nube.

La relevancia de esta variante es de infraestructura mas que de modelado: el checkpoint original se ha descompuesto en tres artefactos (`features.aimodel`, `encoder.aimodel`, `decoder.aimodel`) mas los ficheros auxiliares `tokens.json` y `manifest.json`, de forma que un runtime Core AI pueda orquestar el preprocesado log-mel, la codificacion y la decodificacion autorregresiva por separado. El encoder y el decoder se almacenan en float16, mientras que el modelo de features calcula en float32.

Arquitectonicamente es el transformer encoder-decoder original de Whisper en su variante base, con unos 74 millones de parametros y una ventana de audio fija de 30 segundos a 16 kHz mono. No incorpora mejoras de decodificacion ni cambios en los pesos respecto al original: la fidelidad se valido comparando los tokens greedy del modelo convertido con los de `generate` de Transformers sobre la grabacion de prueba `jfk.flac`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base) |
| Parametros totales | aproximadamente 74 millones (variante base de Whisper) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio fija de 30 s (16 kHz mono); contexto de texto limitado por la longitud de secuencia del decoder de Whisper base |
| Tipos de cuantizacion | float16 en encoder y decoder; float32 en el modelo de features |
| Idiomas soportados | 99 idiomas, incluidos es, en, fr, de, it, pt, ca, gl, eu y el resto de la lista de la model card |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | Core AI (`.aimodel`), mas `tokens.json` y `manifest.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper base de OpenAI, presentado en el articulo "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022). Se trata de un transformer encoder-decoder entrenado con supervision debil a gran escala sobre pares audio-texto de internet. El encoder consume representaciones log-mel de 30 segundos de audio a 16 kHz y el decoder genera tokens de texto de forma autorregresiva, con atencion cruzada sobre la salida del encoder.

La conversion a Core AI no modifica los pesos ni el entrenamiento: solo cambia la representacion y el empaquetado. El pipeline se divide en tres modelos. `features.aimodel` acepta 30 s de muestras mono a 16 kHz y produce caracteristicas log-mel en float16 calculando internamente en float32. `encoder.aimodel` recibe esas caracteristicas y emite las claves y valores de atencion cruzada de cada capa del decoder. `decoder.aimodel` recibe tokens y devuelve logits junto con las puntuaciones de atencion cruzada de las cabezas de alineamiento. El fichero `manifest.json` recoge la version del formato y las constantes de decodificacion (tokens especiales, lista de idiomas y cabezas de alineamiento), y `tokens.json` contiene los bytes de cada token codificados en base64 e indexados por ID.

La validacion de la conversion se limita a comprobar que los tokens greedy coinciden con los de Transformers `generate` sobre `jfk.flac`. No se documenta ningun proceso de ajuste fino, RLHF ni DPO adicional.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en 99 idiomas, con deteccion automatica de idioma y tokens especiales de tarea.
- Transcripcion con marcas de tiempo a nivel de palabra mediante las cabezas de alineamiento expuestas por el decoder.
- Traduccion de voz a texto al ingles (tarea `translate` de Whisper).
- Ejecucion totalmente on-device en hardware Apple, sin llamadas a red.
- Preprocesado log-mel integrado en el propio paquete Core AI.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Transcripcion de reuniones en local: el modelo procesa audio en ventanas de 30 s y permite construir un pipeline de diarizacion y actas sin enviar datos a la nube, lo que encaja en entornos con requisitos de privacidad.
- Subtitulado de video en aplicaciones macOS/iOS: las cabezas de alineamiento permiten obtener marcas de tiempo por palabra para generar subtitulos sincronizados dentro de la propia app.
- Dictado por voz en editores de texto: la ventana de 30 s y el tamano de 74 M parametros permiten latencias bajas en dispositivos consumer, con el modelo empaquetado en un repositorio de 0,1 GB.
- Traduccion de voz al ingles en herramientas de notas: usando la tarea `translate` de Whisper se puede transcribir audio en otros idiomas y volcarlo al ingles en el dispositivo.
- Indexacion y busqueda de archivos de audio: transcripcion por lotes de grabaciones para alimentar un indice de texto local, con soporte multilingue para corpus mixtos.
- Prototipado e investigacion en ASR: al estar dividido en features, encoder y decoder, sirve para experimentar con decodificacion, alineamiento o estrategias de beam search sobre Core AI sin reentrenar.
- Accesibilidad: conversion de voz a texto en tiempo real en aplicaciones de asistencia para personas con discapacidad auditiva, manteniendo el audio en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion descrita es la coincidencia de tokens greedy con Transformers `generate` sobre `jfk.flac`.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa aproximadamente 0,1 GB, por lo que cabe holgadamente en cualquier dispositivo Apple moderno.
- Memoria: al estar en float16 y con 74 M parametros, la huella de pesos es de decenas de MB; el consumo real depende del runtime Core AI y del buffer de features log-mel en float32.
- GPU: disenado para ejecucion on-device en Apple Silicon (Neural Engine, GPU o CPU segun el runtime Core AI). No se documentan requisitos para A100, H100 ni RTX 4090, ya que el formato `.aimodel` no es compatible con CUDA.
- GPU consumer: no aplica en el sentido habitual; el equivalente es ejecucion en iPhone, iPad o Mac con chip Apple.
- Opciones de despliegue: runtime Core AI de Apple. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan el formato `.aimodel`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-base-CoreAI (esta ficha) | ~74 M | 30 s | 99 | MIT | Core AI (`.aimodel`) |
| openai/whisper-base | ~74 M | 30 s | 99 | MIT | PyTorch / safetensors |
| openai/whisper-small | ~244 M | 30 s | 99 | MIT | PyTorch / safetensors |
| openai/whisper-tiny | ~39 M | 30 s | 99 | MIT | PyTorch / safetensors |

La diferencia frente a las variantes de OpenAI no esta en precision ni en cobertura linguistica, sino en el empaquetado para Core AI y en la separacion en tres submodelos. Frente a whisper-small, esta variante base ofrece menor coste computacional a cambio de menor precision en audio ruidoso; frente a whisper-tiny, gana precision con un incremento moderado de tamano. No se dispone de datos de WER comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ejecutable con el runtime Core AI de Apple; no es portable a CUDA, ROCm ni CPU generica sin conversion adicional.
- Ventana de audio fija de 30 s: audios mas largos requieren segmentacion externa y gestion de solapamientos.
- Al ser la variante base de Whisper, la precision en audio con ruido, acentos marcados o jerga tecnica es inferior a la de variantes mayores (medium, large).
- Riesgo de alucinacion en silencios, musica o segmentos sin habla, comportamiento conocido de la familia Whisper.
- Sesgos heredados del entrenamiento con supervision debil sobre datos de internet, con posible infrarrepresentacion de variedades linguisticas y dialectos.
- La licencia MIT permite uso comercial, pero el autor declara no estar afiliado a Apple ni a OpenAI; las marcas y nombres de producto pertenecen a sus titulares.
- No hay garantias de rendimiento en produccion documentadas mas alla de la prueba con `jfk.flac`.
- El repositorio tiene muy poca traccion (6 descargas, 0 likes en el momento de la consulta), por lo que el soporte de la comunidad es practicamente inexistente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kevinhermawan/whisper-base-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-base
- Paper de Whisper: https://arxiv.org/abs/2212.04356
