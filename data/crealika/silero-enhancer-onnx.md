# Crealika/Silero-Enhancer-ONNX

## Resumen

Silero Enhancer (ONNX) es un modelo de mejora de voz (audio-to-audio) desarrollado por Crealika que toma discursos sintetizados con las voces rusas de Silero y elimina el característico timbre "de radio" del audio, conservando las palabras, la sincronización y la melodía originales. Está construido a partir de componentes de matreek/mat-tts-v3: el códec de voz, el decodificador flow-matching y el vocoder Vocos para ruso, sin incluir la red de text-to-speech de Mat-TTS.

El modelo se distribuye como un único grafo ONNX de 240.930.427 bytes (aproximadamente 240,9 MB; el repositorio ocupa 0,2 GB) con los pesos en media precisión, y se acompaña de un fichero `speakers.json` con un vector de 512 números para cada una de las 29 voces rusas de Silero. No es un modelo de texto a voz: entrada de audio, salida de audio, a 24 kHz mono y con tensores float32.

Su relevancia actual es acotada pero concreta: sirve como postprocesado determinista y portable (ONNX Runtime) para pipelines de TTS ruso basados en Silero, empaquetado como una sola inferencia en lugar de un pipeline multi-etapa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Códec de voz + decodificador flow-matching (un solo paso) + vocoder Vocos; grafo ONNX único |
| Parametros totales | No disponible (tamaño del grafo: 240.930.427 bytes en fp16) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica: entrada de audio de `[1, hops * 256]` muestras a 24 kHz, con `hops` impar; longitud de latent `n` = 192, 256, 384, 512 o 640 según la ventana; una ejecución dura hasta unos 15 segundos de audio |
| Tipos de cuantizacion | No disponible (pesos almacenados en media precisión; interfaz en float32) |
| Idiomas soportados | Ruso (ru) |
| Licencia | OpenRAIL (restricciones de uso responsable); código de Mat-TTS v3 en Apache-2.0; Vocos en MIT |
| Formato de pesos | ONNX (`model.onnx`), SHA-256 `14e1b435fe8276d0134c14767815934d53db5d81c35d34cb06fa433bc4e8f9b9` |

## Arquitectura y entrenamiento

El modelo reutiliza tres piezas de matreek/mat-tts-v3: el códec de voz, el decodificador basado en flow-matching y el vocoder Vocos para ruso. Crealika ha realizado cuatro modificaciones: unir las piezas en un único grafo ONNX que acepta audio en lugar de texto; reducir el decodificador a un solo paso; reescribir el espectrograma y su inversa como convoluciones; y almacenar los pesos en media precisión.

No se documenta entrenamiento adicional por parte de Crealika. La información disponible indica que los vectores de hablante de `speakers.json` se calcularon a partir de discurso sintetizado con voces de Silero empleando WeSpeaker CAM++ (un vector de 512 números por voz, 29 voces como `ru_aigul` o `ru_igor`). No hay datos sobre número de tokens, composición del dataset, RLHF ni DPO en la información proporcionada.

## Capacidades

- Mejora de voz (speech enhancement) sobre audio ya sintetizado: elimina el timbre "de radio" manteniendo palabras, timing y melodía.
- Condicionamiento por identidad de voz: acepta un vector de hablante de 512 dimensiones para cada una de las 29 voces rusas de Silero.
- Procesamiento condicional con ruido: recibe un tensor `noise` de forma `[1, 100, hops + 1]` con ruido normal.
- Inversión espectral implementada como convoluciones y decodificador de un paso, lo que reduce la latencia frente a un pipeline de difusión multi-paso.
- Ejecución en CPU mediante ONNX Runtime.
- No incluye generación de texto: no hay tool calling, ni agentes, ni modo de razonamiento, ni capacidades de visión.

## Casos de uso

- Postprocesado de TTS ruso con Silero: tras generar audio con las voces rusas de Silero, se pasa el recorte por el grafo con el vector de hablante correspondiente de `speakers.json` para obtener una señal más limpia antes de entregarla al usuario.
- Integración en Crealika Desktop Voice: es el uso declarado por el autor; el modelo actúa como etapa de mejora en la aplicación de voz de escritorio.
- Doblaje y locución sintética: para vídeo o audiolibro en ruso, se sintetiza con Silero y se mejora cada fragmento, troceando en silencios y uniendo con crossfade para respetar el límite de unos 15 segundos por ejecución.
- Prototipado en CPU sin GPU: el grafo corre en ONNX Runtime sobre el procesador, útil para pruebas de calidad de audio en entornos sin acelerador.
- Normalización tonal de lotes: al fijar la misma voz y vector de hablante en un lote de audios, se homogeneiza el color espectral de una colección generada con distintas configuraciones de Silero.
- Evaluación de pipelines de voz: sirve como etapa comparativa para medir cuánto cambia la huella de voz percibida al aplicar un enhancer determinista de un solo paso frente a alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica de rendimiento documentada es el tamaño del grafo (240.930.427 bytes) y la duración máxima por ejecución (unos 15 segundos de audio).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el grafo pesa unos 240,9 MB en fp16, por lo que la huella en memoria es del orden de cientos de MB en lugar de gigabytes.
- GPU compatibles: no se documentan pruebas en GPU concretas; el autor indica que la prueba se hizo en ONNX Runtime sobre CPU y que DirectML no completó el grafo en su test.
- GPU de consumo: no hay datos sobre ejecución en placas como RTX 4090; dado el tamaño del grafo cabría en cualquier GPU con al menos ~1 GB de VRAM, pero no está verificado.
- Despliegue: ONNX Runtime (CPU verificado); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de audio.
- Latencia y throughput: no disponibles más allá del límite de ~15 segundos de audio por ejecución y de la ventana de latent `n` según `hops` (192, 256, 384, 512 o 640).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Silero Enhancer (ONNX) | Mejora de voz audio-to-audio | Grafo de ~240,9 MB (fp16) | Hasta ~15 s de audio por ejecución, 24 kHz mono | OpenRAIL | Hugging Face (Crealika) |
| matreek/mat-tts-v3 | TTS completo (texto a voz) | No disponible | No disponible | Apache-2.0 + pesos OpenRAIL | Hugging Face |
| Vocos | Vocoder neural | No disponible | No disponible | MIT | Uso como componente |
| Silero TTS (voces rusas) | TTS (fuente del audio a mejorar) | No disponible | No disponible | No disponible | GitHub snakers4/silero-models |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La identidad de la voz cambia: las voces siguen siendo reconocibles pero no son idénticas a las originales, y algunas cambian más que otras.
- Solo se han probado las voces rusas de Silero; el comportamiento con otras voces, idiomas o audio real no está validado.
- El audio de entrada debe tener `hops` impar y respetar las longitudes de latent documentadas; los audios largos hay que cortarlos en zonas silenciosas y unirlos con crossfade, pues cada ejecución admite como máximo unos 15 segundos.
- Hay que ajustar la sonoridad del resultado a la del origen, ya que el enhancer puede modificar el nivel percibido.
- En DirectML el grafo no terminó en las pruebas del autor; no se garantiza aceleración DirectML.
- Riesgo de alucinación del modelo de generación de texto: no aplica, al no existir componente de lenguaje; el riesgo se limita a artefactos espectrales en la señal.
- Licencia OpenRAIL con restricciones de uso responsable: prohibido el uso para suplantación de voz no consentida, fraude, desinformación, acoso o cualquier actividad ilícita. Las restricciones de los pesos de Mat-TTS v3 aplican también a este modelo.
- El código de Mat-TTS v3 es Apache-2.0 y Vocos es MIT, pero el modelo publicado queda bajo OpenRAIL.
- El repositorio no registra descargas ni likes, y la ficha se creó en diciembre de 2026; se trata de un artefacto de nicho sin validación externa publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Crealika/Silero-Enhancer-ONNX
- Modelo base: https://huggingface.co/matreek/mat-tts-v3
- Silero Models (GitHub): https://github.com/snakers4/silero-models
- Paper y demos del modelo base: no disponibles en la informacion proporcionada
