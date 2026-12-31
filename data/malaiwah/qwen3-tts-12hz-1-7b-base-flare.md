# malaiwah/Qwen3-TTS-12Hz-1.7B-Base-FLARE

## Resumen

Qwen3-TTS-12Hz-1.7B-Base-FLARE es un núcleo de ejecución (runtime core) preparado por el usuario malaiwah con la herramienta Hyperflare (`flare`, de NVIDIA) a partir del checkpoint `Qwen/Qwen3-TTS-12Hz-1.7B-Base` de Alibaba Qwen. Se trata de un modelo de texto a voz (TTS) de 1,7 mil millones de parámetros empaquetado con 7 grafos CUDA estáticos que capturan los cinco submodelos de la arquitectura original, de modo que todo el pipeline de síntesis se ejecuta de forma nativa y en streaming sobre GPU.

El paquete añade varios componentes que el checkpoint base no incluye por sí solo: un codificador de hablante ECAPA-TDNN, el codificador de códecs neuronales Mimi a 12,5 Hz, nueve voces predefinidas (`aiden`, `dylan`, `eric`, `ono_anna`, `ryan`, `serena`, `sohee`, `uncle_fu` y `vivian`) tomadas de la variante CustomVoice, el Talker de 28 capas con su CodePredictor autorregresivo de 15 códecs y el vocoder causal de 16 tramas. El resultado es un modelo que soporta clonación de voz zero-shot con aprendizaje en contexto, control de emoción o estilo mediante instrucciones en lenguaje natural y generación de audio PCM a 24 kHz en tramas de 80 ms.

Su relevancia reside en el despliegue: el autor reporta 6,22 GiB de VRAM residente y una tasa de tiempo real (RTF) de 0,271–0,278 sobre una RTX PRO 6000 Blackwell, lo que permite ejecutar síntesis de voz con clonación en GPUs de consumo de 12 GB o más. La licencia es Apache 2.0 y el repositorio ocupa 4,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Talker de 28 capas y 2.048 dim (Qwen3) + CodePredictor de 5 capas, 1.024 dim y 15 codebooks; codificador de hablante ECAPA-TDNN; códec neuronal Mimi a 12,5 Hz (SEANet + Transformer de 8 capas y 512 dim + RVQ de 16 codebooks); vocoder causal de 16 tramas |
| Parametros totales | 1,7 B (nombre del checkpoint base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens; audio de referencia de hasta 30 s (720.000 muestras a 24 kHz) y hasta 375 tramas de prosodia |
| Tipos de cuantizacion | BF16 (Talker, CodePredictor y SpeakerEncoder) y FP32 (códecinas Mimi, vocoder y base mel DFT/Slaney) |
| Idiomas soportados | Ingles, chino, japones y coreano segun la documentacion del autor; el campo de idiomas de la ficha de Hugging Face figura como no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4,30 GiB almacenados en la rama `gb202`) |

## Arquitectura y entrenamiento

El paquete no reentrena el modelo, sino que lo recompila en 7 grafos CUDA estáticos (`init`, `restore`, `snapshot`, `resume`, `audio_encode`, `prefill_512` y `decode_1`) generados con `ignition-audio` a partir de un snapshot BF16 fijado (commit `fd4b254389122332181a7c3db7f27e918eec64e3`). El codificador de hablante ECAPA-TDNN convierte una referencia mono de 24 kHz de hasta 30 s en un embedding x-vector de 2.048 dimensiones; el codificador Mimi de 12,5 Hz extrae 16 codebooks de prosodia para la clonación por aprendizaje en contexto; y el Talker de 28 capas, acoplado a un pequeño proyector de 2.048 a 1.024 dimensiones y a un CodePredictor autorregresivo de 15 codebooks, genera los tokens acústicos. El vocoder decodifica 1.920 muestras float32 a 24 kHz por paso, es decir, 80 ms a 12,5 Hz.

No se dispone de información sobre el dataset de entrenamiento, el volumen de tokens, la composición de los corpus ni el uso de RLHF o DPO en el checkpoint base. Sí se documentan dos capacidades de condicionamiento heredadas de Qwen3-TTS: instrucciones en lenguaje natural para modular emoción o estilo (`supports_instructions: true`) y condicionamiento por transcripción de referencia para clonación ICL (`supports_ref_text: true`). Las voces `dylan` y `eric` incorporan selección automática del dialecto de Pekín (token 2074) y de Sichuan (token 2062).

## Capacidades

- Síntesis de voz a 24 kHz con salida PCM float32 en tramas de 80 ms a 12,5 Hz.
- Nueve voces predefinidas (seis masculinas y tres femeninas) con archivos de voz semilla incluidos en `preset-voices/`.
- Clonación de voz zero-shot mediante aprendizaje en contexto: embedding de hablante de 2.048 dimensiones más 16 codebooks de prosodia y transcripción de referencia.
- Control de emoción y estilo mediante instrucciones en lenguaje natural.
- Síntesis en streaming con latencia de primer audio reportada de 45,19 ms.
- Reconocimiento y selección de dialectos chinos (Pekín y Sichuan) para determinadas voces.
- API compatible con OpenAI: puntos de acceso `/v1/audio/speech` y `/v1/audio/voices`.
- Integración con un servidor TTS (`--backend flare`) y una interfaz web de gestión de clones de voz.
- No es un modelo de propósito general: no realiza razonamiento, generación de código, visión ni tool calling.

## Casos de uso

- Atención al cliente automatizada: el modelo sintetiza respuestas multi-turno con una de las nueve voces predefinidas y ajuste de tono mediante instrucciones, con streaming de 80 ms que reduce la latencia percibida en IVR y agentes telefónicos.
- Clonación de voz para accesibilidad: con una grabación de hasta 30 s y su transcripción exacta se registra una voz personal mediante `/v1/audio/voices` y se usa para leer contenido a personas con dificultad para hablar.
- Audiolibros y narración de contenidos: la capacidad de modular emoción y estilo permite variar la interpretación de un mismo texto sin generar varios modelos, y las tramas PCM en streaming permiten alimentar un reproductor sin esperar a la síntesis completa.
- Doblaje multilingüe: el soporte documentado de inglés, chino, japonés y coreano permite producir pistas de audio para vídeo manteniendo la misma voz en todos los idiomas.
- Servidores TTS compatibles con OpenAI: el repositorio `qwen3-tts-server` con `--backend flare` expone `/v1/audio/speech` y `/v1/audio/voices`, de modo que aplicaciones que ya usan el cliente de OpenAI pueden sustituir el backend sin cambios de código.
- Evaluación acústica en pipeline: el autor verificó el 100 % de inteligibilidad de ida y vuelta usando el núcleo ASR acompañante `Qwen3-ASR-1.7B-FLARE`, lo que sirve de plantilla para construir pruebas automáticas de calidad de voz en CI.
- Prototipado de asistentes de voz en GPU de consumo: con 6,22 GiB de VRAM residente se puede montar un servidor local de síntesis en una RTX 5070, 5080 o 5090 sin infraestructura de centro de datos.

## Benchmarks y rendimiento

El autor publica mediciones de tiempo de ejecución en una NVIDIA RTX PRO 6000 Blackwell con CUDA 13.2. No se han publicado resultados de benchmarks convencionales (WER, MOS u otros) en la información disponible.

| Metrica | Valor |
|---|---|
| Arranque en frio hasta estado operativo | 2,0 s |
| VRAM residente | 6.374 MiB (6,22 GiB) |
| Tiempo hasta el primer audio (TTFA) | 45,19 ms |
| RTF con streaming de PCM de 80 ms | 0,272 (3,68x tiempo real; 6,32 s de audio en 1.721,2 ms) |
| RTF con voces predefinidas (9 voces, en-ing/zh/ja/ko) | 0,272–0,278 |
| RTF con clonación ICL completa | 0,271 (8,48 s de audio en 2.295,1 ms) |
| Inteligibilidad de ida y vuelta con Qwen3-ASR-1.7B | 100 % |

## Requisitos de hardware

- VRAM residente medida: 6,22 GiB (6.374 MiB) en la rama `gb202` con tensor paralelismo 1.
- Hardware objetivo declarado: RTX 5070 12 GB o superior, RTX 5080 16 GB, RTX 5090 32 GB y RTX PRO 6000 Blackwell 96 GB, con SM120.
- Cabe en GPU de consumo desde 12 GB de VRAM; las mediciones del autor son sobre una tarjeta de centro de datos Blackwell, no sobre consumidores.
- Almacenamiento: 4,30 GiB de pesos safetensors y 4,5 GB de tamaño total de repositorio.
- Despliegue: runtime `flare` mediante `flare download` y `flare run` sobre el servidor de puerto 8015; servidor compatible con OpenAI en `malaiwah/qwen3-tts-server` con `--backend flare`.
- Números de vLLM, llama.cpp, Ollama o TGI: no disponibles. El empaquetado depende de los grafos CUDA de Hyperflare, por lo que no hay una ruta de despliegue alternativa documentada.
- Latencia y rendimiento: TTFA de 45,19 ms y RTF de 0,271–0,278 según la tabla anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / referencia | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-Base-FLARE | 1,7 B | 2.048 tokens; 30 s de audio de referencia | RTF 0,271–0,278; TTFA 45,19 ms en RTX PRO 6000 | Apache 2.0 | Hugging Face, rama `gb202` |
| Qwen3-TTS-12Hz-1.7B-Base (original) | 1,7 B | No disponible en la información proporcionada | No disponible | Apache 2.0 (según el modelo base) | Hugging Face (`Qwen/Qwen3-TTS-12Hz-1.7B-Base`) |
| Qwen3-TTS-12Hz-1.7B-CustomVoice | 1,7 B | No disponible | No disponible | No disponible | Hugging Face (`Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice`), origen de las nueve voces predefinidas |
| Qwen3-ASR-1.7B-FLARE | 1,7 B | Núcleo de reconocimiento de voz, no de síntesis | Uso como verificador del TTS | Apache 2.0 | Hugging Face (`malaiwah/Qwen3-ASR-1.7B-FLARE`) |

## Limitaciones y advertencias

- La ficha de Hugging Face figura con 0 descargas y 0 me gusta y fue creada el mismo día de la consulta, por lo que la validación de la comunidad es nula.
- Todas las métricas proceden de una única GPU (RTX PRO 6000 Blackwell, SM120, CUDA 13.2); el rendimiento en GPUs de consumo no está medido. El repositorio de Hyperflare figura bajo el espacio de NVIDIA y su disponibilidad no se ha verificado en la información proporcionada.
- El objetivo de hardware declarado es SM120 (Blackwell); no hay confirmación de funcionamiento en generaciones anteriores.
- La lista de idiomas procede de la documentación del autor (inglés, chino, japonés y coreano); la ficha de Hugging Face no declara idiomas soportados.
- La clonación de voz puede utilizarse para suplantar identidades; la licencia Apache 2.0 no impone restricciones de uso sobre la voz, por lo que el consentimiento y las obligaciones legales recaen en quien despliega.
- No se documenta el dataset de entrenamiento del modelo base, lo que impide evaluar sesgos de acento, género o idioma.
- Riesgo de alucinación acústica e inestabilidad en textos atípicos: no se publican mediciones de WER ni MOS.
- La salida es PCM float32 a 24 kHz; el ejemplo de streaming utiliza PCM s16le, de modo que la conversión de formato debe gestionarse en el cliente.
- La ventana de 2.048 tokens y los 30 s de audio de referencia limitan la longitud de las entradas y de las voces clonadas.
- El despliegue alternativo a `flare` no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/malaiwah/Qwen3-TTS-12Hz-1.7B-Base-FLARE
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Variante CustomVoice (origen de las voces): https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Núcleo ASR acompañante: https://huggingface.co/malaiwah/Qwen3-ASR-1.7B-FLARE
- Servidor TTS compatible con OpenAI: https://github.com/malaiwah/qwen3-tts-server
- Servidor ASR compatible con OpenAI: https://github.com/malaiwah/qwen3-asr-server
- Interfaz web de clones de voz: https://github.com/malaiwah/qwen3-tts-ui
- Núcleo de audio y omni: https://huggingface.co/malaiwah/moshiko-pytorch-bf16-FLARE
- Núcleo omni MiniCPM-o: https://huggingface.co/malaiwah/MiniCPM-o-5_5-FLARE
