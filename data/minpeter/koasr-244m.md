# minpeter/koasr-244m

## Resumen

koasr-244m es un modelo de reconocimiento automatico del habla (ASR) especializado en coreano, desarrollado por el usuario minpeter y publicado en Hugging Face. Se trata de un fine-tuning de openai/whisper-small, un transformer encoder-decoder de 241,7 millones de parametros, orientado a transcripcion de audio en coreano con soporte nativo de marcas de tiempo a nivel de segmento. La version v2.2 anade entrenamiento supervisado con timestamps multi-segmento, corrigiendo el problema de parada temprana que presentaba la version v2 cuando se activaba `return_timestamps=True`.

El modelo resulta relevante por tres motivos concretos: su licencia Apache 2.0 lo hace apto para uso comercial sin restricciones adicionales, su tamano reducido (244M) permite inferencia en hardware modesto, y su enfoque en timestamps nativos lo posiciona para tareas de subtitulado y alineacion temporal. El autor reporta CER (tasa de error de caracteres) de 2,929% en el benchmark Zeroth 16k y 3,423% en FLEURS 16k, cifras que, de confirmarse de forma independiente, serian competitivas para el dominio coreano.

La model card incluye la etiqueta "commercial-safe" y distribuye pesos en safetensors y GGUF, lo que facilita su despliegue tanto en entornos de servidor como en CPU mediante llama.cpp o herramientas compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 241.734.912 (241,7M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | GGUF (cuantizaciones no detalladas en la informacion disponible) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-small, un transformer encoder-decoder con atencion completa disenado para transcripcion de audio en ventanas de 30 segundos. Sobre esta base, el autor aplica un fine-tuning supervisado (SFT) especifico para coreano con un formato de salida que incorpora marcas de tiempo nativas a nivel de segmento, del tipo `<|0.00|> seg1. <|t1|><|t2|> seg2? <|t3|><|endoftext|>`. Esta formulacion permite que el modelo emita directamente los tiempos de inicio y fin de cada segmento de habla, en lugar de depender de heurísticas externas de alineacion.

La innovacion principal de la version v2.2 es el entrenamiento multi-segmento con timestamps, que elimina la parada temprana observada en v2 cuando se activaban los timestamps: segun la model card, el CER completo en clips de 2 a 4 frases con timestamps pasa de 27,41% (v2) a 12,01% (v2.2), y el recall de la frase final sube de 28,57% a 53,57% con una cobertura de tiempo final de 0,958. No se detalla en la informacion disponible el numero de tokens de audio de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (poco habituales en ASR). El autor conserva las ramas v1 y v2 junto a la v2.2.

## Capacidades

- Transcripcion de voz a texto en coreano con salida de texto plano.
- Generacion de marcas de tiempo a nivel de segmento (`return_timestamps=True`), incluyendo inicio y fin de cada segmento.
- Manejo de audio multi-frase en una sola pasada, con soporte mejorado para clips de 2 a 4 frases.
- Robustez declarada frente a audio limpio, audio telefónico de 8 kHz y audio "wild" (condiciones variadas).
- Mitigacion de alucinacion en silencios: la model card reporta 74,0% de alucinacion con timestamps desactivados y 0,0% con timestamps activados.
- Distribucion en GGUF para inferencia en CPU y entornos con recursos limitados.
- No se documentan capacidades de tool calling, agentes, vision ni audio multimodal mas alla de la transcripcion.

## Casos de uso

- Subtitulado automatico de video en coreano: el modelo emite timestamps de inicio y fin por segmento de forma nativa, lo que permite generar ficheros SRT o VTT sin necesidad de un alineador forzado posterior. Es adecuado por su soporte multi-segmento y su cobertura de tiempo final reportada (0,958).
- Transcripcion de reuniones y entrevistas: con clips de varias frases, la version v2.2 mantiene el recall de la frase final (53,57% segun el autor), lo que reduce la perdida de contenido al final de cada ventana de audio.
- Indexacion y busqueda de archivos de audio: los timestamps por segmento permiten construir indices temporales para busqueda por palabra clave en archivos de audio de archivo o mediatecas.
- Atencion al cliente con analitica de llamadas: el modelo es robusto en audio telefónico de 8 kHz (benchmark SVQ-800 con 3,167% CER reportado), lo que lo hace apto para transcribir grabaciones de call center en coreano.
- Despliegue en produccion con requisitos de licencia laxa: al ser Apache 2.0, puede integrarse en productos comerciales sin obligaciones de atribucion mas alla de las habituales, y su tamano de 244M permite ejecutarlo en CPU o GPU de gama media.
- Generacion de actas y resumenes a partir de audio: la transcripcion con timestamps sirve como entrada estructurada a un pipeline posterior de resumen o extraccion de acciones, manteniendo la referencia temporal de cada intervencion.
- Prototipado e investigacion en ASR coreano: su tamano reducido y su disponibilidad en GGUF facilitan experimentos en entornos con una sola GPU consumer o incluso sin GPU.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | CER reportado |
|---|---|
| Zeroth 16k | 2,929% |
| FLEURS 16k | 3,423% |
| SVQ-800 (telefónico 8 kHz) | 3,167% |
| Vibe-140 (wild) | 6,621% |

| Metrica adicional | v2 | v2.2 |
|---|---|---|
| CER completo multi-frase con timestamps (28 clips de 2-4 frases) | 27,41% | 12,01% |
| Recall de frase final con timestamps activados | 28,57% | 53,57% |
| Cobertura de tiempo final | no disponible | 0,958 |
| Alucinacion en silencio (timestamps OFF) | no disponible | 74,0% |
| Alucinacion en silencio (timestamps ON) | no disponible | 0,0% |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,5 GB de pesos mas overhead de activaciones y cache; en la practica, menos de 2 GB en la mayoria de frameworks.
- En cuantizacion GGUF (Q4/Q5/Q8) el modelo ocupa del orden de 150-250 MB, apto para CPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en GPU de datacenter (A100, H100) aunque no es necesario para este tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (pipeline automatic-speech-recognition), llama.cpp y derivados para GGUF, asi como herramientas compatibles con Whisper. No se confirma soporte en vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| koasr-244m (v2.2) | 241,7M | ventana Whisper de 30 s | coreano | Apache 2.0 | Hugging Face, GGUF |
| openai/whisper-small | 244M | ventana Whisper de 30 s | multilingue (99 idiomas) | Apache 2.0 | Hugging Face |
| openai/whisper-base | 74M | ventana Whisper de 30 s | multilingue | Apache 2.0 | Hugging Face |
| openai/whisper-medium | 769M | ventana Whisper de 30 s | multilingue | Apache 2.0 | Hugging Face |

Frente a whisper-small original, koasr-244m sacrifica cobertura multilingue a cambio de especializacion en coreano y timestamps nativos por segmento. Frente a whisper-base, ofrece mayor capacidad a costa de mas computo. Frente a whisper-medium, es mas ligero pero presumiblemente menos preciso en dominios no cubiertos por su fine-tuning. No se dispone de comparaciones directas de CER entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta coreano; no es un modelo multilingue pese a derivar de Whisper.
- Los benchmarks reportados proceden del propio autor y no han sido verificados de forma independiente; conviene validarlos en el dominio de despliegue antes de confiar en ellos.
- La alucinacion en silencio es alta (74,0%) cuando los timestamps estan desactivados; se recomienda mantener `return_timestamps=True` en produccion.
- El recall de la frase final con timestamps es del 53,57%, lo que implica que aun puede perderse contenido al final de ventanas de audio en algunos casos.
- No se detalla la composicion del dataset de entrenamiento, por lo que no puede evaluarse el sesgo demografico, dialectal o de dominio (acentos regionales, jerga, ruido industrial).
- La ventana de audio esta limitada a 30 segundos por pasada, heredada de Whisper; audios mas largos requieren segmentacion previa.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar que los datos de entrenamiento del modelo base y del fine-tuning no impongan restricciones adicionales no declaradas.
- El modelo tiene 92 descargas y 0 likes en el momento de la ficha, por lo que la comunidad de validacion es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minpeter/koasr-244m
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio oficial de Whisper (OpenAI): https://github.com/openai/whisper
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
