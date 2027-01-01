# eborges78/whisper-tiny-french

## Resumen

`whisper-tiny-french` es un ajuste fino monolingüe en francés de `openai/whisper-tiny`, desarrollado por el usuario eborges78. Se trata de un modelo de reconocimiento automático del habla (ASR) de arquitectura transformer encoder-decoder con 37.760.640 parámetros de pesos, pensado para ejecución en dispositivo (móvil, iOS) dentro de un presupuesto de memoria muy reducido. El objetivo declarado era concentrar toda la capacidad del modelo tiny en un solo idioma, el francés, en lugar de repartirla entre las 99 lenguas que cubre el modelo original.

El modelo nace de una prueba de concepto para la aplicación VocaRead (lectura de libros en voz alta); el propio autor indica que la precisión alcanzada no es suficiente para ese caso de uso y que la aplicación no lo emplea. En audio de audiolibros reduce el error frente al tiny original (33 % frente a 39 % de WER en el test de MLS), pero empeora en FLEURS-FR (48 % frente a 44 %) y queda por detrás de `openai/whisper-base` en todos los conjuntos evaluados.

Su relevancia actual es acotada: sirve como ejemplo reproducible de ajuste fino de bajo coste (unos 2 € de cómputo en una RTX 3090) y como pieza de 39 M de parámetros para transcripción francesa en entornos con restricciones severas de memoria, siempre que el audio se parezca al dominio de entrenamiento (lectura de libros en voz alta, habla limpia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), ajuste fino de `openai/whisper-tiny` |
| Parametros totales | 37.760.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por fragmento en Whisper; `chunk_length_s=30` en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible (el repositorio solo publica el checkpoint en PyTorch; no se publica versión Core ML ni GGUF) |
| Idiomas soportados | fr (solo francés) |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint PyTorch para transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint `openai/whisper-tiny` (39 M de parámetros), que mantiene la arquitectura original de Whisper: encoder-decoder transformer con espectrograma mel de 80 canales como entrada y decodificación autoregresiva de tokens de texto. El ajuste se realizó sobre el corpus `facebook/multilingual_librispeech`, configuración `french`, partición `train`: aproximadamente 37 horas (9 000 clips), 4 épocas, 1 128 pasos, tamaño de lote 32, tasa de aprendizaje 1.0e-5 con decaimiento lineal y 500 pasos de calentamiento. Se usó una única RTX 3090 de 24 GB en Vast.ai, con un coste aproximado de 2 € y un tiempo total de unas 6 horas (4 h 29 min de mapeo mel en CPU y 1 h 26 min de entrenamiento en GPU). La pérdida final de entrenamiento fue 0.44, partiendo de 1.32.

No se aplicó RLHF ni DPO: el entrenamiento es supervisado estándar sobre transcripciones. La aumentación de datos se limita a `spec_augment` con parámetros conservadores (`time_mask_param: 30`, `freq_mask_param: 27`). El propio autor documenta que 4 épocas probablemente son insuficientes (la pérdida seguía bajando en la época 4), que el corpus es exclusivamente MLS y que carece de aumentación específica para francés. La evaluación durante el entrenamiento se hacía cada 500 pasos sobre el test de MLS (limitado a 300 clips), alcanzando un WER de 31,96 %.

## Capacidades

- Transcripción de voz a texto en francés sobre audio de hasta 30 segundos por fragmento, con encadenamiento de fragmentos.
- Detección implícita de fin de turno y segmentación por timestamps propia de Whisper (capacidad heredada del modelo base).
- Ejecución en dispositivo con un presupuesto de memoria muy bajo (39 M de parámetros, repositorio de 0,2 GB).
- Integración directa con la librería `transformers` mediante `pipeline("automatic-speech-recognition")` y compatibilidad con endpoints de Hugging Face.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No es multilingüe: está forzado a francés y no admite cambio de idioma.
- No tiene modo de visión ni audio más allá de la transcripción; no es un modelo de propósito general.

## Casos de uso

- Transcripción de audiolibros y lectura en voz alta: es el dominio de entrenamiento (MLS, habla limpia con voz de locutor), donde alcanza 33 % de WER en 400 clips de MLS test. Adecuado para generar borradores de transcripción en aplicaciones de lectura asistida con refuerzo humano.
- Prototipado en dispositivo iOS o móvil: con 37 M de parámetros y 0,2 GB de repositorio cabe en memoria móvil; útil para experimentos de ASR local sin servidor. No hay versión Core ML publicada, por lo que requiere conversión propia.
- Transcribir audio sintético de voces TTS: el autor lo evaluó sobre 100 frases de voz sintética con un WER del 31 %, por lo que sirve para validar la inteligibilidad de sistemas de síntesis de voz en francés.
- Evaluación comparativa de ajustes finos: es una pieza de referencia reproducible (receta completa, coste de 2 €) para investigadores que quieran medir cuánto gana un modelo de 39 M al especializarse en un solo idioma.
- Transcripción de notas de voz limpias de voz continental francesa: con la salvedad de añadir medio segundo de silencio al inicio para evitar la pérdida de la primera palabra.
- Detección de la primera palabra en audio con silencio inicial: introduciendo una cola de silencio de 0,5 s, la tasa de acierto de la primera palabra sube de 56 a 85 sobre 125 frases sintéticas, lo que sirve para experimentos controlados con reintento automático.
- No es adecuado para telefonía, audio de campo lejano, ni para idiomas distintos del francés, como se detalla en limitaciones.

## Benchmarks y rendimiento

| Conjunto | `openai/whisper-tiny` | `whisper-tiny-french` | `openai/whisper-base` |
|---|---|---|---|
| Audiolibros (MLS test), 400 clips, WER | 39 % | 33 % | 28 % |
| Libros leídos por voz sintética, 100 frases, WER | 38 % | 31 % | 31 % |
| FLEURS-FR test, 676 clips, WER | 44 % | 48 % | 27 % |
| FLEURS-FR subconjunto dorado, 50 clips, WER (declarado en model-index) | 48–49 % | 0.4821 | no disponible |
| Evaluación interna en entrenamiento, MLS test (300 clips), WER | no disponible | 31,96 % | no disponible |

Todas las mediciones se realizaron con decodificación voraz, francés forzado, minúsculas, puntuación eliminada y dígitos escritos en palabras. En el subconjunto dorado de FLEURS (50 clips) el valor de la model card es 0.4821 (48,21 %) para el ajuste, mientras el tiny original obtiene 48–49 %: no hay ganancia. La brecha en FLEURS se debe mayoritariamente a cinco clips en los que el modelo entra en bucle. La primera versión de la model card anunciaba un 43 % en 50 clips comparado con una cifra leída en otra fuente; el autor lo corrige y lo reconoce como no comparable.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en `float32` ocupa aproximadamente 151 MB de pesos, y en `float16` unos 76 MB; en la práctica cabe en cualquier GPU con más de 1 GB de memoria, incluidas GPU integradas.
- GPU recomendadas: ninguna específica; sirve desde RTX 3060 o inferiores, Apple Silicon y CPU. El entrenamiento se realizó en una RTX 3090 de 24 GB.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con más de 1 GB y también en CPU. En móvil es viable en términos de memoria (39 M de parámetros), pero no hay artefacto Core ML publicado.
- Opciones de despliegue: la guía del autor indica `transformers` (pipeline de ASR, `chunk_length_s=30`, `generate_kwargs={"language": "fr", "task": "transcribe"}`). No se documentan otra herramientas (vLLM, llama.cpp o Ollama no aplican por la arquitectura del modelo; TGI no está confirmado).
- Latencia y throughput: no disponibles en la información proporcionada.
- Coste de entrenamiento documentado: unos 2 € de cómputo y aproximadamente 6 horas totales (4 h 29 min de preprocesado mel en CPU, 1 h 26 min de entrenamiento en GPU) en una RTX 3090 en Vast.ai.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | WER MLS (400 clips) | WER FLEURS-FR | Disponibilidad |
|---|---|---|---|---|---|---|---|
| `eborges78/whisper-tiny-french` | 37,76 M | fr | 30 s por fragmento | MIT | 33 % | 48 % | Hugging Face, checkpoint PyTorch |
| `openai/whisper-tiny` | 37,76 M | 99 idiomas | 30 s por fragmento | MIT | 39 % | 44 % | Hugging Face, checkpoint PyTorch y más formatos |
| `openai/whisper-base` | 74 M | 99 idiomas | 30 s por fragmento | MIT | 28 % | 27 % | Hugging Face |

El modelo base multilingual `whisper-base` iguala o mejora al ajuste en los tres conjuntos evaluados con el doble de parámetros y sin entrenamiento adicional, lo que sugiere que el coste de capacidad de tiny limita más que la falta de especialización. No se han evaluado otros ajustes monolingües franceses en esta información.

## Limitaciones y advertencias

- Pérdida de la primera palabra: en audio sin silencio inicial, la primera palabra suele perderse o degradarse. Sobre 125 frases sintéticas acierta 56 primeras palabras frente a 87 del original; añadiendo 0,5 s de silencio sube a 85.
- Bucles de repetición: en algunos clips el modelo repite su propia salida, lo que explica gran parte del WER en FLEURS.
- Dominio restringido a habla limpia de audiolibro: degrada con audio telefónico o de campo lejano.
- Solo francés, sin code-switching: para mezcla francés-inglés o idioma desconocido debe usarse `whisper-base` o superior.
- Acentos regionales no evaluados: los hablantes de MLS son en su mayoría de francés continental; el francés de Quebec o África Occidental puede tener un WER mayor.
- Alucinaciones en silencio: como todos los tamaños de Whisper, puede generar texto de relleno sobre entradas de solo silencio; conviene poner un detector de actividad vocal (VAD) o un control de duración por delante.
- Ajuste insuficiente: 4 épocas con la pérdida aún descendiendo; el corpus es solo MLS y la aumentación es conservadora.
- No es adecuado para uso comercial en aplicaciones que exijan ASR preciso: el propio autor declara que no es suficientemente preciso para la tarea de lectura en voz alta de VocaRead.
- Licencia MIT: permite uso comercial sin restricciones más allá de la declaración de la licencia. Al ser un derivado de un modelo de OpenAI, se heredan las condiciones del modelo base y, en su caso, las de la licencia de los datos de entrenamiento de MLS.

## Enlaces

- Hugging Face: https://huggingface.co/eborges78/whisper-tiny-french
- Repositorio de entrenamiento y receta: https://github.com/eborges78/whisper-fr-coreml-slim
- Artículo del autor: https://www.eborges.fr/whisper-french-two-euros/
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset de entrenamiento: https://huggingface.co/datasets/facebook/multilingual_librispeech
- Conjunto de evaluación FLEURS: https://huggingface.co/datasets/google/fleurs
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Aplicación mencionada por el autor: https://www.vocaread.com
