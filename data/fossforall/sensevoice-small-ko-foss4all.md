# fossforall/sensevoice-small-ko-foss4all

## Resumen

SenseVoice-small-ko-foss4all es un ajuste fino (fine-tune) del modelo de reconocimiento automático del habla SenseVoice-Small de FunAudioLLM (Alibaba Group), desarrollado por el usuario fossforall. El modelo está especializado en transcripción de charlas técnicas en coreano con terminología técnica en inglés (code-switching), entrenado sobre 16,64 horas de grabaciones de las conferencias FOSS for All 2025 y 2026. Mantiene la arquitectura original de SenseVoice-Small, con 234 millones de parámetros.

El modelo resuelve un problema concreto: la transcripción literal de habla coreana que mezcla términos técnicos en inglés, preservando los nombres propios y acrónimos en alfabeto latino (Kubernetes, LLM) mientras transcribe el resto en hangul. Sobre un conjunto de evaluación de hablantes no vistos, reduce el CER en coreano del 19,42% al 13,08% respecto al modelo base, con un rendimiento cercano a WhisperX large-v3 y Qwen3-ASR-1.7B pese a ser un modelo mucho más pequeño.

Su relevancia radica en la eficiencia: con solo 234M de parámetros alcanza precisión comparable a modelos de 1,5B-1,7B en coreano, y su velocidad en CPU (23x tiempo real) lo hace viable en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SenseVoice-Small (encoder-decoder no autorregresivo, familia FunASR) |
| Parametros totales | 234M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa segmentos VAD de hasta 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | FunASR Model Open Source License |
| Formato de pesos | pesos FunASR (repo de 0,9 GB), compatible con la libreria funasr |

## Arquitectura y entrenamiento

El modelo parte de SenseVoice-Small (FunAudioLLM), un modelo de reconocimiento del habla no autorregresivo de 234M de parámetros distribuido a través de la librería FunASR. El ajuste fino se realizó sobre los parámetros completos durante 5 épocas, con tasa de aprendizaje 1e-4, 50 pasos de warmup y promediado de los tres mejores checkpoints según pérdida de validación. El entrenamiento se ejecutó en una A100 MIG 3g.40gb y duró aproximadamente 10 minutos.

Los datos de entrenamiento consisten en 6.144 clips (16,64 horas) de 41 ponentes de las conferencias FOSS for All 2025 y 2026: 11,14 horas en coreano y 5,50 horas en inglés. Las transcripciones de referencia se generaron automáticamente y se limpiaron con reglas automáticas, con revisión humana solo en algunos ponentes. Las reglas de transcripción preservan nombres propios, acrónimos e identificadores de código en su forma original (Kubernetes, LLM), transcriben otras palabras inglesas en hangul (커밋, 리뷰), incluyen muletillas ("이제", "뭐") y escriben los números según su pronunciación.

## Capacidades

- Reconocimiento automático del habla (ASR) en coreano e inglés, con soporte de code-switching coreano-inglés.
- Transcripción literal que conserva muletillas y términos técnicos en alfabeto latino.
- Detección de actividad de voz (VAD) integrada mediante fsmn-vad, con segmentación para archivos de más de 30 segundos.
- Normalización de texto inversa (ITN) opcional mediante `use_itn=True`.
- Selección de idioma por llamada ("ko", "en", "auto").
- Postprocesado de transcripción enriquecida con `rich_transcription_postprocess`.
- Procesamiento por lotes con control de duración (`batch_size_s`, `merge_length_s`).
- Inferencia en CPU y GPU.

## Casos de uso

- Transcripción de charlas técnicas y conferencias: el modelo está entrenado específicamente sobre este dominio y preserva términos como Kubernetes o LLM en latino, lo que reduce la corrección manual posterior en actas y subtítulos.
- Generación de subtítulos para vídeos de formación en coreano con jerga técnica: la salida literal con muletillas es adecuada para subtitulado fiel, y el postprocesado `rich_transcription_postprocess` facilita el formateo final.
- Indexación y búsqueda de contenido audiovisual: la transcripción con términos técnicos en su forma original permite búsquedas exactas sobre nombres de herramientas y conceptos en un corpus de charlas.
- Actas automáticas de reuniones de ingeniería en equipos coreanos que usan terminología inglesa: el soporte de code-switching evita transliteraciones erróneas de nombres de servicios o librerías.
- Procesamiento en servidores sin GPU: con 23x tiempo real en CPU (Xeon de 8 núcleos), es adecuado para pipelines de transcripción por lotes en infraestructura modesta.
- Evaluación y anotación de corpus ASR: su velocidad (0,06 s por clip en A100 MIG, 127x tiempo real) permite procesar grandes volúmenes para generar transcripciones preliminares que luego se revisan.
- Integración en aplicaciones de accesibilidad o documentación de eventos: la API de FunASR con VAD integrado simplifica el pipeline completo de audio a texto.

## Benchmarks y rendimiento

Evaluación sobre hablantes no vistos en entrenamiento (coreano: 163 clips de 1 ponente; inglés: 230 clips de 1 ponente). Menor es mejor.

| Modelo | Tamano | CER coreano | CER coreano sin muletillas | WER ingles | CER global |
|---|---|---|---|---|---|
| SenseVoice-Small original | 234M | 19,42% | 17,57% | 7,52% | 8,24% |
| Este modelo | 234M | 13,08% | 11,78% | 7,10% | 6,16% |
| WhisperX large-v3 (VAD off) | 1,5B | 13,31% | 11,13% | 4,53% | 5,50% |
| Qwen3-ASR-1.7B | 1,7B | 12,65% | 11,79% | 4,64% | 5,27% |
| Qwen3-ASR-0.6B | 0,6B | 14,07% | 13,17% | 5,76% | 6,37% |
| Google Transcribe 1 (API) | no disponible | 11,74% | 10,61% | 5,04% | 5,55% |

Velocidad (mismo servidor, un clip cada vez):

| Dispositivo | Este modelo | WhisperX large-v3 |
|---|---|---|
| GPU (A100 MIG 3g.40gb) | 0,06 s/clip (127x tiempo real) | 0,40 s/clip (19x) |
| CPU (Xeon 8 nucleos) | 0,29 s/clip (23x) | 9,0-9,7 s/clip (mas lento que tiempo real) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 234M de parámetros en precisión completa el modelo ocupa aproximadamente 0,9 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el autor reporta mediciones en A100 MIG 3g.40gb (0,06 s/clip). Por tamaño, funciona en cualquier GPU con al menos 2 GB de VRAM (RTX 3060, RTX 4090, etc.).
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: librería `funasr` (AutoModel) con backend PyTorch y torchaudio; VAD integrado mediante `fsmn-vad`; soporte de CPU y CUDA.
- Latencia y throughput estimados: 0,06 s por clip en A100 MIG (127x tiempo real) y 0,29 s por clip en CPU Xeon de 8 núcleos (23x tiempo real), según mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER coreano | WER ingles | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo | 234M | segmentos VAD de hasta 30 s | 13,08% | 7,10% | FunASR Model License | Hugging Face (funasr) |
| SenseVoice-Small original | 234M | segmentos VAD de hasta 30 s | 19,42% | 7,52% | FunASR Model License | Hugging Face |
| WhisperX large-v3 | 1,5B | no disponible | 13,31% | 4,53% | MIT (Whisper) | Hugging Face |
| Qwen3-ASR-1.7B | 1,7B | no disponible | 12,65% | 4,64% | no disponible | Hugging Face |
| Qwen3-ASR-0.6B | 0,6B | no disponible | 14,07% | 5,76% | no disponible | Hugging Face |

En coreano, este modelo iguala a WhisperX large-v3 y Qwen3-ASR-1.7B con una sexta parte de los parámetros; en inglés queda unos 2,5 puntos porcentuales por detrás, por lo que para uso exclusivo en inglés los modelos mayores son preferibles.

## Limitaciones y advertencias

- Dominio restringido: entrenado con charlas técnicas; no se ha evaluado en otros dominios ni en entornos con ruido.
- Términos ingleses no vistos en entrenamiento pueden producir caracteres mezclados (el autor cita el ejemplo `Microsoft` → `micro이소프트`).
- La precisión en inglés es similar a la del modelo base; para inglés exclusivo, WhisperX o Qwen3-ASR son más precisos.
- Evaluación con muestras pequeñas: un solo ponente por idioma en el conjunto de prueba, por lo que diferencias inferiores a 1 punto porcentual pueden ser ruido estadístico.
- Las transcripciones de referencia se generaron automáticamente con revisión humana parcial, lo que introduce incertidumbre en las métricas.
- Licencia FunASR Model Open Source License: es necesario revisar sus términos antes de uso comercial.
- Los datos de entrenamiento (grabaciones de las conferencias) no se han publicado, lo que limita la reproducibilidad completa.
- El modelo no incluye cuantizaciones publicadas; el despliegue se realiza con la librería funasr.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fossforall/sensevoice-small-ko-foss4all
- Modelo base SenseVoice-Small: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Demo (Space): https://huggingface.co/spaces/fossforall/sensevoice-ko-foss4all-demo
- Código de entrenamiento y registro de experimentos: https://github.com/foss-for-all/yeoggwan-dev
- Licencia FunASR Model Open Source License: https://github.com/modelscope/FunASR/blob/main/MODEL_LICENSE
- Repositorio FunASR: https://github.com/modelscope/FunASR
