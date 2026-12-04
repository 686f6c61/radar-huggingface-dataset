# EYEDOL/whisper-tiny-en-ggml-quantized

## Resumen

Whisper tiny.en en formato GGML es una conversión del modelo de reconocimiento automático del habla (ASR) `openai/whisper-tiny.en` de OpenAI al formato GGML empleado por whisper.cpp, con seis variantes de precisión: F16 sin cuantizar y cinco cuantizaciones (q8_0, q5_1, q5_0, q4_1, q4_0). Lo publica el usuario EYEDOL en Hugging Face bajo licencia MIT. El objetivo es ofrecer una versión ligera y ejecutable en CPU para transcripción de audio en inglés con un consumo de disco y memoria mínimo.

El modelo base es un transformer encoder-decoder de tipo Whisper con aproximadamente 39 millones de parámetros, entrenado por OpenAI para transcripción y traducción de voz. Esta conversión no altera la arquitectura ni los pesos más allá de la cuantización, sino que empaqueta los tensores en el formato binario `.bin` que consume whisper.cpp, lo que permite inferencia sin GPU ni frameworks de deep learning pesados.

Su relevancia práctica radica en el tamaño: la variante q8_0 ocupa 43,6 MB y la q4_0 apenas 25,3 MB, lo que lo hace apto para dispositivos con recursos muy limitados, aplicaciones embebidas, transcripción en tiempo casi real en CPU y prototipado rápido. El autor publica una evaluación propia sobre LibriSpeech test-clean con métricas de WER, CER, tamaño y factor de tiempo real (RTF) para cada variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | aproximadamente 39 millones (modelo tiny de Whisper) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos por segmento (estandar de Whisper) |
| Tipos de cuantizacion | F16, q8_0, q5_1, q5_0, q4_1, q4_0 |
| Idiomas soportados | ingles unicamente (variante `.en`) |
| Licencia | MIT |
| Formato de pesos | GGML (`.bin` para whisper.cpp) |
| Tamano del repositorio | 0,2 GB |
| Modelo base | openai/whisper-tiny.en |
| Libreria | ggml / whisper.cpp |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper tiny.en: un transformer encoder-decoder con atención multi-cabeza, entrenado por OpenAI sobre un corpus multilingüe de audio y transcripciones, y posteriormente especializado en inglés en la variante `.en`. El encoder procesa espectrogramas mel de 30 segundos y el decoder genera tokens de texto de forma autorregresiva. No se dispone de detalles sobre el número exacto de tokens de entrenamiento ni sobre la composición del dataset en la información proporcionada.

Esta publicación no reentrena el modelo: se limita a convertir los pesos originales de safetensors/PyTorch al formato GGML y a aplicar cuantización de bloques (esquemas `_0` sin offsets y `_1` con offsets, típicos de ggml). No se documenta en la información disponible si hubo RLHF, DPO ni ninguna innovación adicional más allá de la propia cuantización. La conversión preserva el comportamiento del modelo base, con la degradación propia de cada nivel de cuantización.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés: transcripción de audio a texto.
- Funcionamiento en CPU sin GPU, gracias al backend whisper.cpp.
- Seis niveles de precisión que permiten ajustar el equilibrio entre calidad y tamaño.
- Procesamiento de segmentos de audio de hasta 30 segundos por ventana, con posibilidad de encadenar ventanas para audios más largos mediante whisper.cpp.
- Inferencia offline y local, sin dependencias de servicios en la nube.
- No soporta tool calling, function calling, agentes, visión, audio generativo ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles; el modelo es solo para inglés.

## Casos de uso

- Transcripción local en dispositivos de bajos recursos: la variante q4_0 (25,3 MB) permite transcribir audio en inglés en Raspberry Pi o móviles sin conexión, usando whisper.cpp con pocos hilos de CPU.
- Subtitulado automático de vídeos en inglés: se puede integrar en pipelines de postproducción para generar subtítulos con la variante q8_0, que mantiene un WER de 4,8 % con solo 43,6 MB de disco.
- Prototipado rápido de aplicaciones ASR: sirve para validar flujos de transcripción antes de migrar a modelos mayores, ya que el coste de descarga e inferencia es mínimo.
- Notas de voz a texto en inglés: transcripción de grabaciones cortas en aplicaciones de escritorio o CLI mediante `whisper-cli`.
- Indexación y búsqueda de audio: conversión de archivos de audio en inglés a texto para alimentar motores de búsqueda o sistemas de recuperación de información.
- Pruebas de regresión en pipelines de ASR: el conjunto de variantes cuantizadas permite comparar el impacto de la cuantización en la calidad (WER/CER) antes de desplegar en producción.
- Educación y demos: ejecución de un modelo ASR real en entornos con hardware limitado para talleres o demostraciones.

## Benchmarks y rendimiento

Evaluación publicada por el autor sobre LibriSpeech test-clean (200 clips, 26,1 minutos), normalizador de texto en inglés de Whisper, whisper.cpp en CPU con 4 hilos. Los valores de RTF provienen de una sesión compartida de CPU, por lo que deben tomarse como indicativos.

| Variante | WER % | CER % | Tamano MB | RTF (menor = mas rapido) | dWER vs f16 | Ahorro de tamano % |
|---|---|---|---|---|---|---|
| f16 | 4,75 | 1,76 | 77,7 | 0,142 | 0 | 0 |
| q8_0 | 4,80 | 1,80 | 43,6 | 0,145 | 0,05 | 44 |
| q5_1 | 4,95 | 1,91 | 32,2 | 0,180 | 0,20 | 59 |
| q5_0 | 5,32 | 2,04 | 29,9 | 0,175 | 0,57 | 62 |
| q4_1 | 6,15 | 2,39 | 27,6 | 0,165 | 1,40 | 64 |
| q4_0 | 6,22 | 2,46 | 25,3 | 0,114 | 1,47 | 67 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se realiza en CPU con whisper.cpp. El consumo de memoria es del orden del tamaño del archivo más los buffers de audio (decenas de MB).
- GPU recomendadas: no aplica para esta conversión GGML; el backend principal es CPU. Existen backends opcionales de whisper.cpp con aceleración, pero no se documentan en la información disponible.
- GPU de consumo: irrelevante para este formato; el modelo está pensado para CPU.
- Opciones de despliegue: whisper.cpp (CLI `whisper-cli`), integrable en aplicaciones C/C++ y bindings de terceros. No está pensado para vLLM ni TGI, que no consumen GGML de Whisper.
- Latencia y throughput: RTF entre 0,114 y 0,180 según variante en CPU con 4 hilos, es decir, aproximadamente entre 5,5 y 8,8 veces más rápido que tiempo real en esa configuración (valores indicativos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-tiny.en GGML (este) | ~39 M | 30 s por segmento | Ingles | MIT | GGML |
| openai/whisper-tiny.en (original) | ~39 M | 30 s por segmento | Ingles | MIT | safetensors/PyTorch |
| openai/whisper-base.en | ~74 M | 30 s por segmento | Ingles | MIT | safetensors/PyTorch |
| openai/whisper-small.en | ~244 M | 30 s por segmento | Ingles | MIT | safetensors/PyTorch |

La comparación de rendimiento entre estas variantes no está disponible en la información proporcionada; solo se documentan métricas internas del autor para las cuantizaciones de este repositorio.

## Limitaciones y advertencias

- Solo inglés: la variante `.en` no transcribe ni traduce otros idiomas.
- Modelo tiny: precisión limitada en audio con ruido, acentos marcados, solapamiento de hablantes o vocabulario técnico; el WER base es de 4,75 % en LibriSpeech test-clean, un corpus relativamente limpio.
- Degradación por cuantización: q4_0 y q4_1 incrementan el WER en más de 1,4 puntos absolutos respecto a F16; q8_0 es la opción más segura si la calidad prima.
- Riesgo de alucinación: como todo modelo ASR generativo, puede producir texto plausible no presente en el audio, especialmente en silencios o segmentos ambiguos.
- Sesgos: no se documentan sesgos específicos en la información disponible, pero hereda los del corpus de entrenamiento de OpenAI Whisper.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base original de OpenAI.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; los benchmarks son de evaluación propia del autor y deben interpretarse con cautela.
- RTF medido en una sesión compartida de CPU: los tiempos no son reproducibles de forma estricta.
- No apto para despliegues con vLLM/TGI ni para tareas multimodales más allá de ASR.

## Enlaces

- Hugging Face: https://huggingface.co/EYEDOL/whisper-tiny-en-ggml-quantized
- Modelo base: https://huggingface.co/openai/whisper-tiny.en
- Repositorio whisper.cpp: https://github.com/ggerganov/whisper.cpp
- Paper de Whisper (OpenAI): https://arxiv.org/abs/2212.04356
