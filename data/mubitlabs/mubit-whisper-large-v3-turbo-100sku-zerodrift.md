# MubitLabs/Mubit-Whisper-Large-v3-Turbo-100SKU-ZeroDrift

## Resumen

Mubit-Whisper-Large-v3-Turbo-100SKU-ZeroDrift es un checkpoint de reconocimiento automatico del habla (ASR) publicado por MubitLabs, derivado mediante fine-tuning de `openai/whisper-large-v3-turbo`. Su proposito es transcribir con exactitud 100 nombres de SKU empresariales fuera de vocabulario (identificadores de producto tipo `Zyrvalex`, `Kravonix` o `Meridaxin`) pronunciados por hablantes no vistos durante el entrenamiento. El modelo conserva la arquitectura encoder-decoder transformer de Whisper y sus 809 millones de parametros.

La propuesta de valor es el llamado "zero drift": el fine-tuning eleva la tasa de reconocimiento exacto de SKU con hablantes no vistos del 8,0 % al 61,0 % (+53,0 puntos porcentuales) sin degradar el WER de LibriSpeech `test.clean`, que se mantiene en 3,13 % (+0,000 pp respecto al modelo base). Este equilibrio contrasta con un fine-tuning ingenuo del decoder, que alcanza el 98 % en frases de adaptacion pero colapsa el WER general al 100 %.

Es relevante para entornos empresariales donde el catalogo de productos contiene terminos inventados o poco frecuentes que los modelos ASR genericos confunden sistematicamente con palabras del ingles comun. Se distribuye como checkpoint estandar, sin adaptadores, ficheros de modelado personalizados ni hooks en tiempo de ejecucion, y con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 808.878.080 (809M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio estandar de Whisper, 30 s por segmento) |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en FP16 |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, 1,62 GB) |
| Modelo base | openai/whisper-large-v3-turbo |
| Precision de servicio | FP16 |
| `trust_remote_code` | False |
| Tamano del repositorio | 1,6 GB |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder con atencion estandar y decodificacion autoregresiva de tokens de texto a partir de espectrogramas Mel. El checkpoint resultante es un ajuste fino completo (no un adaptador LoRA ni un modulo adicional) sobre esa arquitectura, manteniendo la interfaz `WhisperForConditionalGeneration` de la libreria `transformers`. No se especifica en la model card el numero de tokens de audio utilizados, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; el entrenamiento se orienta a la adaptacion lexica de 100 SKU.

La innovacion tecnica declarada es la preservacion del comportamiento general del modelo base durante la adaptacion: el autor reporta un drift de WER de +0,000 pp en LibriSpeech `test.clean` (60 clips reales en ingles) frente al modelo original, mientras un fine-tuning convencional del decoder degrada ese mismo conjunto hasta un WER del 100 %. La evaluacion se realizo con decodificacion greedy en una NVIDIA L40S con `trust_remote_code=False`, sobre frases portadoras de adaptacion y frases portadoras retenidas pronunciadas por hablantes no vistos.

## Capacidades

- Transcripcion de voz a texto en ingles con calidad equivalente a Whisper large-v3-turbo en habla general.
- Reconocimiento exacto de 100 nombres de SKU empresariales fuera de vocabulario, incluidos terminos inexistentes en el lexico ingles.
- Generalizacion a hablantes no vistos: 61 % de reconocimiento exacto frente al 8 % del modelo base.
- Robustez ante variacion de frase portadora: 60 % de exactitud con frases de adaptacion retenidas.
- Sin necesidad de `trust_remote_code`, adaptadores ni codigo de inferencia personalizado.
- No se documentan capacidades de traduccion, diarizacion, marcas de tiempo, tool calling ni agentes; es un modelo puramente ASR.

## Casos de uso

- Atencion al cliente telefonica en comercio electronico: transcribir pedidos y reclamaciones donde el cliente dicta referencias de producto. El modelo identifica SKU que un ASR generico transcribiria como palabras parecidas, reduciendo errores de pedido.
- Verificacion de inventario por voz en almacen: operarios que confirman referencias de producto en voz alta; la mejora del 8 % al 61 % en hablantes no vistos reduce la necesidad de repeticion.
- Integracion en sistemas de gestion de pedidos B2B: transcripcion de llamadas de compra con catalogos de cientos de referencias tecnicas o farmaceuticas.
- Post-procesado de notas de voz de comerciales: convertir mensajes de voz que mencionan SKU concretos en texto estructurado para CRM.
- Automatizacion de devoluciones y garantias: dictado de numeros de referencia por parte del cliente en portales de voz interactiva (IVR).
- Evaluacion de calidad de catalogos ASR: usar el checkpoint como referencia para medir la deriva lexica de otros sistemas de reconocimiento en dominios con vocabulario propietario.
- Prototipado rapido en investigacion: al ser un checkpoint estandar con licencia MIT y sin codigo remoto, se puede desplegar en pipelines existentes de `transformers` sin cambios de infraestructura.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy en 1x NVIDIA L40S, 100 SKU empresariales y 60 clips reales de LibriSpeech `test.clean`:

| Modelo | 100-SKU exacto (hablante no visto) | 100-SKU exacto (frase de adaptacion) | LibriSpeech test.clean WER | Drift de WER vs. base |
|---|---:|---:|---:|---:|
| openai/whisper-large-v3-turbo (base) | 8,0 % (8/100) | 8,0 % (8/100) | 3,13 % | +0,000 pp |
| Fine-tuning ingenuo del decoder | 23,0 % (23/100) | 98,0 % (98/100) | 100,00 % | +96,870 pp |
| Mubit-Whisper-Large-v3-Turbo-100SKU-ZeroDrift | 61,0 % (61/100) | 60,0 % (60/100) | 3,13 % | +0,000 pp |

Ejemplos de transcripcion con hablante no visto (frase "Please verify <SKU> immediately."):

| SKU objetivo | Base whisper-large-v3-turbo | Mubit-Whisper-Large-v3-Turbo-100SKU-ZeroDrift |
|---|---|---|
| Zyrvalex | Please verify Zervilex immediately. | Please verify Zyrvalex immediately. |
| Kravonix | Please verify Cravenix immediately. | Please verify Kravonix immediately. |
| Meridaxin | Please verify meridaxan immediately. | Please verify Meridaxin immediately. |
| Veltroban | Please verify Veltreben immediately. | Please verify Veltroban immediately. |
| Xylopren | Please verify Xeloprin immediately. | Please verify Xylopren immediately. |
| Cephralin | Please verify sephiralin immediately. | Please verify Cephralin immediately. |
| Doxametra | Please verify doximetra immediately. | Please verify Doxametra immediately. |

No se han publicado resultados de benchmarks estandar adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no ser un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,7-2,5 GB, incluyendo pesos (1,62 GB) y activaciones; con cuantizacion a int8 o int4 podria reducirse por debajo de 1 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: NVIDIA L40S (plataforma de evaluacion del autor), A100, H100 para lotes grandes; cualquier GPU con al menos 4 GB de VRAM para una sola peticion.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores con al menos 4 GB de VRAM en FP16.
- Opciones de despliegue: `transformers` con `AutoProcessor` y `WhisperForConditionalGeneration` (ruta documentada), ademas de pipelines compatibles con el formato estandar de Whisper como vLLM, TGI o llama.cpp/Ollama si aceptan la arquitectura Whisper.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo indica decodificacion greedy en una L40S sin cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Reconocimiento de SKU (hablante no visto) | WER LibriSpeech test.clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mubit-Whisper-Large-v3-Turbo-100SKU-ZeroDrift | 809M | 30 s por segmento | 61,0 % | 3,13 % | MIT | Hugging Face |
| openai/whisper-large-v3-turbo | 809M | 30 s por segmento | 8,0 % | 3,13 % | MIT | Hugging Face |
| openai/whisper-large-v3 | 1,55B | 30 s por segmento | no disponible | mejor WER general que turbo, cifra no aportada | MIT | Hugging Face |
| Fine-tuning ingenuo del decoder (referencia del autor) | 809M | 30 s por segmento | 23,0 % | 100,00 % | no aplica | no disponible |

La comparativa se limita a los modelos evaluados por el autor; no se dispone de datos de otros ASR especializados en vocabulario propietario.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha evaluado ni declarado soporte para otros idiomas.
- La adaptacion cubre exactamente 100 SKU; el rendimiento con referencias distintas o ampliaciones del catalogo no esta documentado.
- El 39 % de los SKU con hablantes no vistos sigue sin reconocerse de forma exacta, por lo que en produccion conviene combinar el ASR con validacion contra el catalogo o correccion difusa.
- Riesgo de alucinacion inherente a los modelos Whisper en audio con ruido, silencios o habla solapada; no se han publicado evaluaciones en condiciones acusticas adversas.
- El fine-tuning puede haber alterado ligeramente el comportamiento en dominios alejados de las frases portadoras evaluadas, aunque el WER de LibriSpeech se mantiene identico.
- Licencia MIT: permite uso comercial y modificacion con atribucion; conviene conservar el aviso de copyright original.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de los resultados reportados por el autor.
- No se publican datos sobre sesgos demograficos, acentos o variedades dialectales del ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Whisper-Large-v3-Turbo-100SKU-ZeroDrift
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio de Whisper en OpenAI: https://github.com/openai/whisper
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Documentacion de Whisper en transformers: https://huggingface.co/docs/transformers/model_doc/whisper
