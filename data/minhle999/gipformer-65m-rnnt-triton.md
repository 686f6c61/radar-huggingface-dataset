# MinhLe999/gipformer-65M-rnnt-triton

## Resumen

Gipformer 65M RNN-T — Triton model repository es un fork no oficial del modelo de reconocimiento automático del habla (ASR) en vietnamita Gipformer, desarrollado originalmente por G-Group AI Lab. Este repositorio no modifica los pesos del modelo: los ficheros `encoder.onnx`, `decoder.onnx`, `joiner.onnx` y `bpe.model` conservan el mismo SHA-256 que la exportación original (base model, epoch-35-avg-6). Lo único que añade es el empaquetado como repositorio de modelos para NVIDIA Triton Inference Server, con backends Python y ONNX Runtime.

El modelo subyacente emplea la arquitectura Zipformer transducer (implementada sobre icefall/k2), un diseño de encoder convolucional con atención eficiente pensado para reducir coste computacional frente a transformers convencionales en tareas de voz. Con aproximadamente 65 millones de parámetros, está orientado a transcripción de audio mono a 16 kHz y genera texto vietnamita mediante decodificación greedy con detokenización BPE.

Su relevancia práctica es acotada pero concreta: facilita el despliegue del modelo original en infraestructura Triton mediante un ensemble de cinco componentes (extractor de features, encoder, decoder, joiner y scorer), con batching dinámico de hasta 32 peticiones. Es un artefacto de empaquetado e integración, no una nueva versión del modelo, y el propio autor lo marca como material educativo sin afiliación con G-Group AI Lab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer transducer (encoder convolucional + decoder stateless + joiner), sobre icefall/k2 |
| Parametros totales | 65M (aproximado; el modelo base se publica como 68M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por utterance, sin ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible (pesos ONNX sin cuantizar en este repo) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`, `joiner.onnx`) + `bpe.model` (SentencePiece) |

## Arquitectura y entrenamiento

El modelo base es un transducer RNN-T con encoder Zipformer, una familia de arquitecturas de reconocimiento de voz que combina bloques convolucionales con mecanismos de atención de complejidad reducida para abaratar el coste frente a transformers estándar. El decoder es stateless con contexto 2 y el joiner opera sobre un vocabulario de 2000 tokens BPE. La extracción de features sigue la receta Kaldi: 80 bins mel, ventana de 25 ms, desplazamiento de 10 ms y sin dither.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o técnicas de augmentación) no están disponibles en la información proporcionada. El repositorio corresponde a la exportación epoch-35-avg-6 del modelo base, y los backends Python del ensemble siguen la receta offline transducer de k2-fsa/sherpa (Apache-2.0), conservando las cabeceras de copyright originales.

## Capacidades

- Reconocimiento automático del habla en vietnamita a partir de audio mono a 16 kHz.
- Decodificación greedy con detokenización BPE integrada en el scorer del ensemble.
- Procesamiento por lotes con batching dinámico de hasta 32 peticiones.
- Entrada de audio en formato FP32 con rango [-1, 1] y longitudes variables por fila (`WAV_LENS`).
- Salida de transcripciones como tensor STRING.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step.
- No dispone de capacidades multimodales (visión, audio generativo) ni de modo de razonamiento.
- Capacidad multilingüe limitada exclusivamente al vietnamita.

## Casos de uso

- Transcripción de reuniones y entrevistas en vietnamita: el ensemble acepta lotes de audio con longitudes variables y devuelve transcripciones listas para posprocesar, adecuado para pipelines de actas automáticas.
- Subtitulado de vídeo y audio bajo demanda: la salida STRING por lote permite integrar el modelo en un servicio HTTP de Triton que alimente un generador de subtítulos en vietnamita.
- Integración en infraestructura Triton existente: al estar empaquetado como repositorio de modelos, se despliega junto a otros modelos en el mismo servidor sin necesidad de adaptar el cliente.
- Procesamiento por lotes de archivos de call center: el batching dinámico de 32 permite transcribir grandes volúmenes de grabaciones en una sola pasada de GPU.
- Prototipado educativo de ASR con k2/icefall: sirve como ejemplo funcional de cómo empaquetar un transducer Zipformer en Triton con backends Python y ONNX Runtime.
- Validación de pipelines de voz antes de migrar al modelo original: al conservar los pesos intactos, los resultados son idénticos a los del modelo base, útil para comparar rendimiento de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 65M parámetros en FP32 el peso ronda los 0,26 GB, por lo que la VRAM necesaria es modesta y vendrá dominada por el batching y los buffers de activación.
- GPU recomendadas: cualquier GPU NVIDIA compatible con el contenedor de Triton elegido; no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier tarjeta con suficiente VRAM para el contenedor y el batching, aunque no se detalla un mínimo.
- Opciones de despliegue: NVIDIA Triton Inference Server con backends Python y onnxruntime; requiere `torch`, `kaldifeat`, `k2` y `sentencepiece` en el contenedor, con wheels alineados a la versión de torch y CUDA del mismo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gipformer 65M RNN-T — Triton (este repo) | 65M aprox. | no disponible | MIT | Hugging Face, empaquetado Triton |
| g-group-ai-lab/gipformer-68M-rnnt (original) | 68M | no disponible | MIT | Hugging Face, pesos y código originales |
| Alternativas ASR vietnamita comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un fork no oficial y educativo, sin afiliación ni respaldo de G-Group AI Lab; para producción conviene partir del modelo original.
- Solo reconoce vietnamita; no hay soporte para otros idiomas.
- No se han publicado benchmarks ni métricas de error (WER/CER) en este repositorio.
- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR, especialmente con audio ruidoso o acentos no representados en el entrenamiento.
- Los sesgos del modelo dependen del dataset original de G-Group AI Lab, no documentado aquí.
- El despliegue exige instalar dependencias nativas (`kaldifeat`, `k2`) dentro del contenedor de Triton, con riesgo de incompatibilidad entre versiones de torch y CUDA.
- El repositorio ocupa 0,3 GB y no incluye datos de entrenamiento ni scripts de conversión.
- Licencia MIT permite uso comercial, pero la responsabilidad sobre el modelo subyacente recae en los autores originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MinhLe999/gipformer-65M-rnnt-triton
- Modelo base original: https://huggingface.co/g-group-ai-lab/gipformer-68M-rnnt
- Código original: https://github.com/ggroup-ai-lab/gipformer
- Receta offline transducer de referencia: https://github.com/k2-fsa/sherpa
- NVIDIA Triton Inference Server: https://github.com/triton-inference-server/server
