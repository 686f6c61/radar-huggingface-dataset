# Hothaifa/heq-ai-stt-lite

## Resumen

heq-ai-stt-lite es un modelo de reconocimiento automatico del habla (ASR) especializado en arabe y recitacion coranica, desarrollado por Hothaifa Eqbal bajo el sello HEQ-AI dentro del ecosistema HEQ WERDK. Se trata de un ajuste fino (fine-tuning) del modelo base openai/whisper-base de OpenAI, orientado a transcribir audio arabe a texto limpio sin diacriticos (sin tashkil), una decision de diseno que simplifica la salida para downstream tasks como indexacion, busqueda o subtitulado.

Con 72.593.920 parametros y un repositorio de 0,3 GB, es una variante deliberadamente ligera pensada para ejecutarse en dispositivos con recursos moderados. El autor lo posiciona como la version "Lite" de una familia que incluye un modelo "PRO" con full fine-tuning sobre todas las capas y datasets mas complejos orientados a Tajweed. La licencia Apache 2.0 y el hecho de derivar de Whisper lo hacen atractivo para prototipado rapido y para integraciones en productos que necesitan ASR arabe sin infraestructura pesada.

Su relevancia actual reside en cubrir un nicho poco atendido por los modelos ASR generalistas: la fonetica arabe y las particularidades de la recitacion coranica, donde los modelos multilingues tienden a fallar en diacriticos, pausas y articulaciones especificas. Al ser un modelo pequeno y de licencia permisiva, permite iteracion rapida y despliegue en CPU o GPUs de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base) |
| Parametros totales | 72.593.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper base procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar via transformers/optimum) |
| Idiomas soportados | arabe (ar) como idioma principal; el tag de la model card incluye en, pero el pipeline declarado es ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura estandar de Whisper base: un transformer encoder-decoder con atencion completa, entrenado originalmente por OpenAI para ASR multilingue sobre audio de 16 kHz con ventanas de 30 segundos. Sobre esta base, el autor aplico un fine-tuning estandar (no full fine-tuning, segun la propia model card) con datos de audio arabe y recitacion coranica alojados en su CDN privado (HEQ-CDN), ajustando hiperparametros y sensibilidad para capturar la fonetica arabe y las reglas de recitacion.

La model card no especifica el numero de tokens de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables tipicamente en ASR). Tampoco se documentan innovaciones arquitectonicas propias: se trata de un ajuste fino sobre la arquitectura Whisper sin modificaciones estructurales. El autor menciona que los codigos de entrenamiento estan disponibles en su web (heqwerdk.com) para quien quiera reproducir o extender el entrenamiento.

## Capacidades

- Transcripcion de audio arabe a texto sin diacriticos (sin tashkil).
- Reconocimiento de recitacion coranica con cierto grado de adaptacion a reglas de Tajweed (en la version Lite, de forma estandar).
- Procesamiento de audio en ventanas de 30 segundos heredado de Whisper.
- Salida de texto plano listo para indexacion o post-procesado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso (es un modelo ASR puro).
- Capacidades multilingues limitadas: el idioma principal es arabe; el tag "en" aparece en la model card pero no se detalla su rendimiento.
- No se documentan capacidades de vision, audio generativo ni thinking mode.

## Casos de uso

- Transcripcion de recitaciones coranicas para plataformas religiosas: el modelo convierte audio de recitadores en texto sin diacriticos, adecuado para generar transcripciones buscables en bibliotecas digitales o apps de estudio del Coran.
- Subtitulado automatico de contenido arabe en video: al ser ligero (72 M de parametros), puede ejecutarse en pipelines de postproduccion o en servidores modestos para generar subtitulos en arabe de charlas, podcasts o clases.
- Indexacion y busqueda de archivos de audio: la salida de texto limpio permite alimentar motores de busqueda o sistemas de recuperacion de informacion sobre grandes volumenes de audio arabe.
- Prototipado rapido de productos ASR en arabe: su tamano reducido y licencia Apache 2.0 lo hacen ideal para validar ideas antes de escalar a modelos mayores o a la version PRO.
- Asistentes de voz en dispositivos con recursos limitados: puede desplegarse en CPU o GPUs de gama media para transcripcion en tiempo casi real en aplicaciones de accesibilidad o notas de voz.
- Investigacion en fonetica arabe: sirve como punto de partida para experimentos de ajuste fino o comparacion de tecnicas de entrenamiento sobre Whisper base en arabe.
- Educacion y memorizacion del Coran: integrado en apps que verifican la recitacion del usuario comparando la transcripcion con el texto de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara la metrica WER en los tags, pero no incluye valores numericos ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (72 M de parametros), y por debajo de 500 MB en fp16 o cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 3060, RTX 4090, A100 o H100 lo ejecutan con holgura, pero el modelo esta sobredimensionado para estas GPUs.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (pipeline automatic-speech-recognition), ademas de integraciones estandar de Whisper como faster-whisper, whisper.cpp u Ollama si se convierte a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, se espera inferencia en tiempo real o mas rapida en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| heq-ai-stt-lite | 72,6 M | ventanas de 30 s | ar (principal), en (tag) | Apache 2.0 | Hugging Face |
| openai/whisper-base | 74 M | ventanas de 30 s | multilingue (99 idiomas) | MIT | Hugging Face |
| openai/whisper-small | 244 M | ventanas de 30 s | multilingue | MIT | Hugging Face |
| Modelos ASR arabes especializados | no disponible | no disponible | ar | variable | no disponible |

La comparacion directa mas relevante es con openai/whisper-base, del que deriva: heq-ai-stt-lite anade especializacion en arabe y coranico a costa de perder cobertura multilingue amplia. Frente a whisper-small, el modelo de HEQ-AI es mas ligero pero con menor capacidad bruta; la eleccion depende de si prima el rendimiento en arabe o la cobertura de idiomas.

## Limitaciones y advertencias

- Es un fine-tuning estandar (no full fine-tuning), por lo que su precision en recitacion compleja y Tajweed es inferior a la version PRO segun el propio autor.
- Salida sin diacriticos: si el caso de uso requiere tashkil, el modelo no lo proporciona.
- Cobertura limitada a arabe (y posiblemente ingles segun el tag, sin datos de rendimiento); no es un modelo ASR multilingue generalista.
- Riesgo de alucinacion en audio ruidoso, con acentos no representados en el dataset de entrenamiento o con recitaciones atipicas; no se documentan tasas de error.
- Dataset de entrenamiento no publico (alojado en CDN privado), lo que dificulta auditar sesgos o composicion.
- No se documentan sesgos especificos, pero al entrenar sobre recitacion coranica puede tener menor rendimiento en arabe dialectal o conversacional.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; verificar terminos del modelo base (Whisper, MIT) antes de produccion.
- Sin benchmarks publicados: la evaluacion en produccion requiere validacion propia con datos representativos.

## Enlaces

- Hugging Face: https://huggingface.co/Hothaifa/heq-ai-stt-lite
- Modelo base: https://huggingface.co/openai/whisper-base
- Web del proyecto HEQ WERDK: https://heqwerdk.com
