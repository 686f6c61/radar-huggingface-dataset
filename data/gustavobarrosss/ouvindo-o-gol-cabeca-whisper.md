# gustavobarrosss/ouvindo-o-gol-cabeca-whisper

## Resumen

Ouvindo o Gol es un modelo de detección de acciones deportivas (action spotting) sobre audio de retransmisiones de fútbol. Lo desarrolla el equipo Signal FC (Felipe Orlow, Pedro Augusto, Murilo Uchôa y Gustavo Barros) como trabajo final de la asignatura PDSI (INF0413) de la Universidad Federal de Goiás (UFG) en 2026. El modelo no transcribe ni genera texto: identifica eventos concretos (goles, penaltis, tiros a puerta y expulsiones) a partir únicamente de la pista de audio.

Técnicamente no es un modelo completo, sino una cabeza temporal entrenada sobre el encoder congelado de openai/whisper-large-v3. El encoder no se distribuye en este repositorio: se descarga del repositorio original de OpenAI y solo se publican los pesos de la cabeza (unos 1,2 millones de parámetros por cabeza, cinco cabezas en total). Cada cabeza produce una puntuación por segundo de audio, y los picos por encima de un percentil configurable se emiten como alertas.

Su relevancia es acotada pero interesante para investigación: demuestra que el encoder de un modelo ASR de propósito general, sin ajuste fino, contiene información acústica suficiente para localizar eventos deportivos con un F1 de 0,612 en SoccerNet-v2, superando una línea base de gradient boosting con características de audio (F1 0,507). Es un modelo de nicho, académico y con cero descargas en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cabeza temporal: convolución 1D + transformer de 2 capas sobre ventanas de 120 s, alimentada por el encoder congelado de Whisper large-v3 |
| Parámetros totales | Aproximadamente 1,2 millones por cabeza; cinco cabezas (aproximadamente 6 millones en total). El encoder de Whisper large-v3 (aproximadamente 1.550 millones de parámetros) no está incluido en el repositorio |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de 120 s para la cabeza; el encoder procesa bloques de 26 s con 2 s de margen |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Portugués (etiqueta de idioma); el modelo no procesa texto, opera sobre audio |
| Licencia | Uso académico (license: other, license_name: uso-academico). El encoder de Whisper es MIT |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El pipeline funciona en cuatro etapas. Primero, el audio de una parte del partido se convierte a mono a 16 kHz. Después, el encoder de Whisper large-v3, congelado, genera un vector por segundo promediando sus 32 capas, en bloques de 26 s con 2 s de margen. A continuación, cinco cabezas independientes (convolución 1D más un transformer de 2 capas sobre ventanas de 120 s, de aproximadamente 1,2 millones de parámetros cada una) emiten una puntuación por segundo; cada cabeza se entrena en una partición distinta de validación cruzada y la puntuación final es la media de las cinco, suavizada en 2 s. Por último, las alertas son los picos por encima del percentil 97 de la puntuación del propio archivo, con al menos 10 s de separación entre alertas.

El entrenamiento utiliza audio y anotaciones de SoccerNet-v2 con una división por partido: 393 partidos de entrenamiento y 100 de prueba, con 2.479 eventos en el conjunto de test. La model card no detalla el número de tokens de audio, la composición exacta del dataset más allá de SoccerNet ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un modelo de regresión sobre audio). La innovación principal es el uso del encoder ASR congelado como extractor de representaciones acústicas para una tarea de localización temporal, sin ajuste fino del backbone.

## Capacidades

- Detección de eventos de fútbol a partir de audio: goles, penaltis, tiros a puerta (dentro y fuera) y expulsiones.
- Puntuación por segundo de audio, lo que permite localizar el instante del evento y no solo clasificarlo.
- Umbral adaptable por archivo: el percentil de corte es configurable (un percentil más bajo produce más alertas y más falsos positivos).
- Funciona sobre la parte de un partido (un archivo por tiempo), ya que el umbral es relativo a la puntuación del propio archivo.
- Ejecución en CPU posible, aunque el encoder resulta lento sin GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües en el sentido habitual: procesa audio independientemente del idioma de la narración, pero se entrenó y evaluó solo con retransmisiones europeas de SoccerNet.

## Casos de uso

- Indexación automática de retransmisiones: procesar el audio de un partido para generar un CSV de alertas con marcas temporales, que después se usan para cortar clips y construir un índice buscable de momentos destacados.
- Generación de resúmenes de highlights: los cortes de 30 s alrededor de las alertas cubren el 58,6% de los eventos y el 76,5% de los goles en entrenamiento, lo que permite montar un resumen con una fracción mínima del metraje original (12 min por partido frente a la cobertura del 10,9% que daría un muestreo aleatorio).
- Investigación en action spotting multimodal: sirve como referencia o línea base para trabajos que comparen características acústicas frente a visuales en la detección de eventos deportivos.
- Anotación asistida de datasets: preetiquetar eventos en audio de SoccerNet para acelerar el etiquetado manual posterior, dado el recall del 77% en goles.
- Monitorización en directo de baja latencia (experimental): al puntuar por segundo, podría adaptarse a un flujo continuo, aunque el umbral relativo por archivo y la dependencia del encoder lo hacen poco adecuado para producción sin trabajo adicional.
- Docencia y experimentación: caso práctico de reutilización de un encoder ASR congelado para una tarea temporal, útil en cursos de procesamiento de audio o aprendizaje profundo.

## Benchmarks y rendimiento

Resultados en SoccerNet-v2, división por partido (393 de entrenamiento, 100 de test, 2.479 eventos en test). Un alerta se considera correcta si cae a menos de 15 s de un evento aún no emparejado.

| En test (100 partidos) | Precisión | Recall | F1 |
|---|---:|---:|---:|
| Esta cabeza | 64,0% | 58,7% | 0,612 |
| Gradient boosting con características de audio (línea base) | 56,4% | 46,0% | 0,507 |

Recall por tipo de evento en test: 77% en goles, 52% en tiros a puerta, 61% en tiros fuera, 39% en penaltis y 30% en expulsiones. En entrenamiento, con predicciones fuera de la partición, los cortes de 30 s alrededor de las alertas suman 12 min por partido y cubren el 58,6% de los eventos y el 76,5% de los goles (frente al 10,9% y 7,2% de un muestreo aleatorio de 12 min).

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. El encoder de Whisper large-v3 ronda los 1.550 millones de parámetros, lo que en fp16 supone aproximadamente 3 GB solo para los pesos del encoder; las cabezas añaden un consumo despreciable.
- GPU recomendadas: no especificadas. Cualquier GPU con al menos 6-8 GB de VRAM debería poder ejecutar el encoder en fp16; una RTX 4090 o una A100 acelerarían notablemente el procesamiento.
- Cabe en GPU de consumo: previsiblemente sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti o superiores, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: el repositorio incluye un script `inferencia.py` que usa torch, transformers, safetensors, scipy y numpy, con ffmpeg en el PATH. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles. La model card solo indica que funciona en CPU pero que el encoder es lento sin GPU.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de action spotting por audio en la información disponible. La única referencia cuantitativa es la línea base interna de gradient boosting con características de audio (F1 0,507 frente a 0,612). Como referencia estructural, el encoder subyacente es Whisper large-v3 (OpenAI, licencia MIT, aproximadamente 1.550 millones de parámetros), pero su tarea es ASR y no es comparable directamente.

## Limitaciones y advertencias

- Entrenado y evaluado solo en SoccerNet: retransmisiones europeas con narración en varios idiomas. No se ha probado con otras retransmisiones, narradores o mezclas de audio.
- Los goles suelen venir justo después de un tiro a puerta; como cada alerta se asigna a un solo evento, el modelo a menudo acierta el momento pero la alerta cuenta para el tiro, no para el gol.
- Penaltis y expulsiones son eventos raros, y su recall varía mucho (39% y 30% respectivamente en test).
- El umbral es relativo a la puntuación del propio archivo: hay que usar un archivo por parte de partido y no se puede aplicar un umbral global entre archivos.
- Licencia de uso académico: los pesos solo pueden usarse con fines académicos y de investigación. No se permite uso comercial sin autorización del autor.
- Los datos de entrenamiento (audio y anotaciones de SoccerNet) están sujetos a un acuerdo de uso para investigación y no se distribuyen con el modelo.
- Riesgo de alucinación en el sentido de falsos positivos: la precisión del 64% implica que aproximadamente un tercio de las alertas no corresponden a ningún evento.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gustavobarrosss/ouvindo-o-gol-cabeca-whisper
- Modelo base (Whisper large-v3): https://huggingface.co/openai/whisper-large-v3
- Dataset SoccerNet: https://www.soccer-net.org/
- Referencia: Radford, A. et al. Robust speech recognition via large-scale weak supervision. ICML, 2023.
- Referencia: Deliège, A. et al. SoccerNet-v2: a dataset and benchmarks for holistic understanding of broadcast soccer videos. CVPR Workshops, 2021.
