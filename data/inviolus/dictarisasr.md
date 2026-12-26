# inviolus/DictarisASR

## Resumen

DictarisASR es un modelo de reconocimiento automático del habla (ASR) en turco, de código abierto y orientado a microcontroladores (TinyML), desarrollado por inviolus (Erdem Aslan). Se distribuye como modelos TensorFlow Lite cuantizados a INT8, con tamaños que van de los 165,3 KB a los 272,6 KB, y está diseñado para ejecutar inferencia completamente offline en ESP32-P4, ESP32-S3 y ESP32-C6.

La arquitectura es una red convolucional Conv1D con pérdida CTC que opera a nivel de carácter, entrenada desde cero sobre corpus públicos de voz en turco (Common Voice 17.0, FLEURS y MediaSpeech). El repo contiene además el pipeline de entrenamiento para un clasificador de 12 comandos basado en Whisper, que todavía no cuenta con grabaciones reales de hardware.

Su relevancia actual radica en que demuestra ASR neural ejecutable en tiempo real (factor de tiempo real de hasta 7,39x en ESP32-S3 y 6,34x en ESP32-P4) en dispositivos con menos de 100 KB de memoria de arena, a costa de una tasa de error de palabra muy alta (70–85 % WER) en modo vocabulario abierto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conv1D-CTC (red convolucional con pérdida CTC a nivel de carácter); cuantización QAT nativa Conv1D → Conv2D |
| Parámetros totales | no disponible (tamaño de fichero INT8: 165,3 KB – 272,6 KB según variante) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 4,0 s u 8,0 s según configuración |
| Tipos de cuantización | INT8 (QAT y PTQ); pesos en formato `.tflite` |
| Idiomas soportados | Turco (tr), únicamente |
| Licencia | MIT |
| Formato de pesos | TensorFlow Lite (`.tflite`), librería `tflite` |

## Arquitectura y entrenamiento

DictarisASR emplea una arquitectura Conv1D con cabeza CTC para transcripción a nivel de carácter, entrenada desde cero sobre tres corpus públicos de voz en turco: Mozilla Common Voice 17.0, Google FLEURS y MediaSpeech. El repositorio detalla dos variantes de cuantización: QAT (quantization-aware training) con conversión nativa Conv1D → Conv2D, y PTQ (post-training quantization). Los tamaños resultantes van de 165,3 KB (v2 c96 QAT) a 272,6 KB (v2.5 Large PTQ).

La model card distingue dos líneas de trabajo. La primera, el baseline CTC de vocabulario abierto (v2 / v2.5), está congelada para despliegue: funciona en tiempo real en los tres MCU objetivo, pero sin un modelo de lenguaje grande produce WER altos (~70–85 %) y latencias de ventana de 3–5 s. La segunda línea, un clasificador de 12 comandos basado en Whisper (`train.py`, `commands.v1.json`), define un protocolo de grabación con separación por hablante, pero todavía no dispone de muestras (`0` grabaciones reales con micrófono I2S INMP441 o ICS-43434).

Los comandos del contrato `commands.v1.json` son: `unknown`, `silence`, `wake`, `menu_open`, `back`, `wifi_scan`, `wifi_monitor`, `bluetooth_scan`, `rfid_read`, `ir_send`, `errors_show` y `cancel`, con clips mono PCM de 1 segundo a 16 kHz.

## Capacidades

- Reconocimiento de voz offline en turco, con decodificación CTC a nivel de carácter.
- Ejecución en tiempo real sobre microcontroladores ESP32-P4, ESP32-S3 y ESP32-C6 con `esp-tflite-micro` y `esp-tflite-micro` / ESP-NN.
- Clasificación de 12 comandos fijos de control de dispositivo (Wi-Fi, Bluetooth, RFID, IR, menús, errores, wake), con el pipeline definido pero sin modelo entrenado aún con audio real.
- Inferencia totalmente local sin conectividad a red.
- Cuantización INT8 obligatoria (no hay pesos en punto flotante en los ficheros desplegables).
- Sin capacidades multimodales (no visión, no audio generativo), sin tool calling y sin soporte de agentes.

## Casos de uso

- Control por voz de dispositivos IoT en el hogar: los 12 comandos fijos (`wake`, `menu_open`, `wifi_scan`, `rfid_read`, `ir_send`, `cancel`) cubren activación, navegación y radiofrecuencia en un MCU con 68–123 KB de arena y 165–261 KB de flash, sin nube.
- Automatización industrial con ESP32-P4: al procesar ventanas de 4,0 s en 630,46 ms (6,34x tiempo real) con el modelo v2 c96, permite escucha continua en línea de producción y respuesta en menos de un segundo.
- Dispositivos portátiles con ESP32-S3 N16R8: el modelo v2 c96 QAT procesa una ventana de 8,0 s en 3,06 s (2,61x tiempo real) con 89,7 KB de PSRAM, apto para wearables con pulsación de botón para dictado.
- Termostatos y electrodomésticos con ESP32-C6: el v2 c96 QAT cabe en 68,4 KB de SRAM sin PSRAM (5,05 s para una ventana de 8,0 s, 1,58x tiempo real), habilitando reconocimiento offline en productos de bajo coste.
- Investigación en TinyML de ASR: la model card expone el trading-off tamaño/WER/CER/Latencia/RTF por variante (QAT vs PTQ, c96 vs c112 vs c128), lo que sirve de referencia reproducible para comparar cuantización en Conv1D-CTC.
- Pipelines de ASR embebido en robótica con presupuesto de memoria fijo: el modelo no requiere GPU, ni kernel CUDA, ni librerías Python en dispositivo, solo `esp-tflite-micro` y una arena de 41,5–123,3 KB.
- Prototipado de configuración de red Wi-Fi/Bluetooth por voz en dispositivos sin pantalla: los comandos específicos de red (`wifi_scan`, `wifi_monitor`, `bluetooth_scan`) están pensados para sustituir la UI en equipos de campo.

## Benchmarks y rendimiento

Tasa de error de carácter (CER) reportada en la model card para el baseline Conv1D-CTC:

| Modelo | Tamaño | FLEURS TR (Float / INT8) | Common Voice (Float / INT8) | MediaSpeech (Float / INT8) |
|---|---|---|---|---|
| v2.5 Large QAT (C=128) | 261,1 KB | 24,52 % / 26,06 % | 29,58 % / 30,05 % | 30,68 % / 32,29 % |
| v2 Flagship c96 QAT (C=96) | 165,3 KB | 28,42 % / 29,75 % | 33,15 % / 33,42 % | 34,60 % / 35,96 % |
| v2.5 Large PTQ (C=128) | 272,6 KB | 24,52 % / 27,76 % | 29,58 % / 31,68 % | 30,68 % / 33,85 % |
| v2 Flagship PTQ (C=96) | 176,9 KB | 28,42 % / 31,03 % | 33,15 % / 34,69 % | 34,60 % / 37,21 % |
| v2.5 Mid PTQ (C=112) | 221,9 KB | no disponible / 29,69 % | no disponible | no disponible |

Benchmarks en silicio real con ESP-IDF v5.3.5, `esp-tflite-micro` y optimización `-O3`:

| MCU | Modelo | Ventana | Flash | Arena | Latencia media | RTF |
|---|---|---|---|---|---|---|
| ESP32-P4 (360 MHz, ESP-NN) | v2 Flagship c96 | 4,0 s | 176,9 KB | 44,9 KB SRAM | 630,46 ms | 6,34x |
| ESP32-S3 N16R8 (240 MHz, esp-nn 1.6.0) | c56 | 4,0 s | no disponible | 41,5 KB PSRAM | 541,30 ms | 7,39x |
| ESP32-S3 N16R8 (240 MHz, esp-nn 1.6.0) | v2 c96 QAT | 8,0 s | 165,3 KB | 89,7 KB PSRAM | 3.063,69 ms | 2,61x |
| ESP32-S3 N16R8 (240 MHz, esp-nn 1.6.0) | v2.5 Large QAT | 8,0 s | 261,1 KB | 123,3 KB PSRAM | 5.416,72 ms | 1,48x |
| ESP32-C6 (160 MHz, XIP Flash, sin PSRAM) | v2 c96 QAT | 8,0 s | 165,3 KB | 68,4 KB SRAM | 5.051,28 ms | 1,58x |
| ESP32-C6 (160 MHz, XIP Flash, sin PSRAM) | v2.5 Large QAT | 8,0 s | 261,1 KB | 89,9 KB SRAM | 8.777,84 ms | 0,91x |

Además, la model card indica WER de ~70–85 % para el modo de vocabulario abierto sin modelo de lenguaje, y latencia de ventana de 3–5 s.

## Requisitos de hardware

- Memoria: los modelos INT8 ocupan 165,3 KB (v2 c96 QAT) a 272,6 KB (v2.5 Large PTQ) en flash; la arena de ejecución va de 41,5 KB a 123,3 KB según MCU, ventana y modelo.
- MCU objetivo: ESP32-P4 (360 MHz, ESP-NN), ESP32-S3 N16R8 (240 MHz, esp-nn 1.6.0) con PSRAM y ESP32-C6 (160 MHz, XIP Flash, sin PSRAM).
- Modalidad de ejecución: sobre chip; no requiere GPU ni servidor. Ejecución con `esp-tflite-micro` bajo ESP-IDF v5.3.5 compilando con `-O3`.
- Opciones de despliegue: el repositorio documenta `scripts/prepare_dataset.py`, `scripts/train.py` y `scripts/export_tflite.py` para entrenamiento y exportación; no se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo TFLite).
- Latencia y throughput: latencia media entre 541,30 ms y 8.777,84 ms, con factores de tiempo real de 0,91x a 7,39x según la combinación de MCU y modelo.
- Idoneidad de consumo: sí, cabe en los tres MCU de la gama ESP32 cubiertos; no hay datos para GPUs de consumo porque no se necesita GPU.

## Comparativa con modelos similares

| Modelo | Enfoque | Tamaño | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DictarisASR (v2 / v2.5) | Conv1D-CTC TinyML para MCU | 165,3–272,6 KB (INT8) | 4,0 s u 8,0 s de audio | MIT | Hugging Face y GitHub del autor |
| Clasificador Whisper de 12 comandos (mismo repo) | Clasificación de comandos con Whisper | no disponible | Clips de 1 s a 16 kHz | MIT | Pipeline definido, 0 muestras reales |
| Paso de referencia Whisper en servidor | Whisper (ASR) | no disponible | no disponible | MIT | Uso en servidor, no apto para MCU |
| Alternativas TinyML ASR para MCU | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible modelos comparables de terceros en la misma categoría (ASR turco en TFLite INT8 para microcontroladores) con datos verificables.

## Limitaciones y advertencias

- WER muy alto en vocabulario abierto: la model card reporta ~70–85 % de WER, suficiente para comandos pero inadecuado para transcripción de voz en producción.
- CER en turco de 26 %–38 % en las variantes medidas; la cuantización INT8 degrada el CER entre 1,1 y 2,6 puntos según dataset y variante.
- Solo funciona en turco (idioma `tr`); no hay soporte para castellano ni para otros idiomas.
- La línea de clasificador de 12 comandos basado en Whisper no está entrenada con grabaciones reales (0 muestras); no debe presentarse como funcionalidad lista para uso.
- La línea de ASR de vocabulario abierto está marcada como "frozen": no recibirá mejoras de precisión.
- Latencia de ventana de 3–5 s en modo de ventana larga impide respuesta subsegundo en algunas configuraciones (ESP32-C6 con v2.5 Large rinde a 0,91x tiempo real, es decir, más lento que tiempo real).
- Los pesos solo se distribuyen como `.tflite` INT8; no hay pesos en punto flotante publicados en el repo (el repo ocupa 0,0 GB según Hugging Face).
- Al depender de cuantización y de kernels ESP-NN, el comportamiento fuera de ESP-IDF v5.3.5 y del toolchain documentado no está garantizado.
- La licencia MIT permite uso comercial sin restricciones adicionales, siempre que se conserve el aviso de copyright.
- La model card advierte de que los audios crudos y las grabaciones personales no se publican; quien reproduzca el pipeline debe gestionar sus propios datos de voz con las obligaciones de privacidad correspondientes.

## Enlaces

- Hugging Face: https://huggingface.co/inviolus/DictarisASR
- Repositorio GitHub: https://github.com/ErdemWilkinson/DictarisASR
- Perfil del autor en Hugging Face: https://huggingface.co/inviolus
- Perfil del autor en GitHub: https://github.com/ErdemWilkinson
- Protocolo de grabación de calidad (referenciado en la model card): https://github.com/ErdemWilkinson/DictarisASR/blob/main/QUALITY_RECORDING_PROTOCOL.md
- Dataset Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Dataset Google FLEURS: https://huggingface.co/datasets/google/fleurs
