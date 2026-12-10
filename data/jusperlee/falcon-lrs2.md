# JusperLee/Falcon-LRS2

## Resumen

Falcon-LRS2 es un modelo de extracción de hablante objetivo (target-speaker extraction) que separa la voz de un interlocutor concreto a partir de una mezcla de audio mono, utilizando como pista auxiliar vídeo sincronizado de la boca de ese hablante. Lo desarrolla JusperLee y se publica bajo licencia Apache 2.0 en Hugging Face. El modelo combina una red de audio denominada `FalconSpeakerContrastive` con un codificador visual congelado `FRCNNVideoModel`, y se ha entrenado sobre el conjunto LRS2-2Mix.

El problema que resuelve es relevante en escenarios de habla superpuesta, donde los sistemas de separación ciega de fuentes tienen dificultades para decidir qué voz corresponde a quién. Al condicionar la separación con la información visual de la boca del hablante objetivo, el modelo puede aislar esa voz concreta en lugar de limitarse a separar las fuentes de forma genérica. Esto resulta útil en transcripción de reuniones, subtitulado selectivo, asistencia auditiva o análisis forense de audio.

La información disponible es limitada: el repositorio tiene 0.0 GB de tamaño declarado, 25 descargas y no se detallan parámetros totales, longitud de contexto ni resultados de benchmarks. La model card describe el flujo de inferencia con ventanas de audio de 16 kHz y recortes de boca en escala de grises de 96 × 96 píxeles a 25 fps.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida audio-visual: red de audio `FalconSpeakerContrastive` + codificador visual congelado `FRCNNVideoModel` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas de audio; la model card menciona ventanas de dos segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`falcon-lrs2.pt`) y `config.yaml`; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

Falcon-LRS2 es un sistema de separación/extracción de hablante que combina dos componentes: una red de audio (`FalconSpeakerContrastive`) encargada de modelar la mezcla y estimar la voz objetivo, y un codificador visual (`FRCNNVideoModel`) que procesa recortes de la boca del hablante en escala de grises de 96 × 96 píxeles a 25 fps. El codificador visual está congelado durante el entrenamiento, de modo que la adaptación se concentra en la parte de audio y en la fusión audio-visual.

El entrenamiento se realizó sobre LRS2-2Mix, un conjunto derivado de LRS2 con mezclas de dos hablantes. La model card no especifica el número de tokens, horas de audio, composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables en este tipo de tarea). Tampoco se detallan innovaciones como decodificación especulativa o atención lineal. La inferencia se realiza mediante el paquete `falcon_runtime` y scripts del repositorio Falcon, que gestionan el recorte central y la normalización de los fotogramas.

## Capacidades

- Extracción de voz de un hablante objetivo a partir de una mezcla mono, condicionada por vídeo sincronizado de la boca.
- Separación de habla superpuesta en escenarios de dos hablantes (entrenado con LRS2-2Mix).
- Procesamiento de audio a 16 kHz y vídeo de boca a 25 fps con recortes de 96 × 96 píxeles en escala de grises.
- Inferencia por ventanas (la model card muestra ejemplos con los primeros dos segundos de audio y 50 fotogramas).
- Integración con el runtime propio del proyecto (`FalconRuntime`, `infer_file.py`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio o modo thinking.

## Casos de uso

- Transcripción selectiva en reuniones: dado un vídeo de una reunión con varios participantes, se puede aislar la voz de un participante concreto usando sus recortes de boca y alimentar después un sistema ASR, mejorando la precisión cuando hay solapamiento de voces.
- Subtitulado por hablante: en producción audiovisual, extraer la voz de cada personaje a partir de su vídeo permite generar pistas de subtítulos o doblaje atribuidas correctamente a cada interlocutor.
- Asistencia auditiva: en dispositivos con cámara y micrófono, el modelo puede reforzar la voz del interlocutor al que se mira, reduciendo el ruido de conversaciones cruzadas.
- Análisis forense de audio: separar la voz de una persona concreta en una grabación con vídeo disponible para su posterior análisis o verificación biométrica.
- Limpieza de datasets de voz: aislar la voz objetivo en grabaciones con ruido de fondo o habla superpuesta antes de usarlas para entrenar modelos ASR o TTS.
- Investigación en separación audio-visual: servir como checkpoint de referencia para comparar métodos de extracción de hablante condicionados por vídeo sobre LRS2-2Mix.
- Prototipos de videoconferencia inteligente: integrar el modelo en un pipeline que resalte o transcriba únicamente al hablante activo detectado por cámara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del checkpoint no se detalla en la información proporcionada).
- GPU recomendadas: no disponibles; al ser un modelo PyTorch con codificador visual CNN y red de audio, se espera que quepa en GPUs de consumo, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no confirmada por falta de datos de tamaño y memoria.
- Opciones de despliegue: runtime propio del proyecto Falcon (`falcon_runtime`, `infer_file.py`) y PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de parámetros que permitan una comparación cuantitativa fiable con alternativas de la misma categoría (separación audio-visual de hablante). La información proporcionada no incluye modelos comparables con métricas publicadas en este contexto.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Falcon-LRS2 | no disponible | no disponible | Apache 2.0 | Hugging Face (JusperLee/Falcon-LRS2) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no se garantiza un comportamiento correcto en otros idiomas.
- Requiere vídeo sincronizado de la boca del hablante objetivo; sin esa pista visual no puede realizar la extracción condicionada.
- El entrenamiento se limita a LRS2-2Mix (mezclas de dos hablantes); el rendimiento en mezclas con más hablantes o dominios distintos no está documentado.
- La model card no reporta métricas de calidad (SI-SNR, SDR, WER posterior), por lo que no se puede evaluar su rendimiento real frente a alternativas.
- Riesgo de alucinación o artefactos en la señal de audio separada, especialmente en condiciones de baja relación señal-ruido o desincronización audio-vídeo.
- No se documentan sesgos específicos, pero al entrenarse sobre LRS2 (corpus de habla en inglés de vídeos de la BBC) puede presentar sesgos de dominio, acento y demografía.
- El repositorio declara 0.0 GB de tamaño, lo que puede indicar que los pesos no están alojados o que la información de tamaño es incompleta; conviene verificar la disponibilidad real de los ficheros antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero el codificador visual congelado `FRCNNVideoModel` podría tener su propia licencia no detallada en la model card; conviene revisar el repositorio antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/JusperLee/Falcon-LRS2
- Repositorio de código Falcon: https://github.com/JusperLee/Falcon
- Paper: https://arxiv.org/abs/2610.32749
- Licencia: https://github.com/JusperLee/Falcon/blob/main/LICENSE
