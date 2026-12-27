# GoodnotesLtd/multispeaker-meeting-transcription-en-0.7b-coreml

## Resumen

Multispeaker meeting transcription es un modelo de reconocimiento automático del habla (ASR) desarrollado por Goodnotes, derivado de Pandemonium (BUT Speech@FIT), a su vez derivado de Parakeet-TDT-0.6b-v3 de NVIDIA. Está diseñado para transcribir grabaciones de reuniones o llamadas ya finalizadas, separando las palabras de cada hablante incluso cuando varias personas hablan a la vez. Funciona exclusivamente en Apple Silicon (macOS 15 o posterior) porque está empaquetado en Core ML con pesos de 8 bits.

El modelo está condicionado por hablante: requiere un diarizador externo que indique quién habla en cada momento, y toma hasta ocho hablantes simultáneos con marcas cada 80 ms. El encoder se ejecuta una vez por hablante con integración cruzada en cuatro puntos. Procesa ventanas de 60 segundos con hasta 10 segundos de contexto adicional a cada lado, y la salida en minúsculas y sin puntuación se refina con un segundo modelo de 3 millones de parámetros que restaura mayúsculas, signos y contracciones.

Su relevancia radica en ser una opción local y privada para transcripción de reuniones en Mac, con soporte de solapamiento vocal y procesamiento de audio largo, sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo TDT (token-and-duration transducer) de Parakeet con integración cruzada entre hablantes en 4 puntos; segundo modelo refinador de 3M de parametros |
| Parametros totales | 0,7B (aproximadamente, según el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de 60 segundos con hasta 10 segundos de contexto adicional por lado |
| Tipos de cuantizacion | Pesos de 8 bits (Core ML) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML (`.mlmodelc`), más `vocab.json`, `word-lists.bin`, `form.bin`/`form.json`, `metadata.json` y `MANIFEST.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TDT de NVIDIA Parakeet-TDT-0.6b-v3, adaptada por BUT Speech@FIT en Pandemonium y finetuneada por Goodnotes. El encoder se divide en cinco partes (`seg0` a `seg4`) y produce una fila de piezas de palabra con marcas temporales por hablante. La condición de hablante entra mediante un tensor de marcas de 0 a 1 cada 80 ms, con hasta ocho hablantes y cuatro capas `joint` donde los hablantes se integran entre sí. Se entrena únicamente el encoder (1064 pasos con 40 minutos de audio por paso, sin tocar la cabeza de texto) y se convierte con coremltools 9.0 y PyTorch 2.9.1 a 8 bits.

Los datos de entrenamiento suman 709 horas reproducidas (con repeticiones), con una composición de AMI (45,4% + 16,5%), Earnings-21 (25,0%), VoxPopuli (8,5%) y NOTSOFAR-1 (4,6%). Los objetivos de texto son transcripciones humanas para AMI y NOTSOFAR-1, y salidas de Parakeet-TDT-0.6b-v3 para Earnings-21 y VoxPopuli. Se aplican aumentos de datos (simulación de línea telefónica en un 30% de ventanas, códec Opus en un 20%). Las marcas de hablante proceden mayoritariamente de Nemotron-3-Diarization. El refinador de 3M de parámetros se entrena con unas 42 horas adicionales (23% de Earnings-21) y almacena una tabla del cabeceado de texto del modelo grande.

## Capacidades

- Transcripción de voz a texto para grabaciones de reuniones y llamadas en inglés.
- Separación por hablante con hasta ocho voces y manejo de solapamiento vocal.
- Entrada condicionada por marcas de diarización de un diarizador externo.
- Procesamiento de audio largo mediante ventanas de 60 segundos con contexto adicional.
- Salida raw en minúsculas y sin puntuación, que se refina con un modelo secundario que restaura mayúsculas, comas, puntos, signos de interrogación y contracciones.
- Búsqueda de palabras mediante lista de palabras y bigramas (`word-lists.bin`) para beam search; opcionalmente se puede decodificar por pieza de palabra.
- Entrada de audio mono a 16 kHz.

## Casos de uso

- Transcripción local de reuniones grabadas en Mac: el modelo procesa el archivo completo y entrega un texto separado por orador, sin enviar audio a la nube.
- Actas de llamadas comerciales: al separar las intervenciones de hasta ocho participantes, se pueden generar resúmenes por hablante y atribuir decisiones o acciones a cada persona.
- Búsqueda y archivo de contenido hablado: el texto resultante sirve como índice para buscar términos en reuniones previas, con marcas temporales por pieza de palabra.
- Procesamiento de audio de entrevistas o earnings calls en inglés: aprovecha los datos de Earnings-21 y VoxPopuli del entrenamiento y las ventanas de 60 segundos con contexto para grabaciones largas.
- Aplicaciones de privacidad y cumplimiento: al ejecutarse íntegramente en Core ML sobre Apple silicon, evita el envío de audio confidencial fuera del dispositivo.
- Punto de partida para pipelines de diarización ASR: el modelo acepta marcas de un diarizador externo (por ejemplo, Nemotron-3-Diarization) y puede combinarse con ese sistema para crear un pipeline de atribución de voces a texto.
- Investigación en ASR multihablante: sus pesos Core ML y las listas de palabras permiten experimentar con decodificación beam search y refinado de puntuación en entornos Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,8 GB con pesos de 8 bits; el modelo pesa aproximadamente 0,7B parámetros y debe caber en la memoria unificada de un Mac con Apple silicon.
- GPU recomendadas: Apple silicon (M1/M2/M3/M4 o posteriores) con macOS 15 o posterior; no se indica compatibilidad con GPUs NVIDIA o AMD.
- Cabe en consumer GPU Apple: sí, en la línea Apple M de consumo, aunque no se especifica la cantidad mínima de memoria unificada.
- Opciones de despliegue: `coreml` (Core ML) exclusivamente; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el modelo está pensado para grabaciones ya finalizadas, no para transcripción en vivo.
- Requisitos adicionales: audio mono a 16 kHz, un diarizador externo que genere las marcas de hablante y un programa que corte ventanas, realice la búsqueda de palabras y aplique el refinador de puntuación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|---|
| Goodnotes multispeaker meeting transcription en 0.7B Core ML | 0,7B | Ventanas de 60 s + 10 s por lado | Inglés | CC BY 4.0 | Core ML (macOS 15+) | Multi-hablante condicionado, solapamiento vocal, refinador de puntuación |
| BUT-FIT/Pandemonium | no disponible | no disponible | no disponible | no disponible | PyTorch | Modelo base del que deriva este finetune |
| NVIDIA Parakeet-TDT-0.6b-v3 | 0,6B | no disponible | no disponible | no disponible | PyTorch / NeMo | Modelo base de Pandemonium y generador de objetivos de texto |

Los datos de los modelos comparables no están disponibles en la información proporcionada; la comparacja se limita a su relación genealógica.

## Limitaciones y advertencias

- Uso previsto solo para grabaciones finalizadas, no para transcripción en tiempo real.
- Requiere un diarizador externo: el modelo no detecta hablantes por sí mismo.
- Solo inglés; no hay soporte multilingüe.
- La salida raw está en minúsculas y sin puntuación; el refinador de puntuación es un componente aparte que debe integrarse.
- Necesita macOS 15 o posterior y Apple silicon; no se puede ejecutar en Linux, Windows ni GPUs no Apple.
- Las marcas de hablante usadas en entrenamiento provienen de diarizadores automáticos (principalmente Nemotron-3-Diarization), no de anotaciones humanas, lo que puede introducir sesgos en la detección de turnos.
- Licencia CC BY 4.0: permite uso comercial con atribución; revisar `LICENSES.md` del repositorio para las condiciones completas.
- BUT Speech@FIT y NVIDIA no han revisado ni respaldado este modelo derivado.
- Riesgo de alucinación y errores en nombres propios, números y solapamientos difíciles no cuantificado, ya que no se publican benchmarks.
- El repositorio no incluye el programa de inferencia completo: el usuario debe implementar el corte de ventanas, la búsqueda de palabras, la puntuación y la conversión de números en palabras a dígitos.
- Datos de entrenamiento limitados y sesgados hacia reuniones (AMI), llamadas de resultados (Earnings-21) y parlamentos europeos (VoxPopuli); el rendimiento en otros dominios no está garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/GoodnotesLtd/multispeaker-meeting-transcription-en-0.7b-coreml
- Modelo base Pandemonium: https://huggingface.co/BUT-FIT/Pandemonium
- Parakeet-TDT-0.6b-v3 de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Nemotron-3-Diarization: https://huggingface.co/nvidia/Nemotron-3-Diarization
- AMI Meeting Corpus: https://groups.inf.ed.ac.uk/ami/corpus/
- NOTSOFAR-1: https://github.com/microsoft/NOTSOFAR1-Challenge
- Earnings-21: https://github.com/revdotcom/speech-datasets/tree/main/earnings21
- VoxPopuli: https://github.com/facebookresearch/voxpopuli
- SCOWL: http://wordlist.aspell.net/
- Licencias del repositorio: https://huggingface.co/GoodnotesLtd/multispeaker-meeting-transcription-en-0.7b-coreml/blob/main/LICENSES.md
