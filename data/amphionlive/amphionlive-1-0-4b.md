# AmphionLive/AmphionLive-1.0-4B

## Resumen

AmphionLive-1.0-4B es un modelo de interaccion por voz full-duplex desarrollado por AmphionLive, construido como un fine-tune del backbone Qwen3-4B. Su rasgo diferencial es que procesa el audio entrante en tramas de 80 ms mientras genera la respuesta hablada, lo que permite que el usuario interrumpa a mitad de turno, algo que los modelos de voz por turnos tradicionales no soportan. El checkpoint integra un Thinker en BF16 con el adaptador LoRA ya fusionado sobre Qwen3-4B, junto con tokenizer, plantilla de chat, proyector de audio y cabezas duplex.

El modelo tiene 4.022.468.096 parametros (unos 4B) y se distribuye en formato safetensors con un tamano de repositorio de 9,0 GB. Se publica bajo licencia Apache 2.0 y esta pensado para conversacion de voz en tiempo real: preguntas y respuestas habladas, llamadas a herramientas y delegacion de tareas largas a un agente backend mediante el harness de AmphionLive. La relevancia actual reside en que ofrece un pipeline full-duplex abierto y reproducible, con un servidor batcheado que en frio y con una respuesta en streaming consume un pico de 19,9 GiB en una A100 de 80 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3-4B) con proyector de audio y cabezas duplex; Thinker en BF16 con LoRA fusionado |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el checkpoint principal; existe un bundle MLX 4-bit para Apple Silicon |
| Idiomas soportados | no disponible (la model card lo describe como multilingue sin listar idiomas) |
| Licencia | Apache 2.0 (backbone Qwen3-4B Apache 2.0; plantilla de chat Xiaomi MiMo MIT) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B y anade un proyector de audio que mapea las representaciones acusticas al espacio del backbone, mas unas cabezas duplex que gestionan la entrada y salida simultaneas de audio. El procesamiento se realiza en tramas de 80 ms, lo que habilita el comportamiento full-duplex: el modelo escucha mientras habla y puede ser interrumpido. La model card indica que el checkpoint principal lleva el adaptador LoRA fusionado en el Thinker, y que la revision `d179bd15` conserva los pesos LoRA sin fusionar junto con el proyector de audio y las cabezas duplex, para quien quiera hacer fine-tuning sobre Qwen3-4B original.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. Si se menciona el dataset EmiliaDuplex como recurso asociado. La plantilla de chat incluida sigue la de Xiaomi MiMo. El despliegue de referencia combina el checkpoint con un encoder ASR en streaming (nvidia/nemotron-3.5-asr-streaming-0.6b) y un Talker compartido (AmphionLive-1.0-Talker), con el campo `talker_bridge: false` en la configuracion del servidor.

## Capacidades

- Interaccion de voz full-duplex: procesa audio entrante en tramas de 80 ms mientras genera la respuesta, permitiendo interrupciones a mitad de turno.
- Audio-to-audio: pipeline declarado como `audio-to-audio`, con entrada y salida de voz.
- Preguntas y respuestas por voz en tiempo real mediante el harness de AmphionLive.
- Llamada a herramientas (tool calling) desde el flujo de voz.
- Delegacion de tareas largas a un agente backend, orientada a escenarios de agente de codigo.
- Capacidades multilingues declaradas por el autor, sin listado de idiomas.
- Razonamiento y generacion de texto heredados del backbone Qwen3-4B.
- Modo de pensamiento (etiquetas think) heredado del backbone Qwen3.

## Casos de uso

- Atencion al cliente por voz: el modelo mantiene conversaciones habladas donde el usuario puede interrumpir y corregir a mitad de respuesta, gracias al procesamiento en tramas de 80 ms, algo critico en soporte telefonico.
- Asistente de voz para preguntas y respuestas: integrado en el servidor batcheado de AmphionLive y conectado desde un cliente de navegador, responde consultas habladas en streaming.
- Agente de codigo por voz: mediante el harness, el modelo delega tareas largas a un agente backend, de modo que el usuario dicta una peticion y el sistema ejecuta el trabajo de codigo.
- Kioscos y terminales interactivos: el comportamiento full-duplex permite que un usuario interrumpa una explicacion larga sin esperar a que termine el turno.
- Prototipado de investigacion en interaccion por voz: al ser Apache 2.0 y publicar la revision con LoRA sin fusionar, sirve como base para experimentos de fine-tuning sobre Qwen3-4B.
- Despliegue en portatiles Apple Silicon: el bundle MLX 4-bit permite ejecutar el modelo en equipos con memoria unificada, para demos y pruebas locales.
- Evaluacion de pipelines ASR + LLM + TTS: el servidor de referencia combina un encoder ASR en streaming, el Thinker y un Talker compartido, util para medir latencia extremo a extremo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra de rendimiento documentada es el pico de memoria del servidor completo: 19,9 GiB desde arranque en frio hasta una respuesta en streaming, sobre una A100 de 80 GB con el checkpoint BF16 y el Talker BF16 compartido.

## Requisitos de hardware

- VRAM estimada: el checkpoint BF16 ocupa 9,0 GB en disco; el servidor completo con encoder ASR y Talker alcanza un pico de 19,9 GiB en una A100 de 80 GB.
- GPU recomendadas: A100 80 GB es la configuracion medida por el autor; por el pico de 19,9 GiB, cabria en GPUs de 24 GB o mas si el despliegue se ajusta, aunque no hay mediciones publicadas en esas tarjetas.
- Consumer GPU: no hay datos publicados de ejecucion en RTX 4090 u otras consumer GPU; el bundle MLX 4-bit esta orientado a Apple Silicon.
- Opciones de despliegue: servidor batcheado propio (`python -m amphionlive1.batched_server`) con configuracion YAML; cliente de navegador para el harness; bundle MLX 4-bit para Apple Silicon. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se conoce el pico de memoria de 19,9 GiB.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia interna de la misma familia, el autor publica checkpoints de 0,6B, 1,7B y 9B, ademas del Talker compartido, pero no se incluyen cifras comparativas de rendimiento.

## Limitaciones y advertencias

- No hay datos publicados de benchmarks, por lo que el rendimiento real frente a alternativas no esta cuantificado.
- La lista de idiomas soportados no esta disponible; el autor solo declara que es multilingue.
- La longitud de contexto no esta documentada.
- El despliegue de referencia depende de componentes externos (encoder ASR en streaming y Talker compartido), lo que anade complejidad y consumo de memoria.
- El checkpoint principal lleva el LoRA fusionado; para fine-tuning hay que usar la revision `d179bd15` con los pesos sin fusionar.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; al heredar el backbone Qwen3-4B, son aplicables los riesgos habituales de un LLM de ese tamano.
- Licencia Apache 2.0 permite uso comercial, pero la plantilla de chat de Xiaomi MiMo mantiene terminos MIT y el backbone Qwen3-4B su propia licencia Apache 2.0; conviene revisar los ficheros de licencia incluidos.
- El modelo esta orientado a interaccion de voz; no se documentan capacidades de vision ni de audio mas alla del pipeline audio-to-audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B
- Revision con LoRA sin fusionar: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B/tree/d179bd15affa2ec80acdf13ccef433fdd2922732
- Bundle MLX 4-bit: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B-MLX-4bit
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Talker compartido: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Checkpoints de la familia: https://huggingface.co/AmphionLive
- Checkpoint 0.6B: https://huggingface.co/AmphionLive/AmphionLive-1.0-0.6B
- Checkpoint 1.7B: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B
- Checkpoint 9B: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B
- Codigo fuente y documentacion: https://github.com/AmphionTeam/AmphionLive
- Guia de configuracion GPU: https://github.com/AmphionTeam/AmphionLive/blob/main/model_serving/README.md#quick-start
- Cliente de navegador: https://github.com/AmphionTeam/AmphionLive/blob/main/docs/get-started/hosts/web.md
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Demo: https://amphionlive.github.io/
- Video de demo: https://github.com/user-attachments/assets/015eff0a-51cc-449b-afa2-a86dda7dd1e7?raw=1
- Paper: https://arxiv.org/abs/2612.13684
- Paper en Hugging Face: https://huggingface.co/papers/2612.13684
- Plantilla de chat Xiaomi MiMo: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
