# ArifiLabs/WeSpeaker-ResNet34-LM-GGUF

## Resumen

WeSpeaker-ResNet34-LM-GGUF es la conversión a formato GGUF del modelo de reconocimiento e identificación de hablante `Wespeaker/wespeaker-voxceleb-resnet34-LM`, una red ResNet34-LM desarrollada por el proyecto WeSpeaker (WeNet) que produce embeddings de voz de 256 dimensiones. El modelo original está entrenado sobre VoxCeleb y se utiliza para tareas de speaker verification y speaker recognition: comparar la huella vocal de un audio con voces previamente registradas para determinar si pertenecen a la misma persona.

La aportación de ArifiLabs consiste en un único fichero GGUF en precisión F16 de 12,7 MiB, ejecutable en CPU pura mediante su runtime nativo en C++20 `llama-voice.cpp`, sin requerir Python ni VRAM de GPU. Según la model card, el autor reporta 37,3x de tiempo real en CPU y un 0,00 % de EER con AUC de 1,0000 sobre un conjunto propio de 122 clips de campo lejano en interior, lo que lo sitúa como primera opción entre los siete modelos de hablante que probaron.

Su relevancia práctica radica en que permite incorporar identificación de hablante y bloqueo de eco de TTS en aplicaciones de voz locales con huella de memoria mínima (12,7 MiB), algo poco habitual en modelos de speaker embedding, que suelen distribuirse como checkpoints PyTorch de mayor tamaño y con dependencias de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet34-LM (red convolucional residual con embedding de hablante de 256 dimensiones) |
| Parametros totales | 6.630.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embedding de audio, no generativo) |
| Tipos de cuantizacion | F16 (unico fichero publicado: `wespeaker-resnet34-f16.gguf`) |
| Idiomas soportados | en (segun metadatos del Hub; el modelo opera sobre audio, no sobre texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es una ResNet34-LM de WeSpeaker, una red convolucional residual de 34 capas con una capa de pooling estadístico (LM, *logarithmic mean*) que agrega las activaciones a lo largo del eje temporal y produce un vector de embedding de 256 dimensiones por segmento de audio. Este embedding se emplea para calcular similitud coseno entre voces, que es la base de las tareas de verificación (¿son la misma persona?) e identificación (¿a cuál de los hablantes registrados corresponde?).

El modelo original se entrena sobre el corpus VoxCeleb, un conjunto de audio de habla espontánea extraído de vídeos, con el objetivo de minimizar la distancia intra-clase y maximizar la inter-clase en el espacio de embeddings. La model card no detalla el número de tokens, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un modelo de embedding). La conversión a GGUF la realiza el script `tools/convert_wespeaker_to_gguf.py` del repositorio `ArifiLabs/llama-voice.cpp`, que reimplementa la inferencia en C++20 (`src/models/speaker_id.cpp`). La model card menciona además mejoras a nivel de runtime: *Adaptive VoicePrints* con triple guarda, clustering automático de invitados y memoria por hablante, que son funcionalidades del servidor `llama-voice-server`, no del modelo en sí.

## Capacidades

- Extracción de embeddings de hablante de 256 dimensiones a partir de audio.
- Verificación de hablante (1:1): comparar dos audios para decidir si pertenecen a la misma voz.
- Identificación de hablante (1:N): asignar un audio a uno de los hablantes registrados (VoicePrints).
- Bloqueo de eco de TTS: detectar si el audio entrante corresponde a la propia voz sintetizada del sistema.
- Clustering automático de invitados y memoria por hablante (funcionalidad del runtime `llama-voice.cpp`, no del modelo).
- Ejecución en CPU pura sin VRAM de GPU (0 MiB según la model card).
- No es un modelo generativo: no produce texto, no soporta tool calling, ni razonamiento multi-paso, ni capacidades multilingües de texto.

## Casos de uso

- Identificación de hablante en el hogar: el modelo permite registrar las voces de los miembros de una casa como VoicePrints y etiquetar cada fragmento de audio entrante con el hablante correspondiente, con 12,7 MiB de huella y sin GPU.
- Bloqueo de eco de TTS en asistentes locales: al detectar que el audio captado por el micrófono coincide con la voz sintetizada por el propio sistema, se evita que el asistente se responda a sí mismo en bucles de conversación.
- Atención al cliente con verificación de identidad por voz: en un flujo telefónico o de VoIP, el embedding del audio del cliente se compara contra el VoicePrint registrado para autenticar la llamada antes de dar acceso a información sensible.
- Control de acceso físico o lógico: integrado en un pipeline de audio en tiempo real, el modelo puede verificar en CPU que la persona que habla es quien dice ser antes de desbloquear una puerta o una sesión.
- Anonimización y etiquetado de grabaciones: en un pipeline de post-procesado de reuniones o entrevistas, los embeddings permiten agrupar segmentos por hablante y asignar etiquetas antes de transcribir o publicar el audio.
- Detección de voces no registradas: en un sistema de vigilancia o monitorización de audio, el modelo puede marcar segmentos cuyo embedding no supera el umbral de similitud con ningún hablante conocido, para revisión posterior.
- Integración con diarización: combinado con `Nemotron-3-Diarization-GGUF` (según la model card), permite construir líneas temporales de reuniones con varios hablantes solapados y etiquetas nominales por hablante.

## Benchmarks y rendimiento

La model card reporta los siguientes resultados sobre un conjunto propio de 122 clips de campo lejano en interior:

| Metrica | Valor | Contexto |
|---|---|---|
| EER | 0,00 % | 122 clips de campo lejano en interior |
| AUC | 1,0000 | Mismo conjunto |
| Posicion en comparativa | #1 de 7 modelos de hablante probados | Mismo conjunto |
| Throughput | 37,3x RT | CPU pura, 0 MiB VRAM |

No se han publicado resultados de benchmarks estandar (VoxCeleb EER, etc.) en la informacion disponible. Los datos anteriores provienen del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 MiB (el fichero F16 ocupa 12,7 MiB y se ejecuta en CPU según la model card).
- GPU recomendadas: no aplica; el modelo está pensado para ejecución en CPU. La model card no menciona aceleración por GPU.
- Cabe en cualquier equipo: 12,7 MiB de disco y unos pocos MB de RAM en tiempo de ejecución.
- Opciones de despliegue: `llama-voice-cli` y `llama-voice-server` del proyecto `ArifiLabs/llama-voice.cpp`. No se menciona soporte en vLLM, llama.cpp estándar, Ollama ni TGI en la información disponible.
- Latencia y throughput: 37,3x tiempo real en CPU pura según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeSpeaker-ResNet34-LM-GGUF (este) | 6.630.080 | no aplica (embedding) | 0,00 % EER, AUC 1,0000 en 122 clips propios | Apache-2.0 | GGUF, 12,7 MiB |
| Wespeaker/wespeaker-voxceleb-resnet34-LM | no disponible | no aplica (embedding) | no disponible en la informacion proporcionada | Apache-2.0 | Checkpoint PyTorch original |
| Nemotron-3-Diarization-GGUF | no disponible | no aplica | no disponible | no disponible | GGUF (mencionado como complementario) |

La model card indica que el modelo quedó en primera posición entre siete modelos de hablante evaluados, pero no detalla cuáles son los otros seis ni sus resultados. No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas como ECAPA-TDNN o x-vector.

## Limitaciones y advertencias

- El benchmark reportado (122 clips propios, EER 0,00 %) procede del propio autor y no ha sido validado de forma independiente; un EER de 0,00 % en un conjunto tan pequeño no es representativo de condiciones reales diversas.
- Entrenado sobre VoxCeleb (audio en inglés y condiciones de grabación de vídeo); el rendimiento puede degradarse con acentos no representados, ruido severo, reverberación o canales telefónicos.
- El modelo produce embeddings, no texto: no debe esperarse ninguna capacidad de generación, razonamiento o tool calling.
- Los metadatos del Hub declaran únicamente el idioma `en`, aunque al operar sobre audio la noción de idioma es indirecta.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `Wespeaker/wespeaker-voxceleb-resnet34-LM` y del corpus VoxCeleb (uso no comercial en su licencia original).
- Las funcionalidades de VoicePrints adaptativos, clustering de invitados y memoria por hablante pertenecen al runtime `llama-voice.cpp`, no al fichero GGUF; su comportamiento depende de la versión del servidor.
- Solo se publica una cuantización F16; no hay versiones Q4, Q8 ni otras que permitan reducir aún más el tamaño.
- El repositorio tiene 0 GB declarados en el Hub y 109 descargas en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArifiLabs/WeSpeaker-ResNet34-LM-GGUF
- Modelo base: https://huggingface.co/Wespeaker/wespeaker-voxceleb-resnet34-LM
- Runtime C++20: https://github.com/ArifiLabs/llama-voice.cpp
- Colección de GGUFs de voz: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
