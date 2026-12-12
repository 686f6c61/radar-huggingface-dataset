# CXCO3/crayney_v5_lora

## Resumen

Crayney v5 LoRA es un adaptador LoRA para el modelo de síntesis de voz Irodori-TTS v5-Small, desarrollado por el usuario CXCO3. Su función es fijar una identidad vocal concreta (una voz andrógina, ligeramente aguda y suave, con tendencia masculina) sin necesidad de proporcionar audio de referencia en cada inferencia, algo que el modelo base no permite: sin referencia ni Voice caption, Irodori-TTS genera una voz distinta en cada llamada. El adaptador resuelve ese problema de consistencia vocal y añade control explícito de 20 emociones mediante Style captions en japonés y etiquetas en inglés al inicio del texto.

Técnicamente es un LoRA de rango 16 con alpha 32 aplicado a las capas de atención del difusor (`diffusion_attn`), entrenado junto con el Duration Predictor durante 4.000 pasos con batch efectivo de 32. El repositorio ocupa 0,1 GB en safetensors y requiere el código de la rama v5 de Irodori-TTS (el commit 8761685 es el verificado por el autor); no carga con el código de la v4.

Es relevante para quien necesite voces japonesas expresivas y reproducibles en pipelines TTS sin depender de grabaciones de referencia, y como ejemplo de destilación de identidad vocal mediante datos sintéticos generados por el propio modelo base, con licencia MIT tanto en el adaptador como en el modelo subyacente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo TTS Irodori-TTS v5-Small (arquitectura del base: no disponible en la información proporcionada) |
| Parámetros totales | no disponible (el adaptador es un delta LoRA; el modelo base es la variante "Small" de Irodori-TTS v5) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | japonés (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Irodori-TTS v5-Small, un modelo de texto a voz que, según la model card, emplea un mecanismo de difusión (las capas objetivo del LoRA son `diffusion_attn`). El LoRA usa r=16 y alpha=32, y se entrena de forma conjunta con el Duration Predictor, que controla la duración de la síntesis. El resultado es un delta ligero: el repositorio pesa 0,1 GB y el modelo base se descarga automáticamente en la primera ejecución.

El entrenamiento se realizó íntegramente con datos sintéticos: 20 emociones × 100 frases × 2 tomas = 4.000 audios generados por el propio Irodori-TTS v5-Small usando una voz de referencia (creada a su vez por el autor con Irodori-TTS v4.1-Small), Style caption y etiquetas de emoción. Tras verificar la pronunciación con ASR y descartar los 200 audios con menor similitud vocal según WavLM, quedaron unos 3.720 audios (3,48 horas) para entrenamiento y 80 para evaluación. No se documentan fases de RLHF ni DPO; el ajuste es supervisado sobre el delta LoRA y el predictor de duración.

## Capacidades

- Síntesis de voz en japonés con una identidad vocal fija y consistente entre generaciones, sin audio de referencia ni Voice caption.
- Control de 20 emociones mediante Style caption en japonés y etiqueta en inglés al inicio del texto: neutral, joy, fun, angry, sulk, sad, cry, surprise, fear, shy, tease, proud, worry, plead, sleepy, whisper, panic, relief, tender y shout.
- Modo susurro mediante el par de etiquetas `whisper` que envuelve la frase completa.
- Inserción de etiquetas adicionales en mitad de la frase (por ejemplo `[soft laugh]` o `[pause]`), aunque su efecto depende del modelo base al no estar en los datos de entrenamiento.
- Generación por línea de comandos (`infer.py`) y mediante interfaz Gradio (`gradio_app.py`).
- No soporta tool calling, razonamiento multi-paso ni otras capacidades de texto: es exclusivamente un modelo TTS.

## Casos de uso

- Doblaje de personajes en proyectos de anime o videojuegos indie: el adaptador mantiene la misma voz entre episodios o escenas sin conservar muestras de referencia, y las 20 emociones permiten ajustar el tono por diálogo.
- Novelas visuales y juegos narrativos: integración en el motor mediante el script `infer.py` para pregenerar líneas de voz por personaje, usando la etiqueta de emoción adecuada a cada rama del guion.
- Audiolibros y ficción sonora en japonés: la ventana de emociones (tender, sad, cry, whisper) permite narrar pasajes con matices sin cambiar de hablante sintético.
- Asistentes conversacionales con personalidad definida: la consistencia vocal sin referencia simplifica el despliegue, ya que no hay que almacenar ni servir un WAV de referencia por sesión.
- Prototipado rápido de voces para VTubers o contenido en directo: la licencia MIT y el tamaño reducido (0,1 GB) permiten iterar localmente; conviene revisar las prohibiciones de suplantación de personas reales de la model card.
- Generación de datasets de voz etiquetados por emoción: el propio flujo del autor (Style caption + etiqueta + verificación ASR) se puede reutilizar para producir corpus sintéticos de entrenamiento para otros modelos.
- Investigación en TTS emocional: sirve como caso de estudio de adaptación de identidad vocal mediante LoRA sobre datos sintéticos, con métricas de similitud vocal (WavLM) reproducibles.

## Benchmarks y rendimiento

| Métrica | Resultado | Referencia |
|---|---|---|
| Precisión ASR (40 frases de evaluación, sin referencia) | 39/40 correctas | — |
| Similitud vocal con la voz de referencia (WavLM) | 0,893 | Modelo base con referencia: 0,895 |

No se han publicado resultados de benchmarks estándar (MOS, CMOS, MCD) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un adaptador sobre la variante "Small" de Irodori-TTS v5, la huella corresponde al modelo base más el delta LoRA (0,1 GB).
- GPU recomendadas: no disponibles en la información proporcionada. El repositorio de Irodori-TTS ofrece extras de instalación para CUDA 12.8 (`--extra cu128`), ROCm en Linux (`--extra rocm`) y CPU (`--extra cpu`), lo que indica soporte de GPU NVIDIA, AMD y ejecución en CPU.
- GPU de consumo: no confirmado; la denominación "Small" del modelo base sugiere que puede caber en GPU de consumo, pero no hay datos publicados que lo verifiquen.
- Despliegue: script oficial `infer.py` y aplicación Gradio (`gradio_app.py`) del repositorio Irodori-TTS, con el directorio del adaptador pasado mediante `--lora-adapter`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Emociones | Licencia | Consistencia sin referencia |
|---|---|---|---|---|---|
| Crayney v5 LoRA (este) | LoRA sobre Irodori-TTS v5-Small | ja | 20 vía Style caption + etiqueta | MIT | Sí (similitud 0,893) |
| Irodori-TTS v5-Small (base) | TTS con difusión | ja | vía etiquetas del modelo | MIT | No (voz distinta por generación) |
| Crayney v4 LoRA | LoRA sobre Irodori-TTS v4.1-Small | ja | vía emojis (no compatible con v5) | MIT | Sí |

No se dispone de datos de otros modelos TTS comparables (por ejemplo, familia XTTS o StyleTTS2) en la información proporcionada, por lo que no se incluyen cifras de rendimiento cruzadas.

## Limitaciones y advertencias

- La intensidad emocional varía según la frase y la semilla; el autor recomienda regenerar con otra semilla si el resultado no convence.
- En frases muy cortas compuestas solo por interjecciones, o en emociones fuertes como llanto o grito, la voz puede alejarse del timbre de referencia.
- Solo admite japonés; no hay soporte multilingüe documentado.
- Requiere el código de la rama v5 de Irodori-TTS; el código de la v4 no puede cargar este adaptador.
- El sistema de emociones de la v4 basado en emojis ya no funciona en la v5.
- Las etiquetas insertadas a mitad de frase no forman parte de los datos de entrenamiento, por lo que su efecto es impredecible.
- La salida incluye una marca de agua (silentCipher) insertada por el código de Irodori-TTS.
- La model card prohíbe el uso para suplantar a personas reales, para fraude, difamación o discriminación, y para presentar el audio generado como declaraciones de personas reales.
- Riesgo de alucinación acústica: al ser datos sintéticos, pueden aparecer artefactos o pronunciaciones erróneas no detectadas por el filtro ASR; la tasa observada en evaluación fue de 1 error en 40 frases.
- Licencia MIT en adaptador y modelo base, lo que permite uso comercial, pero las prohibiciones de la model card deben respetarse como condición de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CXCO3/crayney_v5_lora
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Versión anterior v4.1: https://huggingface.co/CXCO3/crayney_v4_lora
- Repositorio de código Irodori-TTS: https://github.com/Aratako/Irodori-TTS
