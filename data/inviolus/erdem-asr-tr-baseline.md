# inviolus/erdem-asr-tr-baseline

## Resumen
DictarisASR (anteriormente Turkish Whisper-Command ASR) es un proyecto de reconocimiento de voz en turco orientado a microcontroladores, desarrollado por el usuario inviolus. El repositorio `inviolus/erdem-asr-tr-baseline` aloja la ruta de linea base CTC a nivel de caracter sobre Mozilla Common Voice y FLEURS, pensada como referencia de investigacion y no como objetivo de despliegue. El objetivo final del proyecto es un clasificador de comandos fijos (12 etiquetas) que se ejecute de forma totalmente desconectada en un dispositivo tipo ESP32.

La arquitectura de la linea base CTC es una red convolucional 1D con `stride=2` y bloque de cuello de botella, exportada a TFLite en formato full-int8. La familia v2.5 (de 84,7 KB a 272,6 KB) reporta un CER del 24,52 % en float y del 27,76 % en int8 completo sobre el conjunto de test turco de FLEURS. La relevancia actual radica en que demuestra que es viable ejecutar ASR offline en un ESP32-P4 real (630,46 ms por cada 4 s de audio, 6,34 veces mas rapido que tiempo real) con un arena de 44,9 KB.

El estado del clasificador de comandos, que es el objetivo de despliegue, es preliminar: el pipeline y el contrato de datos estan definidos y programados, pero la grabacion del dataset de comandos y la superacion de la puerta de precision aun no se han completado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D con CTC (linea base); bloque de cuello de botella, ReLU6, `stride=2` en v2.5 |
| Parametros totales | No disponible en la informacion proporcionada (tamanos de archivo exportado: 84,7 KB Pico a 272,6 KB Large en v2.5; 176,9 KB en v2 Flagship) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de 1 s a 16 kHz para el clasificador de comandos; clips de 4 s evaluados en ESP32-P4) |
| Tipos de cuantizacion | float y full-int8 (TFLite) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | TFLite (exportado desde Keras/TensorFlow) |

## Arquitectura y entrenamiento
La linea base CTC emplea una red convolucional 1D con `stride=2`, un bloque de cuello de botella y activacion ReLU6, con una perdida CTC intermedia que no anade bytes al archivo exportado. Los modelos v2.5 forman una familia de cinco variantes (Pico, Small, Mid, Large y Flagship) que van de 84,7 KB a 272,6 KB. El entrenamiento se realiza desde cero sobre datos publicos y personales: Mozilla Common Voice 17.0 (respetando el split oficial train/dev) y Google FLEURS, ademas de pares audio-transcripcion exportados de Wispr Flow History.

El clasificador de comandos, que es el objetivo de despliegue, es una tarea de clasificacion de etiquetas fijas (12 clases: `unknown`, `silence`, `wake`, `menu_open`, `back`, `wifi_scan`, `wifi_monitor`, `bluetooth_scan`, `rfid_read`, `ir_send`, `errors_show`, `cancel`) con clips de 1 s a 16 kHz y split disjunto por hablante. La clase `wake` corresponde a "hey flipper". No se indica en la informacion disponible si hubo RLHF, DPO ni tecnicas de alineacion adicionales; al tratarse de un modelo CTC de transcripcion, no se describe ningun ajuste por preferencias.

## Capacidades
- Reconocimiento de voz offline en turco con salida CTC a nivel de caracter (linea base de investigacion).
- Clasificacion de comandos fijos de voz (12 etiquetas) para el clasificador de despliegue, incluida deteccion de susurros a volumen muy bajo.
- Ejecucion en microcontrolador (ESP32, ESP32-P4) con cuantizacion int8 completa.
- Inferencia en tiempo real: 630,46 ms por cada 4 s de audio en ESP32-P4 (6,34x tiempo real).
- No se describe soporte de tool calling, agentes, vision, audio generativo ni modo de razonamiento en la informacion disponible.
- Capacidad multilingue limitada al turco.

## Casos de uso
- Control por voz de un dispositivo tipo Flipper: el clasificador de comandos mapea frases turcas fijas a acciones de menu (`wifi_scan`, `rfid_read`, `ir_send`, etc.) con inferencia local sin conexion.
- Deteccion de palabra de activacion ("hey flipper"): la clase `wake` permite activar el dispositivo con un comando corto de 1 s, con clases negativas `unknown` y `silence` para evitar falsos positivos.
- Dispositivos IoT con restricciones de memoria: los modelos v2.5 de 84,7 KB a 272,6 KB y el arena de 44,9 KB en ESP32-P4 permiten integrar ASR en placas con pocos cientos de kilobytes de RAM.
- Transcripcion offline de audios cortos en turco: la linea base CTC puede transcribir clips de Common Voice o FLEURS sin conexion, util para validacion de pipelines de datos.
- Investigacion en ASR de bajo recurso: sirve como referencia para medir cuanto CER se obtiene con un modelo desde cero sobre datos publicos y personales en turco.
- Evaluacion de cuantizacion int8 en microcontroladores: la comparativa float frente a int8 completo (por ejemplo, 24,52 % frente a 27,76 % CER en FLEURS) permite estudiar el impacto de la cuantizacion en precision y tamano.

## Benchmarks y rendimiento
Los datos disponibles corresponden a la familia v2.5 y al modelo v2 Flagship, no directamente al repositorio de linea base:

| Modelo | Dataset | CER float | CER int8 completo |
|---|---|---|---|
| v2.5 Large (272,6 KB) | FLEURS TR test | 24,52 % | 27,76 % |
| v2.5 Large (272,6 KB) | Common Voice | 29,58 % | 31,68 % |
| v2.5 Large (272,6 KB) | MediaSpeech TR | 30,68 % | 33,85 % |
| v2.5 Mid (221,9 KB) | FLEURS TR test | No disponible | 29,69 % |
| BiGRU v11 (linea base anterior) | No disponible | 45,6 % | No disponible |

Rendimiento en hardware: v2 Flagship (176,9 KB) en ESP32-P4 procesa 4 s de audio en 630,46 ms (6,34x tiempo real) con un arena de 44,9 KB.

## Requisitos de hardware
- VRAM: no aplica; el objetivo son microcontroladores, no GPUs. El arena de inferencia medido es de 44,9 KB en ESP32-P4 para v2 Flagship.
- GPU recomendadas: no disponibles; el entrenamiento se realiza en Python/TensorFlow, pero no se especifican GPUs concretas.
- Consumer GPU: no aplica al despliegue; el modelo esta disenado para ejecutarse en microcontroladores (ESP32, ESP32-P4).
- Opciones de despliegue: TFLite (formato exportado) y firmware ESP-IDF en C; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 630,46 ms por 4 s de audio en ESP32-P4 (6,34x tiempo real).

## Comparativa con modelos similares
No se han proporcionado modelos comparables en la informacion disponible. Como referencia interna del mismo proyecto, la linea base BiGRU v11 reporta un 45,6 % CER, frente al 24,52 % en float de v2.5 Large en FLEURS TR.

| Modelo | Parametros / tamano | Contexto | CER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| v2.5 Large | 272,6 KB | No disponible | 24,52 % float / 27,76 % int8 (FLEURS) | MIT (proyecto) | Hugging Face |
| v2.5 Mid | 221,9 KB | No disponible | 29,69 % int8 (FLEURS) | MIT (proyecto) | Hugging Face |
| BiGRU v11 | No disponible | No disponible | 45,6 % | MIT (proyecto) | Hugging Face |

## Limitaciones y advertencias
- El clasificador de comandos, que es el objetivo de despliegue, aun no tiene dataset grabado ni ha superado la puerta de precision; su estado es preliminar.
- La linea base CTC es explicitamente una referencia de investigacion, no un modelo para produccion.
- El CER de la linea base es alto (24,52 % a 33,85 % segun dataset y cuantizacion), insuficiente para transcripcion general de calidad.
- Solo soporta turco; no hay capacidades multilingues.
- La cuantizacion int8 completa degrada la precision entre 2 y 3 puntos de CER respecto a float.
- El proyecto no tiene una placa objetivo decidida para el clasificador de comandos (el dispositivo original, un ESP32-C6, carece de microfono).
- Parte del dataset son grabaciones de voz personales que no se publican en el repositorio; la reproducibilidad completa depende de reconstruir esos datos localmente.
- Licencia MIT: permite uso comercial, pero debe conservarse el aviso de copyright.
- No se han documentado sesgos especificos ni tasas de alucinacion; al ser un modelo CTC de transcripcion, el riesgo principal es la sustitucion de caracteres, no la generacion libre.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/inviolus/erdem-asr-tr-baseline
- Familia DictarisASR en Hugging Face: https://huggingface.co/inviolus/DictarisASR
- Proyecto makeshift-flipper: https://github.com/ErdemWilkinson/makeshift-flipper
- Mozilla Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Google FLEURS: https://huggingface.co/datasets/google/fleurs
