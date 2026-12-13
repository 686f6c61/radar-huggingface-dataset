# ArifiLabs/openWakeWord-GGUF

## Resumen

openWakeWord-GGUF es la conversión nativa a formato GGUF del detector de palabras de activación openWakeWord, desarrollado originalmente por David Scripka. ArifiLabs empaqueta en un único archivo de 4,71 MiB el front-end de mel-espectrograma, el backbone de embeddings de voz de Google y cinco clasificadores de wake word (hey_jarvis, alexa, hey_mycroft, hey_rhasspy y timer), eliminando la dependencia de ONNX, TFLite y Python.

El modelo está pensado para ejecutarse 24/7 sobre CPU pura (0 MiB de VRAM, en torno al 3-5 % de un núcleo), lo que lo hace adecuado para dispositivos de domótica y asistentes de voz locales. Se integra directamente con Home Assistant mediante el protocolo Wyoming en el puerto 10400 y con el motor de inferencia propio de ArifiLabs, llama-voice.cpp.

La relevancia actual del modelo reside en su enfoque de detección de wake word completamente local y de bajo coste computacional, con una versión v0.6.0 que incorpora endurecimiento frente a falsos positivos (reuniones, TV, homófonos del propietario) y mejora de la recall en campo lejano. No es un modelo generativo: es un clasificador de audio especializado en keyword spotting.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de clasificacion de audio: mel-espectrograma + backbone de embeddings de voz (Google speech embedding) + 5 clasificadores de wake word |
| Parametros totales | 1.234.214 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por ventanas de audio en streaming) |
| Tipos de cuantizacion | F32/F16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo unico `openwakeword.gguf`, 4,71 MiB) |

## Arquitectura y entrenamiento

El modelo replica la arquitectura de openWakeWord: un front-end que calcula mel-espectrogramas sobre el audio de entrada, un backbone de embeddings de voz basado en el modelo de Google, y cinco cabezas clasificadoras independientes, una por cada wake word (hey_jarvis, alexa, hey_mycroft, hey_rhasspy y timer). Todo el pipeline se ha reimplementado en C++20 sobre ggml para su ejecución nativa sin dependencias de Python ni de runtimes ONNX/TFLite.

La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino supervisado; esa información corresponde al proyecto upstream openWakeWord y no se reproduce en esta ficha. La versión v0.6.0 del bundle añade un VAD Silero dual (limpio + crudo), un mecanismo de rescate AGC sobre audio crudo silencioso, confirmación fonética estricta para falsos despertares débiles del propietario (umbral prob < 0,62) y un filtro ChatterGate basado en Sidechat-GGUF para descartar conversación de fondo.

## Capacidades

- Detección de palabras de activación en streaming para cinco wake words predefinidas: hey_jarvis, alexa, hey_mycroft, hey_rhasspy y timer.
- Clasificación de audio en tiempo real sobre CPU, sin GPU ni VRAM.
- Integración con Home Assistant mediante el protocolo Wyoming (puerto 10400).
- Filtrado de falsos positivos en entornos ruidosos mediante VAD Silero dual y AGC de rescate.
- Rechazo de conversación de fondo (ChatterGate) y de homófonos del propietario mediante confirmación fonética.
- Funcionamiento en campo lejano con recall mantenida hasta -20 dB en escenarios de cocina.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un clasificador especializado.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Asistente de voz para el hogar: el modelo detecta la wake word en dispositivos de domótica y activa el asistente local sin enviar audio a la nube, gracias a su ejecución en CPU y su integración con Wyoming.
- Home Assistant con activación por voz: se despliega como servidor Wyoming en el puerto 10400 y se conecta directamente al pipeline de voz de Home Assistant para despertar el asistente.
- Dispositivos embebidos de bajo consumo: al ocupar 4,71 MiB y consumir en torno al 3-5 % de un núcleo, cabe en Raspberry Pi y otros SBC para detección continua 24/7.
- Entornos ruidosos (cocina, salón con TV): el endurecimiento v0.6.0 rechaza falsos despertares de TV y conversación de fondo, lo que permite desplegarlo en estancias con ruido ambiental.
- Reuniones y espacios compartidos: el filtro ChatterGate y el VAD dual rechazan clips de reuniones reales, evitando activaciones no deseadas en oficinas.
- Preprocesado de pipelines de voz: combinado con el denoiser DPDFNet-GGUF de ArifiLabs, sirve como etapa de activación previa a un ASR o a un modelo de lenguaje en un asistente completamente local.
- Prototipado de interfaces de voz sin Python: el CLI de llama-voice.cpp permite descargar el modelo y levantar el servidor con dos comandos, sin instalar ONNX ni TFLite.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a pruebas internas del bundle v0.6.0, no a benchmarks estándar de la literatura:

| Metrica | Resultado |
|---|---|
| Recall en entorno ruidoso duro | 92,2 % (107/116) |
| Falsos despertares TV/charla | 0/81 |
| Clips de reunion real rechazados | 17/17 |
| Homofonos del propietario rechazados | 3/3 |
| Falsos despertares de TV rechazados | 4/4 |
| Recall en cocina de campo lejano | 6/6 hasta -20 dB |
| VRAM | 0 MiB |
| Consumo de CPU | ~3-5 % de 1 nucleo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM: 0 MiB; la inferencia es exclusivamente en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier CPU consumer, incluidas Raspberry Pi y otros SBC; consume en torno al 3-5 % de un núcleo.
- Opciones de despliegue: llama-voice.cpp (CLI `llama-voice-cli` y servidor `llama-voice-server`), con integración Wyoming en el puerto 10400 para Home Assistant.
- Latencia y throughput: no disponibles de forma explícita; el modelo procesa audio en streaming en tiempo real con el coste de CPU indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ArifiLabs/openWakeWord-GGUF | 1.234.214 | no disponible | Apache-2.0 | GGUF | Conversion C++/ggml, 5 wake words, 0 VRAM |
| dscripka/openWakeWord (upstream) | no disponible | no disponible | Apache-2.0 | ONNX/TFLite | Implementacion original en Python, requiere runtime ONNX/TFLite |
| ArifiLabs/DPDFNet-GGUF | no disponible | no disponible | no disponible | GGUF | Denoiser complementario del mismo autor, no es un detector de wake word |

No se dispone de datos de otros detectores de wake word comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- Las wake words están fijas a las cinco incluidas (hey_jarvis, alexa, hey_mycroft, hey_rhasspy y timer); no se pueden añadir nuevas sin reentrenar.
- Es un clasificador de audio, no un modelo generativo: no genera texto, no razona y no soporta tool calling.
- Los resultados de rendimiento (92,2 % de recall, rechazos de TV y reuniones) provienen de pruebas internas del autor y no de benchmarks independientes.
- La detección en campo lejano y en entornos muy ruidosos puede degradarse fuera de las condiciones evaluadas.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del proyecto upstream openWakeWord y de los componentes de embeddings de voz de Google incluidos.
- El modelo depende del motor llama-voice.cpp de ArifiLabs; no es un GGUF estándar cargable en llama.cpp genérico.
- Riesgo de falsos negativos con acentos no nativos o pronunciaciones alejadas del inglés estándar.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/openWakeWord-GGUF
- Repositorio del motor: https://github.com/ArifiLabs/llama-voice.cpp
- Modelo upstream: https://github.com/dscripka/openWakeWord
- Denoiser complementario: https://huggingface.co/ArifiLabs/DPDFNet-GGUF
- Bundle integral de domotica: https://huggingface.co/ArifiLabs/llama-voice-gguf
