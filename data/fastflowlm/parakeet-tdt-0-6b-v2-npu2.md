# FastFlowLM/Parakeet-TDT-0.6B-v2-NPU2

## Resumen

Parakeet-TDT-0.6B-v2-NPU2 es una réplica del modelo de reconocimiento automático del habla (ASR) `nvidia/parakeet-tdt-0.6b-v2`, publicada por el usuario FastFlowLM con el sufijo NPU2, que sugiere una variante orientada a ejecución en unidades de procesamiento neuronal. El modelo original lo desarrolla NVIDIA y está diseñado para transcripción de audio en inglés con alta calidad, incluyendo puntuación automática, capitalización y predicción de marcas temporales a nivel de palabra.

Se trata de un modelo de 617,8 millones de parámetros basado en la arquitectura FastConformer XL con decodificador TDT (Token-and-Duration Transducer). Su relevancia radica en que combina una precisión competitiva en benchmarks estándar de ASR con un rendimiento muy alto en velocidad de transcripción (RTFx de 3380 en el leaderboard HF-Open-ASR con batch 128), lo que lo hace adecuado para procesar audio de larga duración en una sola pasada, hasta 24 minutos por segmento.

La ficha se centra en la información disponible en el repositorio de Hugging Face; los detalles específicos de la variante NPU2 (diferencias respecto al modelo original de NVIDIA) no están documentados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer XL con decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | 617.875.078 (aproximadamente 0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | segmentos de audio de hasta 24 minutos en una sola pasada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (librería NeMo, PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura FastConformer XL, una variante optimizada del Conformer para procesamiento de audio, integrada con un decodificador TDT (Token-and-Duration Transducer). El decodificador TDT predice conjuntamente tokens y duraciones, lo que permite una decodificación más eficiente que los transductores tradicionales. El modelo se entrena con atención completa (full attention), lo que habilita la transcripción de segmentos de audio de hasta 24 minutos en una única pasada sin necesidad de fragmentación.

Los datos de entrenamiento provienen de los conjuntos `nvidia/Granary` y `nvidia/nemo-asr-set-3.0`, según los metadatos del repositorio. No se dispone en la información proporcionada del número exacto de horas de audio, la composición detallada del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO (poco habituales en modelos ASR). La innovación técnica destacable es la combinación FastConformer-TDT con atención completa, que logra un RTFx de 3380 en el leaderboard HF-Open-ASR (batch 128), además de soporte para predicción de timestamps a nivel de palabra y puntuación/capitalización automáticas.

## Capacidades

- Reconocimiento automático del habla en inglés con transcripción de alta calidad.
- Predicción de marcas temporales a nivel de palabra (word-level timestamps).
- Puntuación automática y capitalización en la salida transcrita.
- Buen rendimiento en números hablados y transcripción de letras de canciones.
- Procesamiento de audio de larga duración (hasta 24 minutos por segmento) en una sola pasada.
- No es un modelo generativo de texto ni soporta tool calling, agentes o razonamiento multi-paso; su única tarea es ASR.
- Capacidad multilingüe: no disponible en esta versión (solo inglés; existe una versión v3 multilingüe con 25 idiomas europeos según la model card).

## Casos de uso

- Transcripción de reuniones y conferencias: el modelo puede procesar grabaciones de hasta 24 minutos en una sola pasada con timestamps por palabra, lo que facilita la generación de actas y la búsqueda dentro del audio. Su WER de 11,16 en AMI (Meetings test) lo hace adecuado para audio de reuniones con múltiples hablantes.
- Subtitulado automático de vídeo: la predicción de timestamps a nivel de palabra permite alinear subtítulos con precisión, y la puntuación automática reduce el postprocesado necesario.
- Transcripción de llamadas de atención al cliente: el modelo puede transcribir conversaciones telefónicas o de centro de contacto en inglés con buena robustez, integrándose en pipelines de análisis de calidad y cumplimiento.
- Generación de actas de earnings calls y audio financiero: su WER de 11,15 en Earnings-22 lo posiciona para transcripción de audio corporativo y financiero, donde la terminología y los números hablados son frecuentes.
- Indexación y búsqueda de archivos de audio: al combinar timestamps por palabra con alta velocidad de procesamiento (RTFx 3380), es viable transcribir grandes volúmenes de audio para construir índices de búsqueda textual.
- Transcripción de contenido multimedia y podcasts: la capacidad de procesar segmentos largos y la robustez en letras de canciones y números hablados lo hacen útil para transcripción de podcasts, entrevistas y contenido musical.
- Pipelines de ASR en producción con requisitos de latencia: el alto RTFx permite procesar audio en tiempo real o casi real en servidores con GPU, reduciendo el coste por hora de audio transcrito.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Dataset | Metrica | Valor |
|---|---|---|
| LibriSpeech (clean) | Test WER | 1,69 |
| LibriSpeech (other) | Test WER | 3,19 |
| SPGI Speech | Test WER | 2,17 |
| TED-LIUM v3 | Test WER | 3,38 |
| Vox Populi (en) | Test WER | 5,95 |
| GigaSpeech | Test WER | 9,74 |
| Earnings-22 | Test WER | 11,15 |
| AMI (Meetings test, ihm) | Test WER | 11,16 |

Además, la model card declara un RTFx de 3380 en el leaderboard HF-Open-ASR con batch size 128, con la advertencia de que el rendimiento RTFx puede variar según la duración del audio y el tamaño de batch.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 617,8 millones de parámetros en precisión completa (fp32) serían aproximadamente 2,5 GB de pesos, y en fp16/bf16 alrededor de 1,2 GB, más memoria para activaciones y buffers de audio.
- GPU recomendadas: no especificadas en la información proporcionada. El sufijo NPU2 del repositorio sugiere orientación a NPU (unidades de procesamiento neuronal), pero no se detallan modelos concretos.
- Cabe en GPU de consumo: por el tamaño del modelo (0,6B parámetros) es previsible que quepa en GPUs de consumo con suficiente VRAM (por ejemplo, RTX 3060 o superiores), aunque no hay confirmación en la información disponible.
- Opciones de despliegue: librería NeMo (PyTorch); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ASR de este tipo.
- Latencia y throughput: RTFx de 3380 con batch 128 en el leaderboard HF-Open-ASR (dato declarado por el autor); no se proporcionan cifras de latencia por segmento.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| Parakeet-TDT-0.6B-v2-NPU2 (este) | 617,8M | inglés | CC-BY-4.0 | Variante NPU2 publicada por FastFlowLM; WER 1,69 en LibriSpeech clean |
| nvidia/parakeet-tdt-0.6b-v2 | 0,6B | inglés | CC-BY-4.0 | Modelo original de NVIDIA; misma arquitectura FastConformer-TDT |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6B | 25 idiomas europeos | no disponible en la información | Versión multilingüe anunciada en la model card como sucesora |
| Whisper large-v3 (referencia de la categoría) | aproximadamente 1,55B | multilingüe | no disponible en la información | Modelo ASR ampliamente usado; no se aportan datos comparativos en la información proporcionada |

No se dispone en la información proporcionada de una comparativa cuantitativa directa con modelos alternativos más allá de los datos de la propia model card.

## Limitaciones y advertencias

- Solo soporta inglés; no es adecuado para transcripción en castellano ni otros idiomas (para ello existe la versión v3 multilingüe).
- El WER en audio de reuniones (AMI, 11,16) y financiero (Earnings-22, 11,15) es notablemente superior al de audio limpio (LibriSpeech clean, 1,69), lo que refleja la dificultad de audio con solapamiento de hablantes, ruido y terminología específica.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index.
- La variante NPU2 no documenta en la información disponible qué cambios introduce respecto al modelo original de NVIDIA; se desconoce si el rendimiento o los requisitos de hardware difieren.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y ausencia de validación comunitaria.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero exige cumplir sus términos de atribución.
- Al ser un modelo ASR, no genera texto libre ni razona; no debe usarse para tareas de generación, agentes o tool calling.
- Riesgo de errores en nombres propios, jerga y números hablados pese a la mejora declarada; se recomienda validación en el dominio de producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FastFlowLM/Parakeet-TDT-0.6B-v2-NPU2
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Versión multilingüe v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/nvidia/parakeet-tdt-0.6b-v2
- Documentación de NeMo ASR (FastConformer): https://docs.nvidia.com/deeplearning/nemo/user-guide/docs/en/main/asr/models.html#fast-conformer
- Documentación de NeMo Framework ASR: https://docs.nvidia.com/nemo-framework/user-guide/latest/nemotoolkit/asr/models.html
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/legalcode.en
- Papers citados en los tags: arXiv:2305.05084, arXiv:2304.06795, arXiv:2406.00899, arXiv:2410.01036, arXiv:2505.13404
- Portal de desarrolladores de NVIDIA: https://developer.nvidia.com
- NVIDIA Riva Speech: https://developer.nvidia.com/riva
