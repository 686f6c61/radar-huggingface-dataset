# anusoft/konjac-nano-en-4-coreml

## Resumen

Konjac Nano en-4 for Core ML es una conversión al formato Core ML de un modelo de reconocimiento automático del habla (ASR) derivado de CohereLabs/cohere-transcribe-2.0-nano. Lo publica el usuario anusoft y su propósito es ejecutar transcripción de voz en inglés directamente sobre hardware Apple (iPhone, iPad, Mac) mediante el framework Core ML, sin depender de servidores externos. El paquete ocupa 0,3 GB y está cuantizado en una mezcla de INT4 e INT8 para reducir la huella de memoria en dispositivos de gama consumer.

La relevancia de esta ficha radica en que se trata de un artefacto de despliegue, no de un modelo entrenado desde cero: no hay entrenamiento adicional, sino una recompresión del modelo base de CohereLabs. El autor documenta una única métrica de calidad (WER del 4,79 % en inglés) y un rendimiento medido en un Mac de prueba, con un factor de tiempo real (RTF) de 0,0697, es decir, transcribe aproximadamente 14 segundos de audio por cada segundo de cómputo. La información pública es escasa y se limita a la model card y a los metadatos de Hugging Face.

La licencia es Apache 2.0, lo que permite uso comercial, aunque conviene revisar los ficheros NOTICE.txt y LICENSE.txt del repositorio por si el modelo base impone condiciones adicionales. El idioma declarado es únicamente inglés, y el autor advierte de que otras variantes del mismo proyecto pueden emitir otros idiomas, pero no esta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de reconocimiento automático del habla (ASR); encoder denso y decoder, según la descripción del autor |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa clips de audio; no se documenta ventana de tokens) |
| Tipos de cuantizacion | Mezcla de INT4 (encoder denso y decoder) e INT8 (convoluciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage / .mlmodelc); requiere compilación en el dispositivo Apple de destino |
| Tamano del repositorio | 0,3 GB |
| Modelo base | CohereLabs/cohere-transcribe-2.0-nano (relación: quantized) |
| Vocabulario | 11 779 tokens (la variante completa conserva el vocabulario original) |
| Frecuencia de audio | 16 kHz mono |
| Frontend | Mel frontend del modelo upstream |
| Decoder | Greedy decoder con caché y prompt local |

## Arquitectura y entrenamiento

El modelo es una conversión Core ML del modelo ASR CohereLabs/cohere-transcribe-2.0-nano, a su vez derivado de una versión Q8 publicada por FluidInference. El autor no aporta detalles sobre la arquitectura interna del transformer subyacente ni sobre el número de parámetros; solo indica que el encoder denso y el decoder están cuantizados a INT4, mientras que las convoluciones se mantienen en INT8. El vocabulario resultante tiene 11 779 tokens y la variante "en-4" conserva el vocabulario completo del modelo base.

No se realizó entrenamiento adicional: se trata de una recompresión de pesos orientada al despliegue. El pipeline exige usar audio de 16 kHz mono, el frontend mel del modelo upstream y un decoder greedy con caché que consume el prompt local, el ancho de logits y los IDs de token definidos en los ficheros routing.json y vocab.json. El autor advierte explícitamente de que no se deben mezclar paquetes de distintas variantes (por ejemplo, combinar el encoder de una variante con el decoder de otra), ya que el routing y el vocabulario están acoplados.

No se documentan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO, porque el modelo no se ha reentrenado. La innovación técnica principal es la propia cuantización mixta INT4/INT8 y el empaquetado Core ML para ejecución local en Apple Silicon.

## Capacidades

- Transcripción de voz a texto en inglés sobre audio de 16 kHz mono.
- Ejecución local en dispositivos Apple mediante Core ML, sin conexión a red.
- Decodificación greedy con caché para reducir latencia en clips ya completados.
- Vocabulario de 11 779 tokens que cubre el repertorio del modelo base.
- Variante especializada por script (en-4) que, según el autor, puede emitir otros idiomas de forma residual, aunque no está garantizado.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio de entrada distinto de voz ni modo de razonamiento explícito.
- No se documenta capacidad multilingüe más allá del inglés declarado.

## Casos de uso

- Transcripción de notas de voz en iPhone: el paquete Core ML se compila en el dispositivo y permite convertir grabaciones de reuniones o dictados a texto sin enviar audio a la nube, lo que encaja con requisitos de privacidad y con el RTF de 0,0697 medido en Mac.
- Subtitulado local de vídeos en Mac: dado que el modelo procesa clips completos con una latencia mediana de 653 ms, se puede integrar en un script que recorra una carpeta de vídeos y genere subtítulos en inglés sin depender de servicios externos.
- Aplicaciones de accesibilidad en iPad: transcripción en tiempo casi real de conversaciones para personas con dificultades auditivas, aprovechando la huella de memoria de aproximadamente 583 MB de pico medida en la prueba del autor.
- Dictado por voz en editores de texto para macOS: el modelo puede alimentar un servicio local que convierta pulsaciones de teclado y audio en texto, con la ventaja de que el paquete de 0,3 GB cabe en el almacenamiento de un portátil.
- Procesamiento por lotes de audios de atención al cliente: un pipeline en Mac mini o Mac Studio puede transcribir grandes volúmenes de llamadas en inglés antes de pasarlas a un sistema de análisis, ya que el modelo no requiere GPU dedicada y se ejecuta sobre Apple Silicon.
- Prototipado de asistentes de voz offline: desarrolladores que necesiten un componente ASR embebido en una app Swift pueden usar este paquete como base y sustituirlo después por una variante con más idiomas, siempre que respeten la advertencia de no mezclar paquetes.
- Investigación en ASR de bajo consumo: el modelo sirve como referencia para estudiar el impacto de la cuantización mixta INT4/INT8 en la calidad de transcripción, comparando el WER del 4,79 % con el del modelo base sin cuantizar.

## Benchmarks y rendimiento

El autor publica una única tabla de resultados sobre el "Konjac Mac test split", con 40 enunciados por idioma y fecha del 14 de diciembre de 2026. Las métricas miden la transcripción de un clip ya completado; iPhone e iPad no se midieron.

| Métrica | Valor |
|---|---|
| WER en inglés | 4,79 % |
| Latencia mediana | 653,1 ms |
| Latencia p95 | 1253,4 ms |
| RTF (factor de tiempo real) | 0,0697 |
| Huella de memoria pico | 583 125 536 bytes (≈ 583 MB) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, LibriSpeech, Common Voice) en la información disponible. Los datos anteriores corresponden únicamente a la prueba interna del autor y no son directamente comparables con evaluaciones públicas de ASR.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en Apple Silicon con memoria unificada. La huella pico medida es de aproximadamente 583 MB.
- GPU recomendadas: hardware Apple con soporte Core ML (chips M1, M2, M3, M4 y posteriores). No se documenta compatibilidad con GPU NVIDIA o AMD.
- Cabe en dispositivos consumer: sí, en iPhone, iPad y Mac con Apple Silicon; el autor no midió iPhone ni iPad, solo Mac.
- Opciones de despliegue: Core ML (compilación de los paquetes en el dispositivo de destino). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de texto generativo.
- Latencia y throughput: mediana de 653,1 ms y p95 de 1253,4 ms por clip completado en Mac; RTF de 0,0697. No hay datos de throughput para streaming ni para dispositivos móviles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Formato | Rendimiento documentado |
|---|---|---|---|---|---|---|
| Konjac Nano en-4 (este) | no disponible | no disponible | en | Apache 2.0 | Core ML | WER 4,79 % en prueba interna; RTF 0,0697 en Mac |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible en esta ficha |
| FluidInference/cohere-transcribe-2.0-nano-coreml (Q8) | no disponible | no disponible | no disponible | no disponible | Core ML | no disponible en esta ficha |
| Whisper (variantes small/base) | 244 M / 74 M | 30 s de audio | multilingüe | MIT | múltiples (incl. Core ML) | benchmarks públicos amplios, no comparables directamente con la prueba interna del autor |

La comparación con Whisper es solo orientativa: no se dispone de una evaluación cruzada en el mismo conjunto de prueba, por lo que no es posible afirmar qué modelo obtiene mejor WER en condiciones equivalentes. Para el modelo base y la variante Q8 no se han encontrado especificaciones públicas en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés; el autor señala que otras variantes del proyecto pueden emitir otros idiomas, pero esta no está pensada para ello.
- El WER del 4,79 % procede de una prueba interna de 40 enunciados por idioma, no de un benchmark público; la cifra puede no generalizarse a otros dominios, acentos o condiciones de ruido.
- Las latencias se midieron únicamente en Mac; iPhone e iPad no se evaluaron, por lo que el rendimiento en móvil es desconocido.
- No se deben mezclar paquetes de distintas variantes: el routing, el ancho de logits y los IDs de token están acoplados y una combinación incorrecta puede producir transcripciones erróneas.
- El modelo requiere compilación en el dispositivo Apple de destino; no es un paquete listo para ejecutar en otros sistemas.
- No se documentan sesgos lingüísticos ni demográficos, pero al ser un modelo entrenado por terceros y reempaquetado, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinación en audio con ruido, silencios largos o habla no inglesa: el decoder greedy puede generar texto plausible pero incorrecto.
- La licencia Apache 2.0 permite uso comercial, pero deben revisarse NOTICE.txt y LICENSE.txt del repositorio por si el modelo base añade restricciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (14 de diciembre de 2026), lo que indica que no ha pasado por una validación comunitaria amplia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anusoft/konjac-nano-en-4-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Variante Q8 de referencia: https://huggingface.co/FluidInference/cohere-transcribe-2.0-nano-coreml/tree/79acae34e5ca9a7f6c21615788db8fd67305423e/q8
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
