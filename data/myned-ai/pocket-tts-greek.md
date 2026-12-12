# myned-ai/pocket-tts-greek

## Resumen

Pocket TTS Greek es un modelo de síntesis de voz (text-to-speech) especializado en griego moderno y griego chipriota, desarrollado por myned-ai como un ajuste fino del modelo base kyutai/pocket-tts. Resuelve un problema concreto: la práctica ausencia de sistemas TTS ligeros, de calidad y ejecutables en CPU para griego, un idioma con escasa cobertura en el ecosistema TTS dominado por el inglés. El modelo tiene aproximadamente 110 millones de parámetros (109.502.146 según los pesos en safetensors) y está diseñado para inferencia en dispositivo, con salida en streaming y velocidad superior al tiempo real en un portátil convencional.

La arquitectura es una destilación por profundidad de un modelo profesor de 24 capas hasta un estudiante de 6 capas, con la guía (guidance) incorporada en el estudiante. Se entrenó sobre unas 2.395 horas de habla griega procedente de más de 3.900 hablantes, con un 50 % de voces femeninas y 115 horas de griego chipriota, e incluye un tokenizador SentencePiece propio de 4.000 tokens entrenado sobre transcripciones con puntuación correcta.

Su relevancia actual radica en tres factores: la licencia CC BY 4.0 que permite uso comercial con atribución, la capacidad de clonar voz a partir de una muestra de 10 a 15 segundos y la viabilidad de despliegue en hardware modesto sin GPU. Según la evaluación del autor, el modelo alcanza una tasa de error de palabras del 11,2 % medida con Whisper large-v3, inferior a la del habla real del mismo conjunto de prueba (12,5 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal basada en Pocket TTS, estudiante de 6 capas destilado por profundidad de un profesor de 24 capas |
| Parametros totales | 109.502.146 (~110 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Griego moderno (el) y griego chipriota (el-CY) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (tamano del repo: 1,8 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Pocket TTS de Kyutai, un sistema TTS pensado para ejecución en CPU con salida en streaming. El proceso de entrenamiento partió de un profesor de 24 capas ajustado desde el checkpoint `english_2026-04_24l` con un embedding de texto nuevo, entrenado durante 300.000 pasos. A partir de él se destiló por profundidad un estudiante de 6 capas durante 250.000 pasos, con la guía del profesor incorporada en el estudiante. Todo el entrenamiento se completó en una única GH200 en aproximadamente 23 horas, usando el código de entrenamiento oficial de Pocket TTS.

Los datos consisten en 2.395 horas de habla griega (766.000 enunciados, más de 3.900 hablantes, 50 % femenino), de las cuales 115 horas son chipriotas. La mayor parte proviene de pódcasts griegos transcritos y alineados automáticamente, complementados con Mozilla Common Voice (el y el-CY). El tokenizador es un SentencePiece de 4.000 tokens entrenado sobre las transcripciones. Un detalle técnico relevante: el ASR marcaba las preguntas con el signo latino `?` en lugar del signo griego `;`, y los autores convirtieron estas marcas a la forma griega correcta antes del entrenamiento, de modo que el modelo conserva el signo de interrogación griego en la configuración.

## Capacidades

- Síntesis de voz en griego moderno y griego chipriota con calidad inteligible comparable al habla real según la evaluación del autor.
- Clonación de voz a partir de una muestra de 10 a 15 segundos de una toma continua y limpia; el modelo copia la calidad, la sala y el ritmo de la grabación.
- Ocho voces predefinidas: Eleni, Athina, Katerina, Sophia (chipriota), Spyros, Kostas, Nikos y Giorgos (chipriota).
- Salida en streaming, apta para aplicaciones interactivas de baja latencia.
- Inferencia en CPU más de tres veces más rápida que el tiempo real en un portátil.
- Control de expresividad mediante temperatura (0,3 por defecto; 0,5–0,7 para una entrega más viva pero menos uniforme).
- Manejo del signo de interrogación griego (`;`) como parte del texto de entrada.
- No soporta tool calling, agentes ni razonamiento multi-step: es exclusivamente un modelo de texto a voz.
- No dispone de capacidades de visión ni de audio de entrada más allá del prompt de voz para clonación.

## Casos de uso

- Audiolibros y lectura de prensa en griego: el modelo convierte texto literario o periodístico en audio con voces naturales, y su ventana de inferencia en CPU permite procesar lotes largos en servidores sin GPU; conviene escribir los números como palabras para evitar lecturas erróneas.
- Asistentes de voz para atención al cliente: con salida en streaming y más de tres veces el tiempo real en CPU, puede integrarse en centralitas telefónicas o chats de voz para responder en griego con baja latencia y voces profesionales como Athina o Kostas.
- Accesibilidad para personas con discapacidad visual: la clonación de voz permite generar lecturas de pantalla con la propia voz del usuario a partir de una muestra de 10 a 15 segundos, lo que reduce la fatiga de escucha en uso prolongado.
- Localización de contenidos para Grecia y Chipre: el soporte de griego chipriota y de dos voces específicas (Sophia y Giorgos) permite doblar vídeos, anuncios o cursos dirigidos a ambos mercados sin contratar hablantes nativos.
- Sistemas de navegación y avisos en vehículo: el reducido tamaño (~110 M de parámetros) y la ejecución en CPU facilitan el despliegue en dispositivos empotrados o unidades de infoentretenimiento con recursos limitados.
- Preservación y docencia del griego chipriota: al ser una variedad con poca cobertura tecnológica, el modelo sirve para generar materiales didácticos y audios de práctica con pronunciación chipriota, aunque la calidad en esta variedad solo se ha validado por escucha.
- Pruebas automatizadas de sistemas de reconocimiento de voz: la generación de audio controlado con voces y frases conocidas permite construir conjuntos de evaluación para ASR en griego sin depender de grabaciones reales.

## Benchmarks y rendimiento

Evaluación sobre 80 frases griegas de 10 hablantes de Common Voice no vistos en entrenamiento, con un prompt de voz de otra grabación del mismo hablante y Whisper large-v3 como juez a temperatura 0,3.

| Metrica | Este modelo | Grabaciones reales |
|---|---|---|
| Tasa de error de palabras (WER) | 11,2 % (excluida una alucinación de Whisper) | 12,5 % |
| Similitud de hablante (WavLM) | 0,912 | 0,937 (dos clips reales) |
| UTMOS | 2,98 | 2,46 |

Además, en las 8 voces por 59 frases de estilo agente, el 87 % de los clips se leyeron con claridad. El autor advierte que Whisper malinterpreta el 12,5 % de las palabras incluso en habla griega real y que las frases de prueba son en gran parte literarias, por lo que los errores absolutos no son comparables con los de modelos ingleses. La variedad chipriota no pudo puntuarse automáticamente porque Whisper falla en torno al 46 % en habla chipriota real; solo se evaluó por escucha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está diseñado para ejecución en CPU y no requiere GPU.
- GPU recomendadas: no aplica para el caso de uso principal; el entrenamiento se realizó en una NVIDIA GH200.
- Cabe en GPU de consumo: sí, por su tamaño (~110 M de parámetros y repo de 1,8 GB), aunque no es el escenario objetivo.
- Opciones de despliegue: la librería `pocket-tts` (Python) y la CLI `uvx pocket-tts generate`, con configuración remota mediante `hf://myned-ai/pocket-tts-greek/greek.yaml`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: más de tres veces el tiempo real en la CPU de un portátil, con salida en streaming; no se publican cifras concretas de latencia por token de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Ejecucion en CPU | Notas |
|---|---|---|---|---|---|
| Pocket TTS Greek (este modelo) | ~110 M | Griego y chipriota | CC BY 4.0 | Si, >3x tiempo real | Clonacion de voz, 8 voces, destilado de 6 capas |
| kyutai/pocket-tts (base) | no disponible | Ingles principalmente | CC BY 4.0 | Si | Modelo base del que se destila este; sus voces inglesas no funcionan con el griego |
| Alternativas TTS multilingues de gran tamano | no disponible | Multiples | variable | No en la mayoria de casos | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos publicados de otros modelos TTS especificos para griego en la informacion proporcionada, por lo que la comparacion cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Respuestas muy cortas ("Εντάξει.", "Χαίρετε."): aproximadamente 1 de cada 5 sale poco clara; se recomienda usar frases completas ("Εντάξει, το κανονίζω.").
- Las preguntas presentan una elevación final más débil que el habla natural.
- Palabras poco frecuentes fuera de la conversación cotidiana (por ejemplo, "πλησιέστερο") se leen mal en ocasiones.
- La calidad en griego chipriota solo se ha valorado por escucha, sin métricas automáticas fiables.
- La clonación de voz copia la calidad, la sala y el ritmo de la grabación de referencia; muestras ruidosas degradan el resultado. Solo debe clonarse voz con permiso explícito.
- Riesgo de alucinación de audio en entradas atípicas, como demuestra la alucinación de Whisper detectada en la evaluación.
- El modelo solo cubre griego y chipriota; no es multilingüe y no acepta texto en otros idiomas.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero las voces incluidas proceden de Mozilla Common Voice y su uso debe respetar las condiciones de esa fuente.
- No es un modelo de lenguaje: no realiza razonamiento, tool calling ni generación de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/myned-ai/pocket-tts-greek
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Dataset de entrenamiento: https://huggingface.co/datasets/myned-ai/pocket-tts-greek-data
- Repositorio de Pocket TTS: https://github.com/kyutai-labs/pocket-tts
- Codigo de entrenamiento: https://github.com/kyutai-labs/pocket-tts/tree/main/training
- Muestras de voz: https://huggingface.co/myned-ai/pocket-tts-greek/resolve/main/samples/eleni.wav (y equivalentes para el resto de voces)
- Configuracion del modelo: https://huggingface.co/myned-ai/pocket-tts-greek/blob/main/greek.yaml
