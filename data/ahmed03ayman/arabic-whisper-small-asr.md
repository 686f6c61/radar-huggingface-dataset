# Ahmed03Ayman/arabic-whisper-small-asr

## Resumen

Arabic Fine-Tuned Whisper-Small ASR es un ajuste fino del modelo openai/whisper-small (241 millones de parametros) desarrollado por Ahmed03Ayman para reconocimiento automatico del habla en arabe. El modelo parte de la arquitectura encoder-decoder transformer de Whisper presentada por Radford et al. en ICML 2023 y ha sido especializado en un unico idioma, el arabe, mediante fine-tuning supervisado. El autor reporta un WER normalizado en arabe del 22,11% y un CER del 6,16%, cifras que sitúan al modelo como una opcion ligera para transcripcion en ese idioma.

El interes practico del modelo reside en su tamano reducido (241M parametros, repositorio de 1,0 GB) y su licencia MIT, que permite uso comercial sin restricciones adicionales. Frente a variantes mayores de Whisper, esta version pequena puede desplegarse en hardware modesto, incluyendo GPU de consumo, lo que facilita su integracion en pipelines de transcripcion a escala o en entornos con recursos limitados.

El repositorio incluye utilidades adicionales mas alla de los pesos: un modelo de lenguaje de palabras en arabe (`data/arabic_word_lm.pt`) para rescoring opcional de n-best, configuraciones en `configs/`, y mecanismos de proteccion contra repeticiones y fallback de temperatura, ademas de segmentacion por ventana deslizante para audios de mas de 30 segundos con marcas de tiempo. No se han publicado datos sobre el conjunto de entrenamiento ni sobre el proceso de ajuste mas alla de la referencia al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, con chunking por ventana deslizante para audios mayores) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con PyTorch y transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Whisper original: un encoder transformer que procesa espectrogramas mel de audio y un decoder transformer autorregresivo que genera tokens de texto. Con 241 millones de parametros, corresponde a la variante "small" de la familia Whisper. El ajuste fino se realizo sobre el checkpoint openai/whisper-small, especializando el modelo en arabe y descartando la capacidad multilingue original en favor de un rendimiento superior en un unico idioma.

La model card no detalla el volumen de datos de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en modelos ASR). Si se mencionan innovaciones de inferencia: protecciones contra repeticiones, fallback de temperatura para evitar bucles degenerativos, segmentacion por ventana deslizante con marcas de tiempo para audios de mas de 30 segundos, y un modelo de lenguaje de palabras en arabe incluido en el repositorio para rescoring opcional de las n-best hipotesis generadas por el decoder.

## Capacidades

- Reconocimiento automatico del habla en arabe con salida de texto y marcas de tiempo a nivel de segmento.
- Procesamiento de audios de duracion superior a 30 segundos mediante chunking por ventana deslizante.
- Generacion de marcas de tiempo (timestamps) alineadas con los segmentos de audio.
- Rescoring opcional de n-best mediante el modelo de lenguaje de palabras en arabe incluido.
- Mecanismos internos de proteccion contra repeticiones y fallback de temperatura para estabilizar la decodificacion.
- Integracion directa con la libreria transformers de Hugging Face mediante `WhisperForConditionalGeneration` y `WhisperProcessor`.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo puramente ASR.
- No dispone de capacidades de vision, audio generativo ni modo thinking.

## Casos de uso

- Transcripcion de reuniones y entrevistas en arabe: el modelo convierte audio en texto con marcas de tiempo, y el chunking por ventana deslizante permite procesar grabaciones de duracion arbitraria sin truncar el contenido.
- Subtitulado automatico de video en arabe: los timestamps por segmento facilitan la generacion de subtitulos sincronizados para plataformas de video o archivos de subtitulos estandar.
- Indexacion y busqueda de archivos de audio: transcribir grabaciones de archivo, podcasts o llamadas para hacerlas buscables por texto, aprovechando el tamano reducido del modelo para procesar grandes volumenes en lote.
- Atencion al cliente y centros de llamadas: transcripcion de conversaciones telefonicas en arabe para analisis de calidad, cumplimiento o mineria de datos, con despliegue en GPU de consumo que reduce el coste por hora de audio.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en contenido en arabe, integrable en aplicaciones de escritorio o moviles mediante exportacion a ONNX o cuantizacion.
- Investigacion en ASR arabe: el modelo sirve como linea base ligera y reproducible (licencia MIT) para experimentos de ajuste fino, comparacion de tecnicas de rescoring o evaluacion de WER/CER en dialectos arabes.
- Procesamiento por lotes en entornos con recursos limitados: al caber en GPU de consumo, permite ejecutar pipelines de transcripcion masiva sin depender de infraestructura cloud especializada.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| WER normalizado en arabe | 22,11% |
| CER | 6,16% |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en benchmarks estandar (MMLU, HumanEval, GSM8K no aplican a un modelo ASR). Tampoco se detalla el conjunto de evaluacion empleado para obtener el WER y el CER reportados.

## Requisitos de hardware

- VRAM estimada para inferencia en precision fp32: aproximadamente 1 GB para los pesos (241M parametros), mas overhead de activaciones y del procesador de audio.
- En fp16: alrededor de 0,5 GB de pesos, con un consumo total tipico por debajo de 2 GB incluyendo buffers.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en GPUs integradas o CPU para inferencia por lotes pequenos.
- GPU recomendadas para produccion de alto throughput: A100, H100 o L4 para procesamiento masivo en paralelo; para uso individual, cualquier GPU con 4 GB o mas es suficiente.
- Opciones de despliegue: transformers (PyTorch), exportacion a ONNX Runtime, y potencialmente llama.cpp/Ollama si se genera una conversion compatible (no documentada en la informacion disponible). Tambien es viable el despliegue con TGI o vLLM si se adapta la pipeline ASR.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera un throughput alto en GPU modernas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | WER arabe reportado |
|---|---|---|---|---|---|
| Ahmed03Ayman/arabic-whisper-small-asr | 241M | 30 s por segmento (chunking) | arabe | MIT | 22,11% (normalizado) |
| openai/whisper-small | 244M | 30 s por segmento | multilingue (99 idiomas) | MIT | no disponible en esta ficha |
| openai/whisper-medium | 769M | 30 s por segmento | multilingue | MIT | no disponible en esta ficha |
| openai/whisper-large-v3 | 1550M | 30 s por segmento | multilingue | MIT | no disponible en esta ficha |

La comparativa se limita a la familia Whisper porque no se dispone de datos de benchmarks de modelos ASR arabes alternativos en la informacion proporcionada. El modelo ajustado sacrifica cobertura multilingue a cambio de especializacion en arabe, con un coste computacional muy inferior al de las variantes medium y large.

## Limitaciones y advertencias

- El modelo solo soporta arabe; no reconoce otros idiomas aunque el modelo base original fuese multilingue.
- El WER del 22,11% implica que aproximadamente una de cada cinco palabras se transcribe de forma incorrecta en el conjunto de evaluacion, lo que limita su uso en escenarios que requieran transcripcion casi perfecta sin revision humana.
- No se documenta la composicion del dataset de entrenamiento, por lo que se desconoce el sesgo hacia dialectos concretos (por ejemplo, arabe estandar moderno frente a dialectos regionales) y el rendimiento en dominios especificos como terminologia medica o juridica.
- Riesgo de alucinacion: como todo modelo generativo, puede producir texto plausible no presente en el audio, especialmente en segmentos con ruido, silencios o habla solapada; los mecanismos de fallback de temperatura y proteccion contra repeticiones mitigan pero no eliminan este riesgo.
- La licencia MIT permite uso comercial sin restricciones, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que carece de validacion comunitaria independiente.
- No se han publicado datos sobre cuantizacion, por lo que las opciones de despliegue en formatos ligeros (GGUF, ONNX) requeririan conversion manual no documentada.
- La fecha de creacion del repositorio (2026-12-05) es posterior a la fecha actual de redaccion, lo que sugiere un posible error en los metadatos de Hugging Face; conviene verificar la disponibilidad real del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ahmed03Ayman/arabic-whisper-small-asr
- Modelo base: https://huggingface.co/openai/whisper-small
- Paper de Whisper (Radford et al., ICML 2023): no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
