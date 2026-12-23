# adlinga/styletts2-76m-arabic

## Resumen

Arabic StyleTTS2-76M es un modelo compacto de síntesis de voz (text-to-speech) en árabe desarrollado por el usuario adlinga, con 75,9 millones de parámetros y salida mono a 24 kHz. Se basa en la arquitectura StyleTTS2, pero adopta un diseño de inferencia simplificado inspirado en Kokoro-82M: en lugar de ejecutar el modelo de difusión y los encoders de referencia en tiempo de inferencia, utiliza vectores de estilo precalculados para cada una de las siete voces fijas incluidas.

El modelo resuelve la generación de voz árabe en entornos con recursos limitados (CPU o GPU modesta) mediante un pipeline ligero que incluye diacritización automática del texto árabe (con el diacritizador CATT), fonemización vía eSpeak NG y control de velocidad por duración. El repositorio ocupa 0,4 GB e incluye pesos en safetensors y ONNX.

Su relevancia actual radica en que ofrece una alternativa open source (licencia Apache 2.0) para experimentación con voz árabe y generación de datos sintéticos de entrenamiento, si bien el propio autor advierte de que la mejora de ASR con sus salidas no ha sido medida y de que las voces son presets fijos sin clonación zero-shot.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (TTS basado en difusión en entrenamiento; inferencia con vectores de estilo precalculados, sin difusión) |
| Parámetros totales | 75.899.986 (~76M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens de PL-BERT (entrada larga se divide por límites de palabra); límite de 4000 caracteres por petición |
| Tipos de cuantización | No disponible (el repo incluye safetensors y ONNX; no se detallan cuantizaciones) |
| Idiomas soportados | Árabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo sigue la familia StyleTTS2, un sistema de TTS neuronal que en su forma original emplea un modelo de difusión para generar la prosodia y encoders de referencia para el estilo. En esta versión compacta, el autor sustituye esas etapas en inferencia por vectores de estilo precalculados (inspirado en Kokoro-82M), lo que reduce el coste computacional y permite ejecución en CPU. Cada uno de los siete presets de voz es la media de las codificaciones acústicas y prosódicas de 16 segmentos de entrenamiento de esa voz. El modelo usa un PL-BERT árabe con vocabulario congelado de 90 IDs (incluidos tokens especiales) para la representación textual.

Los datos de entrenamiento provienen del Arabic Speech Corpus de Nawar Halabi (Universidad de Southampton), con unas 3,907 horas de habla original segmentada. Seis referencias de voz ficticias se diseñaron con Qwen3-TTS VoiceDesign y se transfirieron a las grabaciones árabes mediante Seed-VC. El corpus combinado resultante tiene 19.656 segmentos y 27,3 horas. El PL-BERT árabe se entrenó con el Arabic E-Book Corpus de A. Hallberg (2024), con diacríticos inferidos y fonemización. Los hashes de origen, prompts de diseño de voz y parámetros de conversión están en el directorio `provenance/`.

## Capacidades

- Síntesis de voz en árabe con siete presets de voz fijos: `asc_original` (narrador masculino), `trader` (comerciante callejero anciano), `sheikh` (voz masculina grave y ceremoniosa), `receptionist` (recepcionista masculino cálido), `dictor` (presentadora femenina de TV), `singer` (voz femenina grave y melódica, habla, no canta) y `boy` (timbre infantil sintético aplicado a habla adulta).
- Diacritización automática del texto árabe mediante el diacritizador CATT en CPU; los signos vocálicos ya presentes se preservan. Se puede desactivar con `--no-diacritize`.
- Entrada explícita de unidades fonémicas (lista de unidades atómicas, incluyendo espacios de palabra) para experimentos de pronunciación.
- Control de velocidad por duración en el rango [0.5, 2.0].
- Interpolación experimental entre estilos de voz mediante pesos normalizados (por ejemplo, 0.7 recepcionista + 0.3 sheikh).
- Control de ruido de excitación del decodificador mediante semilla (`--seed`, por defecto 42), sin alterar el estado aleatorio del llamador.
- Salida de audio mono a 24 kHz.
- Soporte de ejecución en CPU y CUDA.
- No dispone de interfaz en lenguaje natural, control arbitrario de emociones ni clonación zero-shot de voces.

## Casos de uso

- Generación de datos sintéticos para entrenamiento de ASR en árabe: el modelo puede producir horas de audio etiquetado con texto a partir de corpus de texto árabe, usando los siete presets para aumentar la variabilidad de hablantes. El autor advierte de que la mejora efectiva de ASR no ha sido medida, por lo que conviene validarla empíricamente antes de usarla en producción.
- Audiolibros y narración de contenidos en árabe: el preset `asc_original` está pensado como narrador masculino y el modelo acepta textos de hasta 4000 caracteres divididos automáticamente por límites de palabra, lo que permite narrar documentos largos en CPU sin GPU dedicada.
- Sistemas de atención telefónica o IVR en árabe: el preset `receptionist` (voz masculina cálida y cortés) resulta adecuado para mensajes de bienvenida y guiones de atención, con control de velocidad para adaptar la locución a diferentes flujos.
- Anuncios y presentaciones televisivas: el preset `dictor` (presentadora femenina) y el control de velocidad permiten generar locuciones para vídeos informativos o boletines sin necesidad de estudio de grabación.
- Prototipado de interfaces accesibles en árabe: integrado vía Python (`ArabicTTS`) o CLI, el modelo puede añadir lectura en voz alta a aplicaciones de accesibilidad en CPU, con una huella de memoria reducida (~76M parámetros).
- Experimentación fonética y de pronunciación: la entrada explícita de unidades fonémicas permite a investigadores en fonética árabe probar realizaciones concretas y comparar el comportamiento del modelo con transcripciones controladas.
- Personajes y contenido creativo: los presets `trader`, `sheikh` y `boy`, junto con la interpolación de voces, sirven para doblaje amateur, videojuegos indie o contenido de audio narrativo con varios personajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente menciona comprobaciones locales que validan la carga estricta de pesos, el recuento de parámetros, la salida finita y no silenciosa, los siete presets y el round-trip de fonemas explícitos. No se proporcionan métricas objetivas como MOS, WER de ASR sobre las salidas ni comparativas numéricas con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ~76M parámetros; en fp32 ocupa aproximadamente 300 MB de pesos, y en fp16 unos 150 MB. Con buffers de activación y el diacritizador CATT, el consumo total es inferior a 1 GB, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU con CUDA, desde una GTX 1060 o RTX 3050 hasta A100/H100; no requiere GPU de gama alta. El propio autor verifica ejecución en CPU con `torch.set_num_threads(4)`.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales y en equipos sin GPU.
- Opciones de despliegue: script CLI incluido (`arabic_tts.py`), API Python (`ArabicTTS`), pesos en safetensors y ONNX (lo que permite despliegue con ONNX Runtime). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS).
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor indica que la inferencia no descarga pesos adicionales y que eSpeak NG se aporta mediante el paquete `espeakng-loader`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Arabic StyleTTS2-76M (este) | ~76M | 256 tokens PL-BERT; 4000 caracteres por petición | Árabe | Apache 2.0 | 7 voces fijas, sin clonación, CPU/CUDA |
| Kokoro-82M | ~82M | No disponible en esta ficha | Multilingüe (inglés principalmente) | Apache 2.0 | Inspiración del diseño de inferencia; no comparte pesos ni API |
| StyleTTS2 original | No disponible | No disponible | Inglés principalmente | MIT (según repo original) | Arquitectura base; usa difusión y encoders de referencia en inferencia |
| Qwen3-TTS VoiceDesign | 1.7B (variante 12Hz) | No disponible | Multilingüe | No disponible | Usado por el autor para diseñar las voces ficticias; mucho mayor |

La comparativa con alternativas árabes específicas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Las descripciones de las voces son objetivos de generación, no etiquetas validadas de edad, dialecto o identidad. El preset `boy` es un timbre infantil sintético aplicado a habla adulta, no entrenado con grabaciones de niños; el preset `singer` habla, no canta; el preset `trader` no establece soporte de dialecto iraquí/bagdadí.
- La diacritización automática puede elegir una lectura incorrecta; para entradas revisadas conviene usar `--no-diacritize` con texto ya vocalizado.
- La entrada debe contener letras y puntuación árabes; el texto latino, la mezcla árabe-inglés y las cadenas de dígitos se rechazan explícitamente. Los números y abreviaturas deben escribirse desarrollados y normalizarse manualmente.
- El inventario de unidades fonémicas proviene de la salida de eSpeak y no ha sido revisado exhaustivamente por un fonetista del árabe; las unidades desconocidas fallan explícitamente.
- La interpolación de voces es experimental: la naturalidad y la identidad percibida pueden cambiar de forma no lineal.
- No hay clonación zero-shot, interfaz en lenguaje natural ni control arbitrario de emociones.
- La mejora de ASR con las salidas sintéticas no ha sido medida; el uso como datos de entrenamiento debe validarse.
- Riesgo de alucinación y sesgos: no se documentan sesgos específicos, pero al ser un TTS entrenado sobre un corpus limitado (~3,9 horas originales más 27,3 horas combinadas), la cobertura de dialectos y estilos es restringida.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar las condiciones del Arabic Speech Corpus de origen para usos derivados.

## Enlaces

- Hugging Face: https://huggingface.co/adlinga/styletts2-76m-arabic
- Kokoro-82M (inspiración del diseño): https://huggingface.co/hexgrad/Kokoro-82M
- CATT diacritizer: https://huggingface.co/TigreGotico/catt-diacritizer
- Arabic Speech Corpus: https://en.arabicspeechcorpus.com/
- Qwen3-TTS VoiceDesign: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Seed-VC: https://github.com/Plachtaa/seed-vc
- Arabic E-Book Corpus (Hallberg, 2024): https://doi.org/10.5878/7rbh-gy93
