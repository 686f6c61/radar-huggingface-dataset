# BuilderHelm/Parakeet-CTC-110M-GGUF

## Resumen

Parakeet-CTC-110M-GGUF es una conversión a formato GGUF del modelo de reconocimiento automático del habla (ASR) `nvidia/parakeet-tdt_ctc-110m`, publicada por BuilderHelm. El modelo original, desarrollado por NVIDIA en colaboración con Suno.ai, es un sistema híbrido que combina un encoder FastConformer compartido con dos cabezas de decodificación: CTC y TDT (Token-and-Duration Transducer). Esta conversión conserva únicamente la ruta CTC y elimina la red de predicción y la red conjunta del decodificador TDT, lo que reduce el artefacto a un único fichero de 158,6 MB (aproximadamente 151,3 MiB) con pesos cuantizados a Q8_0.

La relevancia de esta ficha radica en que permite ejecutar un modelo ASR de NVIDIA en hardware local sin dependencia de CUDA ni de frameworks pesados, gracias al motor parakeet.cpp (versión 0.5.0) con soporte Metal para Apple Silicon. El modelo está pensado para transcripción de inglés y para verificación de vocabulario personalizado mediante puntuaciones CTC a nivel de frame, una funcionalidad que ZenVoice emplea para revisar nombres propios tras una transcripción principal.

El modelo tiene 109.326.305 parámetros reales y una ventana de contexto no aplicable en el sentido de los modelos de lenguaje: procesa audio PCM mono a 16 kHz y emite log-probabilidades CTC con un paso de 80 ms. Su licencia es CC BY 4.0 y está disponible únicamente en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + cabeza CTC; se elimina la ruta TDT del modelo original |
| Parámetros totales | 109.326.305 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (audio PCM mono a 16 kHz; salida CTC con paso de 80 ms) |
| Tipos de cuantización | Q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF (un único fichero de 158.614.144 bytes) |
| Vocabulario de salida | 1.024 piezas más token blank |
| Entrada | audio PCM mono a 16 kHz |
| Salida | transcripción CTC o log-probabilidades por frame |
| Tamaño del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo original es un ASR híbrido con un encoder FastConformer compartido y dos cabezas: CTC y TDT. Esta conversión retiene el encoder preentrenado y la cabeza CTC, cuyos pesos lineales soportados se cuantizan a Q8_0, y descarta la red de predicción y la red conjunta del decodificador TDT. La configuración y el vocabulario SentencePiece se almacenan junto con los pesos, mientras que el preprocesamiento se ejecuta dentro de parakeet.cpp. La salida CTC se produce con un stride de 80 ms, lo que permite tanto transcripción codiciosa como puntuaciones a nivel de frame para verificación de vocabulario.

La conversión no añade entrenamiento alguno. Los datos de entrenamiento del modelo original, según la metadata pública de NVIDIA, incluyen LibriSpeech, Fisher, Common Voice, National Speech Corpus Part 1, VCTK, VoxPopuli, Europarl y Multilingual LibriSpeech, además de un subconjunto privado no especificado. La model card señala una discrepancia en la metadata de NVIDIA entre Common Voice 8.0 y 7.0 que no se resuelve en esta conversión. Earnings22 se emplea únicamente como conjunto de evaluación y se registra por separado en la metadata de evaluación.

## Capacidades

- Transcripción de voz en inglés mediante decodificación CTC codiciosa sobre audio PCM mono a 16 kHz.
- Detección de palabras clave (keyword spotting) y verificación de vocabulario personalizado mediante puntuaciones CTC a nivel de frame.
- Alineación y lógica de comprobación de términos para aplicaciones anfitrionas que necesiten validar nombres propios o vocabulario específico.
- Salida de log-probabilidades por frame con stride de 80 ms, útil para integraciones que requieran scores intermedios.
- Ejecución local en Apple Silicon con Metal a través de parakeet.cpp v0.5.0.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio generativo ni capacidades multimodales más allá del ASR.

## Casos de uso

- Transcripción local en aplicaciones de escritorio para macOS: el modelo se ejecuta con parakeet.cpp y Metal en un Apple M5 con 24 GB, sin necesidad de GPU dedicada ni servicios en la nube, lo que encaja en herramientas de dictado o notas de voz.
- Verificación de nombres propios tras una transcripción principal: ZenVoice usa este modelo en su función "Listen again for names", que comprueba posibles correcciones del diccionario contra la grabación original después de que un modelo Parakeet principal haya transcrito el audio, mejorando la precisión de nombres sin añadir falsos positivos.
- Keyword spotting en dispositivos con recursos limitados: las puntuaciones CTC a nivel de frame permiten a una aplicación anfitriona detectar términos de un vocabulario custom sobre el flujo de audio, con un artefacto de solo 158,6 MB.
- Subtitulado y transcripción por lotes en inglés: con un RTFx de 185,2× en Apple M5, el modelo puede procesar grandes volúmenes de audio (por ejemplo, 3 h 13 min en unos 63 segundos de cómputo efectivo) en pipelines locales.
- Prototipado de ASR en entornos sin CUDA: al ser GGUF y ejecutarse con parakeet.cpp, sirve para validar flujos de transcripción en máquinas Apple antes de escalar a soluciones con GPU NVIDIA.
- Alineación forzada y anotación de corpus: la salida de log-probabilidades por frame facilita tareas de alineación entre audio y transcripción en proyectos de investigación lingüística en inglés.
- Filtrado de vocabulario en asistentes de voz: la comprobación de términos permite descartar o confirmar nombres detectados antes de pasarlos a un sistema posterior de diálogo.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en la model card, sobre el subconjunto contextual de Earnings22 (772 clips, 11.579,52 segundos de audio, aproximadamente 3 h 13 min), con decodificación CTC codiciosa, cuantización Q8_0, normalización de texto Whisper en inglés y sin vocabulary boosting. Ejecución única en un Apple M5 con 24 GB usando parakeet.cpp v0.5.0 con Metal.

| Métrica | Resultado |
|---|---|
| WER de corpus | 17,53 % |
| RTFx | 185,2× tiempo real |
| Recall de términos anotados en la transcripción CTC | 34,41 % (447/1.299) |
| Tiempo mediano por clip nominal de 15 s | 76,7 ms |
| Percentil 95 de tiempo por clip | 116,7 ms |

Evaluación separada de comprobación de diccionario de ZenVoice sobre 464 clips sintéticos:

| Pipeline | Nombres correctos | Adiciones incorrectas del diccionario |
|---|---|---|
| Parakeet Ultra + reparación de texto existente | 180/240 | 0 |
| Mismo pipeline + este checker Q8_0 | 193/240 | 0 |

El WER se calcula con normalización de texto Whisper en inglés y errores totales divididos por palabras de referencia totales. El RTFx excluye carga del modelo, un warmup, decodificación de audio y scoring. El recall de términos mide coincidencias exactas de frases normalizadas para términos anotados presentes en cada referencia, sin boosting contextual ni la reparación de diccionario de ZenVoice. Estos resultados son específicos de este subconjunto, decodificador, normalización y dispositivo, y no constituyen un benchmark del corpus completo de Earnings22 (119 horas) ni una comparación controlada con los resultados Core ML de FluidInference.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto ocupa 158,6 MB en disco; al ser un modelo de 109 M de parámetros en Q8_0, la huella en memoria es del orden de cientos de MB, aunque la model card no desglosa el uso exacto de memoria en ejecución.
- GPU recomendadas: Apple Silicon con Metal (la evaluación se hizo en un Apple M5 con 24 GB); no se documentan requisitos para GPU NVIDIA ni AMD en la información disponible.
- Cabe en GPU de consumo: sí, por tamaño; la model card solo valida el camino Apple Silicon con Metal.
- Opciones de despliegue: parakeet.cpp v0.5.0 (motor específico para este formato); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no están orientados a este tipo de modelo ASR.
- Latencia y throughput: RTFx de 185,2×, mediana de 76,7 ms y percentil 95 de 116,7 ms por clip nominal de 15 s en Apple M5 con Metal.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parakeet-CTC-110M-GGUF (esta ficha) | 109,3 M | audio 16 kHz, salida CTC a 80 ms | WER 17,53 % en Earnings22 contextual (772 clips); RTFx 185,2× en M5 | CC BY 4.0 | GGUF en Hugging Face |
| nvidia/parakeet-tdt_ctc-110m (modelo base) | 109,3 M | audio 16 kHz, cabezas CTC y TDT | no disponible en la información proporcionada | no disponible en la información proporcionada | Hugging Face (NVIDIA) |
| Resultados Core ML de FluidInference | no disponible | no disponible | la model card indica que no es una comparación controlada | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas ASR de otros autores (por ejemplo, variantes de Whisper) en parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües en esta conversión.
- El WER de 17,53 % corresponde a un subconjunto contextual de Earnings22 (772 clips) y no al corpus completo de 119 horas; no debe extrapolarse sin cautela.
- El recall de términos anotados es del 34,41 % sin boosting contextual, por lo que la verificación de vocabulario personalizado requiere lógica adicional en la aplicación anfitriona.
- Los resultados de rendimiento son específicos de un Apple M5 con 24 GB, parakeet.cpp v0.5.0, Metal, decodificación codiciosa y normalización Whisper; otros dispositivos o configuraciones pueden variar.
- La conversión elimina la ruta TDT, de modo que no reproduce el comportamiento del modelo original híbrido; no es un reemplazo funcional completo de `nvidia/parakeet-tdt_ctc-110m`.
- La model card advierte de una discrepancia en la metadata de NVIDIA sobre Common Voice (8.0 frente a 7.0) que no se resuelve.
- Riesgo de alucinación y errores en audio con ruido, acentos no estándar o vocabulario técnico no representado en el entrenamiento; no se documentan sesgos específicos en la información disponible.
- Licencia CC BY 4.0: permite uso comercial con atribución; deben respetarse las condiciones de atribución a BuilderHelm y a NVIDIA.
- El modelo no incorpora tool calling, agentes ni razonamiento multi-paso; su uso está acotado a ASR y verificación de términos.
- La información disponible no detalla el uso exacto de memoria en ejecución ni el comportamiento en GPU no Apple.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuilderHelm/Parakeet-CTC-110M-GGUF
- Modelo base en Hugging Face: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Metadata del modelo base (revisión fijada): https://huggingface.co/nvidia/parakeet-tdt_ctc-110m/blob/431a349f3051ab85c22b9b7a2741b5fe77065665/README.md
- Benchmark reproducible: https://huggingface.co/BuilderHelm/Parakeet-CTC-110M-GGUF/blob/b3db7c2b2150bd97ebec2874f85577957ae55a5d/BENCHMARK.md
- Resultado de benchmark en formato legible por máquina: https://huggingface.co/BuilderHelm/Parakeet-CTC-110M-GGUF/blob/main/benchmark_earnings22.json
- Motor parakeet.cpp v0.5.0: https://github.com/mudler/parakeet.cpp/tree/v0.5.0
- Perfil de BuilderHelm en Hugging Face: https://huggingface.co/BuilderHelm
- ZenVoice (sitio del autor): https://getzenvoice.com
- Conjunto de evaluación Earnings22 contextual: https://huggingface.co/datasets/argmaxinc/contextual-earnings22
