# laion/Humaneness-Voice-Large-1.5-Alpha

## Resumen

Humaneness Voice Large 1.5 Alpha es un modelo de síntesis de voz (text-to-speech) expresivo y multilingüe desarrollado por LAION, la organización sin ánimo de lucro conocida por el dataset LAION-5B. Se distribuye como un adaptador LoRA de rango 128 que se aplica sobre los pesos SFT de Humaneness Voice Large 1.3 Alpha, e incorpora dos fases de aprendizaje por refuerzo orientadas a mejorar el disfrute del contenido (20 %), el emparejamiento emocional (40 %) y la genuinidad de la voz generada (40 %).

El modelo resuelve el problema de la síntesis de voz plana y poco expresiva: permite dirigir la emoción con texto de instrucción (un campo GENERAL y un campo SCRIPT con anotaciones entre paréntesis y duraciones por segmento), admite condicionamiento opcional mediante audio de referencia del hablante y cubre cinco idiomas (inglés, alemán, francés, neerlandés y español). Es relevante porque LAION publica no solo los pesos, sino también el entrenador de continuación, las recompensas, el objetivo numérico y las 2.000 iteraciones del optimizador, lo que facilita la reproducibilidad.

El repositorio ocupa 8,7 GB e incluye la base sin fusionar, el adaptador final y el código de inferencia. La arquitectura concreta no se detalla en la información disponible; el modelo depende de un runtime personalizado (MOSS) que requiere `trust_remote_code=True` y de un códec de audio externo descargado por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (runtime personalizado basado en MOSS, requiere `trust_remote_code=True`) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (referencia de hablante limitada a 5,04–14,96 s de audio) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles, aleman, frances, neerlandes, espanol |
| Licencia | CC BY 4.0 |
| Formato de pesos | Safetensors (base sin fusionar + adaptador LoRA de rango 128) |

## Arquitectura y entrenamiento

El modelo se construye sobre Humaneness Voice Large 1.3 Alpha (revisión fijada `f4cee303eb362af4cf3d205e9fe0198288564398`), cuyos pesos SFT se incluyen sin fusionar en el directorio `base_model/`. Sobre esa base se aplica una única vez un adaptador LoRA acumulativo de rango 128 que contiene las dos fases de RL: la fase 1.4 y la continuación 1.5. La model card advierte explícitamente de que no debe apilarse el adaptador 1.4 ni cargar el adaptador 1.5 sobre una base que ya tenga 1.4 fusionado, para evitar la doble aplicación.

El entrenamiento de la fase 1.5 optimiza una recompensa compuesta con pesos del 20 % para disfrute del contenido, 40 % para emparejamiento emocional y 40 % para genuinidad, a lo largo de 2.000 pasos del optimizador cuyas curvas agregadas se publican en `stats/`. El repositorio incluye además el entrenador de continuación portable, las funciones de recompensa y el objetivo numérico. La inferencia usa un códec de audio externo (MOSS-Audio-Tokenizer-v2) con sus propios términos de uso. El stack probado es Python 3.13, PyTorch 2.9.1 con CUDA 12.8, Transformers 5.14.1 y Accelerate 1.14.0 sobre GPUs GH200.

## Capacidades

- Síntesis de voz expresiva con dirección por texto: 40 emociones y 15 estilos de habla documentados en el manual, con texto de dirección exacto y ajustes CFG por receta.
- Control de duración por segmento mediante anotaciones `[N seconds duration]` dentro del campo SCRIPT.
- Condicionamiento opcional por audio de referencia del hablante (`--reference-wav`), con preservación de identidad no garantizada.
- Multilingüe en inglés, alemán, francés, neerlandés y español, con y sin referencias de hablante.
- Soporte de 14 casos límite documentados (edge cases) con recetas diagnósticas claramente marcadas.
- Integración como herramienta: esquema de inferencia en `tools/inference.schema.json` y entrada para agentes en `AGENT_ENTRY.md`.
- Inferencia programática mediante API Python (`infer.load`, `base_api.build_user`, `base_api.load_codec`).
- Previsualización de prompts con `--compile-only`, que muestra el prompt GENERAL/SCRIPT real antes de sintetizar.

## Casos de uso

- Doblaje y localización de contenido: el modelo cubre cinco idiomas y permite fijar duraciones por segmento, de modo que un estudio puede ajustar cada línea al hueco temporal de la pista original sin recortes manuales.
- Audiolibros y narración expresiva: con 40 emociones y 15 estilos documentados, un pipeline puede asignar una receta de dirección por capítulo o por personaje y mantener un tono consistente a lo largo de horas de audio.
- Asistentes de voz con identidad de marca: usando `--reference-wav` con una grabación limpia de 5,04–14,96 s, se puede clonar la voz de un locutor corporativo para respuestas de atención al cliente, aceptando que la preservación exacta de identidad no está garantizada.
- Prototipado de videojuegos: las recetas de CFG y las anotaciones de duración permiten generar bocetos de diálogo con timing aproximado antes de contratar actores, y el adaptador de rango 128 facilita iterar sobre la base sin reentrenar desde cero.
- Investigación en RL para audio: al publicarse el entrenador de continuación, las recompensas, el objetivo numérico y las curvas de 2.000 pasos, un grupo de investigación puede reproducir la fase 1.5 o sustituir la función de recompensa para estudiar alineación de habla expresiva.
- Generación de voces para accesibilidad: lectura en voz alta de contenido con matices emocionales (por ejemplo, tono tranquilo en avisos médicos o entusiasta en contenido educativo), con control fino mediante el campo GENERAL.
- Evaluación comparativa de TTS: la página de comparación incluye 70 casos generados por modelo en los cinco idiomas, con y sin referencia de hablante, lo que sirve como conjunto de escucha controlado para comparar variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente referencia evaluaciones agregadas de escucha (comparación de cuatro modelos con 70 casos por modelo en cinco idiomas) y curvas de recompensa del optimizador en `stats/`, sin métricas automáticas tipo MMLU, WER o MOS cuantificado.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio pesa 8,7 GB, pero incluye base sin fusionar, adaptador, entrenador y estadísticas; el peso efectivo en memoria tras cargar base y adaptador no se especifica.
- GPU recomendadas: el stack probado se ejecutó en GPUs GH200; no se documentan requisitos mínimos ni pruebas en otras GPU.
- GPU de consumo: no confirmado. No hay información sobre si cabe en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: el loader oficial es `infer.py` (base incluida + adaptador aplicado una vez). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el runtime personalizado MOSS requiere `trust_remote_code=True`.
- Latencia y throughput: no disponibles. El ejemplo de la model card genera 7 segundos de audio, pero no se indica el tiempo de cómputo.
- Dependencias: PyTorch 2.9.1 con CUDA 12.8, Transformers 5.14.1, Accelerate 1.14.0, Python 3.13 y el códec externo `OpenMOSS-Team/MOSS-Audio-Tokenizer-v2`.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de parámetros, contexto ni rendimiento de modelos alternativos de TTS expresivo, por lo que no es posible establecer una comparación cuantitativa fiable. La propia model card ofrece una comparación de escucha contra otras tres variantes de la familia Humaneness Voice (1.3, 1.4 y 1.6), pero sin métricas numéricas.

## Limitaciones y advertencias

- La preservación exacta de la identidad del hablante en el condicionamiento por referencia no está garantizada, según la propia model card.
- Las grabaciones de referencia deben ser limpias, de un solo hablante y durar entre 5,04 y 14,96 segundos; las más largas se recortan antes de la codificación y no se admite música, varios hablantes ni silencios prolongados.
- La referencia debe ser una locución distinta del texto solicitado; usar la misma grabación degrada el resultado.
- Riesgo de doble aplicación del adaptador: no debe apilarse el adaptador 1.4 ni cargar el 1.5 sobre una base con 1.4 fusionado.
- El runtime personalizado exige `trust_remote_code=True`; la model card advierte de no usar revisiones modificadas no revisadas, lo que implica un riesgo de seguridad en la cadena de suministro.
- El códec MOSS se descarga por separado y conserva sus propios términos, distintos de la licencia CC BY 4.0 del modelo.
- Los adaptadores especialistas de la familia (RealSpeech, Intense Bucket) no son compatibles con la base 1.3 ni con el 1.5 sin modificar; la colección de especialistas está sujeta a acceso manual restringido.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero obliga a mantener los avisos de copyright y a indicar cambios; conviene revisar también los términos del códec y de la base 1.3.
- No se documentan sesgos demográficos, acentos ni comportamiento fuera de los cinco idiomas soportados; el rendimiento en variedades dialectales del español o del neerlandés no está cuantificado.
- Estado alfa: el modelo se publica como Alpha y su uso en producción requiere validación propia de calidad y latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/Humaneness-Voice-Large-1.5-Alpha
- Comparación de escucha de cuatro modelos: https://laion-humaneness-voice-large-alpha-comparisons.static.hf.space/
- Manual interactivo y evidencias de audio: https://laion-humaneness-voice-large-prompting-manuals.static.hf.space/synthesis/index.html
- Modelo base 1.3 Alpha: https://huggingface.co/laion/Humaneness-Voice-Large-1.3-Alpha
- Fase RL 1.4: https://huggingface.co/laion/Humane-Voice-Large-Alpha-1.4
- Variante 1.6 Alpha: https://huggingface.co/laion/Humaneness-Voice-Large-1.6-Alpha
- Familia de adaptadores RealSpeech: https://huggingface.co/laion/Humaneness-Voice-Large-1.5-RealSpeech-LoRAs
- Adaptadores especialistas Intense Bucket: https://huggingface.co/laion/Humaneness-Voice-Large-1.5-Intense-Bucket-LoRAs
- Comparación de escucha de especialistas: https://laion-humaneness-voice-large-intense-bucket-loras.static.hf.space/#manual-comparison
- Códec de audio externo: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-v2
