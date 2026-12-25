# abishek-aiml/ada-stt-tamil-base

## Resumen

ADA-STT Tamil v0.1 es un modelo de reconocimiento automático del habla (ASR) para tamil desarrollado por el usuario abishek-aiml. Se trata de un ajuste fino del modelo Whisper base de OpenAI (74 millones de parámetros), convertido al formato CTranslate2 y cuantizado en int8 para su ejecución eficiente en CPU sin necesidad de GPU ni conexión a Internet. El repositorio ocupa 0,1 GB y el paquete cuantizado en int8 pesa 78 MB.

El modelo se entrena con 354 horas de audio abierto en tamil procedente de 766 hablantes distintos, combinando corpus de Common Voice, AI4Bharat Kathbath e IISc-MILE, y se comprueba sobre FLEURS. Su propuesta principal es ofrecer una precisión sustancialmente superior a la de los modelos Whisper estándar en tamil manteniendo un coste computacional bajo: según los datos del autor, alcanza un CER del 3 al 7 % en conjuntos de prueba con hablantes no vistos, por delante incluso de Whisper large-v3 (1.550 millones de parámetros), y procesa audio a una velocidad 7 veces superior al tiempo real con 4 hilos de CPU.

El modelo destaca por su enfoque práctico de despliegue local (librería `ada-speech`, integración con faster-whisper y CTranslate2) y por incluir datos de entrenamiento con audio telefónico simulado y ruido, lo que lo hace adecuado para aplicaciones de transcripción en entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base), convertido a CTranslate2 |
| Parámetros totales | 74 millones (modelo base); 1.550 millones en la comparativa large-v3 |
| Parámetros activos | no disponible |
| Longitud de contexto | No especificada en la ficha; ventanas de audio de 30 s en Whisper base, recomendación de fragmentos de 15 s o menos |
| Tipos de cuantización | Int8 (CTranslate2) |
| Idiomas soportados | Tamil (ta) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (modelo basado en Whisper) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper base de OpenAI, un modelo de tipo encoder-decoder con mecanismo de atención estándar, orientado a tareas de transcripción de voz. La adaptación al tamil se realizó mediante ajuste fino y posterior conversión con CTranslate2 para aprovechar las optimizaciones de cómputo en CPU y la cuantización int8.

El entrenamiento utilizó 354 horas de habla tamil de código abierto procedentes de 766 hablantes, con datos de Mozilla Common Voice Tamil (CC0), AI4Bharat Kathbath (CC BY 4.0), IISc-MILE Tamil ASR (OpenSLR 127, CC BY 2.0) y 22.000 clips de inglés de LibriSpeech train-clean-100 (CC BY 4.0). Durante el entrenamiento, el 30 % de los clips se transformaron en audio de calidad telefónica y otro 30 % recibieron ruido de fondo, lo que introduce robustez ante canales de voz degradados. No se emplean conjuntos de prueba ni hablantes de test en el entrenamiento, y los checkpoints se seleccionaron únicamente con el conjunto de desarrollo. No se menciona el uso de RLHF ni de DPO.

## Capacidades

- Transcripción de voz a texto en tamil.
- Procesamiento de audio telefónico y con ruido (hasta 10-15 dB de ruido de fondo, canal de 8 kHz).
- Funcionamiento en CPU sin GPU y sin conexión a Internet.
- Integración con `ada-speech` y con faster-whisper (`BatchedInferencePipeline`, `WhisperModel`).
- Detección de actividad de voz mediante el pipeline batcheado de faster-whisper.
- Manejo de clips de audio sin voz: el 0 % de clips de silencio o ruido puro producen texto.
- Fragmentos largos mediante ventanas de 15 segundos o menos.

## Casos de uso

- Transcripción local en portátil: con un modelo de 78 MB en int8 y 4 hilos de CPU, permite transcribir grabaciones en tamil sin conexión, útil para periodistas, investigadores de campo o entornos con conectividad limitada.
- Atención al cliente telefónica: el entrenamiento con audio de canal telefónico simulado y la ausencia de falsos positivos en silencio lo hacen adecuado para sistemas de transcripción de llamadas en centros de contacto.
- Generación de subtítulos en tamil para contenido hablado: los datos de FLEURS y Kathbath indican un CER bajo en clips de voz leída, aplicable a documentales, vídeos educativos o archivos de audio.
- Investigación lingüística y etnográfica: al ejecutarse en CPU y sin red, permite procesar entrevistas y corpus orales en tamil en estaciones de trabajo modestas.
- Sistemas de accesibilidad: transcripción en tiempo real de audio en tamil para personas con discapacidad auditiva en dispositivos de bajo coste.
- Creación de datasets etiquetados: al ser MIT, puede integrarse en pipelines de etiquetado automático de audio en tamil.
- Integración en aplicaciones móviles/embebidas: la cuantización int8 y el tamaño reducido (78 MB) permiten su uso en entornos con memoria limitada.

## Benchmarks y rendimiento

Los datos publicados por el autor miden CER (%) en distintos conjuntos de prueba (menor es mejor), con CPU de portátil, int8, beam 5 y VAD activado:

| Conjunto de prueba | ADA-STT v0.1 (74M) | Whisper large-v3 (1.55B) | Whisper large-v3-turbo (809M) | Whisper small (244M) | Whisper base (74M) |
|---|---|---|---|---|---|
| Common Voice ta | **7.05** | 10.98 | 17.30 | 17.62 | 27.96 |
| Kathbath, hablantes no vistos | **5.12** | 11.33 | 15.92 | 19.05 | 32.02 |
| Kathbath, hablantes conocidos | **4.47** | 11.04 | 15.82 | 18.51 | 31.51 |
| IISc-MILE, hablantes no vistos | **4.54** | 13.79 | 16.58 | 19.66 | 30.62 |
| IISc-MILE, hablantes conocidos | **3.13** | 11.47 | 16.03 | 18.99 | 28.06 |
| FLEURS ta, clips sin dígitos | **10.68** | 16.07 | 28.56 | 27.49 | 44.93 |
| Kathbath, telefonía | **6.53** | 13.00 | 18.32 | 20.86 | 35.86 |
| Kathbath, ruido 10 dB | **7.52** | 14.19 | 19.91 | 24.24 | 39.37 |
| Kathbath, telefonía + ruido | **7.18** | 13.99 | 19.64 | 23.40 | 39.08 |
| IISc-MILE, telefonía | **4.82** | 14.52 | 16.14 | 20.22 | 31.54 |

Según el autor, los clips de silencio y ruido sin habla producen texto en el 0 % de los casos. El factor de tiempo real (RTF) es de 0,13 en CPU de portátil con 4 hilos en int8 (5 segundos de audio en aproximadamente 0,65 segundos), frente a RTF 1,65 de Whisper large-v3 en el mismo hardware. En una grabación de 3 minutos el CER es del 4,1 %.

## Requisitos de hardware

- Memoria RAM: 256 MB según la ficha para la ejecución en int8.
- Disco: 78 MB para el modelo cuantizado en int8.
- CPU: funciona completamente en CPU; se reportan resultados con 4 hilos.
- GPU: el modelo está orientado a CPU y no requiere GPU; no se proporcionan datos de rendimiento en GPU.
- Cabe en cualquier portátil de consumo y en dispositivos con recursos limitados.
- Opciones de despliegue: `ada-speech` (`ada-stt`), faster-whisper (`WhisperModel` y `BatchedInferencePipeline`) y CTranslate2.
- Latencia: RTF 0,13 en CPU de 4 hilos, int8 (5 s de audio en unos 0,65 s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | CER en tamil (mejor dato publicado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADA-STT Tamil v0.1 | 74M | Ventanas Whisper de 30 s; se recomienda 15 s | 3,13 % (IISc-MILE, hablantes conocidos) | MIT | Hugging Face, CTranslate2 |
| Whisper large-v3 | 1.55B | Ventana de 30 s | 10,98 % (Common Voice ta) | MIT | OpenAI / Hugging Face |
| Whisper large-v3-turbo | 809M | Ventana de 30 s | 15,82 % (Kathbath, hablantes conocidos) | MIT | OpenAI / Hugging Face |
| Whisper small | 244M | Ventana de 30 s | 17,62 % (Common Voice ta) | MIT | OpenAI / Hugging Face |
| Whisper base | 74M | Ventana de 30 s | 27,96 % (Common Voice ta) | MIT | OpenAI / Hugging Face |

Nota: los CER de la tabla corresponden a distintos conjuntos de prueba según el modelo; la comparativa directa está disponible en la tabla de benchmarks del autor.

## Limitaciones y advertencias

- Los números se transcriben como palabras en tamil (por ejemplo, இருபத்தி நான்கு en lugar de 24) y no se generan signos de puntuación.
- Entrenado con habla leída; no se ha probado en llamadas reales, solapamiento de voces ni dialectos marcados. Los resultados en telefonía y ruido son simulados.
- No se ha probado con frases que mezclan tamil e inglés.
- Audio largo: funciona con fragmentos de 15 segundos o menos; probado en grabaciones de pocos minutos, no de horas.
- Con ventanas estándar de 30 s el modelo tiende a omitir frases completas, según la ficha del autor.
- El modelo es solo para tamil; para inglés se debe usar el Whisper base original, más adecuado para esa lengua.
- No se han publicado datos de sesgos específicos; al tratarse de un ajuste de Whisper, puede heredar sesgos del modelo base.
- La licencia MIT permite uso comercial, pero el autor pide atribución a los datos de entrenamiento (Common Voice, Kathbath, IISc-MILE, LibriSpeech, FLEURS).

## Enlaces

- [Hugging Face: abishek-aiml/ada-stt-tamil-base](https://huggingface.co/abishek-aiml/ada-stt-tamil-base)
- Artículo sobre IISc-MILE: [arXiv:2207.13331](https://arxiv.org/abs/2207.13331) y [arXiv:2207.13333](https://arxiv.org/abs/2207.13333)
- AI4Bharat IndicSUPERB (Kathbath): Javed et al., AAAI 2023
