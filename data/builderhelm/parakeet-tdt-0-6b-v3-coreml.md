# BuilderHelm/Parakeet-TDT-0.6B-V3-CoreML

## Resumen

Parakeet-TDT-0.6B-V3-CoreML es la conversión a Core ML del modelo de reconocimiento automático del habla NVIDIA Parakeet TDT 0.6B v3, publicada por BuilderHelm. El modelo original emplea una arquitectura TDT (Token-and-Duration Transducer) con encoder Conformer, predictor LSTM y una red joint que emite simultáneamente logits de token y de duración. Esta versión traduce ese checkpoint a paquetes Core ML en FP16 sin reentrenamiento adicional, con el objetivo de ejecutar ASR multilingüe completamente en local sobre Apple Silicon.

La relevancia de esta conversión radica en que permite inferencia offline en dispositivos Apple (Macs con M1 o superior y iPhone con iOS 18 o posterior) sin depender de servicios en la nube ni enviar audio a terceros. El bundle pesa aproximadamente 1,27 GB y se divide en preprocesador FP32, dos etapas de encoder FP16, predictor y joint, con soporte para ventanas de 15 y 30 segundos que comparten constantes.

Cubre 25 idiomas europeos, entre ellos español, inglés, alemán, francés, italiano, portugués, neerlandés, polaco, rumano, sueco y ucraniano. Está pensado para integración vía el SDK Swift BuilderHelmAudio 0.2.0 o superior, y mantiene la licencia CC BY 4.0 del modelo base de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer) con encoder Conformer, predictor LSTM y red joint; convertida a Core ML |
| Parametros totales | 0,6B (aproximadamente 600 millones, segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de audio de 15 y 30 segundos; procesamiento por bloques de hasta 480.001 muestras para grabaciones largas |
| Tipos de cuantizacion | FP16 en encoder, predictor y joint; FP32 en frontend y interfaces de punto flotante |
| Idiomas soportados | bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, ru, sk, sl, sv, uk (25 idiomas) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML (.mlpackage), con vocab.json y config.json; bundle de aproximadamente 1,27 GB |

## Arquitectura y entrenamiento

El modelo base es un transductor TDT de NVIDIA: un encoder Conformer que procesa características log-mel, un predictor LSTM de dos capas y 640 unidades, y una red joint que produce 8.193 logits de token y cinco logits de duración. La conversión a Core ML preserva la matemática y los pesos originales en FP16, mientras que el preprocesador y las interfaces de punto flotante se mantienen en FP32. El encoder se particiona en dos programas secuenciales (Encoder y EncoderTail) por debajo de 1 GB cada uno, y las etapas corta y larga comparten constantes, lo que limita el incremento de tamaño al 3,3% al añadir la función de ventana larga.

No hay entrenamiento adicional en esta conversión. El frontend FP32 extrae como máximo 401 tramas log-mel crudas por predicción DFT y normaliza la ventana completa de 15 o 30 segundos; la preénfasis se evalúa en FP32 en tiempo de ejecución. El SDK descarga un commit fijado, verifica hashes SHA-256, compila los paquetes portables y reutiliza la caché. Para grabaciones largas, el audio se lee en bloques acotados, las ventanas conservan contexto derecho, se prefieren cortes en pausas silenciosas y se unen donde las secuencias de tokens solapadas coinciden; el estado del predictor se reinicia por ventana.

## Capacidades

- Reconocimiento automático del habla multilingüe en 25 idiomas europeos, incluido el español.
- Transcripción offline en dispositivo, sin envío de audio a servidores externos.
- Procesamiento de grabaciones largas sin límite fijo de duración mediante ventanas solapadas y fusión de tokens.
- Soporte de dos ventanas de audio (15 y 30 segundos) con selección automática según la duración de la solicitud.
- Ejecución sobre Apple Neural Engine en Macs con M1 o superior y iPhone con iOS 18 o posterior.
- Integración mediante SDK Swift (BuilderHelmAudio 0.2.0 o superior) con API asíncrona y cancelación cooperativa.
- No incluye resultados parciales en vivo, CTC, keyword spotting, timestamps alineados por palabra o segmento, subtítulos ni etiquetado de hablantes. `ctcTranscript` es nulo y `tokens` está vacío para V3.

## Casos de uso

- Transcripción de reuniones y notas de voz en macOS: el SDK procesa archivos de audio completos en bloques acotados y fusiona ventanas solapadas, lo que permite transcribir reuniones de una hora o más sin conexión y sin salir del dispositivo.
- Dictado por voz en aplicaciones iOS: con soporte para iOS 18 y ejecución en el Neural Engine, se puede integrar un campo de dictado que resamplea la entrada a 16 kHz mono y devuelve texto sin enviar audio a la nube.
- Subtitulado offline de archivos multimedia en 25 idiomas: aunque el modelo no genera timestamps alineados, sirve para producir transcripciones por idioma que luego se alinean externamente con herramientas de forced alignment.
- Anonimización y análisis de grabaciones sensibles (sanidad, legal, RRHH): al ejecutarse localmente y no retener audio ni transcripciones fuera del dispositivo, encaja en flujos con requisitos estrictos de privacidad.
- Investigación en ASR multilingüe: permite comparar el rendimiento FP16 en Core ML frente a la referencia FP32 de NVIDIA en CPU, con WER medidos de 14,46% frente a 14,52% en el conjunto reservado multilingüe de 200 archivos.
- Aplicaciones de accesibilidad: transcripción de voz a texto en tiempo casi real para personas con dificultades auditivas, ejecutada en el propio dispositivo sin coste de API.
- Preprocesado de corpus de audio para entrenamiento de otros modelos: transcripción masiva local de grabaciones en varios idiomas europeos antes de su anotación o filtrado.

## Benchmarks y rendimiento

| Evaluacion | Archivos | WER NVIDIA CPU FP32 nativo | WER SDK FP16 |
|---|---:|---:|---:|
| Discurso multilingue reservado | 200 | 14,52% | 14,46% |
| Confirmacion final multilingue separada | 75 | 13,44% | 13,21% |

La model card no incluye resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ya que se trata de un modelo ASR. Tampoco se publican cifras de latencia o throughput; la validacion fisica se realizo en un Mac con M5 y un iPhone 13, y el rendimiento en otros chips y configuraciones de 8 GB no se ha medido.

## Requisitos de hardware

- Almacenamiento: aproximadamente 1,27 GB para el bundle antes de compresion, mas espacio adicional para la caché compilada de Core ML.
- Memoria: no se especifica VRAM ni RAM minima; el modelo se ejecuta en Apple Silicon con Neural Engine, y el rendimiento en configuraciones de 8 GB no esta medido.
- Hardware validado: Mac con chip M5 y iPhone 13. La model card indica compatibilidad con Macs M1 o superior en macOS 15+ e iOS 18+.
- Despliegue: SDK Swift BuilderHelmAudio 0.2.0 o superior, con API `SpeechRecognizer.load(.parakeetTdtV3)` y `transcribe(file:)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a Core ML.
- Latencia y throughput: no disponibles en la informacion proporcionada. El primer uso de una funcion de ventana puede incurrir en coste de preparacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Parakeet-TDT-0.6B-V3-CoreML (esta ficha) | 0,6B | ventanas de 15 y 30 s | 25 idiomas europeos | CC BY 4.0 | Core ML FP16 |
| nvidia/parakeet-tdt-0.6b-v3 (base) | 0,6B | ventanas de audio equivalentes | 25 idiomas europeos | CC BY 4.0 | checkpoint NeMo |
| Whisper large-v3 | aproximadamente 1,55B | ventana de 30 s | multilingue amplio | MIT | safetensors, GGUF, Core ML via conversiones |

La comparacion con Whisper large-v3 se ofrece como referencia de categoria, pero no se dispone de WER comparativos en la informacion proporcionada. No se han publicado datos de benchmarks frente a alternativas en la model card.

## Limitaciones y advertencias

- Solo cubre 25 idiomas europeos; no soporta idiomas fuera de esa lista.
- No ofrece resultados parciales en vivo, CTC, keyword spotting, timestamps alineados por palabra o segmento, subtítulos ni etiquetado de hablantes.
- El rendimiento en chips distintos del M5 y en configuraciones de 8 GB no esta medido, por lo que no puede garantizarse en hardware no validado.
- La cancelacion es cooperativa: las llamadas sincronas activas a Core ML pueden finalizar antes de que la cancelacion retorne.
- El estado del predictor se reinicia por ventana; el experimento de arrastre de estado no se incluye en la version publicada.
- Las ventanas con audio variable dentro de una ventana parcialmente en blanco pueden requerir hasta cuatro reintentos con ventana corta, lo que afecta a la latencia en esos casos.
- Licencia CC BY 4.0: permite uso comercial con atribucion; debe citarse adecuadamente al autor original NVIDIA y la conversion de BuilderHelm.
- Riesgo de alusiones y errores en audio con ruido, solapamiento de hablantes o acentos no representados en los conjuntos de evaluacion; el WER medido ronda el 13-14% en los conjuntos multilingues reportados.

## Enlaces

- Hugging Face: https://huggingface.co/BuilderHelm/Parakeet-TDT-0.6B-V3-CoreML
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio del SDK: https://github.com/BuilderHelm/BuilderHelmAudio
- Perfil del autor: https://huggingface.co/BuilderHelm
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Producto ZenVoice: https://getzenvoice.com
- Descarga ZenVoice para Mac: https://getzenvoice.com/download
