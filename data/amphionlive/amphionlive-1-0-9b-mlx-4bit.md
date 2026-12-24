# AmphionLive/AmphionLive-1.0-9B-MLX-4bit

## Resumen

AmphionLive-1.0-9B-MLX-4bit es la version cuantizada a 4 bits y empaquetada para Apple Silicon (MLX) de AmphionLive-1.0-9B, un modelo de interaccion por voz full-duplex desarrollado por el equipo AmphionLive. A diferencia de los pipelines de voz clasicos (ASR → LLM → TTS en cascada), el modelo escucha en tramas de 80 ms mientras habla, lo que permite que el usuario interrumpa a mitad de respuesta en conversaciones de audio a audio.

El modelo combina tres componentes: un "Thinker" basado en el backbone Xiaomi MiMo (derivado de Qwen3.5-9B), unas cabezas duplex sin cuantizar y un Talker Dots TTS (SOAR) para la sintesis acustica, mas un encoder de voz en streaming de NVIDIA Nemotron (0.6B). El repositorio pesa 10,7 GB e incluye los pesos en safetensors con cuantizacion afin de 4 bits (group size 64) para Thinker y Talker.

Es relevante ahora porque ofrece un agente de voz open source (Apache 2.0) ejecutable localmente en Macs con 16 GB o mas de memoria unificada, sin depender de APIs en la nube, y con soporte multilingue segun la model card del autor. La versión 9B es el mayor bundle publicado para Apple Silicon del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Thinker (LLM transformer Xiaomi MiMo, derivado de Qwen3.5-9B) + cabezas duplex + Talker Dots TTS SOAR + encoder de voz en streaming NVIDIA Nemotron 0.6B |
| Parametros totales | 9B en el Thinker; parametros totales del bundle completo no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afin (group size 64) en Thinker y Talker; cabezas duplex, encoder Nemotron y componentes acusticos Dots sin cuantizar |
| Idiomas soportados | no disponibles en la model card; la descripcion indica "multilingual" y el runtime acepta `--lang en` |
| Licencia | Apache 2.0 (contribuciones AmphionLive); backbone Xiaomi MiMo y chat template bajo MIT; Talker derivado de Dots TTS SOAR bajo Apache 2.0; encoder NVIDIA Nemotron bajo OpenMDW-1.1 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

No se han publicado detalles completos de la arquitectura del Thinker mas alla de que utiliza el backbone Xiaomi MiMo derivado de Qwen3.5-9B, con un chat template propio (MIT). La interaccion full-duplex se articula mediante cabezas duplex sin cuantizar que procesan audio de entrada en tramas de 80 ms mientras el modelo genera salida, lo que habilita la interrupcion mid-reply. La sintesis de voz la realiza un Talker Dots (SOAR) separado, con un backend alternativo `mlx-audio` que descarga pesos Qwen3-TTS bajo demanda. El encoder de audio es el encoder streaming NVIDIA Nemotron 3.5 ASR de 0.6B parametros.

No se dispone en la informacion proporcionada de datos sobre composicion del dataset de entrenamiento, numero de tokens, ni si se emplearon RLHF o DPO. El autor enlaza un dataset propio, EmiliaDuplex, aunque no se detalla su contenido. La innovacion principal es el diseno full-duplex nativo: el modelo percibe audio continuo y puede ser interrumpido, algo que las cascadas ASR-LLM-TTS tradicionales no soportan por construccion.

## Capacidades

- Interaccion de voz full-duplex audio a audio con escucha en tramas de 80 ms y capacidad de interrupcion a mitad de respuesta.
- Comprension de voz en streaming mediante el encoder NVIDIA Nemotron ASR 0.6B.
- Sintesis de voz mediante el Talker Dots TTS SOAR, con opcion de usar backend `mlx-audio` (Qwen3-TTS) para llamadas en vivo.
- Multilingue segun descripcion del autor (idiomas concretos no disponibles).
- Seleccion de voz en el runtime (parametro `--voice`, ejemplo `serena`).
- Soporte de servidor WebSocket para integracion cliente-servidor segun la documentacion del proyecto.
- Inferencia offline sobre audio grabado (WAV) con el Talker empaquetado.
- No se documentan capacidades de tool calling, function calling, agentes instrumentales ni vision en la informacion disponible.

## Casos de uso

- Asistentes de voz en tiempo real en escritorio o servidor: la arquitectura full-duplex permite que los usuarios interrumpan respuestas largas sin esperar a que termine la emision, algo critico en atencion interactiva por voz.
- Atencion al cliente por voz con procesamiento local: al ejecutarse en Apple Silicon sin llamadas externas, se puede desplegar en entornos con requisitos de privacidad donde el audio no debe salir del dispositivo.
- Prototipado de agentes conversacionales por voz: el servidor WebSocket y el runtime `mac/live.py` permiten integrar el agente en demos interactivas o aplicaciones de escritorio con poco trabajo de integracion.
- Transcripcion y respuesta sobre audio grabado (WAV): el backend `dots` empaquetado funciona offline y permite procesar llamadas, reuniones o podcast con respuestas sintetizadas, util para pipelines batch.
- Evaluacion de investigacion en interaccion full-duplex: el modelo permite reproducir y extender resultados del paper (arXiv:2612.13684) sobre interrupcion y latencia en dialogos hablados.
- Interfaz de voz para aplicaciones locales en Mac: el modelo es el mayor bundle disponible para Apple Silicon del proyecto, con 16-36 GB de memoria unificada recomendada, y encaja en apps de escritorio donde no se quiere depender de APIs de terceros.
- Sistemas de kiosko o robots con audio local: el runtime puede ejecutarse embebido en un Mac mini o Mac Studio que sirva de cerebro de un dispositivo fisico, con interrupciones mid-reply como requisito de UX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pensado para Apple Silicon con macOS 14 o superior y al menos 16 GB de memoria unificada; el autor recomienda 24-36 GB para mayor margen.
- Repositorio de 10,7 GB con pesos 4-bit; el Thinker y el Talker cuantizados reducen el diferencial frente a la version BF16, pero cabezas duplex, encoder Nemotron y componentes acusticos Dots permanecen sin cuantizar.
- No esta disenado para GPUs NVIDIA; la libreria es MLX, exclusiva de Apple Silicon. Para ejecutar en GPU o servidor sin Manzana se debe usar la version BF16 en Hugging Face Spaces o el checkpoint BF16.
- Opciones de despliegue: runtime `mac/live.py` del repositorio AmphionLive, servidor WebSocket del mismo proyecto, backend `mlx-audio` (descarga Qwen3-TTS) o backend `dots` (offline con el Talker empaquetado). vLLM, llama.cpp, Ollama y TGI no estan soportados al ser formato MLX.
- Latencia y throughput estimados: la documentacion indica que en chips mas lentos se use `mlx-audio` para llamadas en vivo o se ejecute el Talker empaquetado sobre audio grabado; no se publican cifras concretas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-1.0-9B-MLX-4bit | 9B (Thinker) | no disponible | Voz full-duplex audio a audio | Apache 2.0 (con componentes MIT/OpenMDW-1.1) | Hugging Face, repo AmphionLive |
| AmphionLive-1.0-4B-MLX-4bit | 4B | no disponible | Voz full-duplex | Apache 2.0 | Hugging Face |
| AmphionLive-1.0-1.7B-MLX-4bit | 1,7B | no disponible | Voz full-duplex | Apache 2.0 | Hugging Face |
| AmphionLive-1.0-9B (BF16) | 9B | no disponible | Voz full-duplex | Apache 2.0 | Hugging Face y Space |
| Qwen3.5-9B (base del backbone) | 9B | no disponible | LLM de texto | Apache 2.0 | Hugging Face |

La comparativa se limita a los bundles de la propia familia AmphionLive y al modelo base Qwen3.5-9B; no se dispone de datos para comparar con alternativas full-duplex externas en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere Apple Silicon (MLX); no funciona en GPUs NVIDIA, AMD ni en la mayoria de servidores Linux con GPU, lo que restringe su despliegue en produccion a Macs o a la version BF16.
- La ruta `mlx-audio` depende de descargar en tiempo de ejecucion los pesos Qwen3-TTS; no es completamente offline en la primera ejecucion.
- En chips mas lentos el autor recomienda restringir llamadas en vivo a `mlx-audio` o usar el Talker empaquetado solo con audio grabado, lo que implica limitaciones de latencia no cuantificadas.
- Existen licencias mixtas: backbone MiMo y chat template MIT, encoder Nemotron OpenMDW-1.1, Talker SOAR Apache 2.0 y contribuciones AmphionLive Apache 2.0. Conviene revisar cada componente antes de redistribuir.
- No se documentan sesgos, riesgo de alucinacion discursiva en voz, ni evaluaciones de seguridad o toxicidad en la model card.
- Idiomas soportados no especificados; la funcion multilingue no esta verificada por lista explicita.
- Longitud de contexto no publicada; no apta para tareas que requieran contexto textual extenso sin validacion previa.
- La fecha del paper (arXiv:2612.13684) y del modelo (diciembre de 2026) indica material muy reciente; el ecosistema de herramientas MLX alrededor puede ser inmaduro.
- Sin resultados de benchmarks publicados en la informacion disponible; cualquier eleccion en produccion deberia validarse con pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B-MLX-4bit
- Checkpoint BF16 AmphionLive-1.0-9B: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B
- Bundle 1,7B MLX 4bit: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B-MLX-4bit
- Bundle 4B MLX 4bit: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B-MLX-4bit
- Todos los checkpoints AmphionLive: https://huggingface.co/AmphionLive
- Paper arXiv: https://arxiv.org/abs/2612.13684
- Paper (Hugging Face): https://huggingface.co/papers/2612.13684
- Repositorio GitHub: https://github.com/AmphionTeam/AmphionLive
- Guia de instalacion Mac: https://github.com/AmphionTeam/AmphionLive/blob/main/mac/README.md
- Demo interactiva: https://amphionlive.github.io/
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Inference Space BF16: https://huggingface.co/spaces/hugging-apps/amphionlive
- Video demo: https://github.com/user-attachments/assets/015eff0a-51cc-449b-afa2-a86dda7dd1e7
- Thinker y cabezas duplex (revision fijada): https://huggingface.co/AmphionLive/AmphionLive-1.0-9B/tree/594cf119fa3fe52ad5dad5256ecd353b255255b2
- Dots Talker (revision fijada): https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker/tree/9b3d91e0f596f7812e2c07421f0244efaf21330e
- Encoder NVIDIA Nemotron streaming: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Dots TTS SOAR: https://huggingface.co/dots-studio/dots.tts-soar
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
