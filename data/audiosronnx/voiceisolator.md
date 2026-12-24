# AudioSRonnx/voiceisolator

## Resumen

Voiceisolator es un paquete de grafos ONNX publicados por AudioSRonnx que implementa el modelo de aislamiento de voz de Scicom (Zolkepli, *The Voice on the Line*, arXiv:2610.35272) para el motor `voiceisolator` de la libreria audiosronnx. El modelo resuelve un problema de extraccion de hablante objetivo (*target-speaker extraction*): conserva una sola voz y elimina el resto de voces y el ruido de fondo, trabajando a 16 kHz de entrada y salida en modo causal y en streaming con 10 ms de latencia.

La relevancia practica del paquete es que ofrece dos escalas del mismo modelo con licencia Apache-2.0: una version de CPU de 22 M de parametros (grafo de paso de 85 MB, o 25 MB en int8) y una version de GPU de 555 M de parametros (2,2 GB en `step.onnx.data`), ambas con variantes de compuerta de presencia (*agent*) y con un codificador de hablante (`enroll.onnx`) que permite fijar la voz a conservar mediante un clip de enrolamiento o tomando automaticamente los 3 s mas fuertes de la entrada.

El repositorio ocupa 4,7 GB e incluye las cuatro carpetas de CPU (sin modificar respecto al upstream, revision `1dfac59`) y las dos de GPU (exportadas desde la revision `d41d6d8` con `conversion/export_voiceisolator.py`), junto con la evidencia de paridad numerica frente a las implementaciones PyTorch de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de aislamiento de voz en streaming (grafo ONNX causal); la variante `large/` incorpora WavLM-Large modificado para ser causal |
| Parametros totales | 22 M (CPU) / 555 M (GPU `large/`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No aplica como contexto textual; anillos de atencion de 10 s en el estado de streaming |
| Tipos de cuantizacion | float32 (grafo base) e int8 (carpetas `int8/` y `agent/int8/`) |
| Idiomas soportados | no disponible (el procesamiento es acustico, independiente del idioma; no se declaran idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`step.onnx`, `step.onnx.data`, `enroll.onnx`) con `config.json` por carpeta |

## Arquitectura y entrenamiento

El modelo es una red de extraccion de hablante objetivo que opera sobre el espectro STFT: cada carpeta contiene un `step.onnx` que representa un unico paso de streaming y que recibe el STFT de los fotogramas nuevos junto con todo el estado del flujo, devolviendo el espectro enmascarado y el estado siguiente. El runtime de audiosronnx conserva en NumPy el STFT, el *overlap-add* y los anillos de atencion. La variante CPU usa grafos de 85 MB (25 MB en int8); la variante GPU de 555 M procesa pasos de 50 fotogramas fijos (0,5 s) y anade WavLM-Large hecho causal, con un grafo de paso de 2,2 GB.

Los detalles de entrenamiento (numero de tokens o horas de audio, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card solo documenta la paridad numerica de las exportaciones: error absoluto maximo de 0,0 para los grafos de CPU frente a `voice_isolator/onnx_stream.py` (22 s), de 7,5e-8 para `large/` frente a `stream_step` de PyTorch en float32 (14 s) y de 1,2e-7 para `large/agent/` con la compuerta activada y desactivada; las ejecuciones de 14 s superan el punto en el que los anillos de atencion de 10 s dan la vuelta.

## Capacidades

- Aislamiento de una unica voz en audio: extraccion de hablante objetivo eliminando otras voces y ruido.
- Enrolamiento de hablante: seleccion de la voz a conservar mediante un vector extraido de un clip de referencia (`enroll.onnx`, parametro `enrollment`).
- Seleccion automatica del hablante: si no se aporta enrolamiento, usa los 3 s mas fuertes de la entrada como referencia.
- Procesamiento causal y en streaming con 10 ms de latencia y salida a 16 kHz.
- Compuerta de presencia (*agent*): variantes `agent/` y `agent/int8/` que actuan como detector de presencia de voz.
- Audio a audio: la entrada y la salida son audio (pipeline `audio-to-audio`).
- No se declaran capacidades de texto, codigo, vision, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Limpieza de llamadas grabadas: el modelo aisla la voz del interlocutor principal en grabaciones de telefonia o VoIP, eliminando ruido de fondo y voces secundarias, gracias a los 10 ms de latencia y a la salida fija de 16 kHz.
- Front-end de sistemas de reconocimiento automatico del habla: ejecutar el aislamiento antes del ASR reduce la tasa de error en entornos ruidosos; la version CPU de 22 M puede correr en el mismo servidor que el transcriptor.
- Reuniones y transcripcion de multiples participantes: con un clip de enrolamiento por participante, se generan pistas limpias separadas para cada voz en lugar de una mezcla, lo que permite diarizacion asistida.
- Asistentes de voz en tiempo real: la causalidad y los 10 ms de procesamiento permiten insertar el aislamiento en la cadena de captura de microfono sin introducir latencia perceptible.
- Filtrado de audio para contenidos: limpieza de entrevistas, podcast o material de archivo donde el hablante objetivo aparece mezclado con ambiente y otras voces.
- Deteccion de presencia de voz: las variantes `agent/` funcionan como compuerta que decide si hay voz relevante antes de activar etapas posteriores como grabacion, transcripcion o control por voz.
- Despliegue en dispositivos sin GPU: la variante int8 (25 MB) es desplegable en entornos embebidos o CPUs modestas via ONNX Runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos de la model card son las medidas de paridad frente a los grafos de referencia (error absoluto maximo de 0,0 en CPU, 7,5e-8 y 1,2e-7 en `large/`).

## Requisitos de hardware

- CPU: version de 22 M con grafo de paso de 85 MB; la variante int8 ocupa 25 MB. Suficiente para inferencia en tiempo real en CPUs actuales.
- GPU: version `large/` de 555 M con 2,2 GB de `step.onnx.data`; requiere una GPU con al menos ~3-4 GB de VRAM disponibles (estimacion a partir del tamano de los pesos, no declarada por el autor).
- GPU consumer: la version `large/` es compatible con tarjetas como RTX 3060 12 GB, RTX 4070 o RTX 4090; no se indica compatibilidad con tarjetas de menos de 4 GB.
- Despliegue: ONNX Runtime a traves de la libreria `audiosronnx` (`load_denoise("voiceisolator")`, con opciones `model="agent"`, `quantized=True`, `model="large"`, `enrollment="me.wav"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia: 10 ms en streaming declarados por el autor. Throughput estimado no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Streaming causal | Licencia | Disponibilidad |
|---|---|---|---|---|
| AudioSRonnx/voiceisolator (CPU) | 22 M | Si, 10 ms | Apache-2.0 | Hugging Face, 217 descargas |
| AudioSRonnx/voiceisolator (large) | 555 M | Si, 10 ms | Apache-2.0 | Hugging Face |
| Scicom-intl/voice-isolator-cpu | 22 M | Si | Apache-2.0 | Hugging Face (origen del grafo CPU) |
| Scicom-intl/voice-isolator | 555 M | Si | Apache-2.0 | Hugging Face (origen del grafo GPU) |

No se dispone de datos de rendimiento de otros aislanadores de voz para establecer una comparativa cuantitativa; los modelos de referencia del propio paquete son los repositorios upstream de Scicom.

## Limitaciones y advertencias

- Riesgo de artefactos o residuos de voz no objetivo: al enmascarar el espectro, las voces muy solapadas con la objetivo pueden quedar parcialmente atenuadas o filtradas.
- La seleccion automatica del hablante usa los 3 s mas fuertes de la entrada; si la voz dominante no es la que interesa, hay que aportar enrolamiento explicito.
- El estado de streaming incluye anillos de atencion de 10 s, por lo que el comportamiento en audio continuo largo esta regido por ese limite de memoria, no por un contexto ilimitado.
- No se declaran idiomas ni evaluaciones multilingues: no hay garantia documentada de rendimiento uniforme entre idiomas.
- Los datos de entrenamiento no estan disponibles, por lo que no se puede evaluar el sesgo de los datasets subyacentes ni el dominio acustico cubierto.
- Las cifras de memoria y compatibilidad de GPU son estimaciones derivadas del tamano de los grafos, no declaradas por el autor.
- Los modelos `large/` exigen procesar exactamente 50 fotogramas (0,5 s) por paso, lo que condiciona el diseno del pipeline de captura.
- Uso comercial permitido por Apache-2.0, pero deben conservarse las atribuciones y textos de licencia de los repositorios upstream de Scicom.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AudioSRonnx/voiceisolator
- Paper: https://arxiv.org/abs/2610.35272
- Libreria audiosronnx: https://github.com/TigreGotico/audiosronnx
- Modelo CPU upstream: https://huggingface.co/Scicom-intl/voice-isolator-cpu
- Modelo GPU upstream: https://huggingface.co/Scicom-intl/voice-isolator
