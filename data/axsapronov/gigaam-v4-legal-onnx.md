# axsapronov/GigaAM-v4-Legal-ONNX

## Resumen

GigaAM-v4-Legal-ONNX es el export a formato ONNX de GigaAM-v4-Legal, un modelo de reconocimiento automatico del habla (ASR) en ruso especializado en el dominio juridico. Lo publica el usuario axsapronov y deriva de ai-sage/GigaAM-v4, el modelo base de la familia GigaAM desarrollada por Salute Developers (Sber). El modelo original fue ajustado con datos de audiencias judiciales, sentencias y podcasts legales en ruso, y esta version ONNX conserva exactamente los mismos pesos reconvertidos para ejecucion con onnxruntime en CPU y servidor.

La aportacion principal de este artefacto no es el rendimiento (identico al de la version safetensors) sino el formato: a diferencia de la exportacion GGUF, el paquete ONNX preserva el grafo computacional completo, incluyendo ambas cabezas (CTC "raw" y RNN-T "e2e" con puntuacion y mayusculas) y los caminos de streaming con lookahead configurable de 160, 320 o 640 ms. El repositorio ocupa aproximadamente 483 MB en disco, con cuantizacion dinamica int8 sobre las operaciones MatMul y Gemm.

Su relevancia radica en que permite desplegar transcripcion legal en ruso en entornos sin GPU mediante onnxruntime, con soporte de streaming de baja latencia y una mejora notable frente al modelo base en terminologia juridica: el WER en audiencias judiciales cae del 25,48 % al 2,98 % y la precision en terminos legales sube del 80,59 % al 92,41 %. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder convolucional/recurrente con dos cabezas de decodificacion: CTC (raw) y RNN-T (e2e); exportada como grafo ONNX con caminos causales de streaming |
| Parametros totales | No disponible (el predictor RNN-T de la cabeza e2e tiene 1,58 millones de parametros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (ventana de streaming con lookahead de 160, 320 o 640 ms seleccionable mediante `context_frames`) |
| Tipos de cuantizacion | int8 dinamica (MatMul/Gemm) y fp32 en los grafos ONNX |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | ONNX (8 grafos + manifiesto de streaming + tokenizadores SentencePiece) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base GigaAM-v4 de Sber, con un encoder acustico congelado y una capa predictora RNN-T ajustada para el dominio legal (1,58 millones de parametros). El modelo mantiene dos cabezas de salida: una CTC "raw" sin normalizacion y una RNN-T "e2e" que produce puntuacion y mayusculas. El tokenizador es SentencePiece y se hereda del GigaAM-v4 original. En esta exportacion ONNX se conservan ambas cabezas y la totalidad del grafo, lo que permite tanto inferencia offline con `rnnt_dynamic_encoder.onnx` como streaming mediante `rnnt_dynamic_stream_step.onnx`, `rnnt_dynamic_advance.onnx` y el frontend mel fbank.

El ajuste legal se realizo sobre datos rusos del dominio juridico: kamjke/federal-general-courts-ru (audiencias de tribunales federales), cointegrated/taiga_stripped_rest, axsapronov/ru-legal-podcast-asr (podcasts legales) e irlspbru/RusLawOD. El export ONNX se genero con la utilidad integrada de la libreria gigaam (`model._to_onnx(streaming=True, dynamic_context=True)`) seguida de cuantizacion dinamica int8 con `onnxruntime.quantization.quantize_dynamic`. La equivalencia numerica entre el grafo ONNX y el checkpoint PyTorch se verifico con una discrepancia inferior a 5×10⁻⁷ en los componentes joint y predictor. No se indica en la informacion disponible si el ajuste empleo RLHF o DPO.

## Capacidades

- Transcripcion automatica de voz en ruso con normalizacion de puntuacion y mayusculas mediante la cabeza RNN-T e2e.
- Salida alternativa sin normalizar mediante la cabeza CTC raw.
- Decodificacion en streaming con tres niveles de lookahead: 160, 320 y 640 ms, seleccionables dinamicamente por `context_frames`.
- Inferencia offline sobre ficheros de audio completos con el grafo `rnnt_dynamic_encoder.onnx`.
- Ejecucion en CPU y servidor mediante onnxruntime, con soporte en Python, C++ y .NET.
- Reconocimiento especializado de terminologia juridica rusa (terminos, nombres propios y patrones de citacion).
- No se dispone de informacion sobre soporte de tool calling, capacidades de agente, vision, audio multimodal ni otros idiomas distintos del ruso.

## Casos de uso

- Transcripcion de audiencias judiciales: el modelo alcanza un 2,98 % de WER sobre 1.734 audiencias de tribunales federales rusos, lo que permite generar actas automaticas con una precision muy superior a la de un ASR generico en este dominio.
- Actas y expedientes en streaming: con la ruta causal de 160/320/640 ms se puede transcribir en tiempo real una vista oral y emitir texto parcial con latencia controlada para sistemas de asistencia al letrado o taquigrafia digital.
- Indexacion y busqueda de archivo judicial: la precision del 92,41 % en terminos legales y el 88,16 % en nombres propios reduce los errores de transcripcion que degradan la recuperacion documental sobre grabaciones historicas.
- Transcripcion de podcasts y formacion juridica: el ajuste incluye un corpus de podcasts legales (axsapronov/ru-legal-podcast-asr), por lo que es adecuado para transcribir contenido divulgativo juridico en ruso con puntuacion correcta.
- Procesamiento por lotes en servidores sin GPU: al ser un paquete ONNX int8 de 483 MB, se puede desplegar en infraestructura CPU con onnxruntime para transcribir grandes volumenes de grabaciones sin coste de acelerador.
- Integracion en aplicaciones de escritorio o moviles: los grafos separados por componente (frontend 0,9 MB, joint 0,7 MB, decoders 4,4 MB) permiten cargar solo las piezas necesarias y ejecutar en entornos con memoria limitada.
- Deteccion de patrones en transcripciones judiciales: la metrica de precision de patrones pasa del 52,83 % al 100 % frente al modelo base, lo que lo hace util para extraer formulas procesales y citas normalizadas de forma automatica.

## Benchmarks y rendimiento

Los valores proceden del checkpoint safetensors de la modelo base; el export ONNX contiene los mismos pesos y la equivalencia se valido con una discrepancia inferior a 5×10⁻⁷.

| Metrica | GigaAM-v4 (base) | GigaAM-v4-Legal | Variacion |
|---|---|---|---|
| Court WER (1.734 audiencias) | 25,48 % | 2,98 % | 8,5 veces menos errores |
| TermAcc (237 terminos) | 80,59 % | 92,41 % | +11,82 puntos porcentuales |
| NameAcc (895 nombres) | 71,40 % | 88,16 % | +16,76 puntos porcentuales |
| Pattern-acc (53 patrones) | 52,83 % | 100,00 % | +47,17 puntos porcentuales |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (por ejemplo, Common Voice, MMLU o HumanEval), ni comparativas numericas con otros modelos ASR rusos.

## Requisitos de hardware

- VRAM estimada: el paquete int8 ocupa 483 MB en disco (encoder 230 MB, stream_step 229 MB, resto unos 24 MB); en inferencia, el grafo activo por peticion consume del orden de cientos de megabytes de memoria, aunque no se proporciona una cifra oficial de pico.
- GPU recomendadas: no se especifican; el artefacto esta orientado a onnxruntime en CPU/escritorio y servidor. Cualquier GPU con soporte de onnxruntime (por ejemplo RTX 4090, A100 o H100) puede ejecutarlo, pero no hay datos publicados de rendimiento.
- Cabe en GPU de consumo: si, al tratarse de un paquete de menos de 500 MB y estar cuantizado a int8, es apto para GPUs de consumo, aunque el caso de uso principal declarado es CPU.
- Opciones de despliegue: onnxruntime en Python, C++ y .NET; el ciclo de streaming se implementa con `gigaam.onnx_utils.infer_onnx`. Existen versiones alternativas en safetensors y GGUF Q8_0 (Hex / transcribe.cpp) para otros runtimes.
- Latencia y throughput: no disponibles en la informacion proporcionada. La latencia del modo streaming esta acotada por el lookahead elegido (160, 320 o 640 ms).

## Comparativa con modelos similares

| Modelo | Formato | Idioma | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM-v4-Legal-ONNX | ONNX int8/fp32 | Ruso | MIT | ASR juridico con streaming | Hugging Face |
| GigaAM-v4-Legal | safetensors | Ruso | MIT | Mismos pesos, runtime PyTorch | Hugging Face |
| GigaAM-v4-Legal-GGUF (Q8_0) | GGUF | Ruso | MIT | Mismos pesos, Hex / transcribe.cpp | Hugging Face |
| ai-sage/GigaAM-v4 | no disponible | Ruso | no disponible | Modelo base generalista | Hugging Face |

La comparativa se limita a las variantes del mismo modelo y a su base, ya que la informacion proporcionada no incluye datos de otros sistemas ASR rusos (por ejemplo Whisper o modelos de Sber de otras generaciones) con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El modelo solo soporta ruso; no se ha validado para otros idiomas.
- No es un modelo nuevo: reproduce los pesos de GigaAM-v4-Legal, por lo que hereda sus sesgos y errores, incluidos los del dominio juridico de origen (tribunales federales rusos, podcasts y corpus legales concretos).
- El texto de la model card queda truncado en la seccion de resultados (aparece un campo "FalsePos / Latin-bl..."), de modo que las metricas de falsos positivos y de mezcla con alfabeto latino no estan disponibles y no deben asumirse.
- Existe riesgo de alucinacion propio de los decodificadores RNN-T en audio ruidoso o con solapamiento de voces, especialmente en streaming con lookahead de 160 ms; no hay datos publicados sobre este comportamiento.
- La cuantizacion int8 dinamica puede introducir pequenas perdidas de precision frente al checkpoint fp32; la equivalencia reportada (< 5×10⁻⁷) se refiere a componentes concretos (joint y predictor), no a una evaluacion WER completa del grafo cuantizado.
- La licencia MIT permite uso comercial, pero el usuario debe verificar las condiciones de los datasets de ajuste (kamjke/federal-general-courts-ru, irlspbru/RusLawOD y otros) si redistribuye derivados.
- Al tratarse de un modelo entrenado con datos judiciales rusos, la salida puede contener informacion sensible de procedimientos reales; en produccion conviene aplicar controles de privacidad y retencion.
- No hay informacion sobre el pico de memoria en inferencia ni sobre el rendimiento en GPU, por lo que el dimensionamiento debe medirse en el entorno objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/axsapronov/GigaAM-v4-Legal-ONNX
- Modelo base (safetensors): https://huggingface.co/axsapronov/GigaAM-v4-Legal
- Version GGUF Q8_0: https://huggingface.co/axsapronov/GigaAM-v4-Legal-GGUF
- Modelo original ai-sage/GigaAM-v4: https://huggingface.co/ai-sage/GigaAM-v4
- Repositorio de la libreria GigaAM: https://github.com/salute-developers/GigaAM
- onnxruntime: https://github.com/microsoft/onnxruntime
- Dataset kamjke/federal-general-courts-ru: https://huggingface.co/datasets/kamjke/federal-general-courts-ru
- Dataset cointegrated/taiga_stripped_rest: https://huggingface.co/datasets/cointegrated/taiga_stripped_rest
- Dataset axsapronov/ru-legal-podcast-asr: https://huggingface.co/datasets/axsapronov/ru-legal-podcast-asr
- Dataset irlspbru/RusLawOD: https://huggingface.co/datasets/irlspbru/RusLawOD
