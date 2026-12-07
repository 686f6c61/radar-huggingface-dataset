# anira-project/nemotron-3-diarization

## Resumen

Nemotron 3 Diarization es un modelo de diarización de hablantes (identificación de quién habla y cuándo) desarrollado originalmente por NVIDIA. Esta ficha concreta, publicada por el proyecto anira-project, redistribuye el checkpoint de NVIDIA en formatos optimizados para inferencia en streaming: una exportación ONNX cuantizada a 4 bits, además de exportaciones a ExecuTorch y Core ML pensadas para ejecución en dispositivo (incluidos Mac con chip de Apple). El modelo es el motor de hablantes de los modelos fundacionales de anira, orientados a transcripción de voz.

La arquitectura subyacente es un Streaming Sortformer con caché de hablantes, capaz de etiquetar hasta 8 hablantes en flujo continuo. El procesamiento se realiza por fragmentos de audio de 90 ms, con un modo de baja latencia que puntúa 9 tramas del codificador y aplica 4 tramas de look-ahead. El estado de la conversación (caché de hablantes y cola FIFO) se mantiene fuera del modelo y el llamador debe realimentarlo en cada paso.

La relevancia de esta ficha reside en su enfoque de despliegue: ofrece alternativas ligeras y portables (ONNX q4, ExecuTorch, Core ML) frente al checkpoint original en transformers, con precisiones y latencias medidas. Está pensada para integrarse en pipelines de voz en tiempo real y en aplicaciones de dispositivo. El repositorio ocupa 1,3 GB y la licencia es OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Streaming Sortformer con caché de hablantes (clasificación de tramas de audio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | caché de hablantes de 192 tramas (128 de caché + 64 de FIFO) |
| Tipos de cuantizacion | 4 bits (ONNX q4); float32 (ExecuTorch y Core ML) |
| Idiomas soportados | no disponible (modelo acústico independiente del idioma) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | ONNX (model_q4.onnx + model_q4.onnx_data), ExecuTorch (.pte), Core ML (.mlpackage) |

## Arquitectura y entrenamiento

El modelo es un Streaming Sortformer, una variante de arquitectura orientada a diarización en flujo continuo. Procesa la entrada en fragmentos de 90 ms compuestos por 8 tramas mel cada uno, con una entrada de `input_features [1,104,128]` (104 tramas del codificador, 128 dimensiones mel). En modo de baja latencia puntúa 9 tramas del codificador y aplica 4 tramas de look-ahead. La salida son logits de hablante por trama (`logits [1,1640,8]`), con hasta 8 hablantes simultáneos.

El estado conversacional se gestiona fuera del modelo: el llamador mantiene una caché de hablantes y una cola FIFO (`cached_embeds [1,192,512]`, 128 + 64 tramas) que se realimentan en cada paso. El padding se coloca al principio para preservar las distancias rotatorias de las tramas reales y se anula antes de la convolución de sobremuestreo de 3 tramas de la cabeza, de modo que un paso con padding equivale a uno sin él. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Diarización de hablantes en streaming: etiqueta quién habla y cuándo, con soporte de hasta 8 hablantes.
- Detección de actividad de voz (pipeline declarado: voice-activity-detection).
- Inferencia de baja latencia por fragmentos de 90 ms con 4 tramas de look-ahead.
- Ejecución en dispositivo mediante exportaciones a ExecuTorch (CPU/XNNPACK y Core ML) y Core ML nativo.
- Gestión de estado externa: caché de hablantes y FIFO realimentadas por el llamador.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling ni agentes; es un modelo acústico especializado.

## Casos de uso

- Transcripción con etiquetado de hablantes: combinado con un motor de reconocimiento de voz, permite atribuir cada segmento transcrito a un hablante concreto en reuniones y entrevistas, gracias a la salida de logits por trama y a la caché de hablantes.
- Reuniones y actas automáticas: el modelo separa las intervenciones de hasta 8 participantes en flujo continuo, lo que facilita la generación de actas con atribución por persona.
- Atención al cliente y centros de llamadas: la diarización en streaming permite distinguir agente y cliente en tiempo real y calcular métricas de turnos de palabra y tiempos de respuesta.
- Aplicaciones móviles y de escritorio en dispositivo: las exportaciones a Core ML y ExecuTorch permiten ejecutar la diarización localmente en Mac, iOS y dispositivos compatibles sin enviar audio a la nube.
- Análisis de podcasts y medios: segmentación automática de voces para indexación, búsqueda por hablante y edición posterior.
- Investigación en lingüística y ciencias sociales: etiquetado sistemático de corpus de audio con múltiples hablantes para análisis de interacción y turnos de palabra.
- Sistemas de subtitulado en directo: la baja latencia por fragmentos de 90 ms y el look-ahead de 4 tramas permiten etiquetar hablantes con retardo acotado en emisiones en vivo.

## Benchmarks y rendimiento

La model card proporciona medidas de latencia y desviación respecto a transformers sobre una grabación de 25 s con varias voces (34 fragmentos), realimentando la caché de hablantes de cada formato:

| Formato | Precision | Por fragmento de 90 ms (Mac serie M) | Desviacion maxima de probabilidad de hablante respecto a transformers |
|---|---|---|---|
| ExecuTorch, CPU (XNNPACK) | float32 | 226 ms | 3,3e-6 |
| ExecuTorch, Core ML | float32 | 14 ms | 3,5e-6 |
| Core ML ML program (macOS 13, iOS 16) | float32 | 14 ms | 3,9e-6 |
| ONNX Runtime (q4 de este repositorio) | pesos de 4 bits | 190 ms | 3,0e-2 |

Según la model card, en CPU una caché de 192 tramas es más lenta que el tiempo real con todos los formatos medidos; Core ML se ejecuta en GPU y Neural Engine. No se han publicado resultados de benchmarks estándar de diarización (por ejemplo, DER) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,3 GB; la exportación ONNX q4 pesa aproximadamente 83 MB (model_q4.onnx_data de 82.768.000 bytes más el grafo de 359.731 bytes). Las exportaciones ExecuTorch y Core ML rondan los 397-399 MB en float32.
- GPU recomendadas: no se especifican modelos concretos; las medidas se realizaron en Mac con chip de la serie M (Core ML usa GPU y Neural Engine).
- Cabe en GPU de consumo: sí, dado el reducido tamaño de los artefactos, aunque no se detallan requisitos mínimos por modelo de GPU.
- Opciones de despliegue: ONNX Runtime (exportación q4), ExecuTorch 1.3.1 (CPU con XNNPACK y Core ML), Core ML nativo (.mlpackage), y el runtime de anira (anira-project/backends v2.4.0). También es posible usar el checkpoint original con transformers (`Nemotron3DiarizationForAudioFrameClassification`).
- Latencia y throughput: 14 ms por fragmento de 90 ms con Core ML; 190 ms con ONNX Runtime q4; 226 ms con ExecuTorch CPU. En CPU, la caché de 192 tramas no alcanza el tiempo real según la model card.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones de modelos alternativos de diarización (por ejemplo, variantes de pyannote o de NVIDIA NeMo) que permitan una comparación rigurosa. La comparación más directa disponible es con el checkpoint original de NVIDIA y con la exportación ONNX de onnx-community:

| Modelo | Formato | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|
| anira-project/nemotron-3-diarization | ONNX q4, ExecuTorch, Core ML | 4 bits / float32 | OpenMDW-1.1 | Hugging Face |
| nvidia/Nemotron-3-Diarization | checkpoint transformers | no disponible | OpenMDW-1.1 | Hugging Face |
| onnx-community/Nemotron-3-Diarization-ONNX | ONNX | no disponible | OpenMDW-1.1 | Hugging Face |

## Limitaciones y advertencias

- Es un modelo especializado en diarización y actividad de voz; no genera texto ni responde a instrucciones.
- El estado (caché de hablantes y FIFO) debe gestionarlo el llamador y realimentarse en cada paso; un uso incorrecto degrada la coherencia entre fragmentos.
- La exportación ONNX q4 presenta una desviación máxima de probabilidad de 3,0e-2 respecto a transformers, muy superior a la de las exportaciones float32 (del orden de 1e-6).
- En CPU, con caché de 192 tramas, el modelo es más lento que el tiempo real según las medidas de la model card; para streaming en tiempo real conviene Core ML o hardware con aceleración.
- No se documentan sesgos conocidos, cobertura de idiomas ni límites de número de hablantes más allá de los 8 soportados.
- La licencia OpenMDW-1.1 impone obligaciones de conservación de avisos de origen; debe revisarse antes de uso comercial.
- El modelo base es de NVIDIA y las exportaciones derivan de un checkpoint concreto (`f667ed7`); conviene fijar la revisión y verificar los SHA256 indicados al descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anira-project/nemotron-3-diarization
- Modelo base de NVIDIA: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Exportación ONNX de referencia: https://huggingface.co/onnx-community/Nemotron-3-Diarization-ONNX
- Repositorio de exportaciones: https://github.com/anira-project/models/tree/main/models/nemotron-diarization/export
- Proyecto anira: https://github.com/anira-project/anira
- Licencia OpenMDW-1.1: https://github.com/OpenMDW/OpenMDW
- Corpus LibriSpeech: https://www.openslr.org/12
