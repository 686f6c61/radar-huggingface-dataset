# abdullah-khaled/cadenza-tts-ar

## Resumen

Cadenza TTS (Arabic), también denominado `ResonantFlowTTS` en la documentación del autor, es un modelo de síntesis de voz (text-to-speech) neuronal no autorregresivo entrenado desde cero por el usuario `abdullah-khaled` sobre el corpus `MBZUAI/ClArTTS`. Genera audio a 24 kHz a partir de texto en árabe clásico completamente diacritizado (con tashkeel), empleando Flow Matching condicional para la predicción de duraciones y espectrogramas Mel de 100 bins, y el vocoder preentrenado `charactr/vocos-mel-24khz` para la conversión final a forma de onda.

Su relevancia radica en dos factores: por un lado, cubre un hueco poco poblado como es la síntesis de voz en árabe clásico diacritizado con licencia Apache 2.0 y pesos abiertos; por otro, propone una arquitectura híbrida poco habitual que intercala osciladores complejos bidireccionales multiarmónicos (`ResonantString1D`) con atención global 1D RoPE, tanto en el codificador de texto como en el decodificador de flujo. El repositorio, de 2,2 GB, incluye un paquete de inferencia autónomo (`model.pt`) con pesos EMA, un script de inferencia con soporte de streaming en tiempo real y checkpoints de entrenamiento archivados.

El modelo se publicó el 31 de diciembre de 2026 y, en el momento de redactar esta ficha, registra 0 descargas y 0 likes en Hugging Face, por lo que debe considerarse un lanzamiento reciente y sin validación comunitaria todavía.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida no autorregresiva: codificador de texto y decodificador de flujo con osciladores complejos bidireccionales multiarmónicos (`ResonantString1D`, escaneo de prefijos complejos paralelo Hillis-Steele) intercalados con atención global 1D RoPE; Flow Matching condicional (CFM) con solvers ODE Heun/Euler y Classifier-Free Guidance; vocoder Vocos |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en tokens; el modelo aplica troceado inteligente de texto largo por párrafos, frases (`. ! ? ؟`) y cláusulas (`; : , — ، ؛`) con fundidos cosenos de 10 ms |
| Tipos de cuantización | No disponible (el paquete distribuido es `model.pt` con pesos EMA en precisión de entrenamiento; se menciona AMP en `bfloat16`/`float16` en CUDA) |
| Idiomas soportados | Árabe (`ar`), en concreto árabe clásico completamente diacritizado |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt` con pesos EMA, configuración, tokenizador y estadísticas Mel); checkpoints completos en `checkpoints/latest.pt` y `checkpoints/epoch_*.pt` |

## Arquitectura y entrenamiento

El modelo sigue un pipeline no autorregresivo: el texto pasa por un troceador inteligente, un tokenizador a nivel de carácter (`CharTokenizer`), el `ResonantTextEncoder`, el `FlowDurationPredictor` que predice duraciones logarítmicas y, a continuación, el `ResonantFlowDecoder`, que genera espectrogramas Mel de 100 bins mediante Flow Matching condicional. La síntesis se completa con el vocoder `charactr/vocos-mel-24khz` y un postprocesado de fundido en bordes y unión de fragmentos. La innovación arquitectónica principal es el uso de osciladores armónicos amortiguados bidireccionales (`ResonantString1D`) combinados con atención global 1D RoPE en ambas etapas (codificador y decodificador), una elección poco común en TTS que el autor presenta como "backbone resonante híbrido".

El entrenamiento se realizó desde cero sobre el split `train` de `MBZUAI/ClArTTS`, unas 12 horas de audio y aproximadamente 9.500 enunciados en árabe clásico totalmente diacritizado. El audio original a 40,1 kHz se remuestreó a 24 kHz mono, se recortó silencio por energía RMS (margen de 60 ms en ambos extremos), se filtraron clips fuera del rango 0,4–15,0 s y se normalizó la sonoridad a -23,0 dBFS con techo de pico en 0,98. El texto se normalizó con Unicode NFKC, se eliminaron caracteres de ancho cero y el tatweel árabe (`ـ`), preservando las formas de hamza y el tashkeel. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO; tampoco se especifica el número de parámetros del modelo.

## Capacidades

- Síntesis de voz en árabe clásico diacritizado a 24 kHz, con predicción conjunta de duraciones y espectrogramas Mel mediante Flow Matching condicional.
- Control de la expresividad mediante Classifier-Free Guidance (CFG) y selección de solver ODE (Heun o Euler).
- Streaming en tiempo real: generadores de chunks en Python (`synthesize_stream`), escritura incremental de WAV (`--stream`) y tubería de PCM de 16 bits por stdout (`--stream-stdout`), con un presupuesto de primer chunk reducido para mejorar el Time-To-First-Audio.
- Troceado automático de textos largos con pausas naturales y fundidos cosenos de 10 ms en los bordes, orientado a evitar artefactos en las uniones.
- Normalización de texto específica para árabe (NFKC, eliminación de caracteres de ancho cero y tatweel, orden canónico de diacríticos como shadda + haraka).
- Selección automática de dispositivo: CUDA con AMP en `bfloat16`/`float16` o CPU.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada; es un modelo exclusivamente de texto a voz.

## Casos de uso

- **Locución de contenido religioso o literario en árabe clásico:** el modelo está entrenado específicamente sobre árabe clásico diacritizado, por lo que puede narrar textos con tashkeel (poesía, hadices, prosa clásica) respetando la vocalización explícita del texto de entrada.
- **Audiolibros y lectura de textos largos:** el troceado inteligente por párrafos, frases y cláusulas con pausas naturales y fundidos de 10 ms permite procesar documentos extensos sin fragmentación manual, manteniendo coherencia en las uniones.
- **Asistentes de voz con baja latencia:** el soporte de streaming con presupuesto reducido de primer chunk y la salida por PCM en stdout facilitan la integración en pipelines de telefonía o asistentes conversacionales donde el Time-To-First-Audio es crítico.
- **Sistemas de accesibilidad para contenido educativo en árabe:** conversión de material didáctico diacritizado (gramática, textos escolares) a audio mediante el script `inference.py`, con la ventaja de que el modelo respeta las marcas de vocalización del texto.
- **Generación de audio en entornos sin GPU:** al seleccionar automáticamente CPU cuando no hay CUDA y distribuir pesos en un único `model.pt` independiente de estados de optimizador, es viable desplegar síntesis en servidores modestos o estaciones de trabajo sin acelerador.
- **Investigación en arquitecturas de TTS no convencionales:** el uso de osciladores resonantes bidireccionales combinados con Flow Matching y atención RoPE lo convierte en una referencia reproducible (código y checkpoints incluidos) para estudiar alternativas a transformers estándar en síntesis de voz.
- **Producción de audios con control de expresividad:** la exposición de CFG y de los solvers ODE permite ajustar el compromiso entre calidad y velocidad de inferencia según el caso de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye muestras de audio de referencia (`samples/latest_sample_1.wav`, `samples/latest_sample_2.wav`) y una visualización de espectrogramas Mel (`latest_mel_grid.png`), pero no métricas objetivas como MOS, MCD ni comparativas numéricas con otros sistemas.

## Requisitos de hardware

- **VRAM estimada para inferencia:** no disponible de forma explícita. El repositorio ocupa 2,2 GB e incluye el paquete de inferencia `model.pt` (solo pesos EMA) más checkpoints completos de entrenamiento en `checkpoints/`, por lo que el tamaño real de los pesos de inferencia es inferior a 2,2 GB; el número exacto de parámetros no se ha publicado.
- **GPU recomendadas:** no disponible. El autor solo indica que el modelo selecciona automáticamente CUDA (con AMP en `bfloat16`/`float16`) o CPU.
- **Compatibilidad con GPU de consumo:** no confirmada en la documentación. Dado que el paquete de inferencia cabe holgadamente en el espacio del repositorio (2,2 GB incluyendo checkpoints), es razonable esperar que quepa en GPUs de consumo con 8 GB o más, pero el dato no está publicado.
- **Opciones de despliegue:** el repositorio incluye `inference.py` como script de producción con modos `--stream` y `--stream-stdout`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tipo).
- **Latencia y throughput:** no disponibles numéricamente. El diseño orientado a streaming con un primer chunk más pequeño sugiere que el autor ha optimizado el Time-To-First-Audio, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Cadenza TTS (Arabic) | TTS no autorregresivo, Flow Matching + Vocos | Árabe clásico diacritizado | No disponible | Texto con troceado automático | Apache 2.0 | Hugging Face (`abdullah-khaled/cadenza-tts-ar`) |
| Otras alternativas TTS para árabe | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificados de modelos comparables en la información proporcionada, por lo que no resulta posible establecer una comparativa cuantitativa fiable con sistemas como XTTS, Bark, MMS-TTS u otros TTS multilingües. Cualquier comparación requeriría ejecutar evaluaciones propias sobre el mismo corpus de referencia.

## Limitaciones y advertencias

- **Idioma restringido:** el modelo solo está entrenado para árabe clásico completamente diacritizado; el rendimiento en árabe dialectal, árabe moderno sin tashkeel o en otros idiomas no está documentado y previsiblemente será deficiente.
- **Dependencia del tashkeel:** al haberse entrenado exclusivamente con texto vocalizado, la ausencia de marcas diacríticas en la entrada puede degradar la pronunciación; el preprocesado preserva el tashkeel, pero no lo reconstruye.
- **Riesgo de alucinación acústica:** como todo modelo generativo de audio entrenado con ~12 horas de datos, existe riesgo de artefactos, prosodia incorrecta o pronunciaciones erróneas, especialmente en palabras poco frecuentes o nombres propios.
- **Sesgos de dominio:** el corpus `MBZUAI/ClArTTS` procede de lecturas de árabe clásico, por lo que las voces, estilos y condiciones acústicas están sesgados hacia ese dominio; no se documenta variedad de hablantes ni de estilos.
- **Datos incompletos:** no se publican el número de parámetros, números de benchmarks, mediciones de latencia ni guía de hardware, lo que dificulta la planificación de despliegues en producción.
- **Madurez del lanzamiento:** 0 descargas y 0 likes en el momento de redactar, sin validación de la comunidad; la propia cabecera de la model card contiene una nota `TODO: update license if needed` en el campo de licencia, lo que conviene verificar antes de un uso comercial.
- **Licencia:** Apache 2.0 permite uso comercial, pero conviene comprobar también las condiciones del dataset `MBZUAI/ClArTTS` y del vocoder `charactr/vocos-mel-24khz` en caso de redistribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdullah-khaled/cadenza-tts-ar
- Dataset de entrenamiento: https://huggingface.co/datasets/MBZUAI/ClArTTS
- Vocoder preentrenado: https://huggingface.co/charactr/vocos-mel-24khz
- Muestra de audio 1: https://huggingface.co/abdullah-khaled/cadenza-tts-ar/resolve/main/samples/latest_sample_1.wav
- Muestra de audio 2: https://huggingface.co/abdullah-khaled/cadenza-tts-ar/resolve/main/samples/latest_sample_2.wav
- Animación de onda estacionaria (crédito, Wikimedia Commons): https://commons.wikimedia.org/wiki/File:Standing_wave_2.gif
