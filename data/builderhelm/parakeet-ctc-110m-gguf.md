# BuilderHelm/Parakeet-CTC-110M-GGUF

## Resumen

Parakeet-CTC-110M-GGUF es una conversión a formato GGUF (cuantización Q8_0) del modelo de reconocimiento automático del habla nvidia/parakeet-tdt_ctc-110m, desarrollado originalmente por NVIDIA en colaboración con Suno.ai. La conversión la mantiene BuilderHelm y conserva únicamente la ruta CTC del modelo híbrido original: el encoder FastConformer compartido y la cabeza CTC, eliminando la red de predicción TDT y la red conjunta. El resultado es un artefacto de 158,6 MB pensado para transcripción local en inglés y detección de palabras clave sobre parakeet.cpp.

El modelo resuelve dos problemas concretos: transcripción greedy de audio en inglés a 16 kHz mono y verificación de vocabulario personalizado mediante puntuaciones CTC a nivel de frame con un paso de 80 ms. Su relevancia actual radica en que permite ejecutar ASR en dispositivos de consumo (se documenta su uso en Apple Silicon con Metal) sin depender de servicios en la nube, con un rendimiento de 185,2 veces tiempo real en el benchmark declarado por el autor.

La arquitectura subyacente es un encoder FastConformer con una cabeza CTC de 1.024 piezas de vocabulario más el token blank. El modelo no añade entrenamiento respecto al original: hereda los datos públicos de NVIDIA (LibriSpeech, Fisher, Common Voice, National Speech Corpus Part 1, VCTK, VoxPopuli, Europarl y Multilingual LibriSpeech) y se distribuye bajo licencia CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + cabeza CTC; el modelo original es híbrido CTC/TDT, esta conversión conserva solo la ruta CTC |
| Parametros totales | 109.326.305 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz mono PCM; paso de frames de 80 ms) |
| Tipos de cuantizacion | Q8_0 (única incluida en el repo) |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (un único archivo de 158.614.144 bytes, aprox. 151,3 MiB) |

## Arquitectura y entrenamiento

El modelo original es un sistema ASR híbrido con un encoder FastConformer compartido y dos cabezas de decodificación: CTC y TDT (Token-and-Duration Transducer). Esta conversión descarta la red de predicción y la red conjunta del TDT y retiene el encoder y la cabeza CTC, cuyos pesos lineales soportados se cuantizan a Q8_0. La cabeza CTC proyecta sobre un vocabulario de 1.024 piezas más el token blank, con tokenizador SentencePiece almacenado en la configuración. La entrada es audio PCM mono a 16 kHz y la salida puede ser una transcripción CTC o log-probabilidades a nivel de frame con stride de 80 ms.

La conversión no introduce entrenamiento adicional. Los datos de entrenamiento son los del modelo de NVIDIA: LibriSpeech, Fisher, Common Voice, National Speech Corpus Part 1, VCTK, VoxPopuli, Europarl y Multilingual LibriSpeech, más un subconjunto privado que NVIDIA no detalla. El autor de la conversión señala una discrepancia en los metadatos de NVIDIA entre Common Voice 8.0 (metadatos) y 7.0 (texto en prosa), sin resolverla. No se documenta RLHF, DPO ni ajuste posterior; el valor añadido técnico de esta versión es la cuantización Q8_0 y la integración con parakeet.cpp v0.5.0 con soporte Metal.

## Capacidades

- Transcripción de voz en inglés mediante decodificación CTC greedy sobre audio PCM mono a 16 kHz.
- Detección y verificación de palabras clave (keyword spotting) mediante puntuaciones CTC a nivel de frame, útil para vocabularios personalizados y lógica de alineación.
- Salida de log-probabilidades por frame con stride de 80 ms, lo que permite comprobaciones posteriores de términos concretos contra la grabación.
- Integración en pipelines de reparación de diccionario: el autor lo usa en ZenVoice para la función "Listen again for names", que valida correcciones del diccionario contra el audio tras la transcripción principal.
- Ejecución local en dispositivos de consumo, con soporte documentado en Apple Silicon mediante Metal a través de parakeet.cpp.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio de entrada más allá del ASR ni modo thinking; es un modelo puramente de reconocimiento del habla.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Transcripción local en escritorio: ejecutar parakeet.cpp con el GGUF Q8_0 para dictado o notas de voz en un Mac con Apple Silicon, aprovechando el rendimiento de 185,2 veces tiempo real medido en un M5 con 24 GB.
- Verificación de nombres propios en transcripciones: usar las puntuaciones CTC por frame para comprobar si un término del diccionario del usuario aparece realmente en el audio, como hace ZenVoice con su función de revisión de nombres.
- Detección de palabras clave en audio en tiempo real: consumir los log-probabilidades por frame para activar comandos o alertas cuando se pronuncia un término concreto, sin necesidad de un decoder completo.
- Subtitulado por lotes en inglés: procesar archivos de audio de forma offline con decodificación greedy, adecuado para volúmenes moderados dado el throughput medido (mediana de 76,7 ms por clip nominal de 15 s).
- Preprocesado en pipelines de datos: generar transcripciones preliminares o alineaciones a nivel de frame para anotar corpus de audio antes de un paso de revisión humana.
- Aplicaciones de accesibilidad en local: dictado integrado en herramientas de escritorio que requieran privacidad, al no enviar audio a servicios externos.
- Prototipado de ASR embebido: servir como baseline ligero (158,6 MB) para validar arquitecturas FastConformer+CTC antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Resultado |
|---|---|
| Corpus WER en Earnings22 contextual subset (772 clips, 11.579,52 s de audio) | 17,53 % |
| RTFx | 185,2× tiempo real |
| Recall de términos anotados en la transcripción CTC | 34,41 % (447/1.299) |
| Tiempo mediano por clip nominal de 15 s | 76,7 ms |
| Percentil 95 de tiempo por clip | 116,7 ms |

Condiciones del benchmark: una ejecución en Apple M5 con 24 GB de memoria, parakeet.cpp v0.5.0 con Metal, decodificación CTC greedy, sin boosting de vocabulario, normalización de texto inglesa de Whisper y WER calculado como errores totales de palabra divididos entre palabras de referencia totales. El autor advierte que los resultados son específicos de este subconjunto, decoder, normalización y dispositivo, y que no constituyen un benchmark del corpus completo de Earnings22 (119 horas) ni una comparación controlada con los resultados Core ML de FluidInference.

Evaluación sintética separada del pipeline de diccionario de ZenVoice:

| Pipeline | Nombres correctos | Adiciones incorrectas al diccionario |
|---|---|---|
| Parakeet Ultra + reparación de texto existente | 180 / 240 | 0 |
| Mismo pipeline + este checker Q8_0 | 193 / 240 | 0 |

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 158,6 MB; la inferencia requiere memoria adicional para buffers de audio y estado del decoder, no cuantificada en la información disponible.
- GPU recomendadas: no hay una lista oficial; el único dispositivo documentado en el benchmark es un Apple M5 con 24 GB de memoria usando Metal.
- Cabe en GPU de consumo: sí, por tamaño (menos de 200 MB de pesos), aunque no se documentan pruebas en GPUs NVIDIA o AMD concretas.
- Opciones de despliegue: parakeet.cpp v0.5.0 (con backend Metal documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no están orientados a este formato de ASR.
- Latencia y throughput: mediana de 76,7 ms y percentil 95 de 116,7 ms por clip nominal de 15 s; RTFx de 185,2× en el hardware del benchmark. El RTFx excluye carga del modelo, un warmup, decodificación de audio y scoring.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parakeet-CTC-110M-GGUF (este) | 109,3 M | Audio 16 kHz mono, frames de 80 ms | WER 17,53 % en Earnings22 contextual (772 clips) | CC BY 4.0 | GGUF en Hugging Face, parakeet.cpp |
| nvidia/parakeet-tdt_ctc-110m (base) | 109,3 M | Audio 16 kHz mono | No disponible en la información proporcionada | No disponible en la información proporcionada | Pesos originales en Hugging Face |
| Alternativas de ASR en inglés de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables de otros modelos en la información proporcionada; la comparación con el modelo base se limita a la arquitectura (el original incluye la ruta TDT que esta conversión elimina).

## Limitaciones y advertencias

- Solo inglés: el modelo no soporta otros idiomas, lo que limita su uso en entornos multilingües.
- Solo ruta CTC: se ha eliminado el decoder TDT del modelo original, por lo que no se puede esperar la calidad de transcripción del sistema híbrido completo.
- WER elevado en dominios difíciles: 17,53 % en Earnings22, un corpus de llamadas de resultados financieros con vocabulario especializado y ruido; el rendimiento en audio limpio será distinto y no se documenta aquí.
- Recall bajo de términos anotados: 34,41 % sin boosting de vocabulario, lo que limita su uso directo para extracción de entidades o nombres sin pasos adicionales de reparación.
- Riesgo de alucinación y errores de transcripción inherentes a un modelo CTC pequeño; no hay evaluación de sesgos demográficos o acústicos en la información disponible.
- Los benchmarks son declarados por el autor, no verificados de forma independiente, y corresponden a un único dispositivo y configuración.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero debe verificarse la licencia del modelo base de NVIDIA para el uso de los pesos derivados.
- Dependencia de parakeet.cpp v0.5.0: el ecosistema de despliegue es reducido frente a alternativas como Whisper o wav2vec2.
- El repo tiene 242 descargas y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuilderHelm/Parakeet-CTC-110M-GGUF
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Revisión fijada del modelo base: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m/blob/431a349f3051ab85c22b9b7a2741b5fe77065665/README.md
- Benchmark reproducible: https://huggingface.co/BuilderHelm/Parakeet-CTC-110M-GGUF/blob/b3db7c2b2150bd97ebec2874f85577957ae55a5d/BENCHMARK.md
- parakeet.cpp v0.5.0: https://github.com/mudler/parakeet.cpp/tree/v0.5.0
- ZenVoice: https://getzenvoice.com
- Perfil del autor: https://huggingface.co/BuilderHelm
