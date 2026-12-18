# debdut/srotoswoni-coreml-mixed_4_8_tight

## Resumen

Srotoswoni 116M (CoreML ANE Mixed 4/8 Tight) es un modelo de reconocimiento automático del habla (ASR) basado en FastConformer-CTC con 116 millones de parámetros, derivado del modelo `kazalbrur/Bangla-asr-fastconformer-116m-dialects` y compilado por el usuario `debdut` para ejecutarse en el Apple Neural Engine (ANE) mediante CoreML. Su propósito es transcribir audio en bengalí (`bn`), incluyendo dialectos regionales, directamente sobre hardware Apple con aceleración neuronal nativa.

La relevancia de esta ficha radica en que es un artefacto de despliegue en el borde (edge): el repositorio ocupa 0,1 GB y el modelo en disco pesa 66,6 MB, con un tiempo de carga de 2,54 s y un RTFx de 159,4, lo que indica una velocidad de transcripción muy superior a tiempo real en dispositivos Apple. La cuantización mixta 4/8 bits ("mixed_4_8_tight") reduce el peso y la huella de memoria a costa de una precisión que el autor reporta como 24,34 % de WER y 7,93 % de CER en bengalí.

No se dispone de información sobre la licencia, los idiomas declarados en metadatos ni el pipeline de Hugging Face; los datos técnicos provienen únicamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-CTC (encoder convolucional + atención, salida CTC) |
| Parametros totales | 116 millones (según el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada) |
| Tipos de cuantizacion | Mixta 4/8 bits ("mixed_4_8_tight") para CoreML ANE |
| Idiomas soportados | Bengalí (`bn`), con dialectos regionales |
| Licencia | no disponible |
| Formato de pesos | CoreML (`encoder.mlmodelc`, formato compilado para ANE) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer-CTC, un encoder tipo Conformer con capas de convolución y autoatención diseñado para ASR de alto rendimiento, con cabeza de decodificación Connectionist Temporal Classification (CTC). El upstream es `kazalbrur/Bangla-asr-fastconformer-116m-dialects`, orientado a bengalí y sus dialectos regionales.

La variante publicada por `debdut` no es un entrenamiento nuevo, sino una conversión y cuantización del modelo original a CoreML para el Apple Neural Engine, con precisión mixta de 4 y 8 bits. No se proporcionan datos sobre el corpus de entrenamiento, el número de tokens de audio, el uso de técnicas de aumento de datos ni si hubo ajuste fino posterior. Tampoco se documenta ninguna innovación técnica adicional más allá de la propia compilación para ANE.

## Capacidades

- Transcripción de voz a texto (ASR) en bengalí y dialectos regionales.
- Decodificación CTC, adecuada para transcripción en streaming o por lotes.
- Ejecución acelerada en Apple Neural Engine (ANE) mediante CoreML.
- Bajo consumo de disco (66,6 MB) y tiempo de carga reducido (2,54 s).
- No se documenta soporte de puntuación, diarización, traducción, tool calling, agentes ni capacidades multimodales.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción local en dispositivos Apple: integrar `encoder.mlmodelc` en una app macOS/iOS para dictado o subtitulado sin conexión, aprovechando la aceleración ANE y el bajo peso del modelo.
- Procesamiento por lotes de audio en servidores Mac: transcribir grandes volúmenes de grabaciones en bengalí con un RTFx de 159,4, lo que permite procesar horas de audio en minutos.
- Atención al cliente en bengalí: convertir llamadas o mensajes de voz en texto para su análisis posterior, usando el soporte de dialectos regionales del upstream.
- Generación de subtítulos para contenido audiovisual bengalí: transcripción automática de vídeos con un CER del 7,93 %, adecuado para revisión humana posterior.
- Investigación lingüística y dialectal: recopilación de corpus transcritos de variantes regionales del bengalí para estudios de ASR.
- Prototipado de asistentes de voz en el borde: usar el modelo como componente ASR en pipelines locales de bajo consumo, combinado con otros modelos para la parte de comprensión.
- Archivado y búsqueda de audio: indexar grabaciones históricas en bengalí convirtiéndolas a texto para búsqueda full-text.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card:

| Metrica | Valor |
|---|---|
| Tamano en disco | 66,6 MB |
| Memoria pico | no disponible |
| Tiempo de carga | 2,54 s |
| RTFx | 159,4 |
| WER global | 24,34 % |
| CER global | 7,93 % |
| WER/CER por idioma (`bn`) | 24,34 % WER / 7,93 % CER |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Inferencia orientada a Apple Neural Engine (ANE); requiere hardware Apple compatible con CoreML y ANE (chips de la serie Apple Silicon y equivalentes en iPhone/iPad).
- Huella en disco de 66,6 MB; la memoria pico no está documentada.
- No está pensado para GPU NVIDIA ni para despliegue con vLLM, llama.cpp, Ollama o TGI, ya que el formato es CoreML compilado.
- Despliegue mediante `coremltools.models.CompiledMLModel` con `compute_units=ct.ComputeUnit.ALL`.
- Throughput estimado: RTFx de 159,4 según el autor, lo que implica procesar audio mucho más rápido que en tiempo real en el hardware de referencia.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con alternativas concretas: la información proporcionada no incluye benchmarks de otros modelos ni detalles de licencia que permitan una comparación rigurosa. El único punto de referencia es el modelo upstream `kazalbrur/Bangla-asr-fastconformer-116m-dialects`, del que esta variante es una conversión cuantizada para CoreML.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Srotoswoni 116M (CoreML ANE) | 116M | no disponible | WER 24,34 % / CER 7,93 % (bn) | no disponible | Hugging Face (0 descargas, 0 likes) |
| Upstream Bangla-asr-fastconformer-116m-dialects | 116M | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El WER del 24,34 % es elevado para muchos escenarios de producción; conviene validar con datos propios antes de desplegar.
- La cuantización mixta 4/8 bits puede degradar la precisión respecto al modelo upstream en formato completo.
- Solo cubre bengalí y dialectos regionales; no es multilingüe.
- No se especifica la licencia, por lo que el uso comercial queda sujeto a verificación con el autor y con el modelo upstream.
- El formato CoreML limita el despliegue a ecosistema Apple; no es portable a GPU NVIDIA ni a frameworks estándar de servidor.
- No se documentan sesgos, riesgos de alucinación ni comportamiento en audio ruidoso o con múltiples hablantes.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/srotoswoni-coreml-mixed_4_8_tight
- Modelo upstream: https://huggingface.co/kazalbrur/Bangla-asr-fastconformer-116m-dialects
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
