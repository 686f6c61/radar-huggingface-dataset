# fishaudio/realtime1-mini-atd

## Resumen

Fish Audio Realtime1-Mini-ATD es un modelo de deteccion automatica de turno (Automatic Turn Detection, ATD) disenado especificamente para agentes de voz en tiempo real. Forma parte de la suite Fish Audio Realtime1-Mini de speech-to-speech, junto con el modelo `realtime1-mini-thinker` y un modulo TTS. A diferencia de los detectores de actividad vocal (VAD) clasicos, este modelo analiza la semantica del habla del usuario para distinguir entre pausas, retroalimentaciones ("uh-huh"), interrupciones reales (barge-in) y finales de turno confirmados.

El modelo procesa audio de microfono a 16 kHz en fragmentos de 320 ms y emite, para cada fragmento, una distribucion de probabilidad de 8 clases sobre estados de fondo y eventos de turno. Esto permite a un agente de voz decidir si debe seguir hablando, detenerse, empezar a redactar una respuesta o cancelarla si el usuario retoma la palabra. Con 4.860 millones de parametros y una arquitectura hibrida que combina Gated DeltaNet con atencion GQA, el modelo esta pensado para despliegue en produccion con latencia baja en GPU.

Su relevancia actual radica en que los agentes de voz conversacionales necesitan gestionar la toma de turno de forma natural: ignorar confirmaciones que no interrumpen, detectar barge-ins reales y anticipar respuestas sin reproducirlas hasta confirmar el final del turno del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: encoder de audio causal (32 capas) + backbone hibrido (24 Gated DeltaNet + 8 GQA) |
| Parametros totales | 4.864.492.416 (4,86 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 300 frames (128-bin log-mel continuo) por fragmento de 320 ms; no se especifica contexto conversacional acumulado |
| Tipos de cuantizacion | BF16 (pesos en safetensors BF16); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (el modelo opera sobre audio, no texto) |
| Licencia | fish-audio-community-license-v1.1 |
| Formato de pesos | safetensors (951 tensores BF16, ~9,73 GB) |

## Arquitectura y entrenamiento

El modelo sigue un pipeline de tres etapas. Primero, un encoder de audio causal de 32 capas procesa fragmentos de 320 ms de audio a 16 kHz, representados como log-mel continuo de 128 bins con una ventana de 300 frames, produciendo 4 embeddings de audio por fragmento. Despues, un backbone hibrido de 24 capas Gated DeltaNet y 8 capas de atencion GQA (Grouped Query Attention) genera una distribucion de 8 probabilidades en fp32. Finalmente, una cadena de decodificacion (`decode_chain.py`) traduce esas probabilidades en acciones concretas para el agente de voz.

La innovacion principal es el uso de Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente que reduce el coste computacional frente a la atencion cuadratica estandar, algo critico para inferencia en streaming con latencia baja. El modelo recibe como entrada el flujo de audio del usuario y un token de estado del asistente (`asst_playing` o `asst_idle`) por fragmento, lo que le permite condicionar sus decisiones al hecho de si el asistente esta hablando o no. No se han publicado detalles sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Deteccion automatica de turno en tiempo real con resolucion de 320 ms por fragmento.
- Clasificacion en 8 clases: 3 estados de fondo (silencio del usuario, usuario hablando, sonido de terceros) y 5 eventos de turno (toma de turno/barge-in, backchannel, fin de turno anticipado, reanudacion de turno, fin de turno confirmado).
- Distincion entre retroalimentaciones no interruptivas ("uh-huh", "si") y barge-ins reales que deben detener la respuesta del asistente.
- Redaccion anticipada de respuestas (eager turn end) con cancelacion si el usuario retoma la palabra.
- Condicionamiento por estado del asistente (hablando o inactivo) mediante token de estado por fragmento.
- Procesamiento de audio crudo de microfono a 16 kHz mono float32, sin normalizacion de pico.
- Inferencia en streaming con cache incremental de 8 tokens por fragmento.
- No realiza generacion de texto, codigo, vision ni tool calling: es un clasificador de eventos de turno sobre audio.

## Casos de uso

- Agentes de voz en atencion al cliente: el modelo permite que el asistente ignore confirmaciones del usuario ("si", "vale") mientras habla y solo se detenga ante interrupciones reales, mejorando la fluidez de conversaciones multi-turno.
- Deteccion de barge-in en asistentes conversacionales: cuando el usuario interrumpe al asistente, el modelo emite `user_turn_taken` y el sistema detiene inmediatamente la reproduccion de audio en curso.
- Redaccion anticipada de respuestas: tras un `user_turn_end_eager`, el agente puede empezar a generar la respuesta en segundo plano sin reproducirla, reduciendo la latencia percibida cuando el usuario confirma que ha terminado.
- Gestion de cancelacion de borradores: si el usuario retoma la palabra tras una pausa (`user_turn_resumed`), el sistema cancela el borrador y vuelve a escuchar, evitando respuestas prematuras.
- Filtrado de audio de terceros: el modelo clasifica sonidos de fondo o voces de terceros como `background_third_party`, evitando que el agente interprete ruido ambiental como turno del usuario.
- Integracion en pipelines de voice agents en produccion: al emitir una distribucion de probabilidad por fragmento, permite umbrales configurables y logica de confirmacion (ventana de confirmacion o timeout de silencio) adaptada a cada caso de uso.
- Evaluacion offline de grabaciones: el modo CLI con `quickstart.py` permite procesar WAV de 16 kHz y generar predicciones en JSONL para analizar el comportamiento del detector sobre conversaciones reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9,3 GiB en BF16 para una instancia del modelo (951 tensores BF16, ~9,73 GB de pesos).
- GPU recomendadas: probado en NVIDIA H200; cualquier GPU CUDA con soporte BF16 y al menos ~10 GB de VRAM deberia poder ejecutarlo.
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) en BF16; no se documentan cuantizaciones de menor precision.
- Opciones de despliegue: PyTorch con SDPA (funciona out of the box); `flash-attn`, `flash-linear-attention` y `causal-conv1d` son opcionales. Se proporciona un `AtdStreamingEngine` para streaming y carga directa via `AutoModel` con `trust_remote_code=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el modelo procesa fragmentos de 320 ms con cache incremental de 8 tokens por fragmento.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas frente a otros detectores de turno (como los basados en VAD o clasificadores semanticos de turno) en la informacion proporcionada. Como referencia estructural, los detectores de turno clasicos basados en VAD no analizan semantica y no distinguen backchannels de barge-ins, mientras que este modelo emite una distribucion de 8 clases por fragmento de 320 ms.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| fishaudio/realtime1-mini-atd | 4,86 B | Ventana de 300 frames por fragmento de 320 ms | fish-audio-community-license-v1.1 | Hugging Face |
| Detectores de turno basados en VAD | No disponible | No aplica | Variable | Multiples |
| Clasificadores semanticos de turno | No disponible | No disponible | Variable | No disponible |

## Limitaciones y advertencias

- El modelo es un clasificador de eventos de turno sobre audio; no genera texto ni respuestas, por lo que debe combinarse con un modelo de lenguaje y un modulo TTS en la suite Realtime1-Mini.
- No se documentan sesgos conocidos ni el comportamiento del modelo con acentos, idiomas o condiciones de ruido especificas.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existen riesgos de falsos positivos o negativos en la clasificacion de eventos de turno (por ejemplo, interpretar ruido como barge-in o ignorar una interrupcion real).
- La licencia fish-audio-community-license-v1.1 es una licencia comunitaria con condiciones especificas; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- La longitud de contexto se limita a la ventana de 300 frames por fragmento; no se especifica memoria conversacional acumulada.
- Requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar codigo personalizado del autor.
- El modelo se probo en NVIDIA H200; no se documenta el rendimiento en GPUs de menor gama ni con cuantizaciones.
- El numero de descargas (19) y likes (3) es bajo, lo que sugiere un modelo reciente con poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/fishaudio/realtime1-mini-atd
- Fish Audio (plataforma): https://fishaudio.org/en
- Fish Audio (version en frances): https://fishaudio.org/fr
