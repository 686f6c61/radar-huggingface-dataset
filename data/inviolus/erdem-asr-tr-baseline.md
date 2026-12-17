# inviolus/erdem-asr-tr-baseline

## Resumen

`inviolus/erdem-asr-tr-baseline` es un modelo de reconocimiento automático del habla (ASR) en turco, desarrollado por el usuario inviolus, orientado a su despliegue en microcontroladores (TinyML). Se trata de un modelo convolucional 1D con pérdida CTC y salida a nivel de carácter, exportado en formato TFLite con cuantización int8 completa, pensado para ejecutarse de forma totalmente desconectada en dispositivos tipo ESP32 (incluido ESP32-P4).

El repositorio forma parte de un proyecto mayor llamado DictarisASR (anteriormente *Turkish Whisper-Command ASR*), que persigue dos objetivos diferenciados: un clasificador cerrado de 12 comandos de voz en turco (objetivo de despliegue real, aún no entrenado con datos definitivos) y una línea de investigación de ASR abierto a nivel de carácter sobre Mozilla Common Voice y FLEURS. Este modelo concreto corresponde a la línea de investigación (baseline CTC), no al clasificador de comandos.

Su relevancia radica en que demuestra que un modelo ASR en turco puede caber en menos de 300 KB, ejecutarse en tiempo real en un microcontrolador y mantener un CER razonable, lo que abre la puerta a interfaces de voz offline en dispositivos de bajo consumo sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D con pérdida CTC (character-level), bloques con bottleneck, ReLU6, stride=2 y pérdida CTC intermedia |
| Parametros totales | No disponible (tamaños de archivo reportados: 84.7 KB Pico, 176.9 KB Flagship, 221.9 KB Mid, 272.6 KB Large) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio; se reporta inferencia sobre segmentos de 4 s) |
| Tipos de cuantizacion | Float32 y full-int8 (TFLite) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | TFLite (.tflite), float y full-int8 |

## Arquitectura y entrenamiento

El modelo es una red convolucional 1D con pérdida CTC a nivel de carácter, entrenada desde cero sobre datos públicos y personales en turco. La familia v2.5 introduce un bloque de bottleneck, activación ReLU6, `stride=2` y una pérdida CTC intermedia que no añade bytes al archivo exportado. La variante Flagship (176.9 KB) está diseñada para ejecutarse en un ESP32-P4 real con un arena de 44.9 KB.

Los datos de entrenamiento provienen de Mozilla Common Voice 17.0 (split oficial train/dev preservado) y Google FLEURS, además de pares audio-transcripción personales (Wispr Flow History). Se reporta también una línea previa basada en BiGRU (v11) con un CER del 45.6%. No se especifica el número total de tokens ni si hubo etapas de RLHF/DPO (en un modelo CTC de este tipo no son habituales).

## Capacidades

- Reconocimiento de voz offline en turco a nivel de carácter (transcripción abierta).
- Inferencia en microcontroladores con cuantización int8 completa.
- Ejecución en tiempo real: 630.46 ms por cada 4 s de audio en ESP32-P4 (6.34 veces más rápido que tiempo real).
- Diseñado para clasificación de comandos fijos en su variante de despliegue (12 etiquetas: unknown, silence, wake, menu_open, back, wifi_scan, wifi_monitor, bluetooth_scan, rfid_read, ir_send, errors_show, cancel), aunque esa ruta no está entrenada aún.
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción.
- Capacidad multilingüe limitada al turco.

## Casos de uso

- Comandos de voz en dispositivos empotrados: el modelo puede clasificar un conjunto fijo de 12 comandos turcos (incluido "hey flipper" como wake word) en un ESP32 sin conexión, usando clips de 1 s a 16 kHz.
- Interfaces de voz offline para wearables o dispositivos de bajo consumo: al ocupar menos de 300 KB y ejecutarse en tiempo real en un ESP32-P4, permite añadir entrada de voz sin nube ni latencia de red.
- Transcripción de audio de campo en turco: la variante CTC abierta puede transcribir grabaciones cortas en dispositivos sin conectividad, útil en entornos rurales o industriales.
- Investigación en TinyML y ASR de bajos recursos: sirve como baseline reproducible para comparar arquitecturas CNN 1D con CTC en turco sobre Common Voice y FLEURS.
- Prototipado de asistentes de voz domésticos: con 12 etiquetas cerradas y clases negativas obligatorias (`unknown`, `silence`), se puede integrar en un menú de acciones de un dispositivo tipo Flipper.
- Validación de pipelines de cuantización int8: el repo incluye scripts de exportación float→int8 y métricas comparadas (float vs full-int8), útil para evaluar la pérdida de precisión en despliegues empotrados.
- Evaluación comparativa de modelos ASR turcos pequeños: los CER reportados en FLEURS, Common Voice y MediaSpeech TR permiten situar el modelo frente a alternativas más grandes.

## Benchmarks y rendimiento

Resultados reportados en la model card para la familia v2.5 (CER, menor es mejor):

| Modelo | Tamaño | FLEURS (float / int8) | Common Voice (float / int8) | MediaSpeech TR (float / int8) |
|---|---|---|---|---|
| v2.5 Large | 272.6 KB | 24.52% / 27.76% | 29.58% / 31.68% | 30.68% / 33.85% |
| v2.5 Mid | 221.9 KB | no disponible / 29.69% | no disponible | no disponible |
| v2 Flagship | 176.9 KB | no disponible | no disponible | no disponible |
| BiGRU v11 (baseline previo) | no disponible | 45.6% CER (referencia general) | no disponible | no disponible |

Rendimiento en hardware: v2 Flagship en ESP32-P4 tarda 630.46 ms por cada 4 s de audio (6.34× tiempo real) con un arena de 44.9 KB.

## Requisitos de hardware

- VRAM/RAM: el modelo ocupa entre 84.7 KB y 272.6 KB según variante; el arena de inferencia reportado en ESP32-P4 es de 44.9 KB.
- GPU recomendadas: no aplica para el objetivo de despliegue (microcontrolador). Para entrenamiento o evaluación en escritorio, cualquier GPU consumer es suficiente dado el tamaño.
- Cabe en consumer GPU: sí, con enorme margen; también en CPU y en microcontroladores ESP32/ESP32-P4.
- Opciones de despliegue: TFLite Micro (objetivo principal), TFLite en escritorio; no se reporta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este formato).
- Latencia y throughput: 630.46 ms por 4 s de audio en ESP32-P4 (6.34× tiempo real) para la variante Flagship.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inviolus/erdem-asr-tr-baseline (v2.5 Large) | ~272.6 KB en disco | audio corto (4 s reportados) | 24.52% CER FLEURS (float) | MIT | Hugging Face (TFLite) |
| inviolus/DictarisASR (familia v2.5 y BiGRU v11) | 84.7 KB – 272.6 KB | audio corto | 24.52%–45.6% CER según variante | MIT | Hugging Face |
| Whisper (small/medium) en turco | cientos de millones | 30 s | mucho menor CER, pero no cabe en MCU | MIT | Hugging Face / OpenAI |
| Modelos ASR TinyML genéricos (p. ej. wav2letter reducidos) | decenas–cientos de KB | audio corto | no disponible en la información proporcionada | variable | variable |

La comparativa con Whisper es ilustrativa: Whisper ofrece mucha mejor precisión pero no es desplegable en microcontroladores, que es el nicho de este modelo.

## Limitaciones y advertencias

- El modelo es un baseline de investigación: la model card indica explícitamente que la ruta CTC no es el objetivo de despliegue.
- El clasificador de comandos (la ruta de despliegue real) aún no está entrenado con el dataset definitivo ni ha superado la puerta de precisión.
- El CER es alto (24.5%–33.9% en los mejores casos), insuficiente para transcripción general de calidad.
- Solo soporta turco; no hay capacidades multilingües.
- La cuantización int8 introduce una degradación adicional de 2–3 puntos de CER frente a float.
- Riesgo de alucinación y errores en audio ruidoso o susurrado; el propio proyecto menciona el caso de comandos susurrados a bajo volumen como reto.
- Licencia MIT: permite uso comercial, pero el modelo se distribuye sin garantías y con datos de entrenamiento parcialmente personales no publicados.
- El repositorio tiene muy poca tracción (527 descargas, 1 like) y el tamaño del repo aparece como 0.0 GB, lo que sugiere que los artefactos pueden no estar completamente publicados.

## Enlaces

- Hugging Face: https://huggingface.co/inviolus/erdem-asr-tr-baseline
- Familia DictarisASR: https://huggingface.co/inviolus/DictarisASR
- Proyecto makeshift-flipper: https://github.com/ErdemWilkinson/makeshift-flipper
- Dataset Mozilla Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Dataset Google FLEURS: https://huggingface.co/datasets/google/fleurs
