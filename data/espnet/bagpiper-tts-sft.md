# espnet/bagpiper-tts-sft

## Resumen

Bagpiper-TTS SFT es un modelo de síntesis de voz (text-to-speech) de 8.000 millones de parámetros desarrollado por el grupo ESPnet, que interpreta instrucciones en lenguaje natural libre para generar audio. A diferencia de los sistemas TTS clásicos que reciben texto plano y metadatos fijos, este modelo procesa una petición en lenguaje natural, elabora un plan intermedio junto con un caption rico en detalles y, a partir de ahí, sintetiza el audio final. Está construido sobre el modelo base espnet/bagpiper y afinado mediante supervisión (SFT) para tareas de síntesis universal.

El modelo cubre escenarios que van desde el TTS clásico hasta diálogos multi-hablante, síntesis guiada por intención, role-play, canto y escenas de habla generales. Es importante señalar que acepta únicamente instrucciones de texto: no admite audio de referencia y no es un sistema de clonación de voz. Esta restricción de diseño lo diferencia de aproximaciones como los modelos de voice cloning zero-shot.

La relevancia actual del modelo radica en su enfoque de "captioning rico" para resolver tareas de audio abiertas, una línea de investigación presentada en la Third Conference on Language Modeling. El checkpoint publicado corresponde al paso global 276.686 y se distribuye en formato nativo de ESPnet, no en formato Transformers, lo que condiciona su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Speech language model basado en transformer (ESPnet), con planificación intermedia texto-a-caption y decodificación texto-luego-audio |
| Parametros totales | 8B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint nativo en BF16 con buffer FP32) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | model.pt (checkpoint nativo ESPnet, dict `{"module": state_dict}`, 1.382 tensores) |

## Arquitectura y entrenamiento

Bagpiper-TTS es un speech language model de 8B parámetros que sigue un esquema de decodificación en dos fases: primero interpreta la instrucción en lenguaje natural y genera un plan intermedio junto con un caption descriptivo, y después produce el audio condicionado por ese caption. El checkpoint contiene 1.382 tensores: 1.381 tensores en BF16 provenientes del entrenamiento más un buffer `vocab_weight` en FP32 reconstruido de forma determinista. No incluye estado de optimizador ni de reanudación exacta.

El modelo parte de espnet/bagpiper y se afina mediante SFT (supervised fine-tuning) con datos simulados según el pipeline descrito en la publicación asociada. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, aunque remite al dataset espnet/Bagpiper_TTS_SFT_Data para consultar la disponibilidad y los términos de los datos. La validación del release se realizó con ESPnet PR #6503 (commit 1992821), Python 3.11.15, PyTorch 2.12.1+cu129, Transformers 5.5.4 y FlashAttention-3 3.0.0 sobre una NVIDIA H100 de 80 GB. Los 1.381 tensores originales coincidieron exactamente con el archivo convertido mediante `torch.equal`.

## Capacidades

- Síntesis de voz clásica a partir de texto e instrucciones en lenguaje natural.
- Diálogo multi-hablante con generación de turnos de conversación.
- Síntesis guiada por intención (intent-to-speech), donde la instrucción describe el propósito comunicativo.
- Role-play y caracterización vocal descrita mediante prompts en lenguaje natural.
- Canto (singing voice synthesis).
- Generación de escenas de habla generales y audio abierto.
- Planificación intermedia: produce un plan y un caption rico antes de generar el audio.
- Seguimiento de instrucciones en lenguaje natural libre para controlar atributos del habla.
- No soporta clonación de voz ni acepta audio de referencia.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Audiolibros y narración: el modelo puede generar narraciones con instrucciones de estilo (tono, ritmo, carácter) expresadas en lenguaje natural, sin necesidad de metadatos fijos ni audio de referencia.
- Generación de diálogos para videojuegos: al soportar multi-talker dialogue, permite sintetizar conversaciones entre varios personajes a partir de una instrucción que describa la escena y los roles.
- Prototipado de asistentes de voz: la síntesis guiada por intención facilita generar respuestas con la intención comunicativa adecuada (informar, disculparse, advertir) en fases de diseño de producto.
- Producción de contenido de role-play: útil para crear personajes con estilos vocales descritos textualmente, adecuado en pódcast de ficción o demos interactivas.
- Síntesis de canto para maquetas musicales: permite generar líneas vocales cantadas a partir de instrucciones, útil en preproducción musical.
- Generación de escenas de audio para accesibilidad: puede producir descripciones habladas y escenas de habla con distintos estilos para contenido accesible.
- Investigación en speech language models: sirve como checkpoint de referencia para experimentos de decodificación texto-luego-audio y evaluación de instrucciones en lenguaje natural.

## Benchmarks y rendimiento

Los resultados publicados en el paper (no reejecutados durante la subida al Hub) son los siguientes:

| Evaluacion | Resultado |
|---|---:|
| Seed-TTS-Eval English WER | 1,7 % |
| Cumplimiento medio de tareas avanzadas (Gemini-3-Flash) | 4,09 / 5 |
| Puntuación humana media en tareas avanzadas | 3,69 / 5 |

El nivel de propósito general se evaluó de forma cualitativa. Los resultados subjetivos basados en jueces y en muestras pequeñas no garantizan el rendimiento en prompts arbitrarios.

## Requisitos de hardware

- El release se validó en una NVIDIA H100 de 80 GB HBM3, que es el mínimo práctico documentado para cargar el checkpoint en BF16.
- VRAM estimada para inferencia en BF16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y del decodificador de audio; el entorno de referencia usó 80 GB.
- No cabe en GPUs de consumo como RTX 4090 (24 GB) en BF16 sin técnicas de cuantización no documentadas por el autor.
- Opciones de despliegue: exclusivamente el runtime nativo de ESPnet (`espnet2/speechlm/bin/inference.py`) con `config.yaml`, `inference.yaml` y `model.pt`.
- No es compatible con `from_pretrained` de Transformers ni se declara compatibilidad con vLLM.
- Requiere FlashAttention-3 3.0.0 compilado desde el repositorio de Dao-AILab (subdirectorio hopper).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bagpiper-TTS SFT | 8B | no disponible | TTS guiado por lenguaje natural, sin clonación | no disponible | Hugging Face (ESPnet) |
| Modelos TTS zero-shot con audio de referencia | no disponible | no disponible | Clonación de voz a partir de audio | no disponible | no disponible |
| Modelos TTS clásicos con metadatos fijos | no disponible | no disponible | Control mediante etiquetas y hablantes predefinidos | no disponible | no disponible |

No se dispone de datos comparativos verificables de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El modelo puede alucinar atributos, pronunciar mal o alterar el texto, confundir hablantes y fallar en timing o tono.
- Puede producir artefactos o contenido inseguro.
- El benchmark principal es en inglés; el soporte multilingüe no está disponible.
- Los controles en lenguaje natural son menos deterministas que los metadatos fijos.
- Los prompts descriptivos pueden solicitar personas o estilos reconocibles incluso sin audio de referencia.
- No debe usarse para suplantación de identidad, medios engañosos, acoso, vigilancia, autenticación ni para implicar que una persona real dijo algo que no dijo.
- Debe divulgarse el audio sintético cuando pueda confundirse con una grabación real.
- La licencia no está disponible en la información proporcionada, por lo que el uso comercial requiere verificación adicional.
- El despliegue exige el runtime nativo de ESPnet y FlashAttention-3, lo que limita la portabilidad.
- No es un sistema de clonación de voz ni acepta audio de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/espnet/bagpiper-tts-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/espnet/Bagpiper_TTS_SFT_Data
- Paper Bagpiper (OpenReview): https://openreview.net/forum?id=FuHs64E3X6
- Paper en arXiv: https://arxiv.org/html/2602.05220v4
- ESPnet PR #6503: https://github.com/espnet/espnet/pull/6503
- Repositorio ESPnet (rama de validación): https://github.com/jctian98/espnet
- FlashAttention: https://github.com/Dao-AILab/flash-attention
- Checkpoint fuente: https://huggingface.co/JinchuanTian/bagpipier_tts_ckpt
