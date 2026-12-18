# madhushripatil032003/whisper-tiny-vaani-hindi-ggml

## Resumen

`whisper-tiny-vaani-hindi-ggml` es una conversión a formato GGML cuantizado en `q8_0` del modelo de reconocimiento automático de voz (ASR) `ARTPARK-IISc/whisper-tiny-vaani-hindi`, especializado en hindi. El modelo no ha sido entrenado ni ajustado por el autor de esta ficha: se trata de una conversión del checkpoint original a GGML F16 y su posterior cuantización a 8 bits, pensada para inferencia offline con `whisper.cpp`.

El modelo se apoya en la arquitectura Whisper de OpenAI en su variante "tiny", adaptada al hindi por ARTPARK-IISc. El resultado es un único fichero binario de 41,52 MiB que permite ejecutar transcripción de voz en hindi en CPU y dispositivos con recursos muy limitados, sin necesidad de GPU ni de conexión a red.

Su relevancia radica en el despliegue en entornos con restricciones de cómputo: aplicaciones móviles, sistemas embebidos, transcripción local en tiempo real y pipelines offline donde el hindi es el idioma principal. La licencia Apache-2.0 del modelo base facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) en variante tiny |
| Parametros totales | no disponible (variante tiny de Whisper, del orden de 39 M según la arquitectura original; no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper, no confirmada en la información proporcionada) |
| Tipos de cuantizacion | q8_0 (GGML) |
| Idiomas soportados | hindi (`hi`) |
| Licencia | Apache-2.0 (modelo base); arquitectura Whisper bajo MIT |
| Formato de pesos | GGML binario (`ggml-vaani-tiny-hindi-q8_0.bin`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI: un transformer encoder-decoder diseñado para transcripción de audio, que procesa espectrogramas mel de 30 segundos y genera tokens de texto. La variante "tiny" es la de menor tamaño de la familia Whisper, lo que explica su reducida huella (41,52 MiB en q8_0).

El checkpoint original `ARTPARK-IISc/whisper-tiny-vaani-hindi` fue ajustado al hindi por ARTPARK-IISc a partir de Whisper. El autor de esta ficha no ha entrenado ni ajustado el modelo: únicamente ha convertido el checkpoint a GGML F16 y lo ha cuantizado a `q8_0`. No se dispone en la información proporcionada de detalles sobre el conjunto de datos de ajuste, número de tokens, ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático de voz (ASR) en hindi.
- Transcripción offline mediante `whisper.cpp`, sin dependencia de servicios en la nube.
- Inferencia en CPU y dispositivos con recursos limitados gracias al formato GGML cuantizado.
- Generación de transcripciones con o sin marcas de tiempo (la model card recomienda `-nt` para evitar bucles o alucinaciones).
- No se documentan capacidades de traducción, tool calling, agentes, visión, audio generativo ni razonamiento multi-paso.

## Casos de uso

- Transcripción local en dispositivos móviles o embebidos: el fichero de 41,52 MiB cabe en memoria de cualquier dispositivo moderno y permite transcribir voz en hindi sin conexión, usando `whisper.cpp` en CPU.
- Atención al cliente en hindi con procesamiento local: se puede integrar en centralitas o kioscos que transcriban llamadas o consultas de voz en hindi antes de enviarlas a un sistema de gestión, preservando la privacidad al no salir el audio del dispositivo.
- Subtitulado y accesibilidad offline: generación de transcripciones de audio en hindi para vídeos o grabaciones en entornos sin red, con la opción de marcas de tiempo si se necesita sincronización.
- Pipelines de análisis de audio en servidores sin GPU: al ejecutarse en CPU con `whisper.cpp`, se puede desplegar en contenedores ligeros o servidores de bajo coste para procesar lotes de grabaciones en hindi.
- Prototipado e investigación en ASR para hindi: sirve como línea base ligera para experimentos de reconocimiento de voz en hindi antes de escalar a modelos mayores.
- Integración en aplicaciones de notas de voz: transcripción en tiempo casi real de dictados o mensajes de voz en hindi en aplicaciones de escritorio o móviles con `whisper.cpp` como backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el fichero q8_0 de 41,52 MiB ocupa una fracción mínima de memoria (por debajo de 1 GB en cualquier caso).
- GPU recomendadas: no se requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 4090) puede ejecutarlo con holgura, pero no es necesario.
- Cabe en cualquier GPU consumer y en dispositivos embebidos o móviles con decenas de MB de memoria libre.
- Opciones de despliegue: `whisper.cpp` (librería declarada en la model card), con el binario `whisper-cli`.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al ser un modelo tiny cuantizado a q8_0, se espera una inferencia muy rápida en CPU, pero no hay cifras confirmadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `whisper-tiny-vaani-hindi-ggml` (q8_0) | no disponible (variante tiny) | no disponible | no disponible | Apache-2.0 | Hugging Face, GGML para whisper.cpp |
| `ARTPARK-IISc/whisper-tiny-vaani-hindi` (modelo base) | no disponible (variante tiny) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Whisper tiny original de OpenAI | del orden de 39 M (arquitectura original) | ventana de audio de 30 s | no disponible en la información | MIT | OpenAI / whisper.cpp |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación y bucles en la decodificación: la propia model card recomienda usar `-nt` (`--no-timestamps`) si se observan bucles o alucinaciones.
- El modelo está especializado únicamente en hindi (`hi`); no se garantiza su funcionamiento en otros idiomas.
- Al ser una variante "tiny", la precisión esperada es inferior a la de modelos Whisper de mayor tamaño (small, medium, large), aunque no hay cifras confirmadas.
- La cuantización `q8_0` introduce una pérdida de precisión respecto al checkpoint original en F16, aunque suele ser pequeña.
- El autor de la ficha no ha entrenado el modelo: cualquier problema de calidad proviene del modelo base de ARTPARK-IISc.
- Licencia Apache-2.0 del modelo base y MIT de la arquitectura Whisper: permiten uso comercial, pero conviene conservar los avisos de atribución correspondientes.
- No hay datos publicados de benchmarks ni de latencia, por lo que la evaluación en producción debe hacerse con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/madhushripatil032003/whisper-tiny-vaani-hindi-ggml
- Fichero de pesos: https://huggingface.co/madhushripatil032003/whisper-tiny-vaani-hindi-ggml/resolve/main/ggml-vaani-tiny-hindi-q8_0.bin
- Modelo base: https://huggingface.co/ARTPARK-IISc/whisper-tiny-vaani-hindi
- Repositorio whisper.cpp: https://github.com/ggml-org/whisper.cpp
