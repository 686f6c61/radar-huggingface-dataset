# AmphionLive/AmphionLive-1.0-1.7B

## Resumen

AmphionLive-1.0-1.7B es un modelo de interaccion por voz full-duplex multilingue desarrollado por AmphionLive (equipo Amphion), distribuido como un checkpoint compacto de 1.720.574.976 parametros. Se construye como un fine-tuning con LoRA (fusionado en esta revision) sobre el backbone Qwen/Qwen3-1.7B, al que se anaden un proyector de audio, cabezas duplex y una plantilla de chat derivada de Xiaomi MiMo. El pipeline declarado en el Hub es `audio-to-audio`.

El problema que resuelve es la conversacion por voz con interrupciones: el modelo procesa audio entrante en tramas de 80 ms mientras habla, de modo que el usuario puede interrumpir a mitad de respuesta, algo que los pipelines clasicos de STT + LLM + TTS no permiten de forma natural. Con el harness de AmphionLive, el modelo puede responder preguntas de voz, invocar herramientas y delegar tareas largas a un agente backend. Ademas, se publica como checkpoint compacto para reducir los requisitos de memoria GPU frente a las variantes mayores de la familia (0.6B, 4B, 9B).

La relevancia actual radica en que es una de las pocas implementaciones open source (Apache 2.0) de un agente de voz full-duplex con soporte de tool calling y delegacion a agentes, acompanada de un dataset propio (EmiliaDuplex) y un paper en arXiv (2612.13684). El repo ocupa 4,1 GB y el checkpoint se distribuye en safetensors BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptador LoRA fusionado, proyector de audio y cabezas duplex |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); bundle MLX 4-bit para Apple Silicon; no se detallan otras cuantizaciones |
| Idiomas soportados | multilingue (el autor declara "multilingual", sin listado de idiomas) |
| Licencia | Apache 2.0 (contribuciones AmphionLive y backbone Qwen3-1.7B); plantilla de chat Xiaomi MiMo bajo MIT |
| Formato de pesos | safetensors (BF16); MLX 4-bit en repositorio aparte |

## Arquitectura y entrenamiento

AmphionLive-1.0-1.7B es un modelo de voz full-duplex construido sobre el backbone Qwen3-1.7B. Sobre ese backbone se aplica un adaptador LoRA (fusionado en la revision principal; los pesos LoRA sin fusionar estan disponibles en la revision `54d289e0` para fine-tuning), se anaden un proyector de audio que mapea representaciones acusticas al espacio del LLM y unas cabezas duplex que gestionan la generacion de audio de salida y la deteccion de turnos/interrupciones. El modelo procesa audio entrante en tramas de 80 ms de forma simultanea a la generacion de voz, lo que habilita la interrupcion a mitad de respuesta.

El sistema completo incluye componentes externos: un encoder ASR en streaming (nvidia/nemotron-3.5-asr-streaming-0.6b, formato `.nemo`) y un Talker compartido (AmphionLive-1.0-Talker) que sintetiza la voz. La plantilla de chat sigue el formato de Xiaomi MiMo. El autor declara que el modelo es multilingue, pero no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo etapas de RLHF o DPO. El dataset asociado es EmiliaDuplex (y su variante EmiliaDuplex-Compact). No se han publicado en la informacion disponible detalles sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Interaccion por voz full-duplex: procesa audio entrante en tramas de 80 ms mientras habla, permitiendo interrupciones del usuario a mitad de respuesta.
- Generacion de audio de salida (pipeline audio-to-audio) mediante el Talker compartido.
- Respuesta a preguntas de voz (voice Q&A).
- Invocacion de herramientas (tool calling) dentro del harness de AmphionLive.
- Delegacion de tareas largas a un agente backend.
- Capacidades multilingues declaradas por el autor (sin listado de idiomas).
- Integracion con cliente web de navegador y hosts de agente para delegacion a agentes de codigo.
- Hereda las capacidades del backbone Qwen3-1.7B, aunque la model card no las detalla explicitamente.

## Casos de uso

- Asistente de voz conversacional en navegador: el modelo puede mantener una conversacion por voz con interrupciones naturales gracias al procesamiento en tramas de 80 ms, integrándose via el cliente web del harness de AmphionLive.
- Atencion al cliente telefonica con interrupciones: al detectar y procesar audio entrante mientras habla, el modelo permite que el usuario interrumpa y corrija la respuesta, algo necesario en soporte en tiempo real.
- Agente de voz con herramientas: mediante tool calling, el modelo puede consultar APIs o bases de datos durante una conversacion de voz y verbalizar el resultado.
- Delegacion a agentes de codigo: el harness permite configurar el modelo como interfaz de voz que delega tareas largas a un agente backend (por ejemplo, un agente de programacion), util en entornos de desarrollo manos libres.
- Prototipado de interfaces de voz en investigacion: el checkpoint compacto de 1.7B con licencia Apache 2.0 y pesos LoRA sin fusionar en la revision `54d289e0` facilita experimentos de fine-tuning sobre el backbone Qwen3-1.7B.
- Despliegue en Apple Silicon: el bundle MLX 4-bit permite ejecutar la interaccion de voz en equipos con chip Apple, util para demos locales y pruebas de concepto.
- Evaluacion de modelos full-duplex con EmiliaDuplex: el dataset publicado permite reproducir o comparar experimentos de interaccion por voz full-duplex.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento proporcionado es de memoria: el servidor completo alcanzo un pico de 15,2 GiB desde arranque en frio hasta una respuesta transmitida en streaming sobre una A100 de 80 GB, usando este checkpoint BF16 y el Talker BF16 compartido.

## Requisitos de hardware

- VRAM estimada para inferencia: el servidor completo con este checkpoint BF16 y el Talker BF16 compartido alcanza un pico de 15,2 GiB en A100 80 GB (medicion del autor). El checkpoint solo ocupa 4,1 GB en disco; el resto corresponde al encoder ASR en streaming, el Talker y el estado del servidor.
- GPU recomendadas: A100 80 GB es la configuracion medida por el autor. No se han publicado mediciones para otras GPU.
- Cabe en GPU consumer: no disponible; no se han publicado mediciones para RTX 4090 u otras GPU consumer. Existe un bundle MLX 4-bit para Apple Silicon, que sugiere viabilidad en equipos Apple, pero sin cifras de memoria publicadas.
- Opciones de despliegue: servidor propio `amphionlive1.batched_server` con configuracion YAML (`config/model.yaml`), cliente web de navegador y hosts de agente del repositorio GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el autor solo indica procesamiento en tramas de 80 ms y respuesta en streaming.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia de familia, el autor publica variantes del mismo modelo con distintos tamanos:

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| AmphionLive-1.0-1.7B | 1.720.574.976 | Voz full-duplex sobre Qwen3-1.7B | Apache 2.0 | Hugging Face (checkpoint BF16 y MLX 4-bit) |
| AmphionLive-1.0-0.6B | no disponible | Voz full-duplex, variante compacta | no disponible | Hugging Face |
| AmphionLive-1.0-4B | no disponible | Voz full-duplex, variante mayor | no disponible | Hugging Face |
| AmphionLive-1.0-9B | no disponible | Voz full-duplex, variante mayor | no disponible | Hugging Face |
| AmphionLive-1.0-Talker | no disponible | Talker compartido para sintesis de voz | no disponible | Hugging Face |

No se han publicado comparativas con modelos de terceros en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al heredar el backbone Qwen3-1.7B, es razonable esperar los sesgos del modelo base, pero no hay evaluacion publicada.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasas de alucinacion; en tareas de voz con tool calling conviene validar las respuestas generadas.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible y el autor declara soporte multilingue sin listar idiomas ni niveles de calidad por idioma.
- Restricciones de licencia: las contribuciones de AmphionLive y el backbone Qwen3-1.7B son Apache 2.0; la plantilla de chat de Xiaomi MiMo conserva terminos MIT, por lo que hay que respetar ambas licencias en redistribucion.
- Dependencias externas: el sistema completo requiere el encoder ASR en streaming (nvidia/nemotron-3.5-asr-streaming-0.6b) y el Talker compartido (AmphionLive-1.0-Talker); el checkpoint por si solo no ejecuta la interaccion de voz completa.
- Requisitos de memoria: el pico medido de 15,2 GiB en A100 80 GB implica que el sistema completo no cabe en GPU consumer de 8-12 GB en configuracion BF16, y no hay mediciones publicadas para cuantizaciones en CUDA.
- Revisiones: la revision principal contiene el LoRA fusionado; para fine-tuning hay que usar la revision `54d289e0` con el backbone Qwen3-1.7B original.
- Madurez: el modelo es reciente (creado en noviembre de 2026) y cuenta con pocas descargas y likes en el Hub, por lo que la validacion comunitaria es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B
- Revision con LoRA sin fusionar: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B/tree/54d289e0cfd4b718e0fc07200a2bf1eb41fdc094
- Bundle MLX 4-bit: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B-MLX-4bit
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Paper arXiv: https://arxiv.org/abs/2612.13684
- Paper en Hugging Face: https://huggingface.co/papers/2612.13684
- Repositorio GitHub: https://github.com/AmphionTeam/AmphionLive
- Guia de configuracion GPU: https://github.com/AmphionTeam/AmphionLive/blob/main/model_serving/README.md#quick-start
- Cliente web: https://github.com/AmphionTeam/AmphionLive/blob/main/docs/get-started/hosts/web.md
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Dataset EmiliaDuplex-Compact: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex-Compact
- Pagina de demo EmiliaDuplex: https://emiliaduplex.github.io/
- Demo AmphionLive: https://amphionlive.github.io/
- Talker compartido: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Familia de checkpoints: https://huggingface.co/AmphionLive
- Variante 0.6B: https://huggingface.co/AmphionLive/AmphionLive-1.0-0.6B
- Variante 4B: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B
- Variante 9B: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B
- Plantilla de chat Xiaomi MiMo: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
