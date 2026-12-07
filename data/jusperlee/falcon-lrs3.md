# JusperLee/Falcon-LRS3

## Resumen

Falcon-LRS3 es un modelo de extraccion de hablante objetivo (target speaker extraction, TSE) que separa la voz de un hablante concreto a partir de una mezcla de audio mono utilizando como pista auxiliar el video sincronizado de la boca de ese hablante. Lo desarrolla JusperLee y se distribuye como un checkpoint especifico entrenado sobre el conjunto de datos LRS3-2Mix. Combina una red de audio denominada `FalconSpeakerContrastive` con un codificador visual congelado `FRCNNVideoModel`, de modo que el sistema aprende a alinear la informacion audiovisual para aislar la fuente deseada.

El modelo resuelve el problema del cocktail party: dada una grabacion donde varias personas hablan a la vez, permite recuperar unicamente la voz de la persona cuya region bucal aparece en el video. Es relevante para tareas de transcripcion selectiva, diarizacion asistida y procesamiento de reuniones o contenido audiovisual donde existe una fuente visual del hablante.

Se trata de un modelo especializado de audio-a-audio, no de un modelo de lenguaje: no genera texto ni razona. El checkpoint se carga como diccionario de estado de PyTorch (`torch.load(..., weights_only=True)`), opera con audio mono a 16 kHz y recortes de boca en escala de grises de 96x96 pixeles a 25 fps, y se libera bajo licencia Apache 2.0. La informacion publica disponible es escasa y no incluye el numero de parametros ni la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida audio-visual: red de audio `FalconSpeakerContrastive` + codificador visual congelado `FRCNNVideoModel` (Faster R-CNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas de audio; el ejemplo usa ventanas de 2 segundos, 32.000 muestras a 16 kHz) |
| Tipos de cuantizacion | no disponible (checkpoint en punto flotante PyTorch; no se documentan variantes GGUF, INT8 ni INT4) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`falcon-lrs3.pt`) cargado con `torch.load(..., weights_only=True)`; incluye `config.yaml` |

## Arquitectura y entrenamiento

El modelo es un sistema de extraccion de hablante objetivo de dos ramas. La rama de audio emplea la red `FalconSpeakerContrastive`, mientras que la rama visual utiliza un `FRCNNVideoModel` congelado que procesa recortes de la boca del hablante en escala de grises de 96x96 pixeles a 25 fps. El runtime recorta al centro y normaliza los fotogramas antes de pasarlos al codificador visual. La combinacion de ambas modalidades permite condicionar la separacion de audio sobre la identidad visual del hablante.

La etapa final de ajuste fino utilizo mezclas fijas del split `tt` de LRS3-2Mix. Un detalle critico para interpretar los resultados: entrenamiento, validacion y evaluacion en esa etapa emplearon las mismas 3.000 mezclas, y se evaluaron los dos primeros segundos de cada mezcla usando a cada hablante una vez como objetivo. Por tanto, las metricas publicadas describen el rendimiento sobre mezclas vistas durante el ajuste fino y no constituyen una evaluacion en generalization. No se documentan en la informacion disponible el numero de tokens de audio, la composicion completa del dataset ni el uso de tecnicas como RLHF o DPO (no aplicables a esta tarea).

## Capacidades

- Extraccion de hablante objetivo a partir de una mezcla de audio mono y video sincronizado de la boca del hablante.
- Separacion de fuentes de voz en escenarios de dos hablantes (configuracion LRS3-2Mix).
- Procesamiento audiovisual conjunto: alineacion entre flujo de audio a 16 kHz y fotogramas de boca a 25 fps.
- Entrada de audio mono en formato WAV a 16 kHz y recortes de boca como array NumPy `(frames, 96, 96)` en escala de grises con valores en `[0, 255]`.
- Salida de audio de la fuente objetivo (pipeline `audio-to-audio`).
- Ejecucion en CPU segun el ejemplo de la model card (`runtime.load("cpu")`).
- No soporta tool calling, function calling, razonamiento multi-paso, generacion de texto, codigo ni matematicas; es un modelo puramente de senal de audio.
- Capacidad multilingue: no disponible; solo se declara ingles.

## Casos de uso

- Transcripcion selectiva de reuniones: dado el video de la sala y una mezcla de audio, se aísla la voz de un participante concreto antes de pasarla a un sistema ASR, mejorando la precision al eliminar voces superpuestas.
- Limpieza de audio en contenido audiovisual: en entrevistas o podcasts grabados con microfono ambiente y camara frontal, se recupera la voz del presentador usando sus recortes bucales sincronizados.
- Postproduccion de video: separar la locucion principal de ruido de fondo y conversaciones cruzadas para remezclar o doblar la pista de voz.
- Investigacion en separacion audiovisual: servir como checkpoint de referencia en LRS3-2Mix para comparar arquitecturas de TSE con pista visual.
- Sistemas de asistencia a la audicion: aislar la voz del interlocutor en escenarios con multiples hablantes cuando se dispone de video del rostro.
- Preprocesado para diarizacion y reconocimiento de hablante: generar pistas limpias por hablante antes de alimentar modelos de speaker verification o diarizacion.
- Analisis forense o de archivo audiovisual: recuperar la voz de una persona concreta en grabaciones donde hay solapamiento de habla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion sobre las 3.000 mezclas del split `tt` de LRS3-2Mix, pero no incluye cifras (SI-SNR, SDR u otras metricas) ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el numero de parametros no se documenta; el tamano del repo figura como 0.0 GB, probablemente por metadatos incompletos).
- GPU recomendadas: no disponible; la model card no especifica requisitos de GPU.
- Compatibilidad con GPU de consumo: el ejemplo oficial ejecuta la inferencia en CPU (`runtime.load("cpu")`), lo que sugiere que el modelo es ligero, pero no se confirma ni se detalla el consumo en GPU.
- Opciones de despliegue: repositorio `Falcon` (carpeta `studio`) con `infer_file.py` y `falcon_runtime`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos numericos de alternativas de extraccion de hablante objetivo audiovisual.

## Limitaciones y advertencias

- Evaluacion no representativa: las metricas se obtuvieron sobre las mismas 3.000 mezclas usadas en el ajuste fino, por lo que no reflejan generalization a datos nuevos.
- Dependencia de video: requiere recortes de boca sincronizados del hablante objetivo a 25 fps; sin pista visual el modelo no puede operar.
- Idioma: solo se declara soporte para ingles; el rendimiento en otros idiomas no esta documentado.
- Formato de entrada estricto: audio mono a 16 kHz y arrays NumPy con forma `(frames, 96, 96)` y rango `[0, 255]`; desviaciones en muestreo, sincronizacion o normalizacion pueden degradar el resultado.
- Ventana minima: el ejemplo exige al menos dos segundos de audio y video sincronizados; no se documenta el comportamiento con ventanas mas cortas o mas largas.
- Sesgos: no se documentan sesgos conocidos, pero al entrenarse sobre LRS3 (habla en ingles de videos de YouTube) puede heredar sesgos de dominio, acento y demografia de ese corpus.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero existe riesgo de artefactos o fuga de fuentes no objetivo en la senal separada.
- Uso comercial: permitido bajo Apache 2.0, sin restricciones adicionales documentadas; conviene revisar los terminos del dataset LRS3 para usos derivados.
- Madurez: el repositorio registra 0 descargas y 0 likes, y el modelo se publico en diciembre de 2026; no hay evidencia de validacion independiente en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JusperLee/Falcon-LRS3
- Codigo del proyecto Falcon: https://github.com/JusperLee/Falcon
- Paper: https://arxiv.org/abs/2610.32749
- Licencia Apache 2.0: https://github.com/JusperLee/Falcon/blob/main/LICENSE
