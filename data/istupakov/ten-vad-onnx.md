# istupakov/ten-vad-onnx

## Resumen

ten-vad-onnx es una conversión al formato ONNX del detector de actividad de voz (VAD) TEN VAD, desarrollado originalmente por el framework TEN (TEN-framework). El autor de esta conversión es istupakov, creador del ecosistema onnx-asr, y su objetivo es proporcionar un VAD ligero y ejecutable en CPU mediante ONNX Runtime para integrarse en pipelines de reconocimiento automático del habla (ASR) basados en onnx-asr.

El modelo resuelve el problema de segmentar audio en intervalos de voz y silencio antes de pasarlo a un motor ASR, lo que reduce el coste computacional y mejora la precisión al evitar procesar segmentos sin habla. Procesa audio a 16 kHz en pasos de 16 ms y soporta tanto streaming como procesamiento por lotes, con estados recurrentes independientes por grabación y por llamada.

La relevancia de esta versión radica en su formato ONNX, que permite desplegarlo sin dependencias de frameworks de deep learning pesados, y en su integración directa con onnx-asr para encadenar VAD y reconocimiento (por ejemplo, con Parakeet TDT 0.6B v3). Es una pieza de infraestructura más que un modelo generativo: no produce texto, sino marcas temporales de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente para deteccion de actividad de voz (VAD), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa audio en pasos de 16 ms con estado recurrente |
| Tipos de cuantizacion | no disponible (el repo incluye el modelo base quantized, pero no se detalla el esquema) |
| Idiomas soportados | no disponible (independiente del idioma; opera sobre senal acustica) |
| Licencia | ten-vad-license (other) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es una red recurrente de deteccion de actividad de voz. La version ONNX incorpora dentro del propio grafo la normalizacion de caracteristicas y la actualizacion de contexto de tres tramas, de modo que el consumidor solo aporta audio a 16 kHz en bloques de 16 ms. Los estados recurrentes se mantienen independientes para cada grabacion y para cada llamada, lo que permite procesar varias secuencias en paralelo sin contaminacion de estado.

Un detalle tecnico relevante es que el pitch (tono fundamental) se fija a cero antes de la normalizacion, siguiendo el comportamiento de sherpa-onnx. Esto implica que los resultados pueden diferir de la implementacion original de TEN. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; estos datos pertenecen al modelo original TEN-framework/ten-vad y no se detallan en la model card de esta conversion.

## Capacidades

- Deteccion de actividad de voz sobre audio a 16 kHz con resolucion temporal de 16 ms.
- Segmentacion en intervalos de inicio y fin de voz (`vad.segment("audio.wav")`).
- Modo streaming (procesamiento incremental) y modo batch (procesamiento por lotes).
- Integracion con onnx-asr para encadenar VAD y ASR mediante `with_vad(vad)`.
- Estados recurrentes aislados por grabacion y por llamada, apto para procesamiento concurrente.
- Ejecutable en CPU mediante ONNX Runtime, sin GPU.
- Independiente del idioma en la practica, al operar sobre caracteristicas acusticas.

## Casos de uso

- Preprocesado de pipelines ASR: usar el VAD para recortar silencios antes de pasar el audio a un modelo de reconocimiento como Parakeet TDT, reduciendo el coste de inferencia y evitando alucinaciones del ASR en tramos sin habla.
- Transcripcion de reuniones y llamadas: segmentar grabaciones largas en turnos de voz para procesarlos por separado, con estados independientes por grabacion que permiten paralelizar.
- Deteccion de turnos en agentes conversacionales: en un sistema de voz en tiempo real, el VAD en modo streaming permite saber cuando el usuario empieza y termina de hablar, habilitando la interrupcion (barge-in).
- Filtrado de audio en centros de contacto: descartar automaticamente llamadas o tramos sin voz antes de almacenarlos o analizarlos, ahorrando espacio y coste de procesamiento.
- Subtitulado y transcripcion en tiempo real: alimentar un pipeline de streaming que combine VAD y ASR para generar subtitulos con marcas temporales precisas (16 ms de resolucion).
- Analisis de calidad de audio y datasets: detectar proporciones de voz y silencio en corpus de audio para limpieza y curacion de datos de entrenamiento.
- Sistemas embebidos y edge: al ejecutarse en CPU via ONNX Runtime, puede desplegarse en dispositivos sin GPU para activacion por voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse con ONNX Runtime en CPU, por lo que no requiere VRAM.
- GPU: no es necesaria; puede ejecutarse en GPU si se configura el proveedor de ejecucion de ONNX Runtime, pero no se documenta rendimiento.
- Cabe en cualquier equipo consumer, incluidos portatiles y dispositivos embebidos, al ser un VAD ligero.
- Despliegue: onnx-asr (`pip install "onnx-asr[cpu,hub]"`), ONNX Runtime; compatible con pipelines de sherpa-onnx en cuanto a comportamiento de normalizacion.
- Latencia: procesa en pasos de 16 ms, lo que fija la granularidad temporal de deteccion; el throughput concreto no esta documentado.
- Memoria: no disponible (el tamano del repo figura como 0.0 GB en la informacion, sin detalle de pesos).

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Paso temporal | Licencia | Notas |
|---|---|---|---|---|---|
| ten-vad-onnx (este) | VAD | ONNX | 16 ms | ten-vad-license | Conversion de TEN VAD para onnx-asr, CPU |
| TEN-framework/ten-vad | VAD | Original (framework TEN) | 16 ms | ten-vad-license | Implementacion original; resultados pueden diferir |
| Silero VAD | VAD | ONNX / PyTorch | ~32 ms | MIT (segun su repo) | Alternativa muy extendida, ligera, multilingue |
| WebRTC VAD | VAD | C / bindings | 10/20/30 ms | BSD | Clasico, muy ligero, basado en reglas |

La comparativa se limita a caracteristicas observables; no se dispone de datos de rendimiento comparativo (ROC, precision/recall) en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados pueden diferir de la implementacion original de TEN porque el pitch se fija a cero antes de la normalizacion (comportamiento heredado de sherpa-onnx).
- No se documentan sesgos especificos, pero al ser un VAD acustico puede comportarse peor en condiciones de ruido intenso, audio musical o voces muy alejadas del microfono.
- No es un modelo generativo: no transcribe ni entiende contenido, solo detecta voz; el riesgo de alucinacion no aplica al VAD, pero si al ASR que se encadene despues.
- La licencia es `ten-vad-license` (other): es imprescindible revisar el fichero LICENSE antes de uso comercial, ya que no es una licencia permisiva estandar.
- El repo figura con 0 descargas y 0 likes y un tamano de 0.0 GB en la informacion, lo que sugiere que los metadatos pueden estar incompletos; conviene verificar los ficheros reales.
- No se detalla el esquema de cuantizacion ni el numero de parametros, lo que dificulta estimar consumo de memoria con precision.
- La resolucion temporal de 16 ms puede ser insuficiente para aplicaciones que requieran deteccion sub-10 ms.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/istupakov/ten-vad-onnx
- Modelo base original: https://huggingface.co/TEN-framework/ten-vad
- Repositorio TEN VAD: https://github.com/TEN-framework/ten-vad
- onnx-asr (repositorio): https://github.com/istupakov/onnx-asr
