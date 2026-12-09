# JazerJu/qwen3-asr-ctc-aiinfra

## Resumen

Qwen3-ASR-CTC-aiinfra es una cabeza CTC (Connectionist Temporal Classification) de 85,4 millones de parámetros publicada por el desarrollador independiente JazerJu, que se conecta a un codificador de audio congelado del modelo Qwen3-ASR-1.7B de Alibaba Qwen. No se trata de un modelo de reconocimiento de voz completo, sino de un componente de decodificación que permite transcribir audio y generar alineaciones forzadas a nivel de carácter o palabra, reutilizando las representaciones acústicas del codificador original sin necesidad de reentrenarlo.

El modelo resuelve dos problemas concretos. Por un lado, ofrece una vía de transcripción ligera y desacoplada del decodificador autorregresivo de Qwen3-ASR, lo que reduce coste computacional y facilita el ajuste fino sobre dominios específicos. Por otro lado, incorpora una innovación respecto a su predecesor (JazerJu/qwen3-asr-ctc): adopta Self-conditioned CTC con pérdidas auxiliares Intermediate CTC, y añade un reentrenamiento de 372 horas sobre corpus chino-inglés del dominio de infraestructura de IA (términos como CANN, Ascend C, Ascend, SGLang o HBM).

Es relevante porque demuestra que es posible especializar un modelo ASR multilingüe en jerga técnica sin degradar el rendimiento general: según la model card, ninguno de los 11 idiomas evaluados en FLEURS empeora y 15 conjuntos de test estándar se mantienen o mejoran. Cubre 12 idiomas (chino, inglés, cantonés, japonés, coreano, alemán, francés, español, italiano, portugués, neerlandés y polaco) y se distribuye con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CTC head sobre codificador de audio congelado Qwen3-ASR-1.7B; 5 bloques Transformer (8 cabezas, FFN 128), self-conditioned con Intermediate CTC |
| Parámetros totales | 85.448.596 (cabeza CTC); el codificador Qwen3-ASR-1.7B se carga aparte |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por ventanas; se documenta segmentación en tramos de 8 a 30 segundos) |
| Tipos de cuantización | int4 documentada (44,0 MB); no se detallan otros formatos |
| Idiomas soportados | zh, en, yue, ja, ko, de, fr, es, it, pt, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería pytorch); cabeza ONNX publicada aparte (qwen-ctc-a7avg5) |

## Arquitectura y entrenamiento

La cabeza CTC recibe las salidas del audio tower de Qwen3-ASR-1.7B, que permanece completamente congelado durante todo el entrenamiento. La arquitectura interna consta de una proyección 2048→2048→512 seguida de cinco bloques Transformer con 8 cabezas de atención y FFN de 128 unidades, y una capa de salida sobre un vocabulario compacto de 72.468 clases (incluyendo blank y unk) derivado del vocabulario nativo de Qwen3 de 151.705 entradas. La innovación clave es el mecanismo self-conditioned: tras los bloques 2 y 4 (índices 1 y 3), se calcula una predicción CTC intermedia, se aplica softmax y se proyecta mediante una capa de condicionamiento (72.468→512) que se suma a la entrada de la siguiente capa. Esta ruta participa en la inferencia real, no solo en el entrenamiento, por lo que debe reconstruirse en el grafo a partir de los campos `self_cond: true` e `inter_layers: [1, 3]` del `config.json`.

El entrenamiento parte de un modelo base multilingüe self-conditioned (step 260.503) y continúa con 372 horas de audio chino-inglés del dominio de infraestructura de IA, extraído de 545 vídeos con subtítulos incrustados, más segmentos largos fusionados, inglés y datos sintéticos TTS, sobre los 26 manifiestos del corpus base. Se usaron 8 aceleradores Ascend 910B3, batch de 32 por tarjeta (256 total), acumulación de gradiente 1, 2 épocas, LR coseno desde 8e-5, peso InterCTC de 0,3 y SpecAugment. El total acumulado es de 339.707 pasos (10 horas y 30 minutos de cómputo incremental). La pérdida de validación final fue 0,5321 en el conjunto general y 1,0815 en el de dominio. Una decisión técnica destacable es la fusión de subtítulos contiguos con intervalos de hasta 0,6 segundos para generar segmentos de 8 a 20 segundos, sin concatenar el audio, lo que mejora la robustez en ventanas largas.

## Capacidades

- Transcripción de voz multilingüe en 12 idiomas, con detección implícita del idioma a través del vocabulario compartido.
- Alineación forzada a nivel de carácter o palabra mediante decodificación CTC, útil para generar marcas de tiempo.
- Manejo de audio chino-inglés mezclado en una misma locución (code-switching), validado en el conjunto ASCEND test.
- Reconocimiento de terminología técnica de infraestructura de IA: CANN, Ascend C, Ascend, SGLang, HBM, ZeRO, entre otros.
- Procesamiento de segmentos largos (hasta 30 segundos) sin degradación severa, gracias al reentrenamiento con ventanas extendidas.
- Decodificación greedy con salida de log-probabilidades CTC, apta para integración en pipelines de dos pasadas (CTC + LLM de rescoring).
- No soporta tool calling ni razonamiento multi-paso: es un componente puramente acústico.
- No incorpora visión ni audio generativo; su única modalidad es audio de entrada y texto de salida.

## Casos de uso

- Transcripción de contenido técnico en vídeo: el modelo transcribe conferencias y tutoriales sobre infraestructura de IA (Ascend, CANN, SGLang) con una tasa de acierto del 81% en los 47 términos del dominio, frente al 35% del modelo base, lo que reduce la corrección manual posterior.
- Generación de subtítulos con marcas de tiempo: la alineación forzada CTC permite obtener tiempos por carácter o palabra, adecuada para subtitulado automático y sincronización en plataformas de vídeo.
- Pipeline de dos pasadas para ASR de producción: la primera pasada CTC rápida genera una hipótesis y la segunda, con un LLM, la refina; el bajo coste de la cabeza (85M parámetros) permite ejecutar la primera pasada en hardware modesto.
- Reconocimiento de voz para asistentes en entornos técnicos: transcripción de comandos y consultas que incluyen nombres de herramientas y siglas (HBM, ZeRO, SGLang) sin necesidad de un modelo de gran tamaño en el camino crítico.
- Investigación en adaptación de dominio ASR: al mantener el codificador congelado, sirve como banco de pruebas para estudiar cómo el ajuste de una cabeza CTC afecta a la transferencia entre dominios y al olvido catastrófico.
- Transcripción multilingüe de reuniones: cubre 12 idiomas con un único modelo, útil para equipos distribuidos que alternan inglés, español, alemán o japonés en la misma sesión.
- Evaluación de calidad de audio y alineación en corpus: la salida CTC permite comparar hipótesis contra transcripciones de referencia y detectar desalineaciones en datasets de entrenamiento.

## Benchmarks y rendimiento

Resultados en FLEURS (7.876 frases, misma ejecución y decodificación para base y modelo ajustado):

| Idioma | Métrica | n | Base | Modelo | Diferencia |
|---|---|---:|---:|---:|---:|
| en_us | WER | 647 | 17,89 | 16,98 | −0,92 |
| cmn_hans_cn | CER | 945 | 10,79 | 10,24 | −0,55 |
| ko_kr | CER | 382 | 18,90 | 15,85 | −3,06 |
| ja_jp | CER | 650 | 19,22 | 18,25 | −0,98 |
| yue_hant_hk | CER | 819 | 26,12 | 25,54 | −0,58 |
| de_de | WER | 862 | 38,51 | 36,74 | −1,76 |
| fr_fr | WER | 676 | 43,45 | 42,15 | −1,30 |
| es_419 | WER | 908 | 31,45 | 30,56 | −0,89 |
| it_it | WER | 865 | 46,24 | 44,39 | −1,85 |
| nl_nl | WER | 364 | 48,13 | 46,82 | −1,30 |
| pl_pl | WER | 758 | 74,88 | 73,03 | −1,85 |
| Micro promedio | | | 30,39 | 29,14 | −1,24 |
| Macro promedio | | | 34,14 | 32,78 | −1,37 |

Conjuntos de test estándar:

| Corpus | Métrica | Base | Modelo |
|---|---|---:|---:|
| ASCEND test (chino-inglés mezclado) | MER | 13,91 | 12,43 |
| ReazonSpeech ja test | CER | 21,31 | 19,28 |
| LibriSpeech test-clean | WER | 5,91 | 5,55 |
| AISHELL-1 dev | CER | 4,12 | 3,91 |
| ja_local_1k | CER | 12,88 | 12,06 |

Rendimiento en audio largo (misma grabación segmentada en ventanas fijas, CER):

| Duración del segmento | Base | Modelo |
|---|---:|---:|
| 30 s | 28,1% | 18,4% |
| 20 s | 28,7% | 17,5% |
| 15 s | 27,6% | 17,8% |
| 8 s | 27,3% | 20,6% |

Términos de dominio (955 segmentos propios, 47 términos, 1.158 apariciones, decodificación greedy):

| Ámbito | Base | Modelo |
|---|---:|---:|
| 47 términos agregados | 403 (35%) | 940 (81%) |
| cann (105) | 0% | 80% |
| 昇腾 (73) | 0% | 84% |
| openai (108) | 19% | 84% |
| sglang (24) | 0% | 67% |
| hbm (14) | 7% | 100% |
| ascend (21) | 0% | 95% |
| ascend c (18) | 0% | 72% |
| zero (51) | 86% | 33% |

## Requisitos de hardware

- VRAM estimada: la cabeza CTC en int4 ocupa 44,0 MB; el codificador Qwen3-ASR-1.7B debe cargarse aparte y, en precisión de 16 bits, requiere aproximadamente 3,4 GB solo para los pesos, más memoria para activaciones y atención.
- GPU recomendadas: el entrenamiento se realizó en 8 Ascend 910B3; para inferencia se menciona `device="cuda"`, por lo que se asume compatibilidad con GPU NVIDIA. No se especifican modelos concretos de GPU para producción.
- Cabe en GPU de consumo: sí, siempre que se disponga de al menos 6-8 GB de VRAM para el codificador en FP16 o de 4-6 GB en cuantización int8/int4; la cabeza añade un consumo despreciable.
- Opciones de despliegue: PyTorch con `modeling_ctc.py` y el paquete `qwen-asr` (versión 0.0.6 documentada), safetensors, y exportación ONNX de la cabeza (repositorio qwen-ctc-a7avg5). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. La ventana de 13 fps (76,9 ms por fotograma) del codificador condiciona el coste de la alineación; no se publican cifras de RTF.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-ASR-CTC-aiinfra (este) | 85,4 M (cabeza) + codificador 1,7 B | Segmentos de 8-30 s | 12 | Apache 2.0 | Especializado en jerga de infraestructura de IA; alineación CTC |
| JazerJu/qwen3-asr-ctc (v1) | 48,3 M (cabeza) + codificador 1,7 B | no disponible | no disponible | no disponible | Predecesor sin self-conditioned; int4 de 25,1 MB; menor precisión en términos de dominio |
| Qwen3-ASR-1.7B (modelo base) | 1,7 B (codificador) | no disponible | no disponible | no disponible | Modelo completo de ASR; sirve como referencia de rendimiento en las tablas anteriores |

No se dispone de datos de benchmarks de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- El término `zero` (ZeRO de DeepSpeed) retrocede del 86% al 33% de acierto porque el corpus lo confunde con el número 0; es una regresión reconocida y no corregida.
- En pipelines de dos pasadas (CTC + LLM), la palabra `cann` se corrige erróneamente a «看» en la segunda pasada en aproximadamente el 79% de los casos, pese a que la primera pasada la acierta en el 89%; se recomienda aplicar la reescritura por coincidencia de términos directamente al texto de la segunda pasada.
- La decodificación greedy puede producir caracteres U+FFFD (medio carácter chino) de forma ocasional: 1 de 155 segmentos en el conjunto de test propio.
- El codificador no se incluye en el repositorio y debe descargarse por separado desde Qwen/Qwen3-ASR-1.7B, lo que añade dependencia de red o de un directorio local configurado mediante `QWEN3_ASR_ENCODER`.
- La integración exige construir el grafo con self-conditioning activo; omitir `self_cond` o `inter_layers` produce errores silenciosos en la salida aunque la carga de pesos no falle.
- Es necesario aplicar el parche de attention mask (`patch_qwen3_attention_mask()`) porque la versión 0.0.6 de `qwen-asr` define `_prepare_attention_mask` sin invocarla; sin el parche, la similitud coseno entre inferencia individual y por lotes cae a 0,81-0,88.
- La tasa de fotogramas del codificador es de 13 fps (76,9 ms por fotograma), no los 50 fps de Whisper o GLM; usar la fórmula incorrecta sobreestima la capacidad de la CTC en un factor de 4.
- La entrada del codificador debe ser un tensor 2D `[128, ΣT_mel]` con `feature_lens`, no un tensor 3D `[B, 128, T]`.
- Riesgo de sesgo lingüístico: el reentrenamiento se centró en chino-inglés, por lo que el rendimiento en el resto de idiomas depende del corpus base y no de la especialización.
- Riesgo de alucinación: como todo sistema ASR, puede generar texto plausible en segmentos con ruido o silencio; no se documentan mecanismos de detección de habla.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-ASR-1.7B debe verificarse por separado, ya que sus condiciones pueden diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JazerJu/qwen3-asr-ctc-aiinfra
- Modelo predecesor v1: https://huggingface.co/JazerJu/qwen3-asr-ctc
- Codificador base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Documentación de regresión a7_avg5: https://github.com/JazerJu/bench-asr-ctc/blob/main/docs/a7_avg5.md
- Cabeza ONNX qwen-ctc-a7avg5: https://huggingface.co/JazerJu/glm-asr-ctc-bench/tree/main/qwen-ctc-a7avg5
- Paper de Self-conditioned CTC: arXiv 2104.02724
