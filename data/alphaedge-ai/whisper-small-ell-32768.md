# alphaedge-ai/whisper-small-ell-32768

## Resumen

`whisper-small-ell-32768` es una variante podada (trimmed) de `openai/whisper-small`, desarrollada por el usuario `alphaedge-ai`, especializada en reconocimiento automático del habla (ASR) en griego moderno (`el`). La poda consiste en reducir el vocabulario del tokenizador de 51.865 a 32.768 tokens, eliminando los tokens poco relevantes para el griego, lo que reduce el número de parámetros del modelo de 241.734.912 a 227.068.416 (un 6,07% menos) y disminuye la huella de memoria del repositorio hasta aproximadamente 0,5 GB.

El modelo mantiene la arquitectura encoder-decoder transformer original de Whisper (Radford et al., 2022) y se distribuye en formato `safetensors` bajo licencia Apache 2.0, con soporte para la librería `transformers` y compatibilidad con endpoints. Su relevancia práctica radica en que permite desplegar un ASR en griego con menor consumo de memoria y vocabulario, a costa de perder capacidad multilingüe: al eliminar tokens no griegos, el rendimiento en otros idiomas puede degradarse notablemente.

La selección de tokens a conservar se realizó mediante minería sobre 200.000 textos del conjunto `lbourdois/fineweb-2-trimming`, siguiendo el método de trimming documentado en el blog de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 227.068.416 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Griego (`el`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`: un encoder-decoder transformer con atención estándar, diseñado para recibir espectrogramas log-Mel de 80 canales y generar transcripciones de audio de hasta 30 segundos por ventana. No se ha modificado la arquitectura interna, sino únicamente el vocabulario del tokenizador y, en consecuencia, las matrices de embedding y de proyección de salida asociadas.

El proceso de trimming se aplicó sobre el vocabulario original de 51.865 tokens, reduciéndolo a 32.768 tokens (una reducción del 36,82%). La selección de los tokens a eliminar se basó en la minería de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, conservando aquellos relevantes para el griego. No se documenta en la información disponible si hubo reentrenamiento adicional, ajuste fino posterior a la poda ni datos sobre número de tokens de entrenamiento o técnicas de RLHF/DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) en griego moderno.
- Transcripción de audio de hasta 30 segundos por ventana, con posibilidad de encadenar ventanas para audios más largos mediante el pipeline de `transformers`.
- Tareas de traducción y transcripción configurables mediante `generate_kwargs` (`language: "greek"`, `task: "transcribe"`).
- Integración con la librería `transformers` mediante `AutoModelForSpeechSeq2Seq`, `AutoProcessor` y `pipeline`.
- Compatibilidad con endpoints de Hugging Face (según los tags del repositorio).
- No se documentan capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y llamadas en griego: el modelo puede procesar audio en ventanas de 30 segundos y encadenarlas para obtener transcripciones completas, con una huella de memoria reducida respecto al Whisper small original, lo que facilita su despliegue en servidores modestos.
- Subtitulado automático de vídeo en griego: integrado en un pipeline de procesado de vídeo, permite generar subtítulos en griego con un coste de memoria menor que la versión completa de Whisper small.
- Atención al cliente por voz en griego: el modelo puede alimentar un sistema de transcripción en tiempo casi real para centros de llamadas griegos, aprovechando su tamaño reducido para ejecutarse en GPUs de gama media.
- Archivado y búsqueda de contenido audiovisual en griego: transcripción masiva de grabaciones para indexación y búsqueda textual posterior, donde el ahorro de memoria por instancia permite mayor densidad de despliegue.
- Investigación en ASR de bajos recursos: como punto de partida para experimentos de ajuste fino en griego con menor coste computacional que el modelo base, gracias a la reducción del vocabulario.
- Aplicaciones educativas y de accesibilidad: transcripción de clases o materiales grabados en griego para estudiantes con discapacidad auditiva, desplegable en entornos con recursos limitados.
- Prototipado rápido en entornos de desarrollo: el tamaño de 0,5 GB del repositorio y los 227 millones de parámetros permiten cargar el modelo en estaciones de trabajo convencionales para pruebas de concepto de ASR en griego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 227 millones de parámetros en precisión FP32 se sitúa en torno a 0,9 GB de pesos, y en FP16 alrededor de 0,45 GB, a lo que hay que sumar la memoria de activaciones y del pipeline.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, el modelo es apto para GPUs consumer como RTX 3060, RTX 4060 o superiores, así como para GPUs de centro de datos (A100, H100) si se busca mayor throughput.
- Cabe en GPU consumer: sí, por el tamaño reducido de parámetros (227 millones) y el repositorio de 0,5 GB.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face (según tags). No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-small-ell-32768` | 227.068.416 | No disponible (ventana de 30 s) | Griego (`el`) | Apache 2.0 | Hugging Face |
| `openai/whisper-small` | 241.734.912 | No disponible (ventana de 30 s) | Multilingüe | Apache 2.0 | Hugging Face |
| `openai/whisper-base` | No disponible en la información | No disponible | Multilingüe | Apache 2.0 | Hugging Face |

El modelo podado ofrece un 6,07% menos de parámetros y un vocabulario un 36,82% menor que `openai/whisper-small`, a cambio de perder cobertura multilingüe. Frente a `openai/whisper-base`, es de mayor tamaño pero está especializado en griego; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en griego; el rendimiento en otros idiomas puede degradarse significativamente al haberse eliminado tokens no griegos del vocabulario.
- No se han publicado métricas de evaluación (WER, MMLU u otras) en la información disponible, por lo que el rendimiento real frente al modelo original no está cuantificado.
- Riesgo de alucinación inherente a los modelos Whisper en segmentos de audio con ruido, silencio o habla no inteligible.
- La ventana de audio de Whisper está limitada a 30 segundos por segmento; audios más largos requieren encadenamiento de ventanas y pueden acumular errores en los límites.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `openai/whisper-small` también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El repositorio tiene pocas descargas (31) y ningún like en el momento de la consulta, lo que sugiere un modelo poco validado por la comunidad.
- No se documentan sesgos específicos conocidos más allá de los propios de Whisper (sesgos de género, acento y dominio en datos de entrenamiento).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-ell-32768
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Imagen de referencia del proceso de trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/whisper-small-32768.png
