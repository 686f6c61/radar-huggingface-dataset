# Hebrish/Sabich-Parakeet-110M

## Resumen

Sabich-Parakeet-110M es un modelo de reconocimiento automatico del habla (ASR) desarrollado por el usuario Hebrish, consistente en un ajuste fino (fine-tuning) del modelo NVIDIA Parakeet TDT-CTC 110M. Su proposito es extender las capacidades del modelo base hacia el reconocimiento de habla en ingles con acento hebreo, vocabulario tecnico y situaciones de code-switching (alternancia de idiomas) entre ingles y hebreo. El modelo emplea la arquitectura FastConformer de NVIDIA con cabezas de decodificacion TDT (Token-and-Duration Transducer) y CTC, y mantiene el tamano compacto de aproximadamente 110 millones de parametros del modelo original.

La relevancia de este modelo radica en su caracter especializado: no busca competir en benchmarks generales de ASR, sino resolver un nicho concreto como es la transcripcion de dictado para hablantes nativos de hebreo que trabajan en entornos tecnicos en ingles. El ajuste incorpora datasets como Read-Aloud-Voice-Sentences y LibriSpeech ASR, y anade etiquetas de adaptacion al hablante y vocabulario tecnologico. Al estar construido sobre un modelo de 110M de parametros, esta disenado para inferencia en dispositivo (on-device) con requisitos de hardware modestos.

El acceso al modelo esta restringido (gated) en Hugging Face, lo que implica que los usuarios deben aceptar condiciones adicionales antes de descargarlo. Su licencia CC-BY-4.0 permite uso comercial con atribucion, lo que facilita su integracion en productos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificacion TDT (Token-and-Duration Transducer) y CTC |
| Parametros totales | aproximadamente 110M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), hebreo (he); incluye ingles con acento hebreo e irlandes-ingles segun etiquetas |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (repositorio NeMo, tamano 0.5 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura FastConformer, una variante eficiente del conformer que reduce el coste computacional mediante subsampling de la secuencia de entrada, combinada con dos cabezas de decodificacion: un transducer TDT (que predice conjuntamente tokens y duraciones) y una cabeza CTC. Esta doble cabeza permite flexibilidad en inferencia, pudiendo usar decodificacion greedy CTC o decodificacion transducer con mejores tasas de reconocimiento. El modelo base, NVIDIA Parakeet TDT-CTC 110M, fue entrenado originalmente por NVIDIA sobre grandes corpus de habla en ingles.

El ajuste fino realizado por Hebrish se apoya en los datasets Read-Aloud-Voice-Sentences y LibriSpeech ASR, orientados a adaptar el modelo a voces y vocabulario especificos. Las etiquetas del repositorio indican enfasis en adaptacion al hablante (speaker-adaptation), vocabulario tecnico (tech-vocabulary) y code-switching entre ingles y hebreo. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que estos datos deben considerarse no disponibles.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles y hebreo, con enfasis en habla inglesa de hablantes con acento hebreo.
- Transcripcion de dictado (dictation) para entornos de trabajo tecnico.
- Manejo de code-switching entre ingles y hebreo dentro de una misma intervencion.
- Reconocimiento de vocabulario tecnico especializado.
- Adaptacion al hablante (speaker-adaptation) segun las etiquetas del modelo.
- Inferencia en dispositivo (on-device) gracias a su tamano compacto de 110M de parametros.
- Soporte de decodificacion dual mediante cabezas TDT y CTC.
- No se ha documentado soporte de tool calling, agentes, vision ni audio mas alla del propio ASR.

## Casos de uso

- Dictado tecnico para desarrolladores israelies: el modelo transcribe intervenciones en ingles con acento hebreo y vocabulario de ingenieria, adecuado para documentar decisiones de arquitectura o escribir commits por voz.
- Transcripcion de reuniones bilingues ingles-hebreo: su capacidad de code-switching permite procesar conversaciones donde los participantes alternan idiomas, algo comun en equipos tecnologicos internacionales.
- Asistentes de voz en dispositivo: al tratarse de un modelo de 110M de parametros, puede desplegarse en portatiles o dispositivos moviles sin depender de la nube, reduciendo latencia y preservando privacidad.
- Subtitulado de contenido tecnico: transcripcion de tutoriales, charlas o podcasts en ingles con acento hebreo para generar subtitulos con terminologia especializada.
- Herramientas de accesibilidad: dictado por voz para usuarios con dificultades motoras que trabajen en entornos tecnicos en ingles o hebreo.
- Procesamiento por lotes de archivos de audio: integracion en pipelines de transcripcion masiva gracias a la libreria NeMo y a las cabezas CTC/TDT, que permiten decodificacion eficiente.
- Investigacion en ASR multilingue: punto de partida para estudiar adaptacion de modelos Parakeet a acentos y code-switching en otros pares de idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 110M de parametros, la inferencia en precision FP16 requiere aproximadamente 0,25 GB de pesos, y en FP32 alrededor de 0,5 GB; el consumo total depende del backend y del tamano del lote.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente, incluidas RTX 3060, RTX 4060, RTX 4090; tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2 GB de VRAM disponible, e incluso en CPU.
- Opciones de despliegue: NeMo (libreria nativa del modelo), NVIDIA Riva para despliegue en produccion, y potencialmente exportacion a ONNX para inferencia en dispositivo; no se ha confirmado soporte de llama.cpp, Ollama o vLLM, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| Sabich-Parakeet-110M | aproximadamente 110M | en, he | CC-BY-4.0 | no disponible | Hugging Face (gated) |
| NVIDIA Parakeet TDT-CTC 110M | aproximadamente 110M | en | CC-BY-4.0 | no disponible | Hugging Face (NVIDIA) |
| Whisper small (OpenAI) | 244M | multilingue (99 idiomas) | MIT | 30 s de audio | Hugging Face, ampliamente disponible |
| Whisper base (OpenAI) | 74M | multilingue (99 idiomas) | MIT | 30 s de audio | Hugging Face, ampliamente disponible |

Frente al modelo base de NVIDIA, Sabich anade soporte de hebreo y adaptacion a acentos, a costa de un ajuste especifico que puede degradar ligeramente el rendimiento en ingles general. Frente a Whisper small y base, Sabich es mas pequeno que Whisper small y similar a Whisper base, pero esta especializado en el par ingles-hebreo en lugar de cubrir 99 idiomas; Whisper ofrece mayor cobertura linguistica y una licencia mas permisiva (MIT), mientras que Sabich ofrece mejor adaptacion al nicho concreto de hablantes de hebreo en entornos tecnicos.

## Limitaciones y advertencias

- El modelo esta especializado en un nicho muy concreto (ingles con acento hebreo, vocabulario tecnico, code-switching), por lo que su rendimiento en ingles general o en otros idiomas puede ser inferior al del modelo base.
- No se han publicado benchmarks que permitan cuantificar su calidad frente a alternativas; se desconoce su tasa de error real.
- Riesgo de alucinacion en transcripciones con audio ruidoso o acentos no representados en el ajuste fino.
- La cobertura linguistica se limita a ingles y hebreo; no es adecuado para otros idiomas.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede retrasar su adopcion.
- Aunque la licencia CC-BY-4.0 permite uso comercial con atribucion, conviene verificar las condiciones del modelo base de NVIDIA y de los datasets utilizados en el ajuste.
- El modelo tiene pocas descargas y ninguna valoracion en Hugging Face, lo que sugiere una validacion comunitaria limitada; no se recomienda su uso en produccion critica sin evaluacion propia.
- No se dispone de informacion sobre cuantizaciones disponibles ni sobre el formato exacto de pesos, lo que puede complicar el despliegue fuera del ecosistema NeMo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hebrish/Sabich-Parakeet-110M
- Modelo base NVIDIA Parakeet TDT-CTC 110M: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Dataset Read-Aloud-Voice-Sentences: https://huggingface.co/datasets/danielrosehill/Read-Aloud-Voice-Sentences
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
- Libreria NeMo de NVIDIA: https://github.com/NVIDIA/NeMo
