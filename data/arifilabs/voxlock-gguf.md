# ArifiLabs/VoxLock-GGUF

## Resumen

VoxLock-GGUF es la version cuantizada en formato GGUF del modelo VoxLock (originalmente `TSE_BSRNN`, desarrollado por arbazsiddiqui), una red neuronal recurrente con band-split causal de 24 ms disenada para extraccion de hablante objetivo (target-speaker extraction, TSE). Su funcion es aislar una voz concreta, previamente enrolada mediante una referencia de audio, cuando hay otras voces, television o audio de fondo compitiendo en la misma grabacion. El modelo original tiene 23.482.650 parametros y se distribuye bajo licencia Apache-2.0.

La aportacion de ArifiLabs en este repositorio es el empaquetado en GGUF (variantes F16 y Q8_0) junto con un runtime nativo en C++20 integrado en el proyecto `llama-voice.cpp`. El objetivo es ejecutar la separacion de voz enteramente en CPU, sin VRAM de GPU, con velocidades de 3,63x a 4,13x en tiempo real y una mejora de +10,8 dB en SI-SDR. Ademas, se integra con el modo `--wake-voxlock auto` para que los turnos de un solo hablante no paguen sobrecoste computacional.

Es relevante ahora porque demuestra que un modelo de separacion de voz orientado a produccion puede desplegarse en entornos sin GPU (dispositivos embebidos, portatiles, servidores ligeros) con un binario C++ y pesos de apenas 27 MiB, lo que facilita su inclusion en pipelines de ASR y asistentes de voz locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Band-split RNN causal (TSE_BSRNN), latencia de 24 ms |
| Parametros totales | 23.482.650 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | Q8_0 (27,0 MiB) y F16 (47,0 MiB) |
| Idiomas soportados | no disponible (procesamiento de audio independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

VoxLock emplea una arquitectura de red recurrente con band-split causal (`TSE_BSRNN`) con una latencia de procesamiento de 24 ms, lo que la hace apta para aplicaciones en tiempo real. El modelo opera sobre audio y esta disenado para extraer una unica voz objetivo a partir de una senal mixta, utilizando una muestra de referencia del hablante a aislar. El repositorio GGUF no aporta detalles sobre el dataset de entrenamiento, el numero de horas de audio utilizadas ni si se aplicaron tecnicas de refinamiento como RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

La innovacion destacable de esta distribucion es el runtime nativo en C++20 (`llama-voice.cpp`) que ejecuta el modelo completamente en CPU con 0 MiB de VRAM. El sistema integra un mecanismo de activacion automatica (`--wake-voxlock auto`) que solo dispara la separacion cuando detecta solapamiento real de voces, evitando el coste computacional en turnos de un solo hablante. La cuantizacion Q8_0 reduce el peso a 27,0 MiB manteniendo una mejora reportada de +10,8 dB en SI-SDR y velocidades de 3,63x a 4,13x en tiempo real.

## Capacidades

- Extraccion de hablante objetivo (target-speaker extraction) a partir de una muestra de referencia.
- Separacion de voz cuando hay multiples hablantes, television o audio de fondo compitiendo.
- Procesamiento de audio a audio (pipeline `audio-to-audio`).
- Ejecucion en tiempo real con latencia causal de 24 ms.
- Inferencia completamente en CPU sin uso de GPU (0 MiB de VRAM).
- Activacion automatica condicionada a la deteccion de solapamiento de voces.
- Integracion con pipelines de reconocimiento automatico del habla (ASR) para reducir la tasa de error en presencia de hablantes competitivos.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling, al no ser un modelo de lenguaje.

## Casos de uso

- Transcripcion de reuniones con multiples participantes: el modelo aisla la voz de un hablante concreto antes de pasar el audio a un sistema ASR, reduciendo la tasa de error de palabras (WER) en presencia de voces competitivas del 18,3% al 1,1% segun los datos del autor.
- Limpieza de audio de television o video de fondo: cuando una persona habla mientras suena un televisor o un video, VoxLock extrae unicamente la voz del hablante objetivo para su posterior transcripcion o grabacion.
- Asistentes de voz locales en dispositivos sin GPU: gracias a su ejecucion en CPU con 0 MiB de VRAM y un peso de 27 MiB en Q8_0, puede desplegarse en portatiles, mini-PC o dispositivos embebidos que carecen de aceleracion grafica.
- Pipelines de atencion al cliente con grabaciones mixtas: permite separar la voz del agente de la del cliente en grabaciones donde ambos hablan simultaneamente, facilitando el analisis y la transcripcion por separado.
- Preprocesado para sistemas de reconocimiento de voz en entornos ruidosos con solapamiento: integrado con `--wake-voxlock auto` junto a modelos de reduccion de ruido como DPDFNet, solo se activa cuando existe solapamiento real, manteniendo el rendimiento en audio de un solo hablante.
- Extraccion de declaraciones en entornos forenses o de grabacion de campo: permite aislar la voz de una persona concreta en grabaciones donde hay varias voces, usando una muestra de referencia del hablante.
- Integracion en aplicaciones de edicion de audio o podcast: separar la pista de un invitado concreto de una mezcla donde hablan varias personas simultaneamente.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| WER con hablante competitivo | 18,3% -> 1,1% | Reduccion reportada por el autor tras aplicar VoxLock |
| Mejora SI-SDR | +10,8 dB | Con cuantizacion Q8_0 |
| Velocidad en tiempo real | 3,63x a 4,13x RT | Ejecucion en CPU con Q8_0 |
| Latencia causal | 24 ms | Arquitectura TSE_BSRNN |
| VRAM en GPU | 0 MiB | Ejecucion completamente en CPU |

No se han publicado resultados de benchmarks estandar (como MMLU, HumanEval o GSM8K) en la informacion disponible, al tratarse de un modelo de audio y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 MiB, ya que el runtime nativo ejecuta el modelo completamente en CPU.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU moderna compatible con el runtime C++20 de `llama-voice.cpp`.
- Cabe en GPU consumer: no aplica, al no necesitar GPU.
- Opciones de despliegue: runtime nativo `llama-voice.cpp` (CLI `llama-voice-cli`), con soporte de descarga directa mediante `--download voxlock`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: latencia causal de 24 ms y velocidad de 3,63x a 4,13x en tiempo real sobre CPU con la variante Q8_0.
- Tamano en disco: 27,0 MiB (Q8_0) o 47,0 MiB (F16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxLock-GGUF (Q8_0) | 23,48 M | no aplica (audio) | 3,63-4,13x RT en CPU, +10,8 dB SI-SDR | Apache-2.0 | Hugging Face (GGUF) |
| arbazsiddiqui/voxlock (original) | 23,48 M | no aplica (audio) | Referencia TSE_BSRNN, 24 ms causal | Apache-2.0 | Hugging Face |
| DPDFNet-GGUF (ArifiLabs) | no disponible | no aplica (audio) | Reduccion de ruido en un solo hablante | no disponible | Hugging Face (GGUF) |

DPDFNet-GGUF no es un competidor directo sino un modelo complementario: segun el autor, VoxLock debe usarse para solapamiento de voces y DPDFNet para ruido o reverberacion de un solo hablante. No se dispone de datos de benchmarks comparativos con otros modelos de separacion de voz en la informacion proporcionada.

## Limitaciones y advertencias

- No debe forzarse el modo `always` en audio de un solo hablante con reverberacion de campo lejano o ruido de ventilador: el autor recomienda usar `--wake-voxlock auto` junto con DPDFNet para esos casos.
- El modelo esta especializado en extraccion de hablante objetivo con solapamiento de voces; su rendimiento en otras tareas de audio no esta documentado.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni posibles sesgos de idioma o acento.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de artefactos o distorsion en la senal de audio separada, especialmente en condiciones no vistas durante el entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base `arbazsiddiqui/voxlock` y del runtime `llama-voice.cpp`.
- El numero de descargas (513) y likes (0) es bajo, lo que indica una adopcion limitada y poca validacion comunitaria hasta la fecha.
- No se han publicado resultados de benchmarks estandar ni evaluaciones independientes en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/VoxLock-GGUF
- Modelo base original: https://huggingface.co/arbazsiddiqui/voxlock
- Runtime nativo C++20: https://github.com/ArifiLabs/llama-voice.cpp
- Coleccion de modelos de voz GGUF: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product Hub: https://arifilabs.com/llama-voice-cpp/
