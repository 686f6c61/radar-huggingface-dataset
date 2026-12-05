# AudioSRonnx/voiceisolator

## Resumen

Voiceisolator es una exportación a ONNX del aislador de voz desarrollado por Scicom, empaquetada por AudioSRonnx para su uso con el motor `voiceisolator` de la librería `audiosronnx`. El modelo resuelve un problema concreto de procesamiento de audio: la extracción de un hablante objetivo (target-speaker extraction), conservando una única voz y eliminando el resto de voces y el ruido de fondo. Trabaja a 16 kHz tanto en entrada como en salida y está diseñado para funcionar de forma causal y en streaming, con un retardo de solo 10 ms por paso.

La identidad del hablante que se quiere conservar se especifica mediante un vector de locutor obtenido de un clip de enrolamiento, o bien, si no se proporciona, a partir de los 3 segundos más energéticos de la propia entrada. La publicación incluye varias variantes: una versión para CPU de 22 M de parámetros (85 MB), su versión cuantizada a 8 bits (25 MB), un modelo "agent" que actúa como puerta de presencia, y una versión "large" para GPU de 555 M de parámetros (2,2 GB) que incorpora WavLM-Large convertido a causal.

El interés actual de esta ficha radica en su naturaleza streaming y causal, poco habitual en modelos de separación de voz, junto con la paridad numérica documentada frente a la implementación de referencia en PyTorch. El repositorio ocupa 4,7 GB e incluye los grafos `step.onnx` y `enroll.onnx` para cada variante. La licencia es `other` con nombre `scicom-voice-isolator`, sin texto de licencia publicado en origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de enmascaramiento espectral con STFT y estado de streaming; la variante `large/` incorpora WavLM-Large causal |
| Parametros totales | 22 M (CPU), 555 M (`large/`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana de texto; anillos de atención de 10 s en la variante `large/` |
| Tipos de cuantizacion | float (CPU y `large/`), int8 (`int8/` y `agent/int8/`) |
| Idiomas soportados | no disponible (procesamiento de audio independiente del idioma) |
| Licencia | `other`, nombre `scicom-voice-isolator`; sin texto de licencia publicado en origen |
| Formato de pesos | ONNX (`step.onnx`, `enroll.onnx`, `step.onnx.data` en `large/`) |
| Frecuencia de muestreo | 16 kHz entrada y salida |
| Retardo de streaming | 10 ms por paso |
| Tamano del repo | 4,7 GB |

## Arquitectura y entrenamiento

El modelo sigue un esquema de enmascaramiento espectral en el dominio de la STFT. El grafo `step.onnx` recibe la STFT de las tramas nuevas junto con todo el estado del stream (incluidos los anillos de atención) y devuelve el espectro enmascarado y el estado siguiente; el runtime mantiene en numpy la STFT, el solapamiento y suma (overlap-add) y los buffers de atención. El grafo `enroll.onnx` es el codificador de locutor que genera el vector de enrolamiento. La variante `large/` exporta además WavLM-Large en versión causal y procesa 50 tramas fijas (0,5 s) por paso.

Las carpetas de CPU son los grafos originales sin modificar, en la revisión `1dfac59` del repositorio de origen. Las carpetas `large/` se exportaron desde la revisión `d41d6d8` mediante `conversion/export_voiceisolator.py`. La model card documenta la paridad numérica frente a la implementación de referencia: error absoluto máximo de 0,0 para los cuatro grafos de CPU frente a `voice_isolator/onnx_stream.py` en 22 s de audio, y de 7,5e-8 para `large/` frente a `stream_step` en PyTorch float32 en 14 s. Las pruebas de 14 s superan el punto en el que los anillos de atención de 10 s dan la vuelta, lo que valida el comportamiento del estado a largo plazo.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La referencia académica citada es el artículo *The Voice on the Line* (arXiv:2610.35272), atribuido a Zolkepli.

## Capacidades

- Extracción de hablante objetivo: conserva una voz y elimina las demás y el ruido de fondo.
- Enrolamiento de locutor mediante clip de audio (`enrollment="me.wav"`) o selección automática de los 3 s más energéticos de la entrada.
- Procesamiento causal en streaming con 10 ms de retardo por paso.
- Entrada y salida a 16 kHz.
- Puerta de presencia mediante el modelo `agent`, que indica si el hablante objetivo está presente.
- Cuantización a 8 bits para despliegues con restricciones de memoria.
- No dispone de capacidades de texto, razonamiento, código, matemáticas, visión ni tool calling: es un modelo exclusivamente de audio-a-audio.

## Casos de uso

- Limpieza de llamadas en tiempo real: integrado en un pipeline de VoIP, el modelo procesa tramas de 10 ms de retardo y elimina voces de fondo y ruido antes de la transcripción, lo que mejora la precisión de los sistemas ASR posteriores.
- Reuniones y videoconferencias: con un clip de enrolamiento del hablante principal, se aísla su voz del resto de participantes y del ruido ambiente para generar actas o subtítulos limpios.
- Preprocesado para reconocimiento de hablante: al reducir la interferencia de otras voces, se disminuye la tasa de error de identificación en sistemas de diarización y verificación.
- Atención al cliente grabada: se aísla la voz del agente o del cliente en grabaciones con música de espera, ruido de oficina o voces superpuestas, lo que facilita el análisis de calidad y el cumplimiento normativo.
- Producción de podcast y contenido: la versión `large/` de 555 M permite limpiar entrevistas con solapamiento de voces conservando únicamente al invitado, con calidad superior a la variante de CPU.
- Despliegue en dispositivos con recursos limitados: la variante `int8/` de 25 MB cabe en sistemas embebidos y navegadores mediante ONNX Runtime, lo que permite aislar voz en local sin enviar audio a la nube.
- Detección de presencia de un hablante concreto: el modelo `agent` actúa como puerta que activa o desactiva el procesamiento según si la voz objetivo está presente en el stream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta pruebas de paridad numérica frente a la implementación de referencia:

| Grafos | Referencia | Error absoluto máximo |
|---|---|---|
| CPU, las cuatro carpetas | upstream `voice_isolator/onnx_stream.py`, 22 s | 0.0 |
| `large/` | upstream PyTorch `stream_step`, 14 s, float32 | 7.5e-8 |
| `large/agent/`, puerta activada y desactivada | upstream PyTorch `stream_step`, 14 s, float32 | 1.2e-7 |

## Requisitos de hardware

- VRAM estimada: la variante CPU de 22 M requiere pocos cientos de MB de RAM y no necesita GPU; la variante `large/` de 555 M ocupa 2,2 GB en float32 y en torno a 600 MB en int8.
- GPU recomendadas: la variante `large/` funciona en GPU de consumo como RTX 3060, RTX 4090 o superiores; para despliegues de servidor, A100 o H100 no aportan ventaja significativa dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, la variante `large/` en cualquier GPU con 4 GB o más de VRAM; las variantes CPU e int8 no requieren GPU.
- Opciones de despliegue: ONNX Runtime a través de la librería `audiosronnx` (`load_denoise("voiceisolator")`), con selección de variante mediante los parámetros `model` y `quantized`.
- Latencia y throughput: retardo de 10 ms por paso de streaming documentado; no se han publicado cifras de throughput (RTF) ni de latencia extremo a extremo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, los sistemas de separación de fuentes como Demucs o SepFormer operan por lotes sobre audio completo y no son causales, mientras que este modelo está diseñado específicamente para streaming con 10 ms de retardo. No se han podido verificar parámetros, contexto ni licencia de esas alternativas con la información disponible.

## Limitaciones y advertencias

- La licencia es `other` con nombre `scicom-voice-isolator` y no se publica texto de licencia; los términos de los repositorios de origen aplican a estos ficheros, lo que genera incertidumbre para uso comercial.
- No se documentan sesgos conocidos, pero al tratarse de un modelo de voz, puede presentar diferencias de rendimiento según acento, género, edad o idioma del hablante, sin datos publicados al respecto.
- Riesgo de alucinación en el sentido de artefactos o voces residuales: al ser un modelo generativo de enmascaramiento, puede introducir distorsión en la voz conservada cuando la relación señal-ruido es muy baja.
- La selección automática del hablante a partir de los 3 s más energéticos puede fallar si el hablante objetivo no es el dominante en ese fragmento.
- La ventana de estado de atención es de 10 s en la variante `large/`; no se documenta el comportamiento más allá de ese horizonte.
- El modelo no procesa texto ni otros idiomas en sentido lingüístico; su soporte multilingüe depende únicamente de la señal de audio.
- La variante `large/` requiere exportación desde la revisión `d41d6d8` y no es idéntica a los grafos de CPU; conviene validar la paridad en el pipeline propio antes de producción.
- El repositorio tiene 4,7 GB y solo 111 descargas, con lo que la comunidad de validación es reducida.

## Enlaces

- Hugging Face: https://huggingface.co/AudioSRonnx/voiceisolator
- Repositorio de origen (GPU): https://huggingface.co/Scicom-intl/voice-isolator
- Repositorio de origen (CPU): https://huggingface.co/Scicom-intl/voice-isolator-cpu
- Licencia de referencia: https://huggingface.co/Scicom-intl/voice-isolator
- Artículo: https://arxiv.org/abs/2610.35272
- Librería audiosronnx: https://github.com/TigreGotico/audiosronnx
