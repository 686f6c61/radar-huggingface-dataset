# diarizeapp/nemotron-3-diarization-onnx-qnn

## Resumen

Nemotron-3-Diarization en formato ONNX QNN es una compilación precompilada del modelo de diarización de hablantes de NVIDIA, empaquetada por el usuario `diarizeapp` para ejecutarse sobre la NPU Hexagon (HTP v73) de los SoC Snapdragon X Elite. El modelo original de NVIDIA resuelve el problema de la diarización de hablantes, es decir, determinar quién habla y cuándo en una señal de audio, y esta variante lo adapta para inferencia acelerada en hardware de PC con arquitectura ARM de Qualcomm.

El repositorio no contiene los pesos portables, sino un binario de contexto QNN (`EPContext`) junto con un wrapper ONNX que lo invoca. La entrada es una ventana de audio mono a 16 kHz de 10 segundos y la salida son probabilidades por hablante a resolución de 10 ms por frame, con hasta 8 canales de hablante. Se trata del núcleo offline sin estado (sin AOSC ni FIFO), por lo que la identidad de hablantes entre ventanas debe emparejarse en el código del llamante.

Es relevante porque demuestra la viabilidad de ejecutar diarización de hablantes en la NPU integrada de portátiles Snapdragon X Elite con una latencia medida de 23,6 ms por ventana de 10 s de audio, lo que habilita transcripción y análisis de reuniones en tiempo real sin depender de GPU dedicada ni de la nube. El repositorio es pequeño (0,2 GB) y la licencia es openmdw-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sortformer (diarizacion de hablantes basada en transformer, segun tags); empaquetado ONNX con contexto QNN (EPContext) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 10,0 s (160 000 muestras a 16 kHz); 1008 frames de salida a 10 ms |
| Tipos de cuantizacion | no disponible (build QNN precompilado; pesos portables en repo separado) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma en principio, no confirmado) |
| Licencia | openmdw-1.1 |
| Formato de pesos | ONNX (`diarizer_qnn_ctx.onnx`) + binario de contexto QNN (`*_qnn.bin`) |

## Arquitectura y entrenamiento

El modelo base es `nvidia/Nemotron-3-Diarization`, etiquetado como Sortformer, una familia de arquitecturas de diarización de hablantes basada en transformer que produce directamente matrices de actividad por hablante en lugar de depender de un pipeline de segmentación y clustering. Esta variante concreta no reentrena el modelo: compila el grafo para la NPU Hexagon HTP v73 (SoC model 60) mediante QAIRT 2.53.0.261127142438, onnxruntime 1.32.0 y onnxruntime-qnn 2.9.0, generando un binario de contexto que se carga desde un wrapper ONNX.

La interfaz es estricta: entrada `input_signal` con forma `[1, 160000]` en float32 (PCM mono a 16 kHz), salida `speaker_probs` con forma `[1, 1008, 8]`. Cada frame de salida equivale a 10 ms, por lo que deben conservarse los primeros `floor(samples/160)` frames (1000 para una ventana completa) y aplicarse un umbral sobre las probabilidades sigmoideas (0,5 típico). Los canales se ordenan por orden de aparición del hablante dentro de la ventana, y al ser el núcleo offline sin estado, el emparejamiento de identidades entre ventanas corre a cargo del llamante. El wrapper no ejecuta ningún nodo en CPU (0 nodos en el CPU EP), aunque el fallback de CPU debe permanecer activado si en el futuro se introducen nodos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o ajuste por preferencias; esos datos corresponden a la model card del modelo original de NVIDIA, no incluida en la información proporcionada.

## Capacidades

- Diarización de hablantes: identifica hasta 8 hablantes simultáneos por ventana mediante probabilidades por frame.
- Detección de actividad de voz (VAD): la etiqueta de pipeline del repositorio es `voice-activity-detection`.
- Procesamiento de audio mono a 16 kHz en ventanas de 10 s con resolución temporal de 10 ms.
- Inferencia acelerada en NPU Hexagon HTP v73 de Snapdragon X Elite, con 0 nodos en CPU.
- Núcleo offline sin estado: apto para procesamiento por lotes o streaming con lógica de stitching externa.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo de audio, no un LLM.
- Capacidades multilingües: no disponible (no se documenta dependencia de idioma).
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Transcripción de reuniones con etiquetado de hablantes: el modelo genera probabilidades por hablante cada 10 ms sobre ventanas de 10 s, que un ASR puede combinar para atribuir cada segmento de texto a su interlocutor; encaja en portátiles Snapdragon X Elite sin GPU dedicada.
- Actas automáticas en local: al ejecutarse en la NPU integrada con 23,6 ms por ventana, permite procesar audio en tiempo real manteniendo los datos en el dispositivo, sin subir grabaciones a la nube.
- Análisis de llamadas de atención al cliente: la salida `[1, 1008, 8]` permite separar agente y cliente y medir tiempos de habla, solapamientos y turnos; útil para métricas de calidad sin infraestructura de GPU.
- Subtitulado en directo con identificación de interlocutor: integrado en un pipeline de captura de micrófono, el modelo marca quién habla en cada frame de 10 ms, lo que permite colorear o etiquetar subtítulos en aplicaciones de accesibilidad.
- Investigación en lingüística conversacional: el formato ONNX portable y el binario QNN permiten comparar el comportamiento del mismo modelo en CPU y NPU (coseno 0,99987 frente a CPU) para estudiar el impacto de la cuantización en la precisión de la diarización.
- Prototipado de aplicaciones de voz en Windows on ARM: al registrarse como plugin EP de `onnxruntime-qnn`, se puede abrir el wrapper directamente desde C# o Python y validar la viabilidad de la diarización en el NPU antes de invertir en hardware dedicado.
- Filtrado de audio para asistentes: la detección de actividad de voz y la separación por hablante permiten activar el asistente solo cuando habla el usuario designado, reduciendo falsos positivos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Latencia por ventana de 10 s | 23,6 ms (medido en Snapdragon X Elite, HTP v73) |
| Similitud coseno frente a CPU | 0,9998709360758463 |
| Nodos ejecutados en CPU dentro del wrapper | 0 |
| Resolucion de salida | 10 ms por frame, 1008 frames, 8 canales |

No se han publicado resultados de benchmarks de diarización (DER, WER de atribución) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon HTP v73, SoC model 60 (Snapdragon X Elite). El binario está ligado a la versión de QAIRT y a la arquitectura HTP indicadas.
- No requiere GPU dedicada; la inferencia se ejecuta íntegramente en la NPU.
- VRAM estimada: no aplica; el modelo reside en memoria compartida del SoC. Tamaño del repositorio: 0,2 GB.
- Software: `onnxruntime-qnn` 2.9.0 (plugin EP), onnxruntime 1.32.0, QAIRT 2.53.0.261127142438.
- Despliegue: registrar el plugin EP de `onnxruntime-qnn`, seleccionar el dispositivo `OrtEpDevice` de la NPU y abrir `diarizer_qnn_ctx.onnx`. No se deben pasar `soc_model` ni `htp_arch` en tiempo de ejecución.
- Para otros dispositivos o versiones de SDK es necesario recompilar con `nemotron_pipeline.py`.
- Alternativa portable: pesos ONNX en `diarizeapp/nemotron-3-diarization-onnx`, ejecutables en CPU o GPU mediante onnxruntime estándar.
- Throughput estimado: aproximadamente 424 ventanas de 10 s por segundo de cómputo puro (1/0,0236 s), muy por encima del tiempo real; el rendimiento real dependerá del pipeline de captura y del stitching entre ventanas.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| diarizeapp/nemotron-3-diarization-onnx-qnn | Sortformer, ONNX QNN para NPU Snapdragon | 10 s por ventana | openmdw-1.1 | Hugging Face |
| diarizeapp/nemotron-3-diarization-onnx | Sortformer, ONNX portable | 10 s por ventana | openmdw-1.1 | Hugging Face |
| nvidia/Nemotron-3-Diarization | Sortformer original | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas como pyannote o NeMo Diarization en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El binario QNN está ligado a la versión de QAIRT y a la arquitectura HTP v73 (SoC model 60); no es portable a otros dispositivos sin recompilación.
- El núcleo es offline y sin estado: no mantiene identidad de hablantes entre ventanas, por lo que el llamante debe implementar el stitching (emparejamiento) de identidades.
- Los canales se ordenan por orden de aparición dentro de la ventana, no por identidad global, lo que puede producir cambios de etiqueta entre ventanas.
- Ventana fija de 10 s: audios más largos requieren segmentación y lógica de unión; ventanas incompletas deben truncarse a `floor(samples/160)` frames.
- Umbral de decisión fijado por el usuario (0,5 típico); un umbral inadecuado degrada la precisión de la diarización.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí puede producir falsos positivos de actividad de voz en audio con ruido o música.
- Sesgos conocidos: no documentados; el rendimiento puede degradarse con acentos, solapamientos fuertes o más de 8 hablantes simultáneos.
- Licencia openmdw-1.1: el autor recomienda verificar los términos contra el modelo upstream de NVIDIA antes de uso comercial.
- Al no ejecutarse nodos en CPU en el wrapper, el fallback del CPU EP debe permanecer activado por si se modifica el grafo.
- No se documentan idiomas soportados ni métricas de calidad (DER) en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/diarizeapp/nemotron-3-diarization-onnx-qnn
- Pesos ONNX portables: https://huggingface.co/diarizeapp/nemotron-3-diarization-onnx
- Modelo base de NVIDIA: https://huggingface.co/nvidia/Nemotron-3-Diarization
