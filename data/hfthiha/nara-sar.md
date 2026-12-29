# hfthiha/nara-sar

## Resumen
Nara SAR es un modelo de reconocimiento automático del habla (ASR) para birmano, inglés y habla mixta, desarrollado por Nara y publicado por el usuario hfthiha en Hugging Face. Se obtiene mediante ajuste fino (etapa y paso 6000) del modelo Meta omniASR-CTC-300M de Facebook, con unas 325,5 millones de parámetros. Su función principal es transcribir audio grabado en entornos sin conexión, incluyendo ejecución en CPU, cubriendo un nicho poco atendido como es el ASR birmano abierto.

El modelo utiliza un enfoque CTC con decodificación por haz sobre un modelo de lenguaje bilingüe a nivel de carácter (6-gram) y restricciones estructurales de sílabas birmanas. Es relevante ahora por su licencia Apache-2.0, que permite redistribución y uso comercial, y por liberar pesos en formatos ONNX (INT8 y FP32) y safetensors pensados para inferencia local sin servicios de nube. No obstante, la propia model card advierte de que no se publica evaluación independiente en conjunto reservado ni cifras de CER/WER.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico tipo CTC (base: facebook/omniASR-CTC-300M) con decodificación por haz y LM externo |
| Parametros totales | 325.549.321 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesamiento por fragmentos secuenciales de ~8–10 s; audio admitido por el ejemplo hasta 30 min / 256 MiB) |
| Tipos de cuantizacion | INT8 (solo MatMul en ONNX de CPU; convoluciones en FP32) y FP32 |
| Idiomas soportados | birmano (my), inglés (en) y habla mixta |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (INT8 y FP32), checkpoint Torch para inferencia |

## Arquitectura y entrenamiento
Nara SAR parte del checkpoint facebook/omniASR-CTC-300M y se presenta como modelo de reconocimiento de voz con salida CTC. Las inferencias se realizan con búsqueda por haz de prefijos CTC (beam 16, top-k 10, alpha 0,6, beta 0, blank ID 0) combinadas con un modelo de lenguaje bilingüe de caracteres 6-gram y con restricciones estructurales de sílabas birmanas. Este decodificador está incluido en el repositorio (`sar_decoder.py`, `sar_syllables.py`) junto al tokenizador (`tokenizer.model`) y el mapa de caracteres (`sar.json`).

El preprocesamiento exige audio mono a 16 kHz normalizado a media cero y varianza unitaria con epsilon 1e-5 por fragmento; el ejemplo divide el audio en fragmentos secuenciales de aproximadamente 8–10 segundos buscando puntos de corte con menos energía. Se trata de transcripción de audio completo, no de un modelo de ASR en streaming. La model card no informa del número de tokens de entrenamiento, la composición del dataset ni detalles de RLHF/DPO; indica expresamente que el repositorio no contiene datasets de entrenamiento ni un pipeline completo de entrenamiento o reproducción.

## Capacidades
- Transcripción de voz a texto en birmano, inglés y habla mixta (bilingüe).
- Inferencia sin conexión, incluyendo ejecución en CPU mediante exportación ONNX INT8.
- Decodificación CTC por búsqueda de haz con modelo de lenguaje de caracteres 6-gram.
- Aplicación de restricciones estructurales para la formación de sílabas birmanas durante la decodificación.
- Salida estructurada en JSON desde el runner de ejemplo (`--json`).
- Procesamiento por fragmentos de audio con control del número de hilos de CPU (`--threads`).
- No soporta integración automática con `pipeline()` de Transformers en esta versión; debe usarse el runner incluido.
- No devuelve marcas de tiempo ni diarización de hablantes.
- No es streaming; requiere el audio completo.

## Casos de uso
- Transcripción de notas de voz de usuarios birmanos en aplicaciones móviles: el modelo corre en CPU sin conexión (ONNX INT8 de ~366 MB más LM de ~84 MB), adecuado para dispositivos con conectividad limitada.
- Subtitulado de reuniones y entrevistas bilingües birmano/inglés grabadas: el runner admite audio hasta 30 minutos y fragmenta automáticamente en tramos de 8–10 s con puntos de corte de baja energía.
- Sistemas de atención al cliente en birmano con preprocesamiento de llamadas grabadas: la transcripción puede servir como entrada a un motor de intención o búsqueda.
- Archivado y digitalización de material audiovisual en birmano en entornos sin nube: al no requerir servicio externo, encaja en flujos documentales con requisitos de todo local.
- Herramientas de accesibilidad bilingües para personas con discapacidad auditiva en Myanmar: transcripción de conversaciones presenciales en habla mixta birmano/inglés.
- Prototipado de investigación en ASR de bajo recurso: pesos Apache-2.0 con arquitectura y decodificador disponibles permiten servir como base para experimentos con políticas de decodificación alternativas o cuantizaciones.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hay evaluación independiente en un conjunto reservado y que no se formulan afirmaciones de CER/WER ni comparativas de superioridad frente a Gemini u otros sistemas ASR. Los chequeos de conversión y las pruebas de tiempo son verificaciones funcionales, no benchmarks de precisión.

## Requisitos de hardware
- VRAM estimada: inferencia en CPU; el grafo ONNX INT8 ocupa ~366 MB y el modelo de lenguaje compartido ~84 MB (tamaños decimales). Cada representación en FP32 ocupa ~1,3 GB.
- GPU recomendadas: no disponibles; el flujo documentado es CPU con ONNX INT8/FP32 y Torch CPU (Python 3.11, torch 2.8.0).
- Cabe en hardware de consumo: sí, tanto en CPU de portátiles convencionales como en dispositivos móviles; con ONNX INT8 el total de pesos es inferior a 0,5 GB.
- Opciones de despliegue: runner propio (`transcribe.py`), ONNX Runtime para CPU (INT8 o FP32), Torch CPU; no hay integración automática con Transformers `pipeline()`, y no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card solo menciona pruebas de humo de tiempo y señala que el número de hilos de CPU puede cambiar las predicciones.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto / chunk | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nara SAR (hfthiha/nara-sar) | 325,5 M | fragmentos de ~8–10 s | birmano, inglés, mixto | Apache-2.0 | Hugging Face, ONNX + safetensors |
| facebook/omniASR-CTC-300M | no disponible | no disponible | no disponible en la ficha | no disponible en la ficha | Hugging Face |
| Otros modelos ASR birmano | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa documentada en la información disponible es el modelo base facebook/omniASR-CTC-300M, del que Nara SAR es un ajuste fino; no se dispone de cifras comparativas de rendimiento entre ambos.

## Limitaciones y advertencias
- No hay evaluación en conjunto reservado: no se puede asumir precisión CER/WER ni superioridad frente a otros ASR.
- Riesgo de errores, omisiones y palabras alucinadas, especialmente en nombres propios, números, inglés con acento y habla mixta; se recomienda revisar transcripciones.
- El conjunto de pruebas local es pequeño; no se evalúan de forma exhaustiva acentos, ruido, dispositivos ni condiciones de grabación diversas.
- La cuantización INT8, los kernels de CPU, el número de hilos y los puntos de corte entre fragmentos alteran las predicciones; la model card cita un caso real en el que cambiar el número de hilos de Android modificó una palabra en inglés.
- No garantiza corrección ortográfica legal del birmano: la restricción estructural de sílabas es solo una parte del haz de decodificación.
- No es modelo de streaming, no proporciona marcas de tiempo ni diarización, y no tiene integración directa con Transformers `pipeline()`.
- Licencia Apache-2.0: obligaciones de atribución (secciones 4(a)–4(d)), conservación del NOTICE y marcado de archivos modificados. El crédito sugerido ("Powered by Nara SAR") es recomendación, no condición adicional de licencia.
- No se debe presentar una copia sin modificar o una conversión de formato como un modelo entrenado de forma independiente, ni implicar respaldo oficial de Nara.
- El repositorio no incluye datasets de entrenamiento ni pipeline completo de reproducción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hfthiha/nara-sar
- Modelo base Meta omniASR-CTC-300M: https://huggingface.co/facebook/omniASR-CTC-300M
- Sitio del autor: https://naraaudio.app
- Repositorio del modelo (documentos de atribución y marca): ATTRIBUTION.md y BRANDING.md en el repositorio
- Documento de validación: VALIDATION.md en el repositorio
