# jssaluja/sggs-asr-sravaani-v4-coreml

## Resumen

SGGS ASR SraVaani v4 Core ML es una exportación del checkpoint CTC v4 para reconocimiento automático de voz (ASR) del Sri Guru Granth Sahib (SGGS), el texto sagrado del sijismo, empaquetado como modelo Core ML para su ejecución nativa en dispositivos Apple. Lo publica el usuario jssaluja y deriva del modelo base ARTPARK-IISc/SraVaani-1.0, desarrollado por el Indian Institute of Science en colaboración con ARTPARK. El problema que resuelve es la transcripción fonética del gurbani en panyabí directamente en iPhone y iPad, sin depender de servicios en la nube.

El modelo es un sistema acústico CTC puro: no incluye modelo de lenguaje, alineamiento forzado, marcas temporales ni identificadores de versículos. Trabaja sobre ventanas fijas de exactamente 8 segundos de audio PCM mono a 16 kHz y produce log-probabilidades CTC con una resolución de 80 ms por fotograma. Es relevante porque demuestra un flujo completo de conversión ONNX a Core ML con pesos cuantizados a int8, pensado para inferencia local en el ecosistema Apple.

El repositorio ocupa 1,3 GB e incluye dos variantes `.mlpackage` (FP16 e int8 con compresión por canal), el tokenizador SentencePiece de 512 piezas y los artefactos de paridad. El modelo no ha sido validado ejecutándose en macOS o iPhone: las comprobaciones realizadas son estructurales y de paridad numérica en Linux contra el grafo ONNX en FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer CTC (acústico, sin modelo de lenguaje), exportado a Core ML ML Program |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana fija de 8 segundos de audio (128 000 muestras a 16 kHz); salida de 100 fotogramas a 80 ms por fotograma |
| Tipos de cuantizacion | FP16 (pesos y cómputo) e int8 simétrico por canal con cómputo FP16 |
| Idiomas soportados | panyabí (pa) |
| Licencia | no disponible |
| Formato de pesos | `.mlpackage` (Core ML ML Program); tokenizador SentencePiece (`bpe.model`, 512 piezas) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un modelo acústico CTC basado en transformer, según se deduce del modelo base SraVaani-1.0 de ARTPARK-IISc. La exportación Core ML utiliza un grafo TorchScript de forma fija derivado del grafo ONNX v4, restaurando previamente los pesos MatMul en coma flotante desde el checkpoint final antes de la conversión. La entrada es un tensor `Float32[1, 128000]` y la salida un tensor `Float32[1, 100, 513]` con log-probabilidades CTC; el vocabulario efectivo es de 512 tokens más el token blank (ID 512).

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La model card remite a la ficha del modelo ONNX para los detalles de entrenamiento y evaluación. La innovación técnica destacable es el propio pipeline de conversión: restauración de pesos FP32 desde un checkpoint, generación de un bundle de paridad numérica, exportación con `coremltools==9.0` y verificación de paridad contra el grafo ONNX int8. La decodificación es CTC greedy: argmax por fotograma, colapso de duplicados contiguos, eliminación del blank y decodificación con el `bpe.model` del repositorio.

## Capacidades

- Reconocimiento automático de voz (ASR) de gurbani en panyabí sobre ventanas de 8 segundos exactos.
- Salida de log-probabilidades CTC a 80 ms por fotograma, adecuada para decodificación greedy o para alimentar un decodificador externo con modelo de lenguaje.
- Ejecución local en iOS 17.0 o superior mediante Core ML, sin conexión a red.
- Dos variantes de precisión: FP16 para máxima fidelidad e int8 por canal para reducir el tamaño en disco.
- Tokenizador SentencePiece de 512 piezas incluido en el repositorio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada distinto de PCM mono a 16 kHz, ni marcas temporales o identificadores de versículos.

## Casos de uso

- Aplicación móvil de recitación de gurbani: el modelo transcribe la recitación del usuario en el dispositivo y permite comparar la pronunciación con el texto de referencia, gracias a la ventana fija de 8 segundos que encaja con fragmentos de versos.
- Buscador por voz de versículos: integrado en una app iOS, el usuario pronuncia un fragmento y el sistema usa las log-probabilidades CTC para recuperar el versículo correspondiente mediante un índice construido para este checkpoint.
- Herramienta de accesibilidad para personas con dificultades de lectura: dictado de texto sagrado con retroalimentación inmediata, sin enviar audio a servidores externos.
- Investigación lingüística del panyabí: recogida de transcripciones fonéticas en campo con un iPhone, aprovechando la inferencia local y la ausencia de dependencia de la nube.
- Evaluación de pipelines de conversión ONNX a Core ML: el repositorio sirve como referencia reproducible (scripts `restore_fp32.py`, `prepare_parity.py`, `export_coreml.py`) para equipos que necesiten portar modelos ASR a Apple Silicon.
- Prototipado de decodificadores CTC: las log-probabilidades por fotograma permiten experimentar con decodificación por haz o con modelos de lenguaje externos sin reentrenar el acústico.
- Aplicaciones educativas de aprendizaje del panyabí: ejercicios de pronunciación con puntuación automática basada en la salida CTC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las comprobaciones realizadas son de paridad numérica en Linux contra el grafo ONNX y estructurales sobre los paquetes, y que no miden precisión, latencia, memoria ni compatibilidad con Neural Engine en Core ML. Las evaluaciones del modelo ONNX no son resultados de Core ML.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecución en dispositivo Apple (memoria unificada), no para GPU dedicada.
- GPU recomendadas: no aplica en el contexto Core ML; el despliegue objetivo es iPhone o iPad con iOS 17.0 o superior.
- Cabe en consumer GPU: no es el caso de uso; para ejecución en GPU NVIDIA habría que usar el modelo ONNX o el checkpoint original.
- Opciones de despliegue: Core ML en iOS 17.0 o superior (compilación con Xcode o `MLModel.compileModel(at:)`); el modelo ONNX v4 y el checkpoint original permiten despliegue con ONNX Runtime o PyTorch en servidor.
- Latencia y throughput: no disponibles; la model card no reporta mediciones y recomienda usar `scripts/check_apple_runtime.py` para obtenerlas en un dispositivo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SGGS ASR SraVaani v4 Core ML | no disponible | ventana fija de 8 s | no disponible | Core ML, iOS 17.0+ |
| SraVaani-1.0 (ARTPARK-IISc) | no disponible | no disponible | no disponible | Hugging Face, modelo base |
| SGGS ASR SraVaani v4 ONNX | no disponible | ventana fija de 8 s | no disponible | Hugging Face, ONNX |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo es únicamente un acústico CTC: no incluye modelo de lenguaje, alineamiento forzado, marcas temporales ni identificadores de versículos; cualquier funcionalidad de ese tipo debe implementarse aparte.
- La ventana es fija de exactamente 8 segundos; los audios más cortos deben rellenarse por la derecha y las predicciones sobre la zona rellenada deben descartarse.
- La salida Core ML omite el fotograma extra de relleno presente en el grafo ONNX para ventana fija; no se debe asumir equivalencia exacta de forma.
- No se ha ejecutado ni validado en macOS o iPhone: no hay mediciones de precisión, latencia, memoria ni compatibilidad con Neural Engine en Core ML.
- El modelo está especializado en gurbani en panyabí; no se debe esperar un rendimiento adecuado en panyabí general ni en otros idiomas.
- La licencia no está disponible, por lo que el uso comercial no puede asumirse permitido sin consultar al autor.
- Riesgo de alucinación y errores de transcripción inherente a un modelo acústico sin modelo de lenguaje, especialmente en pasajes con ruido o pronunciación atípica.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jssaluja/sggs-asr-sravaani-v4-coreml
- Modelo base SraVaani-1.0: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
- Modelo ONNX v4: https://huggingface.co/jssaluja/sggs-asr-sravaani-v4-onnx
- Checkpoint CTC v4 promediado: https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-210202-epochs-21-test-2246/tree/807fea5c62f431c8b6c34e62175997c65c19c2e2
- Grafo ONNX v4 (revisión): https://huggingface.co/jssaluja/sggs-asr-sravaani-v4-onnx/tree/9ba74165542d8380e78d82a03d29de2799e2dd4e
