# BSC-LT/whisper-large-v3-LoS

## Resumen

Whisper-large-v3-LoS es un sistema de reconocimiento automático del habla (ASR) desarrollado por el Barcelona Supercomputing Center (BSC-LT) mediante el ajuste fino de openai/whisper-large-v3. El sufijo "LoS" hace referencia a las "Languages of Spain": el modelo está diseñado para transcribir voz en castellano, catalán, gallego y euskera, cubriendo así las cuatro lenguas principales del Estado. Resuelve el problema de la cobertura desigual que los modelos ASR multilingües genéricos ofrecen para estas lenguas, especialmente para el catalán y el euskera, donde el rendimiento del Whisper original es notablemente inferior.

El entrenamiento se realizó sobre 8.110 horas de audio preprocesado, con las horas equilibradas entre las cuatro lenguas para garantizar un rendimiento comparable. Para el euskera se aplicó "speed perturbation" (factores 0,9x y 1,1x) sobre 2.027 horas de audio, que sirvió como referencia para balancear el resto de idiomas. La arquitectura subyacente es la de Whisper large-v3: un transformer encoder-decoder de tipo seq2seq con aproximadamente 1.550 millones de parámetros y una ventana de contexto de audio de 30 segundos.

El modelo es relevante ahora porque cubre un hueco práctico para productos y administraciones que operan en el ámbito lingüístico español y necesitan transcripción de calidad en las cuatro lenguas cooficiales, con una licencia permisiva (Apache 2.0) que facilita su adopción comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq) tipo Whisper |
| Parámetros totales | Aproximadamente 1.550 millones (heredados de whisper-large-v3) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento |
| Tipos de cuantización | No disponible en la información proporcionada (compatible con cuantizaciones estándar de transformers, no verificadas) |
| Idiomas soportados | Catalán, castellano, gallego y euskera |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 23,5 GB en transformers) |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3, un transformer encoder-decoder entrenado originalmente por OpenAI para ASR multilingüe y traducción de voz. El encoder procesa espectrogramas log-Mel de 30 segundos y el decoder genera tokens de texto de forma autorregresiva, con tokens especiales de control de idioma y de tarea. El ajuste fino del BSC-LT conserva esta arquitectura y solo modifica los pesos mediante entrenamiento supervisado sobre datos etiquetados de las cuatro lenguas.

Los datos de entrenamiento combinan fuentes públicas e institucionales. En catalán se usaron 3CatParla, Parlament-Parla-v3, Corts Valencianes, IB3 y el benchmark Common Voice ca 17; en castellano, los corpus ciempiess (light, fem, complementary, balance), CHM150, TEDx Spanish, LibriVox Spanish y Wikipedia Spanish. El total asciende a 8.110 horas, con equilibrio de horas entre idiomas y speed perturbation aplicada al euskera como referencia de balanceo. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Transcripción de voz a texto en catalán, castellano, gallego y euskera.
- Reconocimiento de habla continua en audio de hasta 30 segundos por segmento, con procesamiento por ventanas para audios más largos.
- Manejo de audio a 16 kHz (frecuencia de muestreo esperada por el processor de Whisper).
- Capacidad multilingüe dentro del conjunto de cuatro lenguas, con control de idioma mediante tokens especiales del processor.
- No se documentan capacidades de traducción de voz, diarización de hablantes, timestamps a nivel de palabra ni tool calling en la información disponible.
- No dispone de modo de razonamiento ni de visión; es un modelo exclusivamente de audio a texto.

## Casos de uso

- Transcripción de sesiones parlamentarias: el modelo se ha entrenado con corpus como Parlament-Parla-v3 y Corts Valencianes, por lo que es adecuado para actas automáticas de debates en catalán y castellano con vocabulario institucional.
- Subtitulado de medios audiovisuales: la inclusión de 3CatParla e IB3 en el entrenamiento lo hace idóneo para generar subtítulos en catalán para televisiones y plataformas de contenido.
- Atención al ciudadano en administraciones multilingües: permite transcribir llamadas o mensajes de voz en cualquiera de las cuatro lenguas cooficiales, facilitando el registro y la accesibilidad en servicios públicos.
- Accesibilidad para personas con discapacidad auditiva: generación de transcripciones en tiempo casi real de clases, reuniones o eventos en castellano, catalán, gallego y euskera.
- Documentación clínica o legal dictada: transcripción de notas de voz en entornos donde se alternan lenguas, con la ventaja de un único modelo para las cuatro.
- Investigación lingüística y creación de corpus: generación de transcripciones a gran escala para estudios de variación dialectal, aprovechando el equilibrio de horas entre idiomas.
- Integración en pipelines de subtitulado automático para plataformas de vídeo bajo demanda con contenido en lenguas de España.

## Benchmarks y rendimiento

La model card declara un resultado en el model-index para Mozilla Common Voice 17.0 (test, catalán) con la métrica WER, pero el valor está vacío (null) y no verificado. Adicionalmente, en un comentario HTML de la model card aparece un "Test Result: 0.96" sin contexto claro sobre la métrica o el conjunto de evaluación, por lo que no se puede interpretar como un WER fiable.

| Benchmark | Conjunto | Métrica | Resultado |
|---|---|---|---|
| ASR | Mozilla Common Voice 17.0 (test, ca) | WER | No disponible (valor nulo en model-index) |

No se han publicado resultados de benchmarks verificables en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 3-4 GB para los pesos del modelo (1.550 millones de parámetros), más memoria para activaciones y el processor de audio.
- GPU recomendadas: A100, H100 o L40S para despliegues de alto throughput; RTX 4090, RTX 3090 o RTX A6000 para inferencia individual.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM en fp16; en cuantización de 8 bits o 4 bits podría ejecutarse en GPUs de 6 GB, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers (referencia oficial), vLLM (soporte de Whisper), Hugging Face TGI, y potencialmente llama.cpp/Ollama si se generan conversiones GGUF (no verificadas).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BSC-LT/whisper-large-v3-LoS | ~1.550 M | 30 s por segmento | ca, es, gl, eu | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3 | ~1.550 M | 30 s por segmento | Multilingüe (99 idiomas) | Apache 2.0 | Hugging Face |
| projecte-aina/whisper-large-v3-ca-3catparla | ~1.550 M | 30 s por segmento | Catalán | Apache 2.0 (según repo) | Hugging Face |

El modelo se diferencia de whisper-large-v3 por el ajuste fino específico para las cuatro lenguas de España, a costa de perder cobertura de los 99 idiomas del original. Frente a variantes monolingües como la de 3CatParla (solo catalán), ofrece cobertura simultánea de cuatro lenguas con un único despliegue.

## Limitaciones y advertencias

- No se dispone de información demográfica de los hablantes de los corpus de entrenamiento, por lo que pueden existir sesgos de acento, edad o género no documentados.
- El contenido institucional (parlamentos, televisiones públicas) puede introducir sesgos hacia registros formales y vocabulario político, con menor cobertura de habla coloquial.
- Riesgo de alucinación en segmentos de audio con ruido, silencios largos o música, comportamiento heredado de la familia Whisper.
- La ventana de 30 segundos obliga a segmentar audios largos; errores en los cortes pueden degradar la transcripción.
- Aunque la licencia es Apache 2.0, los corpus de entrenamiento tienen sus propias condiciones (algunos solo públicos en versión anonimizada), lo que conviene revisar antes de un uso comercial.
- No se han publicado métricas WER verificables por lengua, lo que dificulta estimar el rendimiento real en producción sin una evaluación propia.
- El modelo está limitado a cuatro lenguas; no cubre otras lenguas del Estado ni variantes fuera del ámbito entrenado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BSC-LT/whisper-large-v3-LoS
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Notebook de ejemplo: https://colab.research.google.com/drive/1MHiPrffNTwiyWeUyMQvSdSbfkef_8aJC?usp=sharing
- Dataset 3CatParla: https://huggingface.co/datasets/projecte-aina/3catparla_asr
- Dataset Parlament-Parla-v3: https://huggingface.co/datasets/projecte-aina/parlament_parla_v3
- Dataset Corts Valencianes: https://huggingface.co/datasets/projecte-aina/corts_valencianes_asr_a
- Dataset IB3: https://huggingface.co/datasets/projecte-aina/ib3_ca_asr
- Benchmark Common Voice catalán: https://huggingface.co/datasets/projecte-aina/commonvoice_benchmark_catalan_accents
- Dataset ciempiess light: https://huggingface.co/datasets/ciempiess/ciempiess_light
- Dataset ciempiess fem: https://huggingface.co/datasets/ciempiess/ciempiess_fem
- Dataset ciempiess complementary: https://huggingface.co/datasets/ciempiess/ciempiess_complementary
- Dataset ciempiess balance: https://huggingface.co/datasets/ciempiess/ciempiess_balance
- Dataset CHM150: https://huggingface.co/datasets/carlosdanielhernandezmena/chm150_asr
- Dataset TEDx Spanish: https://huggingface.co/datasets/ciempiess/tedx_spanish
- Dataset LibriVox Spanish: https://huggingface.co/datasets/ciempiess/librivox_spanish
