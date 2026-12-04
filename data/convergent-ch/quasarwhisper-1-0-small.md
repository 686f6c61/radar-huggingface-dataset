# Convergent-ch/QuasarWhisper-1.0-Small

## Resumen

QuasarWhisper 1.0-Small es un sistema de asistente de voz local publicado por Convergent-ch, no un modelo individual. Combina varios componentes de terceros redistribuidos sin modificar (Whisper small para reconocimiento de voz, Qwen3-TTS 0.6B y Kokoro-82M para síntesis de voz, Silero VAD para detección de actividad vocal) con un motor de conversación propio y un parche de velocidad basado en CUDA graphs para Qwen3-TTS. El "cerebro" del sistema, Quasar 1.0, es un fine-tune de Qwen3.5-0.8B publicado por separado y no se incluye en este repositorio.

El sistema permite mantener una conversación hablada en inglés o alemán enteramente en local, con capacidad de interrupción (barge-in) y turn taking gestionado por VAD. La contribución técnica principal de Convergent es `fast_tts.py`, que reduce el tiempo real factor (RTF) de Qwen3-TTS de 2.5 a 0.47 sobre una RTX 3060 Ti mediante captura de grafos CUDA en el code predictor y el talker, haciendo viable la síntesis de voz en tiempo real.

El repositorio tiene 3.9 GB y está etiquetado como `automatic-speech-recognition`, aunque en la práctica es un paquete de sistema completo. La licencia es mixta: el código propio es Apache-2.0, pero cada peso de terceros conserva su licencia original, y algunos componentes (voz Piper alemana) no se redistribuyen por restricciones de licencia de sus datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema multi-modelo: Whisper small (encoder-decoder transformer) + Qwen3-TTS 0.6B (talker + code predictor) + Kokoro-82M + Silero VAD + Quasar 1.0 (Qwen3.5-0.8B fine-tune) via Ollama |
| Parametros totales | Aproximadamente 1.65B en total con la voz Natural (0.8B cerebro + 244M Whisper + 0.6B TTS + 2M VAD) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors y ONNX; el cerebro se sirve via Ollama) |
| Idiomas soportados | Ingles y aleman |
| Licencia | Mixta: codigo Convergent Apache-2.0; pesos de terceros bajo sus licencias originales (Whisper MIT/Apache-2.0, Qwen3-TTS Apache-2.0, Kokoro Apache-2.0, Silero VAD MIT, Piper runtime GPL-3.0) |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El sistema no entrena un modelo unificado: orquesta modelos preexistentes. Las "orejas" son Whisper small (244M, OpenAI), redistribuido sin cambios; el autor indica que su propio fine-tune de Whisper no superó al original y por eso no se incluye. La "boca" por defecto es Qwen3-TTS-12Hz-0.6B-CustomVoice (voz Ryan, EN + DE), con un parche de Convergent que no altera los pesos. La opción "Fast" usa Kokoro-82M (voz am_michael en ingles) y Piper de_DE-thorsten-high en aleman. El turn taking lo gestiona Silero VAD (~2M). El "cerebro" es Quasar 1.0, un fine-tune de Qwen3.5-0.8B servido mediante Ollama.

La innovacion tecnica destacable es `fast_tts.py`. El perfilado mostro que el 70 % del tiempo de Qwen3-TTS se iba en el code predictor (una llamada a `generate()` de Hugging Face por cada frame de 80 ms para 15 tokens pequenos) y el resto en el talker de 28 capas; ambos limitados por lanzamiento de kernels, no por computo. El parche captura el code predictor en un buffer fijo de 17 posiciones con atencion causal como un CUDA graph (de 156 ms a 23 ms por frame) y copia las claves y valores del talker a una KV cache estatica con un paso de decodificacion capturado como grafo. El RTF baja de 2.5 a 0.47. La decodificacion del codec es causal con contexto izquierdo de 25 frames, lo que permite streaming por un hilo trabajador con forward hooks.

## Capacidades

- Reconocimiento de voz automatico en ingles y aleman mediante Whisper small.
- Sintesis de voz en tiempo real con dos opciones de voz (Natural con Qwen3-TTS; Fast con Kokoro + Piper).
- Conversacion hablada multi-turno con respuesta en el mismo idioma de la entrada.
- Interrupcion en cualquier momento (barge-in) y turn taking automatico mediante Silero VAD.
- Ejecucion totalmente local en PC con GPU NVIDIA; sin dependencia de servicios en la nube.
- Razonamiento y generacion de texto delegados al cerebro Quasar 1.0 (Qwen3.5-0.8B), servido via Ollama.
- Streaming de audio con latencia reducida gracias al parche CUDA graph.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada mas alla del reconocimiento de voz.

## Casos de uso

- Asistente de voz de escritorio: el sistema completo se instala en Windows con una GPU NVIDIA y ofrece conversacion hablada continua en ingles o aleman, adecuado para prototipos de interfaces conversacionales sin enviar audio a la nube.
- Evaluacion de TTS en tiempo real: `fast_tts.py` sirve como referencia tecnica para quien necesite acelerar Qwen3-TTS con CUDA graphs en produccion de baja latencia (RTF 0.47 frente a 2.5 original).
- Demostracion de barge-in y turn taking: util para investigar interaccion humano-maquina con interrupciones, ya que Silero VAD gestiona el cambio de turno y el motor permite cortar la respuesta.
- Base para asistentes bilingues EN/DE: el sistema responde en el idioma detectado, lo que sirve para prototipos de atencion al cliente o kioscos en entornos germanoparlantes.
- Pipeline de ASR + LLM + TTS modular: cada componente (Whisper, Quasar, Qwen3-TTS) puede sustituirse o reutilizarse por separado en otros proyectos, dado que los pesos se distribuyen sin modificar.
- Benchmarking de latencia en hardware consumer: las mediciones publicadas sobre RTX 3060 Ti permiten comparar el rendimiento de pilas TTS en GPU de gama media.
- Prototipado de voces personalizadas: la voz CustomVoice de Qwen3-TTS y las voces Piper permiten experimentar con distintos timbres en ingles y aleman.

## Benchmarks y rendimiento

| Metrica | Original | Parche predictor | Parche predictor + talker |
|---|---:|---:|---:|
| RTF (segundos de computo por segundo de audio) | 2.5 | 1.14 | 0.47 |
| Code predictor (ms por frame) | 156 | 23 | 23 |

Mediciones realizadas sobre una RTX 3060 Ti. En 8 frases de prueba, Whisper transcribio correctamente el audio parcheado (una frase alemana tuvo la primera palabra ligeramente farfullada). No se han publicado resultados de benchmarks de calidad (WER, MOS) ni comparativas estandar en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA recomendada; la voz Natural necesita una GPU CUDA para velocidad en vivo (el autor lo indica explicitamente).
- Las mediciones se hicieron en una RTX 3060 Ti, lo que sugiere que cabe en GPU consumer de gama media.
- VRAM estimada: no disponible de forma explicita; el sistema suma aproximadamente 1.65B parametros mas el cerebro servido por Ollama, por lo que conviene disponer de al menos 8 GB de VRAM para comodidad, aunque el dato no se confirma.
- Despliegue: aplicacion Electron en Windows con entorno Python (`.venv`), Ollama para el cerebro y `requirements.txt` para las dependencias.
- Opciones de despliegue alternativas (vLLM, llama.cpp, TGI) no documentadas para este sistema; el cerebro usa Ollama.
- Latencia: RTF 0.47 con el parche completo, es decir, aproximadamente medio segundo de computo por segundo de audio generado.

## Comparativa con modelos similares

| Sistema | Parametros | Idiomas | TTS en tiempo real | Licencia | Notas |
|---|---|---|---|---|---|
| QuasarWhisper 1.0-Small | ~1.65B total | EN, DE | Si (RTF 0.47) | Mixta (Apache-2.0 + terceros) | Sistema completo local con barge-in |
| Whisper small (OpenAI) | 244M | Multilingue | No aplica (solo ASR) | MIT / Apache-2.0 | Solo reconocimiento, sin sintesis |
| Qwen3-TTS 0.6B | ~0.6B | Multiples | No por defecto (RTF 2.5) | Apache-2.0 | Requiere parche para tiempo real |
| Kokoro-82M | 82M | EN principalmente | Si | Apache-2.0 | Voz Fast en ingles; aleman via Piper |

## Limitaciones y advertencias

- La mayoria de los pesos son de terceros y conservan sus licencias; el uso comercial exige revisar cada componente por separado.
- La voz Piper alemana (`de_DE-thorsten-high`) no se redistribuye por la licencia restrictiva de sus datos de entrenamiento (Lessac / Blizzard 2013); debe descargarse aparte.
- El runtime de Piper es GPL-3.0, lo que puede afectar a la distribucion de productos derivados.
- Solo soporta ingles y aleman; no hay capacidades multilingues adicionales documentadas.
- El cerebro Quasar 1.0 no se incluye en el repositorio y debe obtenerse por separado desde `Convergent-ch/Quasar-1.0` y servirse con Ollama.
- El fine-tune propio de Whisper no supero al original y no se usa; la calidad ASR es la de Whisper small, con sus sesgos y errores conocidos en acentos y ruido.
- Riesgo de alucinacion y desviacion en la generacion de texto del cerebro (Qwen3.5-0.8B), aunque la longitud de respuesta esta limitada por la longitud del texto.
- El parche de velocidad mantiene inteligibilidad segun pruebas limitadas (8 frases), sin evaluacion formal de MOS.
- La aplicacion esta pensada para Windows con GPU NVIDIA; no se documenta soporte para macOS, Linux ni CPU.
- Requiere instalar Ollama y crear el modelo `quasar-1.0` manualmente antes de usar la aplicacion.

## Enlaces

- Hugging Face: https://huggingface.co/Convergent-ch/QuasarWhisper-1.0-Small
- Cerebro Quasar 1.0: https://huggingface.co/Convergent-ch/Quasar-1.0
- Whisper small (OpenAI): https://huggingface.co/openai/whisper-small
- Qwen3-TTS 0.6B CustomVoice: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Voces Piper: https://huggingface.co/rhasspy/piper-voices
- Silero VAD: https://github.com/snakers4/silero-vad
- Ollama: https://ollama.com
