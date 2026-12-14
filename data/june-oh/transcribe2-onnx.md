# june-oh/transcribe2-onnx

## Resumen

`june-oh/transcribe2-onnx` es una exportación a formato ONNX del modelo de reconocimiento automático del habla Cohere Transcribe 2, desarrollado originalmente por Cohere Labs. La conversión la firma el usuario june-oh y su objetivo es habilitar la dictado en streaming sin dependencia de Python, integrándose como motor embebido del plugin Live Dictation para la aplicación Paseo. El repositorio incluye dos variantes del modelo base (Nano y 2B) en precisión fp16 y fp32, junto con el extractor de características log-mel, un detector de actividad de voz (Silero VAD) y el vocabulario y prompts necesarios.

La relevancia de esta ficha es doble: por un lado documenta un caso práctico de despliegue de ASR en entornos ligeros mediante ONNX Runtime; por otro, expone la existencia de Cohere Transcribe 2, un modelo de transcripción con variantes Nano y 2B parámetros. El repositorio ocupa 7,7 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo original. No hay información publicada sobre idiomas soportados más allá de las evaluaciones en coreano e inglés.

La arquitectura subyacente es la del modelo Cohere Transcribe 2 (encoder-decoder con atención, según se deduce de la presencia de caché de auto-atención y cross-atención en los grafos ONNX), aunque la model card no detalla la arquitectura interna. La innovación principal de esta exportación es la separación del decodificador en dos grafos (`first` y `step`) que permiten decodificación incremental con caché KV y una política de streaming basada en AlignAtt.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer para ASR (detalles internos no disponibles) |
| Parámetros totales | Variante Nano y variante 2B (cifras exactas no disponibles) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | fp16 y fp32 (sin cuantización entera) |
| Idiomas soportados | No disponible (evaluado en coreano e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo original Cohere Transcribe 2. Sin embargo, la estructura de los grafos ONNX exportados revela que se trata de un modelo encoder-decoder con atención: el decodificador se divide en un grafo `*_first` que procesa el prompt y devuelve la caché de auto-atención y cross-atención, y un grafo `*_step` que recibe un token y la caché para generar el siguiente. Ambos grafos devuelven además la fila de cross-atención que consume la política de streaming AlignAtt para decidir cuándo emitir tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor indica que los pesos son idénticos a los del modelo original salvo por la precisión, por lo que cualquier detalle de entrenamiento debe consultarse en la model card de `CohereLabs/cohere-transcribe-2.0`. La exportación incluye un extractor de características log-mel, un VAD de Silero (licencia MIT) y el vocabulario y prompts en la carpeta `common/`.

## Capacidades

- Reconocimiento automático del habla (ASR) en modo streaming con pasos de 0,5 segundos.
- Transcripción en dos variantes de tamaño: Nano (más ligera) y 2B (mayor precisión).
- Decodificación incremental con caché KV gracias a la separación en grafos `first` y `step`.
- Política de streaming basada en AlignAtt que lee la fila de cross-atención para decidir la emisión de tokens.
- Detección de actividad de voz integrada mediante Silero VAD.
- Ejecución sin Python a través de ONNX Runtime, orientada a aplicaciones de escritorio.
- Soporte de fp16 en GPU (probado con DirectML) y fp32 en CPU.
- Idiomas: evaluado en coreano (CER) e inglés (WER); el resto no está documentado.

## Casos de uso

- Dictado en tiempo real en aplicaciones de escritorio: el plugin Live Dictation de Paseo descarga estos pesos para transcribir voz mientras el usuario habla, sin necesidad de un intérprete de Python.
- Subtitulado en directo de reuniones o videollamadas: la variante 2B en fp16 ofrece un WER del 3,83% en inglés con pasos de 0,5 s, adecuada para subtítulos con latencia baja.
- Asistentes de voz embebidos: la variante Nano en fp32 (2,1 GB) puede ejecutarse en CPU y sirve para aplicaciones donde no hay GPU disponible.
- Transcripción de notas de voz en movilidad: el VAD de Silero integrado permite segmentar el audio y evitar transcripciones de silencios.
- Sistemas de accesibilidad para personas con discapacidad auditiva: la decodificación streaming con AlignAtt permite mostrar texto parcial conforme se habla.
- Integración en pipelines de procesamiento de audio sin Python: al ser ONNX, puede cargarse desde C++, C#, Rust o Java mediante ONNX Runtime, lo que facilita su inclusión en aplicaciones nativas.
- Evaluación comparativa de motores ASR: las dos variantes y dos precisiones permiten medir el compromiso entre latencia, memoria y precisión en un mismo entorno.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre FLEURS dev (primeros 40 clips por idioma), streaming con paso de 0,5 s. CER para coreano y WER para inglés:

| Modelo y precisión | Coreano (CER) | Inglés (WER) |
|---|---|---|
| Nano, PyTorch bf16 (CUDA) | 7,02% | 5,56% |
| Nano, ONNX fp16 (DirectML) | 7,07% | 5,43% |
| 2B, PyTorch bf16 (CUDA) | 6,47% | 3,70% |
| 2B, ONNX fp16 (DirectML) | 6,47% | 3,83% |

La exportación a ONNX fp16 mantiene la precisión del original con diferencias de ±0,13 puntos porcentuales. No se han publicado resultados de benchmarks en la información disponible para otros conjuntos (por ejemplo, LibriSpeech o Common Voice).

## Requisitos de hardware

- VRAM estimada: Nano fp16 requiere aproximadamente 1,0 GB de pesos; Nano fp32, 2,1 GB; 2B fp16, 4,5 GB. A esto hay que sumar la memoria del runtime y del caché KV, no cuantificada en la model card.
- GPU recomendadas: cualquier GPU compatible con DirectML o CUDA que disponga de al menos 2 GB para Nano fp16 y 6 GB para 2B fp16. No se especifican modelos concretos (A100, H100, RTX 4090) en la documentación.
- GPU de consumo: Nano fp16 cabe en GPUs integradas o de gama baja con 2 GB; 2B fp16 requiere una GPU de gama media con 6 GB o más. Nano fp32 está pensado para CPU.
- Opciones de despliegue: ONNX Runtime (con ejecución en CPU o GPU vía DirectML/CUDA). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles. La model card solo indica que el streaming usa pasos de 0,5 s.

## Comparativa con modelos similares

No se dispone de datos de otros modelos ASR en la información proporcionada para establecer una comparativa rigurosa. Se puede comparar internamente entre las variantes del propio repositorio:

| Variante | Tamaño en disco | Precisión | WER inglés | CER coreano |
|---|---|---|---|---|
| Nano fp16 | 1,0 GB | fp16 | 5,43% | 7,07% |
| Nano fp32 | 2,1 GB | fp32 | No disponible | No disponible |
| 2B fp16 | 4,5 GB | fp16 | 3,83% | 6,47% |

Frente al modelo original `CohereLabs/cohere-transcribe-2.0` en PyTorch, la diferencia de precisión es mínima (≤0,13 puntos), con la ventaja de no requerir Python. La comparación con alternativas como Whisper no está disponible en la documentación consultada.

## Limitaciones y advertencias

- La model card solo evalúa coreano e inglés; no hay información sobre el resto de idiomas, por lo que el soporte multilingüe es incierto.
- Los benchmarks se basan en los primeros 40 clips por idioma de FLEURS dev, una muestra pequeña que puede no ser representativa.
- No se documentan sesgos conocidos del modelo original ni del proceso de exportación.
- Riesgo de alucinación inherente a los modelos ASR, especialmente en audio con ruido o acentos no representados en el entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el modelo exportado; conviene verificar la licencia del modelo base.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026, por lo que no hay validación comunitaria.
- La integración está orientada al plugin Live Dictation de Paseo; otros usos requieren adaptar los grafos ONNX y la política de streaming AlignAtt.
- No se especifican los requisitos exactos de memoria del caché KV ni la longitud máxima de audio procesable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/june-oh/transcribe2-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Plugin Live Dictation para Paseo: https://github.com/june-oh/paseo-live-dictation
- Scripts de exportación y método de streaming: https://github.com/june-oh/transcribe2-streaming
- Silero VAD: https://github.com/snakers4/silero-vad
