# FeanorLabs/Kirinki-110M

## Resumen

Kirinki-110M es un modelo de reconocimiento automático del habla (ASR) de 110 millones de parámetros desarrollado por FeanorLabs, orientado a la transcripción en tiempo real en dispositivos Apple y Android. Parte de la arquitectura FastConformer con decodificación TDT/CTC de nvidia/parakeet-tdt_ctc-110m y añade capas de corrección orientadas a dictado: eliminación de disfluencias, gestión de autocorrecciones del hablante e inversión de formato de texto (ITN).

La propuesta diferencial es el despliegue local: el repositorio distribuye pesos en Core ML (con objetivo en el Neural Engine de Apple Silicon), ONNX, NeMo y safetensors, orientados a extensiones de teclado en iOS y macOS y a integraciones en Android. La versión v2 emplea una cuantización STE-QAT con tablas de consulta mixtas lut4/lut6 y capas «exact» en FP16, lo que permite ejecutar el modelo en hardware de móvil manteniendo cifras de WER de un dígito en dominios limpios y de entre el 8 % y el 15 % en dominios ruidosos o conversacionales.

Es relevante ahora porque consolida un modelo ASR pequeño, con licencia permisiva dual (CC-BY-4.0 y Apache-2.0), entrenado específicamente para dictado con ruido de habla natural y no solo para audio de laboratorio, y porque publica artefactos ejecutables nativos en lugar de únicamente pesos de investigación. El repositorio ocupa 1,6 GB y acumula 665 descargas y 40 «likes» desde su creación el 18 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer con cabezal híbrido TDT + CTC (heredada de nvidia/parakeet-tdt_ctc-110m) |
| Parámetros totales | 110 millones |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio por chunk no especificada en la información) |
| Tipos de cuantización | FP16; STE-QAT con mixto lut4-lut6-exact (v2); artefactos Core ML (ANE), ONNX y NeMo |
| Idiomas soportados | inglés (en), con evaluación adicional de inglés de la India (en-IN) |
| Licencia | CC-BY-4.0 y Apache-2.0 (licencia dual declarada como cc-by-4.0-and-apache-2.0) |
| Formato de pesos | Core ML, ONNX, NeMo, safetensors |
| Modelo base | nvidia/parakeet-tdt_ctc-110m y google/electra-small-discriminator |
| Pipeline | automatic-speech-recognition |
| Librería | coreml |
| Tamaño del repositorio | 1,6 GB |
| Fecha de creación | 2026-12-18 |
| Última actualización | 2026-12-29 |

## Arquitectura y entrenamiento

La columna vertebral es un FastConformer de 110 millones de parámetros derivado de nvidia/parakeet-tdt_ctc-110m, que decodifica con dos cabezales complementarios: TDT (Token and Duration Transducer), que modela la duración de los tokens y suele mejorar la puntuación en audio continuo, y CTC, útil para decodificación por lotes y para cuantizar de forma más agresiva. Sobre esa base, FeanorLabs introduce módulos orientados a dictado: eliminación de disfluencias, tratamiento de autocorrecciones del tipo «digo... mejor dicho...» y normalización ITN (fechas, números, unidades). El modelo base secundario, google/electra-small-discriminator, aparece como base de cuantización (etiqueta quantized:google/electra-small-discriminator), lo que apunta a un esquema de entrenamiento con cuantización consciente (QAT) usando el discriminador de ELECTRA-small.

El entrenamiento usa los datasets openslr/librispeech_asr y hf-audio/esb-datasets-test-only-sorted (evaluación de referencia) junto con amaai-lab/DisfluencySpeech y los recursos de dominio de dictado VoiceArena/Dictation_Dataset y VoiceArena/Entity_ASR_Dataset, orientados a entidades y dictados reales. La variante v2 se describe como «NeMo FP16 STE-QAT mixed-lut4-lut6-exact»: cuantización con estimador directo (STE) sobre tablas de búsqueda de 4 y 6 bits combinadas con capas mantenidas en FP16. No se especifica el número de tokens de audio de entrenamiento, la composición exacta del dataset ni la presencia de RLHF/DPO.

## Capacidades

- Transcripción de voz a texto en inglés con decodificación TDT y CTC.
- Eliminación de disfluencias («eh», «mmm») y de falsos arranques.
- Gestión de autocorrecciones del hablante en dictado.
- Normalización ITN: números, fechas, monedas y entidades.
- Reconocimiento de entidades específicas y vocabulario de dictado (Entity ASR).
- Ejecución local en Core ML con destino en el Neural Engine de Apple Silicon.
- Exportación ONNX para integración multiplataforma y en Android.
- Uso como extensión de teclado en iOS y macOS.
- Modo de modelado con `model-index` declarado para evaluación reproducible con métrica WER.
- No dispone de visión, audio general, tool calling ni razonamiento multi-paso: es estrictamente un modelo ASR.

## Casos de uso

- Dictado nativo en iOS y macOS: como extensión de teclado, permite transcribir voz a texto sin salir de la aplicación; el tamaño de 110 M y la integración Core ML con Neural Engine son adecuados para latencia interactiva sin nube.
- Notas de reuniones: el WER declarado de 10,28 % en AMI Meeting Corpus (audio de conversación limpio) indica un comportamiento razonable para transcripción de reuniones con voces múltiples, con la ventaja de que los datos no salen del dispositivo.
- Transcripción de llamadas y atención al cliente: el contexto de dominio limpio (SPGISpeech, 3,05 % de WER) encaja con audio telefónico y de atención telefónica; el modelo puede alimentar pipelines de resumen posteriores.
- Dictado de código: la evaluación en VoiceCodeBench (7,77 % de WER) y las capas de normalización ITN permiten dictar identificadores y símbolos con menos errores de puntuación en entornos de desarrollo.
- Transcripción de podcast y contenido formal: VoxPopuli (4,03 %) y Earnings22 (8,90 %) suponen rendimientos adecuados con audio amplificado y buena señal, usando las salidas para búsqueda, subtítulos o analítica.
- Aplicaciones offline y privacidad por diseño: al tener artefactos Core ML y ONNX, se puede integrar en aplicaciones de salud, legal o financiero que no pueden enviar audio a servidores externos.
- Evaluación de calidad de voz y QA de ASR: gracias a la doble métrica TDT/CTC y al `model-index`, puede usarse como modelo de referencia barato para comparar configuraciones de captura de micrófono o denoising en entornos controlados.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, métrica WER con normalización Open ASR). La mayoría procede de la variante v2; la versión v1 se distingue cuando aparece.

### Kirinki-110M v2 (NeMo FP16 STE-QAT mixed-lut4-lut6-exact)

| Dataset | WER |
|---|---|
| SPGISpeech (test) | 3,05 % |
| VoxPopuli (cleaned, AA) | 4,03 % |
| Voice Arena Monsoon (en-IN) | 5,52 % |
| URGENT 2024 (clean) | 6,40 % |
| VoiceCodeBench | 7,77 % |
| GigaSpeech (cleaned) | 8,56 % |
| Earnings22 (cleaned, AA, chunked) | 8,90 % |
| AMI Meeting Corpus (cleaned) | 10,28 % |
| URGENT 2024 (noisy) | 14,52 % |

### Kirinki-110M v1 (Core ML ANE)

| Dataset | WER |
|---|---|
| LibriSpeech test-clean | 2,54 % |
| LibriSpeech test-other | 5,41 % |
| SPGISpeech (test) | 2,61 % |
| VoxPopuli (AA cleaned) | 3,89 % |
| TED-LIUM v3 (test) | 3,97 % |
| Voice Arena Monsoon (en-IN) | dato parcial en la información disponible |

Los valores v2 son inferiores a los de v1 en SPGISpeech (3,05 % frente a 2,61 %) y en VoxPopuli (4,03 % frente a 3,89 %), lo que es coherente con la cuantización agresiva a lut4/lut6 del esquema STE-QAT. El autor no publica números de v2 en LibriSpeech o TED-LIUM en la información disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: 110 M de parámetros en FP16 ocupan aproximadamente 220 MB de pesos y del orden de 0,4 a 0,8 GB de memoria total incluyendo buffers; la variante lut4/lut6-exact reduce el peso por debajo de 200 MB en los artefactos Core ML.
- Ejecución en dispositivos Apple: apta para Neural Engine de Apple Silicon (M-series e iPhone con Neural Engine de generación reciente) mediante los artefactos Core ML; la ejecución en el ANE es el camino previsto por el autor (etiqueta apple-silicon, neural-engine).
- Ejecución en Android y servidor: los artefactos ONNX y NeMo permiten ejecutar en CPU, NPU o GPU mediante ONNX Runtime o NeMo; no se especifican drivers ni versiones concretas.
- GPU de escritorio y servidor: con modelos de este tamaño, una GPU consumer como RTX 4090 o incluso una GPU integrada no es cuello de botella; no se publican cifras de VRAM recomendadas para A100 o H100, pero son innecesarias para 110 M de parámetros.
- Opciones de despliegue: Core ML (macOS/iOS), ONNX Runtime (Android, escritorio), NeMo Toolkit, y exportación a otros runtimes compatibles con ONNX; no se menciona soporte específico de vLLM, llama.cpp, Ollama o TGI, que no son runtimes de ASR.
- Latencia y throughput: no se publican valores de latencia ni de factor de tiempo real (RTF) en la información disponible; por el tamaño y por el destino Neural Engine se sitúa en el rango de tiempo real en dispositivos móviles, pero la cifra concreta es no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Idiomas | Licencia | Contexto | Formatos | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Kirinki-110M | 110 M | FastConformer TDT/CTC | inglés | CC-BY-4.0 y Apache-2.0 | no disponible | Core ML, ONNX, NeMo, safetensors | Hugging Face |
| nvidia/parakeet-tdt_ctc-110m | 110 M | FastConformer TDT/CTC | inglés | no disponible en la información | no disponible | NeMo, safetensors | Hugging Face |
| google/electra-small-discriminator | ~14 M (discriminador base para QAT) | transformer pequeño | inglés | no disponible en la información | no disponible | safetensors | Hugging Face |
| Whisper small (referencia común de la categoría) | 244 M | transformer encoder-decoder | multilingüe | no disponible en la información | 30 s por ventana | múltiples (incl. GGUF, ONNX) | Hugging Face |

La comparación directa más honesta es Kirinki-110M frente a su modelo base nvidia/parakeet-tdt_ctc-110m: comparte arquitectura y tamaño, pero Kirinki añade objetivos de dictado (disfluencias, ITN, vocabulario de entidades) y artefactos Core ML nativos, mientras que parakeet original se distribuye en NeMo y no con esos objetivos. Los datos de comparación de WER entre ambos no están disponibles en la información proporcionada (los benchmarks publicados en esta ficha son de Kirinki y no de parakeet).

## Limitaciones y advertencias

- Solo inglés: los idiomas declarados son `en` y la evaluación multilingüe adicional es en-IN; no cubre otros idiomas.
- Rendimiento degradado en audio ruidoso: URGENT 2024 (noisy) cae al 14,52 % de WER frente al 6,40 % en la versión clean.
- Los benchmarks declarados en el `model-index` están marcados como `verified: false`; conviene reproducirlos antes de usarlos para una decisión de producción.
- Errores de cuantización: v2 pierde algo de precisión en dominios limpios comparada con v1 (SPGISpeech 3,05 % frente a 2,61 %); el autor no detalla la cuantización exacta por capa.
- La licencia aparece declarada como `cc-by-4.0` en la cabecera y como `cc-by-4.0-and-apache-2.0` en el campo `license_name`; hay que revisar el archivo LICENSE del repositorio para saber exactamente qué artefacto queda bajo cada licencia antes de un uso comercial.
- Riesgo de alucinación y repetición inherente a los ASR de tipo transducer: con audio muy bajo o silencios prolongados puede producir transcripciones inventadas o bucles de tokens, especialmente en audio de baja calidad.
- No se especifican los límites exactos de ventana de audio por chunk, ni la estrategia de solapamiento, ni cómo gestiona frases más largas que la ventana; el integrador debe probar este comportamiento.
- No se documenta la gestión de timestamps ni diarización; si se requieren etiquetas de hablante o tiempo por palabra, habrá que verificar con pruebas propias.
- Soporte limitado a la ejecución en Android más allá de la etiqueta: los artefactos son ONNX y no hay pruebas publicadas de rendimiento en hardware Android.
- La etiqueta `keyboard-extension` sugiere uso en el teclado, pero no se documentan requisitos de memoria ni de térmica en móviles de gama baja.

## Enlaces

- Hugging Face: https://huggingface.co/FeanorLabs/Kirinki-110M
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Modelo de cuantización base: https://huggingface.co/google/electra-small-discriminator
- Datasets de evaluación usados: https://huggingface.co/datasets/hf-audio/esb-datasets-test-only-sorted
- Dataset de disfluencias: https://huggingface.co/datasets/amaai-lab/DisfluencySpeech
- Dataset de dictado: https://huggingface.co/datasets/VoiceArena/Dictation_Dataset
- Dataset de entidades ASR: https://huggingface.co/datasets/VoiceArena/Entity_ASR_Dataset
- LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
- No se han encontrado enlaces a paper, blog, demo o repositorio de código en la información disponible.
