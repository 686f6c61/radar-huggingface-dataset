# kantiml/kanti-tiny

## Resumen

Kanti Tiny es un modelo de texto a voz (text-to-speech) en inglés desarrollado por kantiml, disenado para ejecutarse en microcontroladores de la clase ESP32-S3 con PSRAM. Con 556.153 parametros y un paquete completo de 260.241 bytes (voz, codigo del motor, diccionario y reglas), el modelo sintetiza audio mono a 24 kHz y 16 bits usando un motor escrito en C99 sin asignacion dinamica de memoria.

Su relevancia radica en que lleva sintesis de voz neuronal a hardware embebido con recursos muy limitados: aproximadamente 0,5 MB de memoria de trabajo y unos 254 KB de almacenamiento, sin dependencias de espeak-ng ni ONNX Runtime. El modelo se distribuye con licencia Apache-2.0 y pesos en formato safetensors (float32) para estudio o reentrenamiento, mientras que el motor compila los pesos empaquetados de 3 a 8 bits desde `engine/kt_weights.h`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (motor de sintesis en C99; pesos empaquetados de 3 a 8 bits) |
| Parametros totales | 556.153 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; textos largos procesados en fragmentos de hasta 256 sonidos |
| Tipos de cuantizacion | pesos empaquetados de 3 a 8 bits en el motor; safetensors en float32 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float32) y pesos empaquetados en `engine/kt_weights.h` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de la red neuronal. El motor de inferencia esta escrito en C99, no realiza asignacion dinamica de memoria y compila los pesos empaquetados a 3-8 bits desde un fichero de cabecera C. El modelo convierte texto en sonido mediante un diccionario y reglas incluidos en el paquete de 254 KB, con capacidad para leer numeros, precios, horas, fechas y medidas (por ejemplo, "5 km") como palabras. Los pesos de voz ocupan 189.893 bytes.

El entrenamiento se realizo sobre un dataset propietario de audio de aproximadamente 11 horas de habla generada con Ming-3.0-tts-0.5B (MIT), filtrada y alineada por el equipo. Kokoro 82M (Apache-2.0) ayudo a temporizar los clips de entrenamiento. Las frases provienen en parte de un dataset de texto propietario con contenido tipico de dispositivos (numeros, clima, toponimos) y en parte de Wikipedia. El diccionario se elaboro a partir del CMU Pronouncing Dictionary. No se informa de RLHF ni DPO.

## Capacidades

- Sintesis de voz en ingles a 24 kHz, mono, 16 bits.
- Lectura de numeros, precios, horas, fechas y medidas como palabras.
- Ejecucion en microcontroladores ESP32-S3 con PSRAM y en ESP32 con PSRAM (verificado en emuladores con 2, 4 y 8 MB de PSRAM; ejecutado en ESP32-C3 y ESP32-P4 reales).
- Compilacion a WebAssembly con resultados identicos muestra a muestra en Chromium y WebKit para las 50 frases de prueba.
- Sin dependencias de espeak-ng ni ONNX Runtime.
- No dispone de tool calling, capacidades de agente, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Avisos por voz en dispositivos IoT: el modelo cabe en 260.241 bytes en un ESP32-S3 con PSRAM y puede anunciar temperaturas, estados de sensores o alertas con ~0,5 MB de memoria de trabajo, sin conexion a la nube.
- Electrodomesticos conectados: lectura de numeros, horas y medidas como palabras permite emitir mensajes como "El cafe esta listo" o avisos de temporizador directamente desde el microcontrolador.
- Interfaces de accesibilidad en hardware de bajo coste: un altavoz con ESP32 puede verbalizar notificaciones y estados para personas con discapacidad visual sin depender de servicios externos.
- Demos web sin servidor: al compilar a WebAssembly, la sintesis se ejecuta en el navegador con resultados identicos a la version C, util para prototipos y paginas estaticas.
- Sistemas de megafonia o senalizacion industrial: anuncios de seguridad y estados de maquinaria (por ejemplo, "Deje el interruptor en posicion apagada hasta conectar todos los cables") generados localmente.
- Juguetes y dispositivos educativos: respuestas habladas en ingles con un coste de computo de aproximadamente 6 segundos por segundo de audio en un ESP32-C3 real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Como dato de rendimiento, la model card indica que un ESP32-C3 real necesita aproximadamente 6 segundos de computo por cada segundo de habla. Las velocidades en otras placas son estimaciones.

## Requisitos de hardware

- Almacenamiento: 260.241 bytes en ESP32-S3 (voz, codigo del motor, diccionario y reglas); los pesos de voz ocupan 189.893 bytes empaquetados a 3-8 bits.
- Memoria de trabajo: aproximadamente 0,5 MB.
- Hardware objetivo: ESP32-S3 con PSRAM (verificado en emuladores con 2, 4 y 8 MB); ejecutado en ESP32-C3 y ESP32-P4 reales.
- No se especifican requisitos de VRAM ni GPU: el modelo no esta pensado para inferencia en GPU.
- Despliegue: compilacion con GNU Make y compilador C99 (Clang o GCC) en macOS o Linux; version WebAssembly para navegador; firmware para ESP32-C3 disponible en el repositorio de GitHub.
- Latencia: aproximadamente 6 segundos de computo por segundo de audio en ESP32-C3 real; no se informa de throughput en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / capacidad | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kanti Tiny | 556.153 | Fragmentos de hasta 256 sonidos | Apache-2.0 | Hugging Face, GitHub, demo web |
| Kanti Small | no disponible | no disponible | no disponible (pesos abiertos anunciados) | Pendiente de publicacion segun la model card |
| Kokoro 82M | 82M | no disponible en la informacion | Apache-2.0 | Hugging Face (usado para temporizar el entrenamiento) |
| Ming-3.0-tts-0.5B | 0,5B | no disponible en la informacion | MIT | Hugging Face (usado para generar el dataset de audio) |

Kanti Tiny es el unico de los modelos citados disenado explicitamente para microcontroladores; los otros dos se mencionan en la model card como herramientas del proceso de entrenamiento, no como alternativas directas en hardware embebido. No se dispone de datos comparativos de calidad o rendimiento entre ellos.

## Limitaciones y advertencias

- Solo ingles, una unica voz y un unico estilo de habla.
- Aproximadamente 1 de cada 5 palabras raras y mas de 1 de cada 3 nombres raros se pronunciaron mal en las pruebas del autor; se recomienda reescribir foneticamente la palabra.
- Algunas preguntas de si/no no elevan la entonacion al final.
- Los textos largos se leen en fragmentos de hasta 256 sonidos.
- Las velocidades en placas distintas de ESP32-C3 y ESP32-P4 son estimaciones, no mediciones reales.
- La licencia Apache-2.0 exige incluir `CMUDICT-LICENSE` y `NOTICE` en el producto; el nombre Kanti y el logo no estan cubiertos por la licencia.
- Las muestras de audio se distribuyen bajo CC0.
- El autor pide explicitamente no usar el modelo para hacer creer que una persona dijo algo que no dijo.
- Riesgo de alucinacion y sesgos: no se dispone de informacion sobre sesgos; las limitaciones de pronunciacion descritas pueden afectar a la fidelidad del contenido hablado.

## Enlaces

- Hugging Face: https://huggingface.co/kantiml/kanti-tiny
- Demo en el navegador: https://huggingface.co/spaces/kantiml/kanti-demo
- Codigo en GitHub: https://github.com/kantiai/kanti-tts
- Documentacion de placas compatibles: https://github.com/kantiai/kanti-tts/blob/main/docs/BOARDS.md
- Firmware para ESP32-C3: https://github.com/kantiai/kanti-tts/tree/main/firmware/esp32-c3
- Informe de problemas: https://github.com/kantiai/kanti-tts/issues
- Sitio web: https://kantiai.com/
- Ming-3.0-tts-0.5B: https://huggingface.co/inclusionAI
- Kokoro 82M: https://huggingface.co/hexgrad/Kokoro-82M
- Contacto: desk@kantiai.com
