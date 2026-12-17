# jaesungbae/GeLDA

## Resumen

GeLDA es un conjunto de checkpoints publicados por Jaesung Bae y Minje Kim que acompaña al artículo "Semantics-Aware Generative Latent Data Augmentation for Zero-shot Speech Emotion Recognition". No es un modelo generativo de texto ni un modelo fundacional al uso, sino un conjunto de adaptadores de tarea para reconocimiento de emociones en voz (SER) junto con modelos de difusión latente que generan latentes sintéticos de emociones para idiomas objetivo con pocos o ningún dato etiquetado. Los adaptadores se construyen sobre modelos fundacionales de voz congelados: Whisper-large-v3, WavLM-large y emotion2vec-base.

El repositorio pesa 12,4 GB e incluye, para cada combinación de modelo fundacional, idioma objetivo y fold, adaptadores de tarea en formato safetensors para tres etapas (adaptador inicial, difusión latente y adaptador fine-tuneado con GeLDA), además de líneas base "pretrained" y "oracle". La propuesta cubre escenarios zero-shot (francés, alemán, italiano, español, amhárico, bengalí, persa, polaco, ruso y urdu) y few-shot (todos los idiomas de EmoBox), con espacios latentes Z(0), Z(1) y Z(2) según el caso.

Su relevancia radica en abordar el problema del reconocimiento de emociones en idiomas de bajos recursos mediante aumento de datos generativo en el espacio latente, evitando la necesidad de grandes corpus etiquetados en el idioma objetivo. La licencia MIT facilita su uso comercial y de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores de tarea sobre modelos fundacionales de voz congelados (Whisper-large-v3, WavLM-large, emotion2vec-base) + modelos de difusión latente para aumento de datos |
| Parametros totales | No disponible (depende del modelo fundacional subyacente y del adaptador; el repo completo ocupa 12,4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la entrada de audio se limita a 30 s según la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Zero-shot: francés, alemán, italiano, español, amhárico, bengalí, persa, polaco, ruso, urdu. Few-shot: todos los idiomas de EmoBox (14 idiomas en el conjunto de entrenamiento) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

GeLDA no entrena un modelo fundacional desde cero: parte de modelos de voz preentrenados y congelados (Whisper-large-v3, WavLM-large y emotion2vec-base) que codifican el audio en representaciones latentes. Sobre esas representaciones se entrena un adaptador de tarea SER en tres etapas. La etapa 1 entrena un adaptador sobre todos los idiomas fuente (y, en zero-shot, sobre voz neutra del idioma objetivo). La etapa 2 entrena un modelo de difusión latente en un espacio Z(l) que genera latentes sintéticos condicionados a una emoción y a latentes de referencia del idioma objetivo. La etapa 3 fine-tunea el adaptador SER con esos latentes generados por GeLDA.

Los modelos de difusión se publican con pesos EMA y su configuración embebida en los metadatos del safetensors. Los espacios latentes Z(1) y Z(2) operan sobre latentes producidos por el `ser_adapter.safetensors` de la misma carpeta. El artículo reporta cada resultado como media de cinco repeticiones con conjuntos disjuntos de latentes generados y semillas de fine-tuning distintas; los adaptadores publicados corresponden a la repetición 0 (semilla 1234, latentes `[0, 200)` por emoción en zero-shot y `[0, 500)` en few-shot). Los folds siguen la partición de EmoBox.

## Capacidades

- Reconocimiento de emociones en voz en siete clases: Angry, Disgust, Fear, Happy, Neutral, Sad y Surprise.
- Clasificación de audio de hasta 30 segundos mediante codificación con el modelo fundacional congelado y agregación temporal en un vector Z(0).
- Soporte zero-shot para diez idiomas objetivo (francés, alemán, italiano, español, amhárico, bengalí, persa, polaco, ruso y urdu) según el modelo fundacional.
- Soporte few-shot para todos los idiomas de EmoBox con adaptadores por fold e idioma.
- Generación de latentes sintéticos de emociones mediante modelos de difusión latente condicionados a emoción y a latentes de referencia del idioma.
- Inferencia del modelo fundacional a partir del adaptador cargado (selección automática de Whisper-large-v3, WavLM-large o emotion2vec-base).
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni modo de razonamiento.

## Casos de uso

- Reconocimiento de emociones en atención al cliente: el adaptador clasifica utterances de hasta 30 s en siete emociones; útil para enrutar llamadas o priorizar casos con carga emocional negativa en idiomas como español o francés sin datos etiquetados propios.
- Análisis de calidad en centros de contacto multilingües: con adaptadores few-shot por idioma se puede puntuar la emoción del agente y del cliente en grabaciones, integrando el pipeline en herramientas de QA.
- Investigación en SER de bajos recursos: el modelo de difusión latente permite generar latentes sintéticos de emociones para un idioma objetivo a partir de pocos ejemplos, sirviendo como banco de pruebas para experimentos de aumento de datos.
- Detección de riesgo en salud mental o soporte emocional: la clasificación en clases como Sad o Fear puede alimentar sistemas de alerta temprana en llamadas o mensajes de voz, siempre con supervisión humana.
- Análisis de interacciones en asistentes de voz: monitorizar la reacción emocional del usuario a respuestas del asistente para ajustar el comportamiento del sistema.
- Etiquetado asistido de corpus de voz: usar los adaptadores para preetiquetar emociones en grabaciones y reducir el coste de anotación manual antes de entrenar modelos propios.
- Evaluación comparativa de modelos fundacionales de voz: los adaptadores permiten comparar Whisper-large-v3, WavLM-large y emotion2vec-base en la misma tarea SER bajo condiciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al artículo "Semantics-Aware Generative Latent Data Augmentation for Zero-shot Speech Emotion Recognition" para las cifras, pero no las incluye en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo fundacional cargado. Whisper-large-v3 ronda los 1,5-3 GB en fp16, WavLM-large alrededor de 1,2 GB y emotion2vec-base es más ligero. Los adaptadores safetensors añaden una fracción pequeña sobre esas cifras.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Whisper-large-v3 en fp16; RTX 3060, RTX 4090, A100 o H100 son suficientes. emotion2vec-base y WavLM-large caben en GPUs consumer más modestas.
- Cabe en GPU consumer: sí, para los tres modelos fundacionales en fp16 con adaptadores; el cuello de botella es el modelo fundacional, no GeLDA.
- Opciones de despliegue: el repositorio oficial usa Python con el paquete `gelda` instalado desde GitHub (`pip install -e ".[features]"`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeLDA | Adaptadores SER + difusión latente sobre SFM congelados | No disponible (depende del SFM) | Audio hasta 30 s | MIT | Hugging Face (jaesungbae/GeLDA) |
| emotion2vec-base | Modelo fundacional de voz para emoción | No disponible | No disponible | No disponible | Usado como SFM dentro de GeLDA |
| WavLM-large | Modelo fundacional de voz auto-supervisado | No disponible | No disponible | No disponible | Usado como SFM dentro de GeLDA |
| Whisper-large-v3 | Modelo ASR/multilingüe de voz | No disponible | Audio hasta 30 s | No disponible | Usado como SFM dentro de GeLDA |

No se dispone de comparativas directas con otros sistemas de aumento de datos para SER zero-shot en la información proporcionada.

## Limitaciones y advertencias

- El modelo no incluye datos de voz; el repositorio solo contiene checkpoints y adaptadores. Es necesario disponer de audio propio y del modelo fundacional correspondiente.
- La clasificación se limita a siete emociones discretas (Angry, Disgust, Fear, Happy, Neutral, Sad, Surprise), lo que puede no cubrir matices emocionales o culturas con vocabulario emocional distinto.
- La entrada de audio está limitada a 30 segundos; utterances más largas deben trocearse y agregarse.
- Los adaptadores publicados corresponden a la repetición 0 (semilla 1234); los resultados del artículo son medias de cinco repeticiones, por lo que el rendimiento individual puede diferir de las cifras publicadas.
- Los modelos de difusión latente son generadores, no clasificadores; su uso requiere el pipeline de tres etapas descrito en el repositorio.
- No se documentan sesgos conocidos ni evaluación de alucinación, pero al tratarse de clasificación de emociones en voz existe riesgo de sesgo por acento, género, edad y condiciones acústicas.
- La licencia MIT permite uso comercial, pero los modelos fundacionales subyacentes (Whisper, WavLM, emotion2vec) tienen sus propias licencias que deben verificarse antes de uso en producción.
- El repositorio tiene muy pocas descargas y likes (0 en el momento de la consulta) y fue creado en noviembre de 2026, por lo que la comunidad y el soporte son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/jaesungbae/GeLDA
- Repositorio de código: https://github.com/JaesungBae/GeLDA
- EmoBox (partición de folds): https://github.com/emo-box/EmoBox
