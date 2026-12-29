# kantiml/kanti-tiny

## Resumen

Kanti Tiny es un modelo de texto a voz (TTS) en ingles desarrollado por kantiml, disenado especificamente para ejecutarse en microcontroladores de la clase ESP32-S3 con PSRAM. Su propuesta principal es el minimalismo extremo: todo el sistema (voz, codigo del motor, diccionario y reglas de pronunciacion) ocupa 254 KB en el dispositivo, con 556.153 parametros empaquetados entre 3 y 8 bits y un peso de voz de 189.893 bytes.

El motor esta escrito en C99 puro sin asignacion dinamica de memoria, genera audio a 24 kHz mono de 16 bits y consume aproximadamente 0,5 MB de memoria de trabajo. No depende de espeak-ng ni de ONNX Runtime: las palabras se convierten en sonidos mediante un diccionario derivado del CMU Pronouncing Dictionary y reglas propias incluidas en ese presupuesto de 254 KB.

Resulta relevante ahora porque demuestra que es viable integrar sintesis de voz neuronal completa en hardware de muy bajo coste y consumo, con licencia Apache-2.0, permitiendo interfaces habladas on-device sin conexion a la nube. Los pesos entrenados tambien se distribuyen en safetensors en precision de 32 bits para estudio o reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor TTS en C99 puro con pesos empaquetados (3 a 8 bits); arquitectura interna de la red no detallada en la informacion disponible |
| Parametros totales | 556.153 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; procesa textos en fragmentos de hasta 256 sonidos |
| Tipos de cuantizacion | Pesos empaquetados a 3-8 bits (189.893 bytes); safetensors en float32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (codigo y pesos); muestras bajo CC0; nombre y logo excluidos |
| Formato de pesos | Pesos empaquetados en `engine/kt_weights.h` (C) y `kanti-tiny.safetensors` (float32) |

Datos adicionales de la model card: tamano total en ESP32-S3 de 259.878 bytes (254 KB), salida de audio a 24 kHz mono 16 bits, memoria de trabajo aproximada de 0,5 MB, entrada de texto en ingles con lectura de numeros, precios, horas, fechas y medidas como `5 km`.

## Arquitectura y entrenamiento

Kanti Tiny no es un transformer de proposito general, sino un motor de sintesis de voz especifico empaquetado para ejecucion en microcontroladores. El motor compila los pesos empaquetados incrustados en `engine/kt_weights.h`; el archivo `kanti-tiny.safetensors` contiene los pesos entrenados como float de 32 bits para estudio o fine-tuning, y el motor de ejecucion no lo carga. La conversion de texto a fonemas se realiza mediante un diccionario derivado del CMU Pronouncing Dictionary mas reglas incluidas en el propio presupuesto de 254 KB, sin espeak-ng ni ONNX Runtime.

El modelo se entreno sobre un dataset de audio propietario de aproximadamente 11 horas de habla generada con Ming-3.0-tts-0.5B (licencia MIT), posteriormente filtrada y alineada; Kokoro 82M (Apache-2.0) se uso como ayuda para temporizar los clips de entrenamiento. Las frases provienen en parte de un dataset de texto propietario centrado en lo que dicen los dispositivos (numeros, meteorologia, toponimos) y en parte de Wikipedia. No se detalla en la informacion disponible el uso de tecnicas como RLHF o DPO, ni la arquitectura interna exacta de la red neuronal.

## Capacidades

- Generacion de voz en ingles desde texto, con una unica voz y un unico estilo de habla.
- Salida de audio a 24 kHz, mono, 16 bits.
- Normalizacion de entrada: lee numeros, precios, horas, fechas y medidas (por ejemplo, `5 km`) como palabras.
- Ejecucion on-device sin asignacion de memoria dinamica, apta para microcontroladores ESP32-S3 con PSRAM y probada en un ESP32-C3 real.
- Compilacion a WebAssembly: el demo web genera las mismas muestras que la version C para las 50 frases de prueba en Chromium y WebKit.
- Verificacion determinista: `make test` compara el numero de muestras y checksum de 50 frases con resultados de referencia (`50 of 50 sentences match, sample for sample`).
- No dispone de tool calling, razonamiento multi-paso, capacidades de agentes, vision ni audio de entrada; es exclusivamente TTS en ingles.

## Casos de uso

- Dispositivos IoT con avisos hablados: un ESP32-S3 con PSRAM puede sintetizar mensajes como temperaturas, estados de sensores o alertas sin conexion, gracias a los 254 KB totales y 0,5 MB de memoria de trabajo.
- Electrodomesticos conectados: leer en voz alta temporizadores, programas de lavado o mensajes de error mediante el normalizador integrado de numeros, horas y medidas (`5 km`, precios, fechas).
- Domotica y asistentes locales: anunciar eventos del hogar (apertura de puertas, cambios de temperatura) desde hardware embebido sin depender de servicios en la nube ni de conectividad.
- Juguetes y dispositivos interactivos infantiles: frases cortas predecibles y vocabulario comun con un diccionario y reglas embebidos que no requieren almacenamiento externo.
- Sistemas de accesibilidad en hardware dedicado: lectura de avisos y mensajes de estado en dispositivos de bajo coste donde no cabe un modelo TTS mayor.
- Aplicaciones web offline de bajo consumo: gracias al build WebAssembly, un navegador puede sintetizar voz en ingles con resultados identicos a la version nativa C, util para tutoriales, demos o herramientas sin backend.
- Educacion y prototipado en sistemas embebidos: el codigo C99 sin asignacion dinamica y los tests de referencia de 50 frases permiten estudiar e integrar un pipeline TTS completo en placas de recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta datos de validacion funcional y de rendimiento de ejecucion:

| Metrica | Valor |
|---|---|
| Frases de test con coincidencia exacta de muestras | 50 de 50 |
| Emuladores verificados | ESP32-S3 con 2, 4 y 8 MB de PSRAM; ESP32 con PSRAM |
| Placa real verificada | ESP32-C3 |
| Tiempo de sintesis en ESP32-C3 | Aproximadamente 6 segundos de computo por segundo de habla |
| Compatibilidad WASM | Mismo resultado que C en Chromium y WebKit |

## Requisitos de hardware

- Memoria de trabajo: aproximadamente 0,5 MB, mas el codigo, la voz, el diccionario y las reglas (259.878 bytes en total en ESP32-S3).
- Hardware objetivo: ESP32-S3 con PSRAM (2, 4 u 8 MB verificados en emulador). Probado en un ESP32-C3 real; tasas de otras placas son estimaciones.
- Cabe en microcontroladores de muy bajo coste; no requiere GPU ni acelerador.
- Compilacion en escritorio: compilador C99 (Clang o GCC) y GNU Make en macOS o Linux.
- Despliegue: binario nativo C en la placa (`make kanti`, `make test`), firmware para ESP32-C3 disponible en GitHub, y build WebAssembly para navegador.
- Latencia: en ESP32-C3, cerca de 6 segundos de calculo por segundo de audio generado.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Licencia | Idiomas | Despliegue |
|---|---|---|---|---|---|
| Kanti Tiny | 556.153 | 254 KB (pesos 3-8 bits) | Apache-2.0 | Ingles | Microcontrolador ESP32-S3, C99, WASM |
| Kanti Small (misma familia) | no disponible | 5,4 MB (voz, diccionario y reglas, sin motor) | no disponible en este repo | Ingles | ESP32-S3 con 8 MB PSRAM |
| Kokoro 82M | 82 millones | no disponible | Apache-2.0 | no disponible en la informacion | Usado para temporizar el entrenamiento; no comparable en despliegue embebido |
| Ming-3.0-tts-0.5B | 0,5B (por nombre) | no disponible | MIT | no disponible en la informacion | Usado para generar el dataset de entrenamiento |

Los modelos Kokoro 82M y Ming-3.0-tts-0.5B aparecen en la model card como piezas del pipeline de datos, pero no se dispone de datos comparativos de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles, una unica voz y un unico estilo de habla.
- Pronunciacion: aproximadamente 1 de cada 5 palabras raras y mas de 1 de cada 3 nombres raros salieron mal en las pruebas del autor; recomiendan reescribir foneticamente la palabra.
- Algunas preguntas de si/no no realizan la entonacion ascendente final.
- Textos largos se procesan en fragmentos de hasta 256 sonidos.
- En la demo de navegador se deletrean simbolos de unidades usados como iniciales; en C hay que escribir los nombres de las letras manualmente (por ejemplo, `Welcome back, em bee.`).
- El C3 real sintetiza a unos 6 segundos por segundo de habla, lo que limita aplicaciones en tiempo real en placas de gama baja.
- Otras placas distintas del ESP32-C3 y los emuladores aun no tienen mediciones reales; sus velocidades son estimaciones.
- Licencia Apache-2.0 para codigo y pesos, pero el nombre Kanti y el logo quedan excluidos de la licencia; es obligatorio distribuir `CMUDICT-LICENSE` y `NOTICE` con el producto. Las muestras son CC0.
- El autor pide explicitamente no usar el modelo para hacer creer que una persona dijo algo que no dijo (uso indebido de suplantacion).
- No hay modelo de seguridad, moderacion ni control de contenido integrado en el motor.

## Enlaces

- Hugging Face: https://huggingface.co/kantiml/kanti-tiny
- Demo en navegador (Hugging Face Spaces): https://huggingface.co/spaces/kantiml/kanti-demo
- Repositorio en GitHub: https://github.com/kantiai/kanti-tts
- Firmware ESP32-C3: https://github.com/kantiai/kanti-tts/tree/main/firmware/esp32-c3
- Documentacion de placas: https://github.com/kantiai/kanti-tts/blob/main/docs/BOARDS.md
- Reportar errores de pronunciacion: https://github.com/kantiai/kanti-tts/issues
- Sitio web: https://kantiai.com/
- Contacto: desk@kantiai.com
- Muestras de audio: https://huggingface.co/kantiml/kanti-tiny/resolve/main/samples/visual-design.wav
