# kkrishnan90/whispr-asr-packs

## Resumen

`whispr-asr-packs` es un repositorio de modelos de reconocimiento automático del habla (ASR) en formato ONNX, empaquetados y comprimidos por el usuario kkrishnan90 para su ejecución en dispositivos móviles. Agrupa tres bloques diferenciados: un modelo whisper-small adaptado al bielorruso (ventana de 15 segundos, encoder a 4 bits y decoder a 8 bits con caché), el modelo `horizon` de CohereLabs/cohere-transcribe-2.0-nano (14 idiomas, 4 bits en encoder y decoder) y el conjunto `pulse/`, que contiene 37 paquetes de idioma que cubren 73 lenguas procedentes de TelegramMessenger/TinyASR, junto con el detector de voz Silero VAD.

El repositorio no introduce pesos nuevos: todas las conversiones son exportaciones a ONNX y compresiones de modelos ya publicados. La relevancia radica en que permite desplegar transcripción multilingüe en móviles y en navegador mediante ONNX Runtime 1.17 (o versiones superiores) y ONNX Runtime Web, sin GPU dedicada, con el tamaño total del repositorio fijado en 2,2 GB.

La licencia es mixta (`license: other`, con archivo `LICENSES.md`): los componentes derivan de fuentes con licencia MIT (bielorruso), Apache 2.0 (horizon y pulse) y MIT para el detector Silero VAD.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo transformer (derivada de whisper-small en el paquete bielorruso; arquitectura base de cohere-transcribe-2.0-nano y TinyASR no detallada en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 15 s de ventana de audio en el paquete bielorruso; no disponible para el resto |
| Tipos de cuantizacion | 4 bits (encoder bielorruso, encoder y decoder de horizon); 8 bits (decoder bielorruso con cache) |
| Idiomas soportados | 15 declarados en la model card: be, ar, el, ja, ko, vi, zh, en, fr, de, es, it, pt, nl, pl; el bloque `pulse/` cubre 73 idiomas y `horizon` 14 idiomas |
| Licencia | Mixta (`other`): MIT en el modelo bielorruso, Apache 2.0 en horizon y pulse, MIT en Silero VAD; detalle en LICENSES.md |
| Formato de pesos | ONNX (runtime requerido: ONNX Runtime >= 1.17 y ONNX Runtime Web) |

## Arquitectura y entrenamiento

Los archivos del repositorio son conversiones sin entrenamiento adicional: el autor indica explícitamente que en el paquete bielorruso los pesos no se volvieron a entrenar, solo se exportaron a ONNX y se comprimieron. `horizon` parte de los ficheros ONNX publicados de `cohere-transcribe-2.0-nano` en 4 bits, reempaquetados como archivos únicos; se eliminaron las salidas de marcas temporales por palabra y una operación del decoder (GroupQueryAttention) se sustituyó por operaciones básicas para que runtimes más antiguos puedan ejecutarlo, manteniendo la misma salida. El fichero `horizon-decoder.cpu.int4.onnx` es un grafo extra pequeño para uso sin GPU que lee los pesos de `horizon-decoder.webgpu.int4.onnx`, por lo que ambos deben ubicarse en la misma carpeta.

El bloque `pulse/` contiene copias sin modificar de los archivos originales de TelegramMessenger/TinyASR (commit `0b8ad96c`), que se ejecutan con el motor TinyASR, más el detector de voz Silero VAD. No hay información disponible sobre datos de entrenamiento, número de tokens, composición del corpus ni uso de RLHF o DPO en ninguno de los componentes originales, salvo lo que figura en las model cards de las fuentes enlazadas.

## Capacidades

- Reconocimiento automático del habla en 73 idiomas mediante los 37 paquetes de idioma de `pulse/`, en 14 idiomas con `horizon` y en bielorruso con `belarusian-small-*`.
- Detección de actividad de voz (VAD) mediante Silero VAD para segmentar audio antes de la transcripción.
- Ejecución en navegador con ONNX Runtime Web y en dispositivos móviles con ONNX Runtime 1.17 o superior.
- Transcripción con ventana de 15 segundos por segmento en el modelo bielorruso.
- Ejecución en CPU en `horizon` gracias al grafo `horizon-decoder.cpu.int4.onnx`, además de WebGPU.
- No se documenta soporte de tool calling, agentes, visión, audio multimodal ni modo de razonamiento extendido.

## Casos de uso

- Dictado y notas de voz en aplicaciones móviles fuera de línea: los paquetes en 4 y 8 bits reducen el consumo de memoria lo suficiente para ejecutar ASR en el propio teléfono con ONNX Runtime 1.17, sin enviar audio a servidores.
- Transcripción en navegador mediante ONNX Runtime Web: los ficheros ONNX de `horizon` permiten montar un cuadro de transcripción en una página web sin backend propio, usando WebGPU cuando esté disponible.
- Aplicaciones multilingües en Europa del Este y Asia: el paquete bielorruso y los paquetes `pulse/` cubren lenguas con poca representación en los modelos ASR comerciales habituales.
- Anonimización y accesibilidad en tiempo casi real: combinar Silero VAD para detectar voz con el decodificador en CPU de `horizon` permite subtitular vídeos o reuniones en equipos sin GPU.
- Procesamiento por lotes en CPU de grabaciones largas: el grafo `horizon-decoder.cpu.int4.onnx` evita el coste de GPU en granjas de servidores cuando el volumen no exige latencia instantánea, manteniendo ambos ficheros del decoder juntos en la misma carpeta.
- Integración en apps de mensajería o asistentes personales: los paquetes `pulse/` con TinyASR están pensados para ejecutarse con ese motor concreto, lo que facilita incrustar transcripción en clientes de mensajería siguiendo el ejemplo de Telegram.
- Prototipado e investigación comparativa: al ser conversiones de modelos de referencia (whisper-small, cohere-transcribe-2.0-nano, TinyASR), sirven de base reproducible para comparar cuantizaciones 4/8 bits sobre el mismo conjunto de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño total del repositorio: 2,2 GB; conviene descargar solo los paquetes necesarios para cada despliegue.
- VAD (Silero VAD): pensado para ejecutarse en CPU; no se indica huella de memoria exacta.
- `horizon-*`: disponible en 4 bits y con ruta específica para CPU (`horizon-decoder.cpu.int4.onnx`), además de variante WebGPU; no se proporciona VRAM exacta.
- `belarusian-small-*`: encoder a 4 bits y decoder a 8 bits con caché, orientado a móviles; no se indica memoria pico.
- `pulse/*`: 37 paquetes de idioma ejecutados con el motor TinyASR; no se detalla VRAM ni RAM.
- Opciones de despliegue documentadas: ONNX Runtime 1.17 o superior, ONNX Runtime Web y el motor TinyASR para `pulse/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- No se indica compatibilidad con GPU de consumo (RTX 4090, etc.); el diseño apunta a móviles, CPU y WebGPU en navegador.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kkrishnan90/whispr-asr-packs` | Paquete ONNX de conversiones | 15 declarados; 73 con pulse | 4 y 8 bits | Mixta (MIT, Apache 2.0, MIT VAD) | Hugging Face |
| `sheptai/whisper-small-belarusian-v2` | Modelo ASR bielorruso (fuente) | Bielorruso | No especificada | MIT | Hugging Face |
| `CohereLabs/cohere-transcribe-2.0-nano` | Modelo ASR 14 idiomas (fuente) | 14 | No especificada | Apache 2.0 | Hugging Face |
| `TelegramMessenger/TinyASR` | Motor y paquetes de idioma (fuente) | 73 mediante paquetes | No especificada | Apache 2.0 | Hugging Face |

Parámetros totales, longitud de contexto y rendimiento no están disponibles para ninguno de los modelos de la tabla en la información proporcionada.

## Limitaciones y advertencias

- Conversiones no oficiales: el autor declara que no están hechas ni avaladas por los autores originales.
- Licencia mixta (`other`): es imprescindible revisar `LICENSES.md` antes de un uso comercial, ya que cada componente (bielorruso MIT, horizon y pulse Apache 2.0, Silero VAD MIT) tiene condiciones distintas.
- En `horizon` se eliminaron las salidas de marcas temporales por palabra y se sustituyó GroupQueryAttention por operaciones básicas; el autor afirma que la salida es idéntica, pero no se acompaña comparación numérica.
- Dependencia de pares de ficheros: `horizon-decoder.cpu.int4.onnx` necesita `horizon-decoder.webgpu.int4.onnx` en la misma carpeta; borrar uno rompe la ejecución en CPU.
- El paquete bielorruso está limitado a ventanas de 15 segundos, lo que obliga a segmentar audios largos.
- Requiere ONNX Runtime 1.17 o superior; runtimes más antiguos pueden fallar.
- No hay benchmarks publicados ni métricas de error (WER) en la información disponible, por lo que no se puede avalar la precisión frente a los modelos originales.
- No se documentan sesgos, riesgo de alucinación ni cobertura real por idioma dentro de los 73 de `pulse/` y los 14 de `horizon`.
- Cero descargas y un solo «like» en el momento de redactar la ficha: el repositorio no tiene validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kkrishnan90/whispr-asr-packs
- Licencias: https://huggingface.co/kkrishnan90/whispr-asr-packs/blob/main/LICENSES.md
- Modelo origen bielorruso: https://huggingface.co/sheptai/whisper-small-belarusian-v2
- Modelo origen horizon: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Motor TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
