# funasr/fsmn-vad

## Resumen

FSMN-VAD es un modelo de deteccion de actividad de voz (VAD, voice activity detection) desarrollado por FunASR, el framework de reconocimiento de voz de ModelScope. Su funcion es identificar que fragmentos de una grabacion contienen voz humana antes de pasar el audio a un sistema de transcripcion, devolviendo los intervalos de habla en milisegundos. Esto permite segmentar grabaciones largas, eliminar silencios y reducir el coste computacional de los pipelines de ASR.

El modelo se basa en una arquitectura FSMN (Feedforward Sequential Memory Network), una red recurrente ligera disenada para procesar audio en tiempo real con un coste de computo muy bajo. Soporta tanto modo streaming como modo offline sobre audio de 16 kHz. Es un componente de infraestructura mas que un modelo generativo: no transcribe ni genera texto, solo localiza los tramos con voz.

Su relevancia practica radica en que se distribuye con licencia Apache 2.0, se ejecuta en CPU sin GPU y se integra de forma directa en el ecosistema FunASR (por ejemplo, como `vad_model` en el pipeline de Paraformer). El repositorio tiene un tamano practicamente nulo (0,0 GB segun Hugging Face), lo que confirma que se trata de un modelo compacto orientado a despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FSMN (Feedforward Sequential Memory Network) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en streaming o por segmentos; el pipeline permite limitar segmentos a 30 s con `max_single_segment_time`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (integrado en el repositorio de FunASR; tamano del repo 0,0 GB) |
| Frecuencia de muestreo | 16 kHz |
| Modos de operacion | Streaming y offline |
| Pipeline | voice-activity-detection |

## Arquitectura y entrenamiento

FSMN (Feedforward Sequential Memory Network) es una arquitectura recurrente de tipo feedforward que incorpora bloques de memoria secuencial para capturar dependencias temporales en el audio sin las limitaciones de una RNN clasica. Esta disenada especificamente para tareas de voz en tiempo real: baja latencia, bajo consumo de memoria y capacidad de operar en modo streaming.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO (no aplicables en un modelo discriminativo de VAD). Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio diseno FSMN y el soporte dual streaming/offline. La salida del modelo son pares de intervalos de habla en milisegundos; en la muestra incluida (`example/vad_example.wav`) se obtienen cuatro intervalos, el primero de ellos `[70, 26270]`.

## Capacidades

- Deteccion de actividad de voz (VAD) sobre audio de 16 kHz mono en formato WAV.
- Segmentacion de grabaciones largas en intervalos de habla expresados en milisegundos.
- Operacion en modo streaming (procesamiento en tiempo real) y en modo offline (procesamiento por lotes).
- Ejecucion en CPU sin necesidad de GPU.
- Integracion directa como modulo `vad_model` en pipelines de ASR de FunASR (por ejemplo, Paraformer).
- Control del tamano maximo de segmento mediante `vad_kwargs={"max_single_segment_time": 30000}` para limitar cada tramo a 30 segundos.
- Soporte de los idiomas zh y en segun la model card (aunque la tarea es acustica y no depende del idioma del texto).
- No realiza reconocimiento de voz, traduccion ni generacion de texto.

## Casos de uso

- Preprocesado de pipelines de transcripcion: insertar FSMN-VAD como primer paso para recortar silencios y musica antes de enviar el audio al modelo ASR, reduciendo el tiempo de inferencia y el consumo de recursos.
- Segmentacion de grabaciones largas: dividir reuniones, podcasts o llamadas de varias horas en tramos de habla de hasta 30 segundos para que el modelo de transcripcion no exceda su ventana de contexto.
- Deteccion de voz en tiempo real: usar el modo streaming para activar la grabacion o el envio de audio a un asistente de voz solo cuando hay habla, evitando procesar silencios.
- Filtrado de audio en centros de atencion al cliente: descartar llamadas o tramos sin voz antes de almacenarlos o transcribirlos, lo que reduce costes de almacenamiento y computo.
- Diarizacion y transcripcion con etiquetas de hablante: combinar FSMN-VAD con el pipeline de Paraformer (documentado en la model card) para obtener segmentos de voz que luego se asignan a hablantes.
- Sistemas de subtitulado y actas automaticas: detectar los tramos con voz para alinear subtitulos o generar marcas temporales en actas de reunion.
- Despliegue en dispositivos sin GPU: al ejecutarse en CPU y tener un repositorio de 0,0 GB, es adecuado para entornos embebidos, servidores sin acelerador o contenedores ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta disenado para ejecutarse en CPU (`device="cpu"` en el ejemplo oficial).
- GPU recomendadas: no disponibles ni necesarias; el ejemplo de la model card usa CPU.
- Cabe en consumer GPU: si, aunque no es necesario; puede ejecutarse en CPU.
- Opciones de despliegue: libreria `funasr` (con `AutoModel(model="funasr/fsmn-vad", hub="hf")`), PyTorch y TorchAudio; integracion como `vad_model` en pipelines de FunASR. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de VAD).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El modo streaming esta soportado, lo que indica latencia baja por diseno, pero no se publican cifras.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia de categoria, existen otros detectores de actividad de voz como Silero VAD o WebRTC VAD, pero no se dispone de datos comparativos verificados en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FSMN-VAD (funasr/fsmn-vad) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, libreria funasr |
| Alternativas (Silero VAD, WebRTC VAD) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al ser un detector acustico, su comportamiento puede variar segun el idioma, el acento y la calidad del audio.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos (clasificar ruido o musica como voz) y falsos negativos (no detectar voz debil o con ruido de fondo).
- Limitaciones de contexto o idioma: la model card declara soporte para zh y en; el rendimiento en otros idiomas no esta documentado. El audio debe ser de 16 kHz mono en formato WAV.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia.
- Caveats para produccion: es un componente de segmentacion, no un transcriptor; requiere combinarse con un modelo ASR. Para grabaciones largas conviene configurar `max_single_segment_time` (por ejemplo, 30000 ms) para evitar segmentos excesivamente largos. No se publican cifras de latencia ni throughput, por lo que el dimensionamiento debe validarse en el entorno de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/funasr/fsmn-vad
- FunASR en GitHub: https://github.com/modelscope/FunASR
- Guia de implementacion de VAD en streaming: https://www.funasr.com/en/docs/streaming-vad.html
- Pipeline completo de Paraformer: https://huggingface.co/funasr/paraformer-zh#transcribe-with-speaker-labels
