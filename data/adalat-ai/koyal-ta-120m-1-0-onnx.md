# adalat-ai/koyal-ta-120m-1.0-onnx

## Resumen

Koyal Tamil ASR 120M (ONNX) es la exportación a formato ONNX del modelo de reconocimiento automático de voz en tamil `adalat-ai/koyal-ta-120m-1.0`, desarrollado por Adalat AI. Se trata de un modelo Conformer de tipo transducer TDT (Token-and-Duration Transducer) de aproximadamente 120 millones de parámetros, entrenado para transcribir audio en tamil con ortografía rica: puntuación y numerales escritos, como aparecerían en un documento mecanografiado.

La relevancia de esta versión ONNX radica en que permite ejecutar el modelo sin PyTorch ni NeMo, tanto en Python como en otros lenguajes con bindings de ONNX Runtime o directamente en navegador web. El repositorio ofrece tres variantes de cuantización (float32, fp16 e int8) que reducen el peso desde 500 MB hasta 201 MB, facilitando el despliegue en CPU, GPU o WebAssembly.

El modelo base reporta un WER_SCRIBE del 23,90 % en el conjunto de test de FLEURS con referencias curadas a ortografía rica. La licencia es CC-BY-4.0 y el modelo está especializado exclusivamente en tamil (`ta`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NeMo Conformer TDT (transducer híbrido TDT-CTC; solo se exporta la cabeza TDT) |
| Parámetros totales | ~120 M (según el nombre del modelo) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de ASR por frames de 40 ms; sin ventana de contexto textual) |
| Tipos de cuantización | float32, fp16, int8 (cuantización dinámica de pesos MatMul/Gemm) |
| Idiomas soportados | tamil (`ta`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder-model.onnx`, `decoder_joint-model.onnx` y variantes `.fp16` / `.int8`), más `vocab.txt` y `config.json` |

## Arquitectura y entrenamiento

El modelo es un Conformer de tipo transducer con decodificación TDT (Token-and-Duration Transducer), una variante que predice conjuntamente el token y su duración, lo que permite saltar frames durante la decodificación y acelerar la inferencia. El checkpoint original es híbrido TDT-CTC, pero la exportación ONNX solo incluye la cabeza TDT y descarta la cabeza CTC auxiliar. El encoder se inicializó a partir del Conformer preentrenado MahaDhwani de AI4Bharat (licencia MIT).

La exportación se realizó con el script `export_onnx.py` incluido en el repositorio, usando `model.export()` de NeMo con el decodificador TDT seleccionado. La variante int8 aplica cuantización dinámica de ONNX Runtime sobre los pesos MatMul y Gemm (las convoluciones permanecen en float32). La variante fp16 usa `onnxconverter-common` manteniendo entradas y salidas en float32 y convirtiendo a float16 los casts internos del bloque de subsampling. El front-end de audio (features log-mel de 80 bandas con normalización por feature, como en NeMo) no forma parte de los archivos ONNX y lo aporta `onnx-asr`. Los detalles de datos de entrenamiento, composición del dataset y posible RLHF/DPO no están disponibles en la información proporcionada y se remiten a la model card del modelo original.

## Capacidades

- Reconocimiento automático de voz (ASR) en tamil con salida en ortografía rica: puntuación y numerales escritos.
- Decodificación greedy TDT, equivalente a la configuración por defecto de NeMo.
- Entrada de audio a 16 kHz mono; `onnx-asr` re-muestrea otras frecuencias de WAV.
- Ejecución sin PyTorch ni NeMo: en Python vía `onnx-asr`, en otros lenguajes con bindings de ONNX Runtime y en navegador (WebGPU para fp16, WebAssembly para int8).
- Vocabulario de 512 tokens SentencePiece más el token blank.
- No se documentan capacidades de tool calling, agentes, visión, audio bidireccional ni modo de razonamiento.

## Casos de uso

- Transcripción de audio en tamil en producción sin dependencias de PyTorch: el modelo puede cargarse con `onnx-asr` y la variante int8 (201 MB) para servir transcripciones en CPU con un footprint reducido.
- Subtitulado y generación de actas en tamil: la salida en ortografía rica con puntuación y numerales escritos reduce el post-procesado necesario para documentos finales.
- Aplicaciones web de dictado o transcripción en navegador: la variante fp16 (250 MB) está probada con WebGPU en Chrome y CoreML en macOS, y la int8 con WebAssembly, lo que permite ASR local sin servidor.
- Procesamiento por lotes de grabaciones en tamil en entornos sin GPU: la variante int8 en CPU ofrece el menor tamaño y es adecuada para pipelines de transcripción offline.
- Integración en sistemas de atención al cliente o call centers en tamil: el modelo transcribe audio de 16 kHz mono y puede alimentar análisis posteriores de conversaciones.
- Investigación y evaluación de ASR en lenguas de bajos recursos: el modelo sirve como baseline reproducible en tamil con licencia permisiva CC-BY-4.0 y exportación ONNX verificable byte a byte.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| FLEURS test (WER_SCRIBE) | 23,90 % | Referencias curadas a ortografía rica; dato del modelo original |

No se han publicado en la información disponible resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: float32 ~500 MB de pesos; fp16 ~250 MB; int8 ~201 MB (más overhead de runtime y front-end de audio).
- GPU recomendadas: no se especifican modelos concretos; la variante fp16 está probada con WebGPU en Chrome y CoreML en macOS.
- Cabe en GPU de consumo: sí, por el tamaño reducido de los pesos (201–500 MB), aunque no se documentan pruebas en modelos concretos como RTX 4090.
- Opciones de despliegue: `onnx-asr` (Python, con extras `cpu` y `hub`), ONNX Runtime en otros lenguajes, WebGPU/WebAssembly en navegador.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada sobre modelos alternativos de ASR en tamil (parámetros, contexto, rendimiento, licencia y disponibilidad). La única referencia interna es el modelo base `adalat-ai/koyal-ta-120m-1.0` en formato NeMo, del que esta versión es una exportación cuantizada a ONNX.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado solo en tamil, no cubre otros idiomas.
- Riesgo de alucinación: propio de modelos ASR; no se documenta tasa de errores de inserción ni comportamiento en audio ruidoso o silencioso.
- Limitaciones de contexto o idioma: soporte exclusivo de tamil (`ta`); entrada limitada a audio de 16 kHz mono.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; el encoder deriva de MahaDhwani (MIT), por lo que deben citarse las referencias de la model card original.
- Caveats para producción: el front-end de features log-mel no está incluido en los archivos ONNX y depende de `onnx-asr`; la variante fp16 requiere el cambio de casts en el bloque de subsampling para cargar; la reproducción byte a byte exige versiones fijadas (Python 3.11, NeMo 2.8.0rc0 en el commit indicado, torch 2.11.0, onnx 1.21.0, onnxruntime 1.32.0, onnxconverter-common 1.16.0).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/adalat-ai/koyal-ta-120m-1.0-onnx
- Modelo base: https://huggingface.co/adalat-ai/koyal-ta-120m-1.0
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- NeMo (NVIDIA): https://github.com/NVIDIA-NeMo/NeMo
