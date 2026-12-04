# Dmitriy-yiu/sherpa-onnx-nemo-transducer-punct-giga-am-v4-ru-en-2026-11-28

## Resumen

Este repositorio contiene una conversión no oficial del modelo GigaAM-v4 (variante `v4_rnnt`) al formato NeMo transducer que consume sherpa-onnx. GigaAM es una familia de modelos de reconocimiento automático del habla desarrollada por Salute Developers (Sber), y en esta ficha se distribuye como un paquete listo para inferencia offline con la librería sherpa-onnx. El modelo realiza transcripción de audio en ruso e inglés con puntuación y capitalización integradas, gracias a la cabeza `e2e` del modelo de doble cabeza original.

El artefacto es puramente de inferencia: no se publican pesos en formato de entrenamiento, sino tres grafos ONNX (encoder, decoder y joiner) más el vocabulario de tokens. El encoder está cuantizado a int8, lo que reduce el tamaño total del paquete a unos 0,2 GB. Funciona en modo offline (contexto completo), con 64 bins mel, y está probado con sherpa-onnx 2.0.3 usando `model_type="nemo_transducer"`.

Su relevancia práctica es alta para quien necesite ASR bilingüe ruso-inglés en producción sin dependencias de nube: el paquete se integra directamente en el ecosistema sherpa-onnx, admite decodificación con `modified_beam_search` y refuerzo de hotwords, y la licencia MIT del modelo base permite uso comercial. No obstante, al ser una conversión no oficial de un tercero, conviene validar la calidad frente al modelo original antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer (RNN-T) NeMo, encoder + decoder + joiner; modelo base GigaAM-v4 con cabeza e2e |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modo offline de contexto completo) |
| Tipos de cuantizacion | Encoder en int8; decoder y joiner en precisión original (no especificada) |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.onnx, joiner.onnx) + tokens.txt |
| Entrada de audio | 16 kHz, mono, float32 en [-1, 1]; 64 bins mel |
| Tamano del repositorio | 0,2 GB |
| Libreria de inferencia | sherpa-onnx (probado con 2.0.3) |

## Arquitectura y entrenamiento

La arquitectura es un transducer RNN-T en formato NeMo, compuesto por un encoder acústico, un decoder (predictor) y un joiner que combina ambas representaciones para emitir tokens. El modelo base GigaAM-v4 emplea un esquema de doble cabeza, y esta conversión utiliza la cabeza `e2e`, que produce transcripciones con puntuación y capitalización en una sola pasada. El encoder se ha cuantizado a int8 para reducir el coste de memoria y cómputo en CPU; el decoder (4,6 MB) y el joiner (2,7 MB) mantienen su precisión original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste supervisado adicional, ya que la model card de esta conversión no los detalla. La conversión se realizó mediante los scripts `run-rnnt-v4-punct.sh` y `export-onnx-rnnt-v4-punct.py`, partiendo del exportador de la v3 incluido en sherpa-onnx, y se validó con `test-onnx-rnnt.py` usando onnxruntime. El vocabulario incluye piezas latinas, lo que habilita el refuerzo de términos en inglés mediante hotwords.

## Capacidades

- Reconocimiento automático del habla (ASR) offline en ruso e inglés.
- Puntuación y capitalización automáticas integradas mediante la cabeza `e2e`.
- Decodificación con `modified_beam_search` y `max_active_paths` configurable.
- Refuerzo de hotwords para vocabulario específico del dominio, incluidos términos en inglés.
- Procesamiento de audio de 16 kHz mono con 64 bins mel.
- Inferencia en CPU mediante sherpa-onnx y onnxruntime, sin GPU obligatoria.
- Integración directa con el ecosistema sherpa-onnx (Python API y binarios).
- No soporta tool calling, agentes, visión ni audio multimodal; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones bilingües ruso-inglés: el modelo alterna ambos idiomas en un mismo audio y devuelve texto puntuado y capitalizado, lo que reduce el postprocesado manual en actas y notas.
- Subtitulado offline de vídeo y pódcast: al funcionar en modo de contexto completo, procesa ficheros completos por lotes con sherpa-onnx, adecuado para pipelines de generación de subtítulos en servidor.
- Atención al cliente con grabaciones telefónicas: la cuantización int8 del encoder permite desplegar la transcripción en CPU dentro de infraestructura propia, sin enviar audio a servicios externos.
- Dictado y notas de voz en aplicaciones de escritorio: el tamaño reducido del paquete (0,2 GB) y la inferencia en CPU facilitan su empaquetado en aplicaciones locales.
- Indexación y búsqueda de archivos de audio: la transcripción con puntuación mejora la calidad de los índices de texto para motores de búsqueda internos.
- Refuerzo de vocabulario de dominio: mediante hotwords con `modified_beam_search` se pueden boostear nombres de producto, siglas o términos técnicos en inglés en transcripciones de soporte técnico.
- Evaluación comparativa de ASR: sirve como referencia de código abierto para comparar calidad frente a otros motores en entornos ruso-inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso principal, ya que el paquete está pensado para inferencia en CPU con onnxruntime; en GPU, el encoder int8 ocupa unos 240 MB y el resto del paquete es marginal.
- GPU recomendadas: no se especifican; cualquier GPU compatible con onnxruntime (por ejemplo, RTX 4090 o A100) puede ejecutar el modelo, pero no hay datos de rendimiento publicados.
- Cabe en GPU de consumo: sí, con holgura, dado el tamaño total de 0,2 GB.
- Opciones de despliegue: sherpa-onnx (Python API y binarios) sobre onnxruntime; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; dependen del hardware, del número de hilos (`num_threads`) y de la longitud del audio.
- Configuración de referencia: `num_threads=2`, `decoding_method="modified_beam_search"`, `max_active_paths=2`.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM-v4 RNNT (este paquete) | Transducer RNNT, ONNX int8 | ru, en | offline completo | MIT | Hugging Face (conversión no oficial) |
| GigaAM-v3 (paquetes sherpa-onnx) | Transducer RNNT, ONNX | ru | offline completo | MIT | Hugging Face |
| Whisper (variantes multilingües) | Transformer encoder-decoder | multilingüe | ventana de 30 s | MIT | Hugging Face, OpenAI |
| Vosk (modelos rusos) | ASR Kaldi | ru | offline | Apache 2.0 / otras | Sitio de Vosk |

La comparación cuantitativa de precisión no está disponible en la información proporcionada. Frente a GigaAM-v3, este paquete añade inglés y la cabeza de puntuación `e2e`; frente a Whisper, ofrece un paquete ONNX más ligero y orientado a CPU, aunque sin la cobertura multilingüe de Whisper.

## Limitaciones y advertencias

- Conversión no oficial: no está publicada por los autores de GigaAM, por lo que la calidad puede diferir del modelo original.
- Solo ruso e inglés; no cubre otros idiomas.
- Modo offline únicamente: no está pensado para streaming de baja latencia.
- El encoder está cuantizado a int8, lo que puede introducir una pérdida de precisión frente al modelo en punto flotante.
- No se han publicado métricas de WER ni benchmarks; el rendimiento real debe validarse con datos propios.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o solapamiento de hablantes, habitual en modelos ASR.
- Sesgos no documentados en la información disponible.
- La licencia MIT permite uso comercial, pero al tratarse de una conversión de terceros conviene revisar los términos del modelo base GigaAM-v4.
- Repositorio sin descargas ni likes en el momento de la consulta: madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Dmitriy-yiu/sherpa-onnx-nemo-transducer-punct-giga-am-v4-ru-en-2026-11-28
- Repositorio GigaAM (Salute Developers): https://github.com/salute-developers/GigaAM
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
