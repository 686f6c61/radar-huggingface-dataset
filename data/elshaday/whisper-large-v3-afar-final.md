# Elshaday/whisper-large-v3-afar-final

## Resumen

Whisper Large-v3 Afar es un ajuste fino supervisado de openai/whisper-large-v3 realizado por el usuario Elshaday para reconocimiento automatico del habla (ASR) en afar, una lengua cushitica de Etiopia, Eritrea y Yibuti considerada de bajos recursos. El modelo parte de una arquitectura Whisper de tipo encoder-decoder transformer con 1.543.490.560 parametros totales y pesos en formato safetensors de aproximadamente 6,2 GB.

Su relevancia radica en que Whisper Large-v3 no cubre el afar de forma nativa: el tokenizer de Whisper no dispone de token de idioma para el afar, por lo que este ajuste emplea el token de somali como indicacion de idioma en el decodificador. El autor informa de un WER del 37,24 % y un CER del 13,69 % sobre el corpus de evaluacion utilizado, cifras utiles como referencia para una lengua de bajos recursos pero alejadas de la calidad de los idiomas de altos recursos.

El modelo se distribuye bajo licencia Apache 2.0, con etiqueta de pipeline automatic-speech-recognition, y esta pensado para transcripcion de audio a 16 kHz. Con 40 descargas y 0 likes en el momento de la consulta, es un modelo reciente (creado el 24 de diciembre de 2026) orientado a investigacion y a preservacion linguistica mas que a produccion a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 1.543.490.560 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (limite estandar de Whisper); no disponible la longitud de contexto en tokens del decoder |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | Afar (aa); el tokenizer no tiene token nativo de afar y se usa el token de somali como language prompt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI en su variante large-v3: un encoder convolucional seguido de un transformer que procesa espectrogramas mel de 16 kHz en ventanas de 30 segundos, y un decoder autorregresivo que genera tokens de texto, con tokens especiales para idioma, tarea y marcas de tiempo. El autor no documenta cambios en la arquitectura respecto al modelo base.

El entrenamiento consistio en ajuste fino supervisado (SFT) sobre datos de habla en afar procedentes del corpus LacunaSpeech. No se proporciona informacion sobre el numero de horas o de tokens de entrenamiento, la composicion exacta del dataset, ni sobre el uso de RLHF, DPO o tecnicas de alineacion. Tampoco se documenta el procedimiento de conmutacion de idioma en el tokenizer ni el detalle de la evaluacion (conjunto de test, condiciones acusticas).

## Capacidades

- Transcripcion de voz a texto en afar a partir de audio a 16 kHz, en modo transcribe.
- Funcionamiento multilingue residual heredado del modelo base, aunque el ajuste se ha especializado en afar.
- Salida con marcas de tiempo y segmentacion, si se habilitan los tokens especiales de Whisper en la generacion.
- Uso de indicacion de idioma en el decoder mediante el token de somali (language="somali"), necesario porque no existe token de afar.
- Compatible con la API de transformers (WhisperProcessor y WhisperForConditionalGeneration).
- No dispone de tool calling, function calling, modo thinking ni capacidades de agente; es un modelo de ASR puro.

## Casos de uso

- Transcripcion de entrevistas y archivos orales en afar: el modelo convierte grabaciones de trabajo de campo a texto para documentacion linguistica y patrimonial, con el caveat de que la tasa de error ronda el 37 % de WER y requiere revision humana.
- Subtitulado y transcripcion de medios de comunicacion en afares: radios y televisiones regionales pueden generar subtitulos preliminares a partir de audio a 16 kHz antes de edicion.
- Construccion de corpus para entrenamientos posteriores: el modelo sirve para preetiquetar grandes volumenes de audio en afar, reduciendo el coste de anotacion manual, a cambio de limpiar despues los errores.
- Servicios publicos de atencion ciudadana en zonas de habla afar: se puede desplegar como transcripcion de apoyo en puestos administrativos o sanitarios, siempre con supervision humana.
- Investigacion sobre ASR de bajos recursos: permite replicar el pipeline de ajuste sobre Whisper large-v3 y comparar estrategias (token de somali, tokenizacion propia, aumentacion de datos) con una referencia concreta.
- Evaluacion de tecnicas de cuantizacion en ASR: al pesar 1.543 millones de parametros en 6,2 GB, permite estudiar el impacto de la cuantizacion en la precision de la transcripcion en lenguas de bajos recursos.
- Sistemas de busqueda o transcripcion documental para bibliotecas de audio: indexar grabaciones en afar con busqueda por texto, aceptando que la calidad de la transcripcion es limitada y necesita reindexado con modelos mejores.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---:|
| Word Error Rate (WER) | 37,24 % |
| Character Error Rate (CER) | 13,69 % |

No se han publicado mas resultados de benchmarks ni comparaciones con modelos similares en la informacion disponible. No consta el conjunto de test exacto utilizado para estas cifras.

## Requisitos de hardware

- VRAM estimada en fp32: alrededor de 6,2 GB de pesos mas overhead de activaciones; en fp16/bf16, aproximadamente 3,1 GB de pesos y 4-6 GB en total con activaciones.
- GPU recomendadas: A100, H100 o L40S para inferencia por lotes; RTX 4090, RTX 3090, A10 o RTX A6000 para uso individual. Una RTX 4090 con 24 GB de VRAM permite fp16 con margen amplio.
- Cabe en GPU de consumo: si, en GPUs con 8 GB o mas en fp16 (por ejemplo RTX 3060 Ti, RTX 3070, RTX 4060 Ti). En tarjetas de 6-8 GB puede ser necesario usar fp16 y lotes pequenos.
- Opciones de despliegue: transformers (pipeline automatic-speech-recognition), endpoints de Hugging Face (tag endpoints_compatible) y entornos derivados de PyTorch. No se documenta soporte probado en vLLM, llama.cpp, Ollama ni TGI; llama.cpp y Ollama no son vias evidentes para Whisper en este formato.
- Latencia y throughput: no disponibles. Para estimaciones, tener en cuenta que el audio se procesa en ventanas de 30 segundos y que el coste crece de forma aproximadamente lineal con la duracion del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Elshaday/whisper-large-v3-afar-final | ~1.543 M | Ventana de audio de 30 s | WER 37,24 % / CER 13,69 % | Apache 2.0 | Hugging Face (40 descargas) |
| openai/whisper-large-v3 | ~1.543 M | Ventana de audio de 30 s | No cubre afar de forma nativa (sin token de idioma) | Apache 2.0 | Hugging Face |
| whisper-small / medium (OpenAI) | 244 M / 769 M | Ventana de audio de 30 s | No cubren afar de forma nativa | Apache 2.0 | Hugging Face |

No se dispone de otros modelos afinados para ASR en afar con los que comparar directamente en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad de transcripcion limitada: un WER del 37,24 % implica errores frecuentes de palabras; conviene revision humana en usos sensibles como servicios publicos, sanidad o documentacion legal.
- Token de idioma prestado: el modelo usa el token de somali como language prompt porque Whisper no incorpora afar; esto puede introducir interferencias del somali en la salida y no esta documentado como se compensa.
- Riesgo de alucinacion en audio silencioso, ruidoso o fuera de dominio, comportamiento conocido en Whisper y no cuantificado para este ajuste.
- Contexto de audio limitado a ventanas de 30 segundos; no se documenta un mecanismo de contexto largo ni un procedimiento especifico para audio de muy larga duracion.
- Evaluacion poco transparente: no se indica el tamano ni las caracteristicas del conjunto de test, ni se desglosan resultados por dominio, genero o variante dialectal del afar.
- Sesgos posibles por composicion del corpus LacunaSpeech, no descrita en la model card; puede haber sesgo hacia determinadas voces, acentos, dominios o distribuciones demograficas.
- Advertencia de uso en produccion: con 40 descargas y 0 likes, el modelo carece de validacion comunitaria; no se recomienda como componente unico en produccion sin evaluacion propia.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; no se han indicado restricciones adicionales.
- La model card muestra un model_id de ejemplo distinto (Elshaday/whisper-large-v3-afar) al identificador real del repositorio (Elshaday/whisper-large-v3-afar-final); al usarlo hay que emplear el identificador definitivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Elshaday/whisper-large-v3-afar-final
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- No se han encontrado enlaces a papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
