# inviolus/erdem-asr-tr-baseline

## Resumen

`inviolus/erdem-asr-tr-baseline` es un modelo de reconocimiento automático del habla (ASR) en turco orientado a microcontroladores (TinyML), publicado por el autor inviolus (Erdem Aslan) bajo el proyecto DictarisASR. Se trata de una red convolucional unidimensional con cabeza CTC (Conv1D-CTC) entrenada desde cero y exportada en formato TensorFlow Lite con cuantización completa a INT8, con un tamaño de fichero entre 165 y 261 KB segun la variante.

El modelo resuelve el problema de transcripción de voz offline sin conexión ni dependencias de servidor en placas ESP32 (P4, S3 y C6), con latencias que van de 630 ms a 8,8 s por ventana de audio segun la placa y la variante. El repositorio se declara congelado para la rama de vocabulario abierto: el propio autor documenta un WER del 70-85 % y ventanas de 3-5 s, lo que lo hace adecuado para experimentación y benchmarking de inferencia en silicio, no para transcripción de calidad.

La relevancia actual del artefacto es doble: por un lado, ofrece cifras medidas sobre hardware real (ESP-IDF v5.3.5, esp-tflite-micro, `-O3`) que son utiles como referencia de TinyML; por otro, incluye el contrato de un clasificador de 12 comandos (`commands.v1.json`) cuya fase de grabación de audio real aun no ha comenzado (0 muestras).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conv1D con cabeza CTC (cuantizacion nativa Conv1D -> Conv2D QAT) |
| Parametros totales | No disponible (tamano del artefacto: 165,3 KB en `v2 c96 QAT`; 261,1 KB en `v2.5 Large QAT`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de audio de 4,0 s u 8,0 s segun configuracion |
| Tipos de cuantizacion | INT8 completo (QAT y PTQ) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | MIT |
| Formato de pesos | TensorFlow Lite (`.tflite`), libreria `tflite` |
| Canales internos | `C=96`, `C=112` y `C=128` segun variante |
| Entrada de audio | PCM mono a 16 kHz |
| Repositorio | 0,0 GB |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional unidimensional con capa de salida CTC de caracteres, sin modelo de lenguaje externo. El entrenamiento se realizo desde cero sobre corpus publicos de voz en turco: Common Voice 17.0 de Mozilla, FLEURS de Google y MediaSpeech. La cuantizacion se aplica mediante QAT nativo con reescritura de `Conv1D` a `Conv2D`, lo que permite ejecutar la inferencia con `esp-tflite-micro` y las rutinas `esp-nn` en placas sin acelerador neuronal dedicado.

El zoo publicado incluye cinco variantes: `v2.5 Large QAT` (C=128, 261,1 KB), `v2 Flagship c96 QAT` (C=96, 165,3 KB), `v2.5 Large PTQ` (C=128, 272,6 KB), `v2.5 Mid PTQ` (C=112, 221,9 KB) y `v2 Flagship PTQ` (C=96, 176,9 KB). No se documenta el numero de tokens de audio, la composicion exacta del dataset ni el uso de tecnicas de ajuste por preferencias (RLHF/DPO), por lo que esos datos deben considerarse no disponibles.

La segunda rama del proyecto, aun no entrenada, es un clasificador de 12 comandos fijos (`unknown`, `silence`, `wake`, `menu_open`, `back`, `wifi_scan`, `wifi_monitor`, `bluetooth_scan`, `rfid_read`, `ir_send`, `errors_show`, `cancel`) con clips de 1 segundo, 16 kHz, mono y diseno speaker-disjoint; el protocolo de grabacion esta definido pero no existen muestras reales de microfonos I2S (INMP441 / ICS-43434).

## Capacidades

- Transcripcion de voz offline en turco a nivel de caracter mediante CTC, en ventanas de 4 u 8 segundos.
- Inferencia en microcontroladores sin conexion a red y sin PSRAM obligatoria (ESP32-C6 ejecuta con XIP desde flash y 0 PSRAM).
- Ejecucion en tiempo real o superior al tiempo real segun placa: factores de 6,34x RT en ESP32-P4 con ventana de 4 s, 2,61x RT en ESP32-S3 con ventana de 8 s y 1,58x RT en ESP32-C6 con ventana de 8 s para la variante `v2 c96 QAT`.
- Clasificacion de 12 comandos de control (contrato `commands.v1.json`) definida a nivel de pipeline, pendiente de datos reales.
- Exportacion reproducible via scripts: `prepare_dataset.py`, `train.py` y `export_tflite.py`.
- No soporta tool calling, function calling, agentes, vision, audio bidireccional ni modo de razonamiento extendido.
- Multilingue: no; unicamente turco.

## Casos de uso

- Comandos de voz en dispositivos de consumo: con el contrato de 12 etiquetas, un altavoz o panel domotico basado en ESP32-S3 puede detectar `wake`, `wifi_scan` o `ir_send` en local con 89,7 KB de PSRAM para el arena y 3,06 s por ventana, sin enviar audio a la nube.
- Automatizacion industrial con conectividad intermitente: la variante `v2 c96 QAT` cabe en 165,3 KB de flash y 68,4 KB de SRAM en ESP32-C6, lo que permite desplegar reconocimiento de ordenes en nodos alimentados por bateria sin PSRAM.
- Demostraciones y evaluacion de pipelines TinyML: los scripts de preparacion, entrenamiento y exportacion permiten reproducir el flujo completo y comparar QAT frente a PTQ en la misma tarea con diferencias medidas de CER (por ejemplo, 26,06 % frente a 27,76 % en FLEURS TR con `v2.5 Large`).
- Accesibilidad en dispositivos de bajo coste: subtitulado aproximado de frases cortas en turco en kioscos o interfaces embebidas donde no es viable un modelo basado en transformer; util como prototipo, con la advertencia del WER elevado.
- Investigacion en cuantizacion de convoluciones 1D: el par `Conv1D -> Conv2D` con QAT nativo y las cifras de latencia por placa sirven como linea base para estudiar el impacto de INT8 en accuracy y throughput.
- Clasificacion de eventos de audio en domotica: la arquitectura CTC puede reconducirse a etiquetas fijas para detectar palabras clave concretas en lugar de transcribir texto libre, aprovechando la ventana de 1 segundo del contrato de comandos.

## Benchmarks y rendimiento

Calidad ASR (CER) por variante y dataset:

| Modelo | Tamano | FLEURS TR (Float / INT8 CER) | Common Voice (Float / INT8 CER) | MediaSpeech (Float / INT8 CER) |
|---|---:|---:|---:|---:|
| `v2.5 Large QAT` (C=128) | 261,1 KB | 24,52 % / 26,06 % | 29,58 % / 30,05 % | 30,68 % / 32,29 % |
| `v2 Flagship c96 QAT` (C=96) | 165,3 KB | 28,42 % / 29,75 % | 33,15 % / 33,42 % | 34,60 % / 35,96 % |
| `v2.5 Large PTQ` (C=128) | 272,6 KB | 24,52 % / 27,76 % | 29,58 % / 31,68 % | 30,68 % / 33,85 % |
| `v2.5 Mid PTQ` (C=112) | 221,9 KB | no disponible / 29,69 % | no disponible | no disponible |
| `v2 Flagship PTQ` (C=96) | 176,9 KB | 28,42 % / 31,03 % | 33,15 % / 34,69 % | 34,60 % / 37,21 % |

Rendimiento en hardware real (ESP-IDF v5.3.5, `esp-tflite-micro`, `-O3`):

| Placa | Modelo | Ventana | Flash | Arena | Latencia media | Factor tiempo real |
|---|---|---:|---:|---:|---:|---:|
| ESP32-P4 (360 MHz, ESP-NN) | `v2 Flagship c96` | 4,0 s | 176,9 KB | 44,9 KB SRAM | 630,46 ms | 6,34x RT |
| ESP32-S3 N16R8 (240 MHz, esp-nn 1.6.0) | `c56` | 4,0 s | no disponible | 41,5 KB PSRAM | 541,30 ms | 7,39x RT |
| ESP32-S3 N16R8 (240 MHz, esp-nn 1.6.0) | `v2 c96 QAT` | 8,0 s | 165,3 KB | 89,7 KB PSRAM | 3.063,69 ms | 2,61x RT |
| ESP32-S3 N16R8 (240 MHz, esp-nn 1.6.0) | `v2.5 Large QAT` | 8,0 s | 261,1 KB | 123,3 KB PSRAM | 5.416,72 ms | 1,48x RT |
| ESP32-C6 (160 MHz, XIP Flash, 0 PSRAM) | `v2 c96 QAT` | 8,0 s | 165,3 KB | 68,4 KB SRAM | 5.051,28 ms | 1,58x RT |
| ESP32-C6 (160 MHz, XIP Flash, 0 PSRAM) | `v2.5 Large QAT` | 8,0 s | 261,1 KB | 89,9 KB SRAM | 8.777,84 ms | 0,91x RT |

No se han publicado resultados de benchmarks comparativos con modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo es de inferencia en microcontrolador. El artefacto ocupa entre 165,3 KB y 272,6 KB de flash.
- RAM de trabajo (arena): entre 44,9 KB y 123,3 KB segun placa y variante; ESP32-C6 lo ejecuta con 68,4 KB de SRAM interna y 0 PSRAM.
- Placas soportadas y verificadas: ESP32-P4, ESP32-S3 N16R8 y ESP32-C6. El modelo no esta pensado para GPU de escritorio.
- GPU de escritorio (para reentrenamiento o evaluacion en host): no disponible en la informacion proporcionada. El paso de entrenamiento se describe con scripts en Python sin detallar requisitos de GPU.
- Despliegue: `esp-tflite-micro` sobre ESP-IDF v5.3.5 con `esp-nn` 1.6.0 y optimizacion `-O3`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 630,46 ms por ventana de 4 s en ESP32-P4 (6,34x RT); 541,30 ms en ESP32-S3 para la variante `c56`; 3.063,69 ms en ESP32-S3 con `v2 c96 QAT` sobre 8 s; 5.051,28 ms en ESP32-C6 con la misma variante; 8.777,84 ms en ESP32-C6 con `v2.5 Large QAT`, que cae por debajo del tiempo real (0,91x RT).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La tabla siguiente resume la comparacion interna entre las variantes del propio zoo, que es la unica referencia disponible:

| Variante | Tamano | CER INT8 FLEURS TR | Latencia ESP32-S3 (8 s) | Latencia ESP32-C6 (8 s) |
|---|---:|---:|---:|---:|
| `v2 c96 QAT` | 165,3 KB | 29,75 % | 3.063,69 ms (2,61x RT) | 5.051,28 ms (1,58x RT) |
| `v2.5 Large QAT` | 261,1 KB | 26,06 % | 5.416,72 ms (1,48x RT) | 8.777,84 ms (0,91x RT) |

## Limitaciones y advertencias

- WER documentado del 70-85 % en la rama de vocabulario abierto con CTC a nivel de caracter y sin modelo de lenguaje; no es apta para transcripcion de calidad en produccion.
- La rama de clasificador de 12 comandos no tiene datos: 0 muestras reales grabadas con microfonos I2S, por lo que su rendimiento es desconocido.
- Latencia de ventana de 3-5 s en el modo congelado de vocabulario abierto, lo que impide interacciones conversacionales fluidas.
- El modelo es exclusivamente en turco; no hay soporte de otros idiomas ni de mezcla de idiomas.
- Riesgo de alucinacion y salida espuria propio de decodificadores CTC sin LM: inserciones y sustituciones de caracteres frecuentes en audio ruidoso.
- Sesgos de dominio: entrenado con corpus publicos (Common Voice, FLEURS, MediaSpeech); el rendimiento puede degradarse con acentos regionales, habla espontanea o ruido de campo marginal.
- ESP32-C6 con `v2.5 Large QAT` no alcanza el tiempo real (0,91x RT), lo que obliga a usar la variante `c96` en esa placa.
- Requiere PSRAM al menos en ESP32-S3 para el arena de las variantes de 8 s (89,7-123,3 KB en PSRAM).
- Licencia MIT, permisiva y apta para uso comercial, pero el autor no ofrece garantias ni soporte; el propio repositorio etiqueta la rama principal como congelada.
- Los datos de audio y las grabaciones personales del contrato de comandos se excluyen por `.gitignore` y no se publican, lo que impide verificar los datasets de entrenamiento de esa rama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inviolus/erdem-asr-tr-baseline
- Repositorio del proyecto en Hugging Face: https://huggingface.co/inviolus/DictarisASR
- Repositorio GitHub: https://github.com/ErdemWilkinson/DictarisASR
- Perfil del autor en GitHub: https://github.com/ErdemWilkinson
- Perfil del autor en Hugging Face: https://huggingface.co/inviolus
