# JusperLee/Falcon-LRS2

## Resumen

Falcon-LRS2 es un modelo de extraccion de hablante objetivo (target-speaker extraction, TSE) que combina informacion audiovisual: a partir de una mezcla de audio mono y de un video sincronizado de la boca del hablante objetivo, aísla la voz de ese hablante del resto de fuentes sonoras. Lo desarrolla el autor JusperLee y se publica en Hugging Face bajo licencia Apache 2.0. El checkpoint se ha afinado sobre el conjunto LRS2-2Mix, un corpus audiovisual en ingles derivado de LRS2 con mezclas de dos hablantes.

Tecnicamente, el modelo empareja una red de audio (`FalconSpeakerContrastive`) con un codificador visual congelado (`FRCNNVideoModel`), de modo que las pistas visuales de la boca guian la separacion de la fuente sonora. La entrada de audio es un WAV mono a 16 kHz procesado en ventanas de dos segundos (32 000 muestras) y la entrada visual son recortes de boca en escala de grises de 96 x 96 pixeles a 25 fps (50 fotogramas por ventana).

Es relevante para tareas de separacion de voz guiada por video, como el procesamiento de reuniones grabadas, doblaje o transcripcion selectiva. Conviene senalar que, segun la propia model card, el checkpoint se afino con datos que se solapan con las particiones de validacion y test originales, por lo que las metricas sobre esas particiones no constituyen una evaluacion de generalizacion fuera de muestra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de audio `FalconSpeakerContrastive` + codificador visual congelado `FRCNNVideoModel` (fusion audio-visual) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de inferencia de 2 segundos (32 000 muestras a 16 kHz; 50 fotogramas de video) |
| Tipos de cuantizacion | no disponible (pesos en `.pt` de PyTorch) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) + `config.yaml` |

## Arquitectura y entrenamiento

Falcon-LRS2 es un sistema de separacion de fuentes audiovisual. La rama de audio es la red `FalconSpeakerContrastive`, que aprende representaciones contrastivas del hablante objetivo; la rama visual es un `FRCNNVideoModel` congelado que extrae caracteristicas de los recortes de boca. La combinacion de ambas modalidades permite desambiguar al hablante objetivo dentro de una mezcla mono, algo que un sistema puramente acustico no puede resolver cuando las voces se solapan.

El checkpoint se ha afinado sobre LRS2-2Mix. Segun la model card, el conjunto de afinado incluyo fuentes de las particiones de entrenamiento, validacion y test originales de LRS2-2Mix, y el entrenamiento re-mezclaba dinamicamente enunciados de ese pool. Esto implica que las particiones de validacion y test originales se solapan con los datos de afinado, por lo que las puntuaciones sobre ellas no demuestran generalizacion a datos no vistos. No se detalla en la informacion disponible el numero de tokens, horas de audio ni la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no procede en una tarea de separacion de fuentes).

## Capacidades

- Extraccion de hablante objetivo a partir de audio mono y video sincronizado de la boca del hablante.
- Separacion de mezclas de dos hablantes (LRS2-2Mix) guiada por pista visual.
- Procesamiento por ventanas de 2 segundos con audio a 16 kHz y video a 25 fps.
- Entrada visual en formato de recortes de boca en escala de grises de 96 x 96 pixeles.
- Salida de audio con la voz del hablante objetivo (pipeline `audio-to-audio`).
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue: limitada al ingles segun la model card.
- No dispone de modo de razonamiento (thinking), vision general, audio generativo ni otras capacidades fuera de la separacion audiovisual.

## Casos de uso

- Limpieza de grabaciones de reuniones: dado un video de la reunion y el audio mezclado, se extrae la voz de un participante concreto usando sus recortes de boca, util para generar transcripciones por hablante o actas.
- Postproduccion de video y doblaje: aislar la voz de un actor en una escena con ruido de fondo o voces superpuestas para regrabar o mezclar de nuevo.
- Transcripcion selectiva: alimentar un sistema ASR con la voz aislada del hablante objetivo para mejorar la precision en entornos con multiples voces.
- Analisis forense de audio: separar la voz de una persona identificada en el video del resto de fuentes presentes en la grabacion.
- Datasets de entrenamiento: generar pares limpios de voz objetivo a partir de material audiovisual para entrenar otros modelos de separacion o de reconocimiento de hablante.
- Accesibilidad: aislar la voz de un interlocutor concreto en grabaciones para personas con dificultades auditivas o para subtitulado selectivo.
- Investigacion en separacion audiovisual: servir como checkpoint de referencia para comparar arquitecturas de fusion audio-visual en tareas TSE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas (SI-SNR, SDR, etc.) y advierte que las particiones de validacion y test originales se solapan con los datos de afinado, por lo que cualquier puntuacion sobre ellas no seria representativa de generalizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del repo es 0.0 GB y no se especifica el numero de parametros).
- GPU recomendadas: no disponible; el ejemplo de la model card carga el runtime en CPU (`runtime.load("cpu")`).
- Compatibilidad con GPU de consumo: no confirmada; al no conocerse el tamano del modelo no se puede garantizar que quepa en una RTX 4090 u otras GPU consumer.
- Opciones de despliegue: runtime propio `FalconRuntime` del repositorio Falcon (`falcon_runtime`), con CLI `infer_file.py`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa con otras alternativas de separacion audiovisual de hablante objetivo.

## Limitaciones y advertencias

- Solapamiento de datos: el checkpoint se afino con fuentes de las particiones de validacion y test originales de LRS2-2Mix; las metricas sobre esas particiones no miden generalizacion fuera de muestra.
- Idioma: solo se declara soporte para ingles.
- Dependencia de video: requiere recortes de boca sincronizados y alineados con el hablante objetivo; sin video de calidad el rendimiento puede degradarse.
- Formato de entrada estricto: audio mono a 16 kHz y recortes de 96 x 96 en escala de grises a 25 fps, almacenados como `mouth.npy` con valores en `[0, 255]`.
- Ventana corta: la inferencia se plantea en ventanas de 2 segundos, lo que puede afectar a la coherencia en grabaciones largas.
- Riesgo de confusion entre hablantes cuando las voces son similares o el video no esta bien alineado.
- Sesgos: no documentados en la informacion disponible; al entrenarse sobre LRS2 (corpus en ingles de retransmisiones) puede heredar sesgos de ese dominio.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del repositorio Falcon y de los datos LRS2 subyacentes.
- Tamano del repo de 0.0 GB y cero descargas: el checkpoint es muy reciente y no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JusperLee/Falcon-LRS2
- Repositorio de codigo Falcon: https://github.com/JusperLee/Falcon
- Paper: https://arxiv.org/abs/2610.32749
- Licencia Apache 2.0 del repositorio: https://github.com/JusperLee/Falcon/blob/main/LICENSE
