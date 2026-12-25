# INGMUYLEANG/sota-khmer-asr

## Resumen

Sota (សោតៈ) Khmer ASR es un modelo de reconocimiento automático del habla (ASR) especializado en jemer (khmer), desarrollado por el usuario INGMUYLEANG y publicado en Hugging Face bajo el identificador `INGMUYLEANG/sota-khmer-asr`. El modelo emplea una arquitectura Conformer con cabecera CTC y se distribuye en formato ONNX cuantizado a int8, con un tamaño de repositorio de 0,7 GB, lo que lo orienta a inferencia en dispositivo (on-device) y despliegue ligero.

El modelo resuelve el problema del ASR de baja latencia y bajo coste computacional para jemer, un idioma con recursos limitados en comparación con el inglés. Su relevancia actual radica en que combina una arquitectura moderna (Conformer + CTC) con cuantización int8 y exportación ONNX, lo que permite ejecutarlo en hardware modesto sin depender de GPUs de datacenter. El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar los pesos.

La model card declara resultados de CER (Character Error Rate) de 3,33 sobre un conjunto de test propio de 12,0 horas (6.513 clips, 16 hablantes no vistos) y de 7,81 sobre el test de FLEURS en jemer, ambos con beam 5. Estos datos son declarados por el autor y no están verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con cabecera CTC |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada no especificada) |
| Tipos de cuantizacion | int8 (exportacion ONNX) |
| Idiomas soportados | jemer (km), ingles (en) |
| Licencia | sota-free-use (etiquetada como `license:other` en Hugging Face) |
| Formato de pesos | ONNX (cuantizado int8) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura Conformer, que combina bloques de auto-atención con convoluciones para capturar dependencias locales y globales en la secuencia de audio, y utiliza una cabecera CTC (Connectionist Temporal Classification) para la transcripción sin necesidad de alineamiento explícito. Esta combinación es habitual en ASR de alto rendimiento y permite decodificación con beam search (la model card reporta resultados con beam 5).

No se dispone de información detallada sobre el número de tokens o horas de audio empleados en el entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO (poco habituales en ASR). La model card referencia un dataset propio (`muyleanging/Sota-ASR-Khmer-Data-Preview`) y dos artículos de arXiv (2509.24650 y 2205.12446), pero los detalles de entrenamiento no están disponibles en la información proporcionada. La cuantización int8 y la exportación a ONNX son las innovaciones técnicas destacables de cara al despliegue.

## Capacidades

- Reconocimiento automático del habla en jemer (khmer), con soporte declarado también para inglés.
- Transcripción con decodificación CTC y beam search (beam 5 reportado en los benchmarks).
- Inferencia en dispositivo (on-device) gracias a la exportación ONNX e cuantización int8.
- Modelo ligero (repositorio de 0,7 GB) apto para entornos con recursos limitados.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, visión, audio más allá del ASR, ni modos especiales como thinking mode.

## Casos de uso

- Transcripción de audio en jemer en dispositivos móviles o embebidos: el formato ONNX int8 y el tamaño reducido permiten ejecutar el modelo localmente sin conexión, útil para aplicaciones de dictado o notas de voz en zonas con conectividad limitada.
- Subtitulado y transcripción de contenido audiovisual en jemer: el modelo puede procesar clips de audio para generar transcripciones que alimenten pipelines de subtitulado o indexación de vídeo.
- Atención al cliente en jemer: integrado en un sistema de telefonía o mensajería de voz, el modelo transcribe las intervenciones del usuario para su posterior procesamiento por un sistema de comprensión o enrutamiento.
- Archivado y búsqueda de grabaciones: transcripción masiva de grabaciones (por ejemplo, llamadas, entrevistas o reuniones) para habilitar búsqueda por texto sobre audio histórico en jemer.
- Accesibilidad: generación de transcripciones en tiempo real o diferido para personas con discapacidad auditiva en contextos donde se hable jemer.
- Evaluación y anotación de datos: uso del modelo como pre-anotador en proyectos de creación de corpus de voz en jemer, reduciendo el esfuerzo manual de transcripción.
- Sistemas de voz a texto en entornos con requisitos de privacidad: al ejecutarse on-device, el audio no necesita salir del dispositivo, lo que facilita el cumplimiento de requisitos de privacidad.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Conjunto de evaluacion | Metrica | Valor | Configuracion |
|---|---|---|---|
| Sota held-out test (12,0 h, 6.513 clips, 16 hablantes no vistos) | CER | 3,33 | beam 5, v4b |
| FLEURS Khmer test | CER | 7,81 | beam 5, v4b |

No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, WER en otros conjuntos, MMLU, HumanEval u otros) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,7 GB en formato ONNX int8, por lo que la huella en memoria es reducida y compatible con CPU y GPUs de gama baja.
- GPU recomendadas: no se especifican; por el tamaño y la cuantización int8, el modelo es apto para ejecución en CPU y en GPUs consumer (por ejemplo, RTX 3060 o superiores) sin requisitos de datacenter.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna e incluso en CPU, dado el tamaño del repositorio (0,7 GB).
- Opciones de despliegue: ONNX Runtime (formato nativo del modelo); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un modelo ASR Conformer.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos comparables de ASR en jemer (por ejemplo, modelos de la familia Whisper ajustados a jemer u otros Conformer específicos) con los que establecer una comparativa rigurosa de parámetros, contexto, rendimiento y licencia. Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks (CER 3,33 y 7,81) son declarados por el autor y no están verificados de forma independiente; deben interpretarse con cautela.
- El acceso al repositorio está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede afectar a la automatización de pipelines.
- La licencia se etiqueta como `license:other` y el campo de licencia indica `sota-free-use`; no se detallan en la información disponible las restricciones exactas para uso comercial, por lo que conviene revisar los términos completos antes de un despliegue en producción.
- El soporte de idiomas se limita a jemer e inglés; no hay información sobre el rendimiento en otros idiomas ni sobre code-switching.
- No se dispone de información sobre sesgos conocidos, tasas de alucinación en transcripción, ni sobre el comportamiento con audio ruidoso, acentos o hablantes fuera de la distribución de entrenamiento.
- No se especifican los requisitos de ventana de audio ni la longitud máxima de entrada, lo que limita la planificación de despliegues con clips largos.
- Al ser un modelo ASR (no un LLM), no ofrece capacidades de razonamiento, tool calling ni generación de texto libre; su uso debe restringirse a transcripción.

## Enlaces

- Hugging Face: https://huggingface.co/INGMUYLEANG/sota-khmer-asr
- Dataset referenciado: https://huggingface.co/datasets/muyleanging/Sota-ASR-Khmer-Data-Preview
- Articulo arXiv 2509.24650: https://arxiv.org/abs/2509.24650
- Articulo arXiv 2205.12446: https://arxiv.org/abs/2205.12446
