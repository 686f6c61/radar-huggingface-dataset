# litert-community/Kanaria-v1.0-LiteRT

## Resumen

Kanaria v1.0 LiteRT es la conversion no oficial a formato LiteRT/TFLite del modelo de reconocimiento automatico del habla Kanaria v1.0, desarrollado por Parakeet Inc. El modelo transcribe una unica locucion en japones de hasta 60 segundos de duracion y esta disenado para ejecutarse en dispositivo (on-device) con la libreria LiteRT de Google. La conversion la mantiene la comunidad litert-community a partir de los ficheros ONNX en float32 del modelo original, que cuenta con unos 262 millones de parametros.

Arquitectonicamente es un sistema RNN-T (transducer) con encoder, decoder y joiner, orientado a inferencia local en CPU. El encoder se ha dividido en nueve ficheros LiteRT (`front.tflite`, seis `stack*.tflite`, `lm.tflite` y `project.tflite`), mientras que el decoder y el joiner son dos modelos pequenos adicionales. La salida es texto japones generado mediante busqueda voraz (greedy search).

Es relevante ahora porque demuestra la viabilidad de llevar un ASR japones de calidad a entornos sin GPU y sin conexion, con una huella de memoria de unos 2,3 GB y la misma salida, caracter por caracter que el original, en pruebas con audio real. No obstante, la version LiteRT no reproduce el beam search del modelo original ni sus tasas de error se han medido de forma independiente, y el desplegable en Android requiere portar manualmente el preprocesado y la decodificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (encoder + decoder + joiner); encoder dividido en 9 ficheros LiteRT |
| Parametros totales | ~262 millones (modelo base Kanaria v1.0) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (ASR); audio de hasta 60 segundos por locucion |
| Tipos de cuantizacion | float32 en todos los ficheros LiteRT; el original ofrece encoder int8, no usado en esta conversion |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT/TFLite (11 ficheros) + `processor.npz` con constantes del encoder |

## Arquitectura y entrenamiento

Kanaria v1.0 es un modelo de reconocimiento del habla basado en RNN-T (recurrent neural network transducer), una arquitectura de tres componentes: encoder que procesa las caracteristicas acusticas, decoder de red de prediccion y joiner que combina ambos para emitir tokens. El modelo original se distribuye como ficheros ONNX float32 (262 millones de parametros) y proporciona tambien un encoder cuantizado a 8 bits, que LiteRT no utiliza: la conversion parte del encoder float32.

Kanaria se obtuvo por ajuste fino a partir de ReazonSpeech k2 v2 (licencia Apache 2.0) y parte de su encoder se inicializo desde ModernBERT-Ja-70M (licencia MIT). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. En la conversion LiteRT se realizaron tres cambios respecto al original: conversion de ONNX a LiteRT, division del encoder en nueve partes y anadido de una fila de ceros a la tabla de tokens de `decoder.tflite`. El preprocesado de audio y los pasos intermedios se ejecutan en NumPy, y la busqueda voraz replica el ejemplo Python del autor original. La decodificacion utiliza unicamente busqueda voraz; no se ha portado el beam search.

## Capacidades

- Transcripcion de voz a texto en japones para locuciones unicas de hasta 60 segundos.
- Inferencia completamente local y sin conexion (on-device) sobre CPU con LiteRT.
- Entrada WAV con muestras enteras o flotantes; convierte automaticamente frecuencias distintas de 16 kHz y estereo a mono.
- Salida de texto japones mediante busqueda voraz, con tablas de tokens identicas a las del original.
- Deteccion de silencio digital puro, que produce una linea vacia como salida.
- El preprocesado y postprocesado se exponen como codigo Python (`kanaria_litert.py`), no como operaciones LiteRT nativas.
- No soporta tool calling, agentes, vision, audio bidireccional ni otros idiomas distintos del japones.

## Casos de uso

- Transcripcion local de notas de voz: una aplicacion de escritorio o movil puede convertir grabaciones de hasta 60 segundos sin enviar audio a la nube, gracias a que el modelo cabe en unos 2,3 GB de memoria y funciona con CPU.
- Asistentes de voz en japones en dispositivos sin GPU: en entornos como portatiles Windows/Linux o moviles, el modelo se ejecuta con LiteRT en CPU y evita los costes de llamadas a APIs externas.
- Subtitulado offline de clips cortos: dividiendo el audio en locuciones de menos de 60 segundos, se pueden generar subtitulos en japones para contenido multimedia en una maquina personal.
- Sistemas de dictado para desarrolladores: integrado en editores o herramientas CLI, permite transcribir comandos y notas habladas en japones con una dependencia minima (`numpy`, `ai-edge-litert`, `huggingface_hub`).
- Prototipado e investigacion de ASR on-device: investigador que necesita comparar el rendimiento en CPU del modelo original frente a la conversion LiteRT sobre grabaciones de FLEURS, reutilizando `kanaria_litert.py` como referencia.
- Procesado por lotes en servidores sin GPU: para transcripciones cortas y embebidas en pipelines ligeros donde no se justifica un accelerador; el modelo se adapta a contenedores con solo CPU.
- Validacion de portabilidad de modelos ONNX a LiteRT: el repositorio sirve como ejemplo de conversion de un modello ASR grande a TFLite con division del encoder en partes, util para equipos que migran modelos a moviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han medido tasas de error (WER/CER) de la conversion LiteRT y que las tasas del modelo original no deben atribuirse a estos ficheros. Se proporcionan, sin embargo, datos de comparacion cualitativa:

- Ocho grabaciones del conjunto de prueba FLEURS (6,4 a 22,6 s) produjeron exactamente el mismo texto que el modelo original (ejemplo Python con encoder float32 y greedy search), caracter por caracter.
- Con una grabacion de 57 segundos, la salida difiere en unos pocos caracteres con respecto a la transcripcion de sus cuatro partes y no se comparo con el original.
- En un Pixel 11 Pro, los once ficheros LiteRT ejecutados en CPU con LiteRT 1.4.2 reprodujeron los 15 tokens de texto del original.
- Tiempos en Intel Core Ultra 9 386H con 4 hilos: entre 3,3 y 7,3 s por grabacion en la primera ejecucion (carga del modelo incluida) y entre 1,8 y 2,6 s en la segunda.
- Memoria pico: aproximadamente 2,3 GB para las ocho grabaciones y 2,7 GB para el audio de 57 segundos.

## Requisitos de hardware

- VRAM: solo CPU; no requiere GPU. Memoria RAM pico aproximada de 2,3 GB en inferencia normal y hasta 2,7 GB para audios de 57 segundos.
- GPU recomendadas: no aplica; el modelo esta pensado para CPU. En GPU (Pixel 11 Pro con LiteRT 1.4.2) el decoder no carga y la mayor parte del encoder no se ejecuta en GPU (solo entre 43 de 418 y 1030 operaciones segun el fichero).
- Compatibilidad en consumidor: ejecuta en CPU de portatiles y moviles; probado en Intel Core Ultra 9 386H y Pixel 11 Pro. No se ha probado en Mac, Windows, iPhone ni NPUs.
- Opciones de despliegue: LiteRT/AI Edge (`ai-edge-litert==2.5.0`) en Python; el script `kanaria_litert.py` es el unico cliente disponible. El preprocesado, pasos intermedios y greedy search corren en NumPy, por lo que la portabilidad a Android exige implementar esos pasos manualmente.
- Latencia y throughput: en CPU x86 con 4 hilos, 1,8 a 2,6 s por locucion de 6,4 a 22,6 s (segunda ejecucion, con carga del sistema); en el Pixel 11 Pro se valido la correccion de la salida, sin tiempo medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Kanaria v1.0 LiteRT | ~262 M | locucion de hasta 60 s | japones | Apache 2.0 | LiteRT/TFLite, CPU on-device |
| Kanaria v1.0 (original, Parakeet-Inc) | ~262 M | locucion de hasta 60 s | japones | Apache 2.0 | ONNX float32 + encoder int8; greedy y beam search |
| ReazonSpeech k2 v2 | no disponible en la informacion | no disponible | japones | Apache 2.0 | modelo base del que se parte el ajuste fino |
| ModernBERT-Ja-70M | ~70 M (encoder parcial) | no disponible | japones | MIT | componente del encoder original |

La conversion LiteRT mantiene el mismo modelo y licencia que Kanaria v1.0, pero pierde el beam search y la opcion de encoder int8/ONNX, y no mide WER propio. ReazonSpeech k2 y ModernBERT-Ja-70M se citan como base y componente de inicializacion, no como alternativas equivalentes de despliegue.

## Limitaciones y advertencias

- Usar CPU: en GPU el `decoder.tflite` no carga y la mayor parte del encoder no se ejecuta en GPU.
- Solo busqueda voraz; no se ha portado el beam search del original.
- No es el encoder por defecto del original: el ejemplo del autor usa por defecto el encoder int8; esta conversion usa el float32.
- Las tasas de error del modelo original no aplican a estos ficheros; no se han medido tasas propias.
- No hay codigo de aplicacion Android: el preprocesado, los pasos intermedios y el greedy search deben portarse desde `kanaria_litert.py`.
- No probado en audio en directo, Macs, Windows, iPhone, NPUs ni telefonos distintos del Pixel 11 Pro.
- Entrada limitada a locuciones de una sola voz de hasta 60 s en japones; un silencio digital puro devuelve linea vacia.
- Riesgo de alucinacion y errores del propio modelo original: la model card reconoce errores en las transcripciones de FLEURS, identicos en ambos formatos.
- Licencia Apache 2.0; se mantienen las licencias heredadas de ReazonSpeech k2 v2 (Apache 2.0) y ModernBERT-Ja-70M (MIT), que deben conservarse (`NOTICE`, `LICENSE-MIT-ModernBERT-Ja-70M.txt`).
- Conversion no oficial de la comunidad, no realizada por Parakeet Inc.; la velocidad de inferencia sigue en ajuste segun la model card.
- Los ficheros deben mantenerse juntos en una carpeta (1,05 GB).

## Enlaces

- https://huggingface.co/litert-community/Kanaria-v1.0-LiteRT
- https://huggingface.co/Parakeet-Inc/kanaria
- https://huggingface.co/Parakeet-Inc/kanaria/tree/3aa46a13011f357e7acb029e1ab0b4fa0986036a
- https://huggingface.co/reazon-research/reazonspeech-k2-v2
- https://huggingface.co/sbintuitions/modernbert-ja-70m
- https://huggingface.co/datasets/google/fleurs
- https://huggingface.co/litert-community/Kanaria-v1.0-LiteRT/blob/main/LICENSE
- https://huggingface.co/litert-community/Kanaria-v1.0-LiteRT/blob/main/NOTICE
- https://huggingface.co/litert-community/Kanaria-v1.0-LiteRT/blob/main/LICENSE-MIT-ModernBERT-Ja-70M.txt
