# chadouming/cohere-transcribe-2.0-nano-int8-ov

## Resumen

cohere-transcribe-2.0-nano-int8-ov es una exportación cuantizada a OpenVINO INT8 del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario chadouming. El modelo base lo desarrolla Cohere Labs y está especializado en transcripción de audio con marcas de tiempo a nivel de palabra. Esta versión concreta no es un modelo nuevo, sino un artefacto de despliegue optimizado para ejecutarse en CPU Intel e Intel Arc GPUs mediante el runtime OpenVINO.

La relevancia de esta ficha radica en su orientación a producción en hardware Intel sin GPU dedicada de gran tamaño: el bundle completo ocupa 492,7 MiB (516.626.052 bytes), lo que permite desplegar transcripción con timestamps en equipos de sobremesa o portátiles con gráfica integrada. La arquitectura del modelo base es del tipo Conformer para el encoder más un decoder Transformer autorregresivo de un solo paso, con cabeceras de alineamiento CTC para generar marcas de tiempo.

La cuantización se ha realizado con NNCF 3.5.0 sobre OpenVINO 2026.5.1, comprimiendo a INT8 los pesos del encoder (excluyendo `subsampler` y `alignment_head`) y del decoder, manteniendo el almacenamiento en FP16 para las capas no comprimidas y en FP32 para `alignment_head`. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer encoder + Transformer decoder autorregresivo (ASR), exportado a OpenVINO IR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; restricciones de exportación: MAX_ENC_LEN=448, MAX_DEC_LEN=448 (tokens de decoder, no audio) |
| Tipos de cuantizacion | INT8 (NNCF weight compression) en encoder y decoder; FP16 en capas no comprimidas; FP32 en `alignment_head` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`), FP16/INT8 mixto |
| Tamano del bundle | 492,7 MiB (516.626.052 bytes) |
| Entrada del encoder | `[1, 1..3520, 128]` con buckets de mel en runtime: 608, 1216, 2432, 3520 |
| Version de tooling | openvino 2026.5.1, nncf 3.5.0, transformers 5.27.1 |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR de dos componentes: un encoder Conformer que procesa características mel de entrada (128 dimensiones, hasta 3520 frames por bucket) y un decoder Transformer autorregresivo que genera la transcripción token a token con una caché KV estática de tamaño fijo (MAX_ENC_LEN=448, MAX_DEC_LEN=448). El encoder incorpora además un proyector multimodal y las proyecciones cross-KV del decoder, y las cabeceras de alineamiento (CTC para timestamps de palabra y detección de límites de palabra) se mantienen en FP32 para preservar la precisión de la alineación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base a partir de la información proporcionada. La innovación técnica destacable de esta exportación es la compresión INT8 selectiva: se excluyen `subsampler` y `alignment_head` de la cuantización para no degradar la calidad de los timestamps, mientras que el resto de pesos se comprimen, y se usan formas estáticas y buckets de mel para permitir inferencia eficiente en CPU y GPU Intel Arc sin recompilación dinámica.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto).
- Generación de marcas de tiempo a nivel de palabra mediante cabecera CTC de alineamiento.
- Detección de límites de palabra (`word boundary`) como salida auxiliar.
- Inferencia sobre CPU Intel e Intel Arc GPUs vía OpenVINO.
- Soporte de entrada de audio con longitudes variables mediante buckets de mel (608, 1216, 2432, 3520 frames).
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso ni capacidades multimodales más allá del audio.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Transcripción de reuniones y actas: el modelo genera texto con timestamps por palabra, lo que permite alinear la transcripción con el audio y marcar intervenciones por minuto; el bundle de 492,7 MiB cabe en portátiles con CPU Intel moderna.
- Subtitulado automático de vídeo: los timestamps de palabra y los límites de palabra permiten construir subtítulos SRT/VTT con sincronización fina sin post-procesado de alineamiento forzado.
- Indexación y búsqueda de contenido audiovisual: transcribir podcasts o clases grabadas en local sobre hardware Intel permite crear índices de texto buscables sin enviar audio a la nube.
- Asistentes de voz en el borde (edge): al ejecutarse en OpenVINO sobre CPU o iGPU Intel Arc, es adecuado para dispositivos sin GPU dedicada que requieren transcripción en tiempo casi real.
- Accesibilidad: generación de transcripciones en vivo para personas con discapacidad auditiva en aplicaciones de escritorio, aprovechando la inferencia local y la licencia Apache 2.0 para integrarlo en productos.
- Análisis de llamadas de atención al cliente: procesar grabaciones por lotes en servidores con CPU Intel para extraer transcripciones con marcas temporales y alimentar analítica de calidad.
- Despliegue en pipelines de datos: al ser un artefacto OpenVINO IR con formas estáticas, se integra en servicios de inferencia existentes basados en OpenVINO Model Server o en scripts Python con el runtime de OpenVINO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el bundle pesa 492,7 MiB; el consumo en memoria en runtime es algo superior por buffers de activación, caché KV estática (448x448) y buckets de mel, pero no se dispone de cifra exacta.
- GPU recomendadas: Intel Arc (mencionada explícitamente en los tags); no se documentan GPU NVIDIA o AMD para esta exportación.
- CPU: procesadores Intel con soporte del runtime OpenVINO 2026.5.1.
- ¿Cabe en GPU de consumo? Sí, por tamaño (menos de 0,5 GiB de pesos); está pensado para iGPU Intel Arc y CPU, no requiere GPU dedicada.
- Opciones de despliegue: OpenVINO Runtime (Python/C++), OpenVINO Model Server, integración con transformers 5.27.1 para el tokenizador de alineamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-nano-int8-ov (esta ficha) | no disponible | MAX_ENC_LEN=448, MAX_DEC_LEN=448 | OpenVINO IR INT8/FP16 | Apache 2.0 | Optimizado para Intel CPU/Arc |
| CohereLabs/cohere-transcribe-2.0-nano (base) | no disponible | no disponible | safetensors (presumible) | Apache 2.0 | Modelo original sin cuantizar; requiere framework estándar |
| Whisper (variantes small/medium) | 244M / 769M (referencia pública) | 448 tokens de decoder | safetensors, GGUF, etc. | MIT | Referencia habitual en ASR; no comparable directamente por falta de datos del base |

No se dispone de datos de rendimiento del modelo base ni de comparativas publicadas en la información proporcionada, por lo que la comparación se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base en la información disponible.
- Riesgo de alucinación inherente a los sistemas ASR: posibles sustituciones de palabras o frases inventadas en audio ruidoso.
- Idiomas soportados no especificados; no se puede garantizar cobertura multilingüe sin consultar la model card del modelo base.
- Restricción de longitud: la caché KV estática limita a 448 tokens de encoder y 448 de decoder; audios que excedan el bucket máximo de 3520 frames de mel requerirán segmentación.
- La cuantización INT8 puede degradar ligeramente la precisión frente al modelo base en FP16/BF16; no se han publicado métricas de degradación (WER) en esta exportación.
- El artefacto está atado a versiones concretas de OpenVINO (2026.5.1) y NNCF (3.5.0); cambios de versión pueden requerir reconversión.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base CohereLabs/cohere-transcribe-2.0-nano por si añade condiciones adicionales.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chadouming/cohere-transcribe-2.0-nano-int8-ov
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio OpenVINO: https://github.com/openvinotoolkit/openvino
- NNCF (Neural Network Compression Framework): https://github.com/openvinotoolkit/nncf
- OpenVINO Model Server: https://github.com/openvinotoolkit/model_server
