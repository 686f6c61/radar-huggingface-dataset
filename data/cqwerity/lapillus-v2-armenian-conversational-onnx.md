# cqwerity/lapillus-v2-armenian-conversational-onnx

## Resumen

Chepr Armenian ONNX es una exportación a ONNX del modelo de reconocimiento automático del habla (ASR) Lapillus-v2, desarrollado por el usuario cqwerity como parte de la aplicación de dictado Chepr. Se trata de un ajuste fino de davitlive5/Lapillus-v2, un FastConformer híbrido RNN-T/CTC de 115 millones de parámetros especializado en armenio oriental, que a su vez deriva del modelo de NVIDIA stt_hy_fastconformer_hybrid_large_pc. En esta variante solo se emplea la rama RNN-T.

El objetivo del modelo es transcribir habla conversacional cotidiana en armenio (pódcasts, programas de comedia y debate, entrevistas de radio) con una precisión superior a la del modelo base en ese dominio, manteniendo un tamaño reducido y un formato ONNX listo para desplegar en entornos con recursos limitados. La relevancia actual reside en que cubre una lengua de bajos recursos y un registro informal (habla espontánea) con un artefacto cuantizado de aproximadamente 0,7 GB, fácilmente integrable en aplicaciones de dictado o pipelines de subtitulado.

La principal advertencia es que las transcripciones de entrenamiento y de evaluación son pseudoetiquetas generadas por Gemini, no transcripciones humanas, por lo que las métricas reflejan concordancia con ese modelo, no con anotación humana. La versión está marcada como experimental y su licencia es CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer híbrido RNN-T/CTC (solo rama RNN-T en este repo), exportado a ONNX |
| Parametros totales | 115 M (según model card: modelo base de 115M; variante híbrida RNN-T/CTC) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el encoder acepta secuencias variables de features log-mel de 80 bins, forma [B, 80, T]) |
| Tipos de cuantizacion | FP32 y int8 dinámico (QUInt8), con convoluciones del encoder en float |
| Idiomas soportados | armenio (hy) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (hy-encoder.onnx, hy-decoder_joint.onnx; versiones int8 con sufijo .int8.onnx) |

Datos adicionales: vocabulario de 1024 tokens con blank en el id 1024; entradas del encoder `audio_signal` [B, 80, T] y `length`; entradas del decoder/joint `encoder_outputs`, `targets`, `target_length` y dos estados LSTM. Tamaño del repositorio: 0,7 GB.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer en configuración híbrida RNN-T/CTC, aunque esta exportación conserva únicamente la rama RNN-T para la decodificación. La rama RNN-T combina un predicador con estados LSTM y una cabecera joint sobre las salidas del encoder, lo que permite decodificación en streaming o por lotes con secuencias de longitud variable.

El ajuste fino se realizó sobre el modelo base davitlive5/Lapillus-v2 (ell mismo derivado de NVIDIA stt_hy_fastconformer_hybrid_large_pc) con aproximadamente 17 horas de habla conversacional: pódcasts, programas de comedia y debate, entrevistas de radio y un pequeño conjunto de grabaciones privadas, mezcladas con audio de entrenamiento de FLEURS en armenio. Las transcripciones conversacionales son pseudoetiquetas generadas por Gemini y se eliminaron los sonidos de duda. Se entrenaron todas las capas durante 2.800 pasos con una tasa de aprendizaje máxima de 4e-5. No se publican datos ni transcripciones en el repositorio.

## Capacidades

- Reconocimiento automático del habla en armenio (variante oriental) sobre audio conversacional y lectura.
- Transcripción de audio de longitud variable mediante features log-mel de 80 bins.
- Decodificación RNN-T con soporte de ajustes de decodificación como la penalización de blank.
- Exportación ONNX con versiones FP32 e int8 dinámico para despliegue en CPU y GPU sin framework NeMo en tiempo de inferencia.
- No dispone de soporte documentado de diarización, puntuación, marcas de tiempo ni traducción.
- No dispone de soporte documentado de tool calling, agentes ni multimodalidad (solo audio a texto).

## Casos de uso

- Subtitulado de pódcasts y programas de entretenimiento en armenio: el modelo está ajustado específicamente con audio de pódcasts, comedia y radio, lo que reduce los errores propios del habla espontánea en comparación con el modelo base.
- Aplicación de dictado en tiempo real: el formato ONNX int8 y el tamaño de 0,7 GB permiten ejecutar la inferencia en dispositivos cliente sin GPU dedicada, integrándolo en la app Chepr o en aplicaciones similares.
- Transcripción de entrevistas de radio: la combinación de FLEURS y audio radiofónico en el entrenamiento busca mantener robustez tanto en habla leída como conversacional.
- Generación de transcripciones para archivos de audio en servidores: la versión FP32 permite mayor precisión en pipelines por lotes con GPU.
- Indexación y búsqueda de audio archivado en armenio: las transcripciones generadas pueden alimentar un motor de búsqueda textual sobre catálogos de pódcast.
- Investigación en ASR para lenguas de bajos recursos: el modelo sirve como referencia para comparar estrategias de pseudoetiquetado y ajuste fino en armenio.
- Integración en herramientas de accesibilidad: transcripción de audio para usuarios con discapacidad auditiva en contenido armenio, desplegando la versión int8 en entornos sin aceleración dedicada.

## Benchmarks y rendimiento

Tasa de error de caracteres (CER) en int8, evaluación sobre clips completos, con `և` y `եւ` tratados como equivalentes. Los 23 vídeos de prueba no se usaron en entrenamiento ni ajuste y se puntuaron una sola vez. Las referencias son también pseudoetiquetas de Gemini, por lo que las cifras reflejan concordancia con Gemini.

| Audio de prueba | Lapillus-v2 | Chepr | Chepr + penalización de blank 1.0 |
|---|---|---|---|
| Programas ausentes del entrenamiento (13 vídeos) | 12,16 | 10,77 | 10,27 |
| Episodios de pódcast (10 vídeos) | 14,99 | 14,01 | 12,93 |
| Conjunto total | 13,59 | 12,41 | 11,61 |

Además, en una muestra de FLEURS en armenio (habla leída) el CER no cambia: 4,6 antes frente a 4,5 después. La penalización de blank se aplica en el decodificador restando 1,0 de la puntuación del blank antes de elegir el mejor token; a partir de 2,0 el modelo añade texto no pronunciado.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 115 M de parámetros, la versión FP32 ocupa aproximadamente 0,46 GB en pesos y la int8 en torno a 0,12 GB (estimación a partir del número de parámetros; el repo completo mide 0,7 GB e incluye ambas variantes).
- GPU recomendadas: cualquier GPU consumer moderna, incluidas RTX 3060, RTX 4090 y similares, es suficiente para inferencia por lotes; para servidores, A100, H100 o T4 funcionan sin problema.
- Cabida en GPU consumer: sí, con margen amplio; incluso puede ejecutarse en CPU con la versión int8.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA o CoreML/OpenVINO como proveedores), así como frameworks compatibles con ONNX. No se documenta despliegue directo con vLLM, TGI o llama.cpp, ya que no son aplicables a un modelo ASR ONNX.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER conversacional | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chepr Armenian ONNX (este modelo) | 115 M | secuencias variables | 11,61 (con penalización blank) sobre el conjunto de prueba | CC BY 4.0 | ONNX FP32 e int8 |
| davitlive5/Lapillus-v2 | 115 M | secuencias variables | 13,59 sobre el conjunto de prueba | no indicado en la información disponible (modelo base) | disponible en Hugging Face |
| NVIDIA stt_hy_fastconformer_hybrid_large_pc | no disponible | secuencias variables | no disponible (modelo original en inglés y otros idiomas; base de la cadena) | no disponible | disponible en Hugging Face |
| FLEURS baseline en armenio | no disponible | no disponible | CER 4,6 (habla leída) en Lapillus-v2, 4,5 en Chepr | no disponible | referencia externa |

La comparación se limita a la cadena de derivación documentada en la model card; no se dispone de datos de otros modelos ASR en armenio para una comparativa más amplia.

## Limitaciones y advertencias

- Las transcripciones de entrenamiento y de evaluación son pseudoetiquetas de Gemini, no anotaciones humanas; los CER reflejan la concordancia con Gemini y no la precisión frente a transcripción humana.
- Los sonidos de duda se eliminaron de las transcripciones de entrenamiento, por lo que el modelo puede no transcribir de forma fiel ese fenómeno del habla espontánea.
- El presentador del pódcast aparece en el entrenamiento, mientras que los invitados con nombre no; el rendimiento puede degradarse en voces no vistas.
- La penalización de blank no forma parte de los archivos: debe configurarse en el decodificador; a partir de 2,0 el modelo añade texto no pronunciado.
- Solo cubre armenio oriental; no hay capacidades multilingües ni traducción.
- Modelo marcado como experimental; no se documenta estabilidad en producción ni pruebas con datos humanos.
- Licencia CC BY 4.0: permite uso comercial con atribución obligatoria a davitlive5 (Lapillus-v2) y NVIDIA (modelo base).
- No se publican ni audio ni transcripciones en el repositorio, lo que limita la reproducibilidad del ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/cqwerity/lapillus-v2-armenian-conversational-onnx
- Modelo base: https://huggingface.co/davitlive5/Lapillus-v2
- Modelo original de NVIDIA: https://huggingface.co/nvidia/stt_hy_fastconformer_hybrid_large_pc
- Documentación de NVIDIA NeMo: no disponible en la búsqueda
- Artículo técnico o paper: no disponible en la búsqueda
- Repositorio de código o demo: no disponible en la búsqueda
