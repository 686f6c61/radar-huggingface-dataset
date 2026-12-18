# nehi-h/modernbert_reazon-speech-large_L10_teacher

## Resumen

`nehi-h/modernbert_reazon-speech-large_L10_teacher` es un modelo encoder de 10 capas basado en ModernBERT, derivado de `sbintuitions/modernbert-ja-30m` y afinado por el usuario nehi-h para la tarea de G2P (grapheme-to-phoneme) en japones en modo streaming. Su proposito es decidir, caracter a caracter, cuando el sistema debe emitir una transcripcion fonetica o retener el contexto (decision de "hold"), lo que permite un G2P incremental con lag bajo en lugar de esperar a la frase completa. Se distribuye como modelo ONNX cuantizado dinamicamente a INT8 de solo 35,75 MB, pensado para ejecucion en CPU.

El modelo es la version "teacher" de 10 capas previa a una destilacion de conocimiento a 3 capas, dentro del proyecto `stream_jpg2p` (Streaming Japanese G2P with Adaptive Look-ahead Optimization). En inferencia se descarta la cabeza LM auxiliar (`aux_only`) y solo se conservan el encoder y las cabezas de clasificacion de hold. Es relevante porque demuestra que un G2P japones de calidad (PER 1,52 % en JSUT basic5000) puede ejecutarse en streaming sobre CPU con un modelo de decenas de megabytes, lo que habilita sintesis de voz de baja latencia en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder de 10 capas + cabeza de decision de hold G2P (`aux_only`; cabeza LM eliminada en inferencia) |
| Parametros totales | no disponible (derivado de un modelo base de 30M; el ONNX INT8 pesa 35,75 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamico (MatMul + Embedding INT8 por fila) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.int8_dynamic.onnx`), libreria `onnxruntime` |

## Arquitectura y entrenamiento

El modelo parte de `sbintuitions/modernbert-ja-30m`, un encoder ModernBERT en japones de 30 millones de parametros, y se recorta a 10 capas. Sobre esa base se anaden cabezas de clasificacion: una cabeza de decision de hold (`needs_hold`) que determina si el sistema G2P debe retener el caracter actual a la espera de mas contexto, y una cabeza LM auxiliar con vocabulario podado de 32.768 tokens usada como perdida auxiliar de "pseudo look-ahead". En el momento de exportar a ONNX se elimina la cabeza LM (`aux_only`), de modo que en inferencia solo quedan el encoder de 10 capas y las cabezas de hold, cuantizadas con INT8 dinamico (MatMul y Embedding INT8 por fila).

El entrenamiento se realizo sobre ReazonSpeech large, con 2.186.110 enunciados, aplicando muestreo aleatorio en fronteras de caracter para simular el regimen de streaming, la perdida auxiliar de pseudo look-ahead y la perdida de hold G2P. No se indica en la informacion disponible el numero total de tokens procesados ni si hubo fases de RLHF o DPO; al tratarse de un encoder discriminativo con cabezas de clasificacion, no se documenta alineamiento por preferencias.

## Capacidades

- Decision de hold en streaming para G2P japones: dado un flujo de caracteres, indica si emitir la transcripcion o esperar mas contexto.
- Integracion con `pyopenjtalk-plus` para la generacion fonetica subyacente y con el paquete `stream_jpg2p` para el bucle de streaming.
- Ejecucion en CPU con ONNX Runtime y cuantizacion INT8, con latencia por caracter inferior a 1 ms en un hilo en Apple Silicon M5.
- Soporte de inferencia incremental caracter a caracter (`feed`) y volcado final (`flush`).
- No dispone de generacion de texto libre, tool calling, capacidades de agente, vision ni audio; la cabeza LM se descarta en inferencia.
- Capacidad multilingue limitada al japones.

## Casos de uso

- Sintesis de voz (TTS) en tiempo real en dispositivos sin GPU: el modelo decide cuando emitir fonemas a medida que llega texto, permitiendo que un motor TTS japones empiece a sintetizar antes de recibir la frase completa con un lag efectivo de 0,91 caracteres.
- Asistentes de voz de baja latencia en edge: al ejecutarse en ONNX INT8 sobre CPU con 35,75 MB, se puede desplegar en Raspberry Pi o portatiles para convertir texto incremental en fonemas sin depender de la nube.
- Lectura de texto en pantalla (screen readers) en japones: el G2P en streaming permite iniciar la vocalizacion mientras el usuario escribe o mientras se recibe texto de un OCR, reduciendo la latencia percibida.
- Integracion en pipelines de subtitulado o doblaje automatico: la salida fonetica incremental se puede encadenar con un sintetizador para generar audio alineado con el texto entrante.
- Generacion de etiquetas foneticas para datasets de habla: el modelo puede procesar transcripciones de ReazonSpeech o corpus propios para producir anotaciones G2P de forma masiva y rapida en CPU.
- Evaluacion y prototipado de algoritmos de look-ahead adaptativo: al ser el modelo "teacher" de 10 capas antes de la destilacion a 3 capas, sirve como referencia de calidad para comparar variantes destiladas en el proyecto `stream_jpg2p`.
- Sistemas de lectura de noticias o textos largos en japones: el bajo lag y el throughput de 0,905 ms por caracter permiten procesar textos extensos en tiempo real en un solo hilo de CPU.

## Benchmarks y rendimiento

Evaluacion en JSUT `basic5000` test (4.800 frases), 1 hilo de CPU, Apple Silicon M5, `pyopenjtalk-plus` 0.4.1.post10 + ONNX Runtime, `internal_threshold=0.25`:

| Metrica | Valor |
|---|---|
| Effective Lag [chars] (p95) | 0,91 (3,03) |
| PER [%] (Phoneme Exact [%]) | 1,52 (75,88) |
| Prosody F1 [%] | 84,42 |
| Step Time [ms/char] | 0,905 |
| Step Time p95 [ms] | 1,458 |

No se han publicado resultados comparativos con otros modelos G2P en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no requiere GPU; el modelo ONNX INT8 ocupa 35,75 MB, por lo que cabe holgadamente en cualquier CPU moderna.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU via ONNX Runtime.
- Cabe en consumer GPU y en CPU de gama baja (incluidos dispositivos edge y Apple Silicon).
- Opciones de despliegue: ONNX Runtime (libreria declarada), a traves del paquete `stream_jpg2p`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no son aplicables a un encoder G2P).
- Latencia y throughput estimados: 0,905 ms por caracter de media y 1,458 ms en p95 con 1 hilo de CPU en Apple Silicon M5.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base `sbintuitions/modernbert-ja-30m` es un encoder japones de 30M de parametros con licencia MIT, pero no es un modelo G2P y no se han publicado metricas comparables en esta ficha.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nehi-h/modernbert_reazon-speech-large_L10_teacher | no disponible (base 30M) | no disponible | G2P japones en streaming | MIT | Hugging Face (ONNX) |
| sbintuitions/modernbert-ja-30m | 30M | no disponible | Encoder japones general | MIT | Hugging Face |
| Otros modelos G2P japoneses | no disponible | no disponible | G2P | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en japones; no soporta otros idiomas.
- No es un modelo generativo: no puede usarse para chat, generacion de texto, codigo ni razonamiento; su unica funcion es la decision de hold en G2P.
- La cabeza LM se elimina en inferencia, por lo que no se puede reutilizar para tareas de lenguaje sin reentrenar o reexportar.
- El rendimiento reportado (PER 1,52 %, Effective Lag 0,91) se ha medido en un unico conjunto (JSUT basic5000) y en un hardware concreto (Apple Silicon M5, 1 hilo); el comportamiento en otros dominios o CPUs no esta documentado.
- El modelo es un "teacher" de 10 capas previo a destilacion; su uso en produccion puede estar pensado para servir de referencia, no como modelo final.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero errores en la decision de hold pueden provocar emisiones prematuras o retenciones excesivas en fronteras morfologicas o nombres propios.
- La licencia MIT cubre pesos y codigo; el corpus de entrenamiento (ReazonSpeech large, CDLA-Sharing-1.0) y el de evaluacion (JSUT, CC-BY-SA-4.0) tienen condiciones propias que deben respetarse al redistribuir derivados.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera del conjunto de test.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nehi-h/modernbert_reazon-speech-large_L10_teacher
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-30m
- Repositorio `stream_jpg2p`: https://github.com/i17oonaka-h/stream_jpg2p
- Corpus de evaluacion JSUT: https://huggingface.co/datasets/sarulab-speech/jsut-label
