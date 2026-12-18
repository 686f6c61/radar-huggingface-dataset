# debdut/cohere-transcribe-2.0-nano-coreml-q8

## Resumen

`debdut/cohere-transcribe-2.0-nano-coreml-q8` es una exportación a CoreML del modelo de reconocimiento automático del habla (ASR) `CohereLabs/cohere-transcribe-2.0-nano`, publicada por el usuario `debdut`. Se trata de un paquete optimizado para ejecución en hardware Apple: el encoder Conformer se compila para la Neural Engine (ANE) en modo troceado (chunked) y el decodificador se ejecuta en la GPU vía Metal. El modelo resuelve transcripción de voz multilingüe en local, sin necesidad de conexión a servicios en la nube.

La relevancia de esta ficha radica en que es una exportación de cuantización Q8 (8 bits) con un tamaño de disco de 468,6 MB, lo que permite ejecutar un sistema ASR de 14 idiomas en equipos Apple con recursos limitados. La model card reporta métricas de evaluación sobre FLEURS (28 muestras, 14 idiomas) con un WER global del 0,25 % y un CER del 0,06 %, así como una velocidad de 81,8x en tiempo real (RTFx). No obstante, el repositorio tiene 0 descargas y 0 likes, y no dispone de licencia ni pipeline declarados en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder chunked para CoreML ANE) + decodificador en Metal |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana ANE de 35 s (`T_mel=3520 -> T_enc=440`) |
| Tipos de cuantizacion | Q8 (8 bits) |
| Idiomas soportados | 14 + autodeteccion: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (`unklang`) |
| Licencia | no disponible |
| Formato de pesos | CoreML (paquete `.mlpackage`/`.mlmodelc`; tamano total 468,6 MB, `weightBytes` 465,6 MB) |

## Arquitectura y entrenamiento

La arquitectura es un encoder Conformer troceado (chunked) exportado a CoreML para ejecutarse en la Neural Engine de Apple, combinado con un decodificador que corre sobre Metal. La ventana de proceso es de 35 segundos, con una entrada mel de 3520 frames que se reduce a 440 frames en la salida del encoder (`T_mel=3520 -> T_enc=440`). El modelo soporta dos modos de transcripción: `verbatim` (transcripción literal) y `clean` (transcripción normalizada).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla la innovación técnica del modelo base `CohereLabs/cohere-transcribe-2.0-nano` más allá de lo indicado en la exportación. La model card menciona que la evaluación se realizó mediante la herramienta `CohereBench` sobre 28 muestras de FLEURS en 14 idiomas.

## Capacidades

- Transcripción automática del habla (ASR) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Detección automática de idioma mediante el token `unklang`.
- Dos modos de salida: `verbatim` y `clean`.
- Procesamiento por ventanas de 35 segundos en la ANE.
- Ejecución local en hardware Apple (ANE + Metal), sin dependencia de la nube.
- No se reportan capacidades de tool calling, agentes, visión, audio generativo ni razonamiento multi-paso; el modelo es exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y llamadas en local: el modelo procesa audio en ventanas de 35 s con una velocidad de 81,8x en tiempo real, lo que permite transcribir grabaciones largas en equipos Apple sin enviar datos a servidores externos.
- Subtitulado y accesibilidad: con 14 idiomas y detección automática (`unklang`), puede generar subtítulos para vídeo en múltiples lenguas en un flujo de postproducción.
- Dictado y entrada de voz en aplicaciones macOS/iOS: al ejecutarse sobre la Neural Engine con 468,6 MB de disco y 133,6 MB de huella física pico, es viable integrarlo en apps de escritorio o móviles Apple.
- Análisis de atención al cliente: transcripción de grabaciones de soporte en español, inglés, francés, alemán, etc., para alimentar pipelines de análisis de sentimiento o búsqueda.
- Investigación en ASR multilingüe: el paquete `CohereBench` permite reproducir la evaluación sobre FLEURS y comparar métricas (WER 0,25 %, CER 0,06 %) con otras variantes.
- Procesamiento de medios en edge: al no requerir GPU dedicada ni conexión, encaja en flujos de periodismo o archivística que transcriben material sensible en local.
- Integración en pipelines de CI/CD de audio: la CLI `CohereBench` permite automatizar la transcripción de muestras y la generación de informes JSON (`report.json`).

## Benchmarks y rendimiento

Evaluación sobre 28 muestras de FLEURS en 14 idiomas mediante `CohereBench`:

| Metrica | Valor |
|---|---|
| WER global | 0,25 % |
| CER global | 0,06 % |
| RTFx | 81,8x |
| Tamano en disco | 468,6 MB (`weightBytes`: 465,6 MB) |
| Huella fisica pico | 133,6 MB |
| Asignacion Metal | 204,4 MB |
| Tiempo de carga | 25,16 s |

WER% / CER% por idioma:

| `ar` | `de` | `el` | `en` | `es` | `fr` | `it` | `ja` | `ko` | `nl` | `pl` | `pt` | `vi` | `zh` |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0,0/0,0 | 0,0/0,0 | 1,3/0,2 | 0,0/0,0 | 0,0/0,0 | 1,2/0,4 | 0,0/0,0 | 0,0/0,0 | 0,0/0,0 | 0,0/0,0 | 0,0/0,0 | 0,0/0,0 | 0,0/0,0 | 0,0/0,0 |

Advertencia: la evaluación se basa en 28 muestras, un tamaño muy reducido, por lo que los valores de WER y CER deben interpretarse con cautela y no como rendimiento generalizable.

## Requisitos de hardware

- VRAM/RAM: huella física pico de 133,6 MB y asignación Metal de 204,4 MB; 468,6 MB de disco.
- Hardware objetivo: equipos Apple con Neural Engine (ANE) y GPU Metal (chips de la serie M y A).
- No está pensado para GPU NVIDIA ni para ejecución en CUDA; es una exportación específica de CoreML.
- Opciones de despliegue: ejecución nativa CoreML en macOS/iOS; la model card incluye una CLI `CohereBench` para evaluación local y un comando `hf download` para descarga desde un endpoint local (`HF_ENDPOINT`).
- Latencia y throughput: RTFx de 81,8x y tiempo de carga de 25,16 s según la model card.
- No se indican opciones de despliegue como vLLM, llama.cpp, Ollama o TGI, que no aplican a este formato CoreML.

## Comparativa con modelos similares

No se han publicado datos comparativos con otros modelos en la información disponible. Como referencia, el modelo base del que deriva es `CohereLabs/cohere-transcribe-2.0-nano`, pero no se dispone de sus especificaciones ni métricas en la información proporcionada para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `debdut/cohere-transcribe-2.0-nano-coreml-q8` | no disponible | ventana 35 s | 0,25 % (FLEURS, 28 muestras) | no disponible | Hugging Face (0 descargas) |
| `CohereLabs/cohere-transcribe-2.0-nano` | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado) |

## Limitaciones y advertencias

- El repositorio no declara licencia en los metadatos de Hugging Face; antes de un uso comercial es imprescindible verificar la licencia del modelo base `CohereLabs/cohere-transcribe-2.0-nano`.
- La evaluación se realizó con solo 28 muestras en 14 idiomas (2 por idioma aproximadamente), por lo que las métricas de WER/CER son poco representativas.
- El modelo está restringido a hardware Apple con CoreML/ANE/Metal; no es portable a GPU NVIDIA ni a entornos Linux con CUDA.
- La ventana de proceso es de 35 s; audios más largos requieren troceado y posible gestión de solapamientos.
- No se dispone de información sobre sesgos, comportamiento ante ruido, acentos o audio de baja calidad.
- No se reportan mecanismos de mitigación de alucinaciones en transcripción (inserción de texto no presente en el audio).
- El repositorio tiene 0 descargas y 0 likes, sin señales de mantenimiento o soporte de la comunidad.
- No se indica el pipeline en Hugging Face, lo que puede dificultar la integración automática con librerías estándar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/debdut/cohere-transcribe-2.0-nano-coreml-q8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
