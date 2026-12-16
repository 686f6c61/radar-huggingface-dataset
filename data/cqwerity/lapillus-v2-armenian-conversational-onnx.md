# cqwerity/lapillus-v2-armenian-conversational-onnx

## Resumen

Lapillus-v2 Armenian Conversational ONNX es un modelo de reconocimiento automático del habla (ASR) en armenio oriental, publicado por el usuario cqwerity como una versión ajustada (fine-tuned) de davitlive5/Lapillus-v2 y exportada a formato ONNX. El modelo base es un FastConformer híbrido RNN-T/CTC de 115 millones de parámetros, derivado a su vez del modelo de NVIDIA stt_hy_fastconformer_hybrid_large_pc. En esta variante solo se conserva la rama RNN-T.

El ajuste se ha orientado a voz conversacional en armenio: alrededor de 17 horas de audio de podcasts, programas de comedia y tertulias, entrevistas de radio y grabaciones privadas, mezcladas con audio de entrenamiento de FLEURS en armenio. El resultado es un modelo experimental de 0,7 GB de tamaño de repositorio, distribuido en FP32 e int8 dinámico, con licencia CC BY 4.0.

Su relevancia radica en que cubre un nicho poco atendido (ASR conversacional en armenio) y lo hace en un formato ONNX ligero, apto para despliegue en entornos sin GPU de gran capacidad. No obstante, las transcripciones de entrenamiento y de referencia son pseudoetiquetas generadas por Gemini, por lo que las métricas publicadas miden acuerdo con Gemini y no con transcripciones humanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer híbrido RNN-T/CTC (solo rama RNN-T en esta variante) |
| Parametros totales | 115 M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; entrada log-mel de 80 bins, sin ventana de contexto textual publicada) |
| Tipos de cuantizacion | FP32 y int8 dinamico (QUInt8); las convoluciones del encoder permanecen en float |
| Idiomas soportados | Armenio (código `hy`, armenio oriental) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`hy-encoder.onnx`, `hy-decoder_joint.onnx`, y variantes `.int8.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer híbrida de NVIDIA NeMo, que combina un encoder Conformer con subsampling rápido de secuencias y una cabeza de decodificación conjunta RNN-T (red neuronal recurrente con transductor). En esta versión solo se exporta y utiliza la rama RNN-T, descartando la rama CTC del modelo base. El encoder consume características log-mel de 80 bins con forma `audio_signal` [B, 80, T] y longitud `length`; el decodificador/joint recibe `encoder_outputs`, `targets`, `target_length` y dos estados LSTM. El vocabulario es de 1024 tokens con el token blank en el id 1024.

El entrenamiento consistió en 2800 pasos con un learning rate máximo de 4e-5, actualizando todas las capas. Los datos son aproximadamente 17 horas de habla conversacional (podcasts, comedia, tertulias, entrevistas de radio y un pequeño conjunto de grabaciones privadas) mezcladas con audio de entrenamiento de FLEURS en armenio. Un punto crítico es que las transcripciones conversacionales son pseudoetiquetas generadas por Gemini, no transcripciones humanas, y se eliminaron los sonidos de duda o hesitación. No se publica información sobre tokens de audio procesados ni sobre técnicas de regularización o aumento de datos más allá de lo indicado.

## Capacidades

- Reconocimiento automático del habla en armenio oriental, orientado a voz conversacional (podcasts, entrevistas, tertulias).
- Transcripción de audio en formato log-mel de 80 bins mediante inferencia ONNX.
- Decodificación RNN-T con control del blank penalty (restar 1,0 a la puntuación del blank antes de elegir el mejor token).
- Funciona tanto en FP32 como en int8 dinámico, con encoder y decoder/joint separados.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales: es un modelo puramente ASR.
- Capacidad multilingüe limitada al armenio (`hy`); no se documenta soporte de otros idiomas.
- No dispone de modo de pensamiento ni de salida de texto generativo más allá de la transcripción.

## Casos de uso

- Transcripción de podcasts y programas de radio en armenio: el modelo se ha ajustado específicamente con audio conversacional de podcasts y tertulias, por lo que es adecuado para generar transcripciones de episodios completos con un pipeline ONNX ligero.
- Subtitulado de entrevistas y paneles de discusión: la rama RNN-T permite decodificación en streaming o por clips, útil para generar subtítulos en armenio de contenido conversacional.
- Archivado y búsqueda de contenido audiovisual en armenio: al transcribir grabaciones de radio y televisión, se habilita la indexación y búsqueda textual sobre archivos de audio históricos.
- Asistentes de voz y atención al cliente en armenio: el modelo puede integrarse en sistemas de reconocimiento de voz para atención telefónica o chatbots de voz, siempre que se acepte el rendimiento experimental y se valide con datos propios.
- Investigación en ASR de bajos recursos: sirve como punto de partida para experimentos de ajuste fino en armenio, dado su tamaño reducido (115 M) y su formato ONNX portable.
- Despliegue en dispositivos con recursos limitados: la versión int8 dinámica y el tamaño de 0,7 GB permiten ejecutar el modelo en CPUs o GPUs modestas para aplicaciones de transcripción local.
- Evaluación comparativa de pseudoetiquetado: puede usarse para estudiar el impacto de entrenar con pseudoetiquetas de Gemini frente a transcripciones humanas en lenguas de bajos recursos.

## Benchmarks y rendimiento

Los resultados publicados son de tasa de error de caracteres (CER) en int8, clips completos, tratando `և` y `եւ` como equivalentes. Las 23 grabaciones de test no se usaron en entrenamiento ni ajuste y se puntuaron una sola vez. Las referencias son también pseudoetiquetas de Gemini, por lo que los números reflejan acuerdo con Gemini, no con un humano.

| Audio de test | Lapillus-v2 | Este modelo | Este modelo + blank penalty 1.0 |
|---|---|---|---|
| Programas ausentes del entrenamiento (13 vídeos) | 12,16 | 10,77 | 10,27 |
| Episodios de podcast (10 vídeos) | 14,99 | 14,01 | 12,93 |
| Conjunto total | 13,59 | 12,41 | 11,61 |

Una muestra de FLEURS en armenio (habla leída) permanece sin cambios: CER 4,6 antes y 4,5 después. El blank penalty es un ajuste del decodificador, no forma parte de los ficheros: se resta 1,0 a la puntuación del blank antes de elegir el mejor token. A partir de 2,0 el modelo añade texto que no se dijo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 115 M de parámetros, el modelo FP32 ocupa aproximadamente 0,46 GB en pesos y la versión int8 alrededor de 0,12 GB, más el estado del encoder y del decodificador.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 2 GB de VRAM debería ser suficiente (GTX 1650, RTX 3050, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer actuales, e incluso en CPU mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cqwerity/lapillus-v2-armenian-conversational-onnx | 115 M | no disponible | CER 11,61 (total, con blank penalty 1.0) | CC BY 4.0 | Hugging Face, ONNX |
| davitlive5/Lapillus-v2 | 115 M | no disponible | CER 13,59 (total) | no disponible | Hugging Face |
| nvidia/stt_hy_fastconformer_hybrid_large_pc | no disponible (modelo base) | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la información disponible; no se han encontrado otros modelos ASR en armenio comparables en la búsqueda.

## Limitaciones y advertencias

- Las transcripciones de entrenamiento y las referencias de test son pseudoetiquetas generadas por Gemini, no transcripciones humanas; las métricas miden acuerdo con Gemini y pueden no reflejar la calidad real frente a habla humana.
- Se eliminaron los sonidos de hesitación de las transcripciones, lo que puede degradar la transcripción de habla espontánea con muletillas.
- El modelo es experimental y solo se ha validado en armenio oriental; no hay garantías para otros dialectos o acentos.
- El blank penalty debe ajustarse con cuidado: a partir de 2,0 el modelo añade texto que no se dijo.
- El presentador del podcast aparece en el entrenamiento, pero los invitados con nombre no; esto puede sesgar la evaluación hacia voces conocidas.
- La licencia CC BY 4.0 exige atribución a davitlive5 (Lapillus-v2) y a NVIDIA (modelo base); es compatible con uso comercial siempre que se respete la atribución.
- No se incluyen audio ni transcripciones en el repositorio, lo que dificulta la reproducibilidad del ajuste.
- El modelo solo cubre la rama RNN-T; no se ofrece la rama CTC del modelo base.
- Riesgo de alucinación en ASR: como todo modelo de reconocimiento, puede insertar o omitir palabras, especialmente con audio ruidoso o voces no vistas.

## Enlaces

- Hugging Face: https://huggingface.co/cqwerity/lapillus-v2-armenian-conversational-onnx
- Modelo base Lapillus-v2: https://huggingface.co/davitlive5/Lapillus-v2
- Modelo original de NVIDIA: https://huggingface.co/nvidia/stt_hy_fastconformer_hybrid_large_pc
