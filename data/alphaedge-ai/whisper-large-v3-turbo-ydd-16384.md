# alphaedge-ai/whisper-large-v3-turbo-ydd-16384

## Resumen

`whisper-large-v3-turbo-ydd-16384` es una versión recortada (trimmed) del modelo de reconocimiento automático del habla `openai/whisper-large-v3-turbo`, publicada por el usuario `alphaedge-ai`. El modelo está optimizado para yiddish (código de idioma `ydd`) mediante reducción del vocabulario: pasa de 51.865 tokens a 16.384 tokens, lo que supone una reducción del 68,41 % en el vocabulario y del 5,61 % en el número total de parámetros (de 808.878.080 a 763.461.120).

La técnica de trimming consiste en eliminar del vocabulario y de las matrices de embeddings y de la cabeza de salida aquellos tokens que no son relevantes para el idioma objetivo, manteniendo intacto el resto de la arquitectura. El resultado es un modelo más pequeño en disco (1,5 GB en el repositorio) y con menor huella de memoria, que debería comportarse de forma similar al original en yiddish, pero que pierde capacidad para otros idiomas cuyos tokens hayan sido eliminados.

Es relevante porque permite desplegar ASR de alta calidad para un idioma de bajos recursos como el yiddish en entornos con restricciones de memoria, y porque ilustra una técnica reproducible de compresión de vocabulario aplicable a cualquier modelo Whisper. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para speech-to-text) |
| Parametros totales | 763.461.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion posterior con herramientas estándar) |
| Idiomas soportados | yiddish (`ydd`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamaño del repo 1,5 GB, pipeline `automatic-speech-recognition`, librería `transformers`, modelo base `openai/whisper-large-v3-turbo` (relación `quantized`), dataset de minería `lbourdois/fineweb-2-trimming`, 31 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI: un encoder-decoder transformer con atención estándar, entrenado originalmente con supervisión débil a gran escala (paper arXiv:2212.04356). La variante `large-v3-turbo` reduce el número de capas del decoder respecto a `large-v3`, lo que acelera la inferencia manteniendo calidad cercana.

Sobre esa base, `alphaedge-ai` aplica trimming de vocabulario: se minaron 125.061 textos del dataset `lbourdois/fineweb-2-trimming` para determinar qué tokens del vocabulario original (51.865) son relevantes para yiddish, y se conservaron los 16.384 más frecuentes o necesarios. Las matrices de embeddings de entrada y la proyección de salida se recortan en consecuencia, reduciendo los parámetros de 808.878.080 a 763.461.120. No se indica en la información disponible si hubo reentrenamiento adicional, fine-tuning o ajuste de calibración tras el recorte; la model card afirma que el modelo recortado "debería rendir de forma similar al original" en el idioma objetivo.

## Capacidades

- Reconocimiento automático del habla (transcripción) para yiddish.
- Traducción de audio a texto si se configura la tarea `translate` en el pipeline de Whisper (capacidad heredada de la arquitectura base, aunque no verificada específicamente tras el trimming).
- Procesamiento de audio a 16 kHz, con ventana de 30 segundos por segmento (característica estándar de Whisper).
- Integración directa con `transformers` mediante `AutoProcessor` y `pipeline("automatic-speech-recognition")`.
- Compatible con endpoints de inferencia (`endpoints_compatible` en los tags).
- No dispone de tool calling, modo de razonamiento ni capacidades de visión o audio generativo: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de archivos de audio en yiddish para archivos históricos o comunitarios: el modelo convierte grabaciones a 16 kHz en texto con un pipeline de `transformers`, y su menor huella de memoria facilita procesar lotes grandes en servidores modestos.
- Subtitulado automático de vídeo en yiddish: se segmenta el audio en ventanas de hasta 30 segundos y se transcribe cada segmento con el pipeline, generando pistas de subtítulos alineadas temporalmente.
- Búsqueda y accesibilidad en contenidos orales: transcripción previa de podcasts o entrevistas para indexar el texto y permitir búsqueda por palabras clave.
- Análisis de llamadas o reuniones en comunidades yiddish-hablantes: el modelo transcribe conversaciones multi-participante para su posterior revisión o resumen con un LLM.
- Investigación lingüística y preservación del yiddish: generación de corpus escritos a partir de material oral para estudios de fonética, léxico o dialectología.
- Despliegue en dispositivos con recursos limitados: al tener 763 millones de parámetros y un vocabulario reducido, cabe en GPUs de consumo con cuantización, lo que permite transcripción local sin depender de la nube.
- Integración en aplicaciones de atención al ciudadano o servicios comunitarios que atiendan a hablantes de yiddish, usando el endpoint de inferencia compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta las métricas de reducción de vocabulario y parámetros (vocabulario 51.865 → 16.384 tokens, −68,41 %; parámetros 808.878.080 → 763.461.120, −5,61 %) y afirma cualitativamente que el rendimiento debería ser similar al original en yiddish, sin cifras de WER ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3,1 GB solo para pesos (763 M × 4 bytes), más overhead de activaciones y buffers de audio; en la práctica, entre 4 y 6 GB.
- En fp16/bf16: unos 1,6 GB de pesos, con un total estimado de 2,5 a 4 GB de VRAM.
- En int8: aproximadamente 0,8 GB de pesos; en int4, alrededor de 0,4 GB, aunque la cuantizacion de Whisper requiere cuidado con las capas convolucionales y de atención.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para fp16 (RTX 3050, RTX 4060, T4); A100, H100 o L40S para despliegues de alto throughput por lotes.
- Cabe en GPU de consumo: sí, en tarjetas con 4-6 GB o más en fp16, y en 2-3 GB con cuantizacion int8.
- Opciones de despliegue: `transformers` (pipeline ASR), servidores compatibles con la API de inferencia de Hugging Face (`endpoints_compatible`), y en general cualquier runtime que cargue safetensors de Whisper (por ejemplo, implementaciones basadas en ONNX o CTranslate2, aunque no se documentan en la ficha).
- Latencia y throughput estimados: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-large-v3-turbo-ydd-16384` | 763.461.120 | 16.384 | yiddish | apache-2.0 | Trimmed para yiddish, repo 1,5 GB |
| `openai/whisper-large-v3-turbo` | 808.878.080 | 51.865 | multilingue (99 idiomas) | apache-2.0 (según modelo base) | Modelo original completo, mayor huella |
| `openai/whisper-large-v3` | ~1.550 M | 51.865 | multilingue | apache-2.0 | Mayor calidad y coste que turbo |
| `openai/whisper-small` | 244 M | 51.865 | multilingue | apache-2.0 | Alternativa ligera, menor precisión |

La comparativa se limita a la familia Whisper porque no se dispone de información sobre otros modelos trimmed para yiddish. El modelo recortado ofrece un 5,61 % menos de parámetros que `large-v3-turbo` y un vocabulario un 68,41 % menor, a costa de perder cobertura multilingüe.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no usados en yiddish; el modelo no rendirá bien en otros idiomas y no debe emplearse como ASR multilingüe genérico.
- No se han publicado métricas de WER ni evaluaciones formales tras el trimming; la afirmación de rendimiento similar al original es del autor y no está verificada con datos.
- Riesgo de alucinación en segmentos de audio con ruido, silencios largos o vocabulario fuera de dominio, comportamiento común en modelos Whisper.
- El idioma está fijado a `ydd` en los metadatos; usar `generate_kwargs={"language": "yiddish"}` es necesario según el ejemplo de la model card.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base de OpenAI por si hubiera obligaciones adicionales de atribución.
- El modelo tiene muy poca tracción en el Hub (31 descargas, 0 likes) y fue creado en 2026; no hay evidencia de mantenimiento continuo ni de soporte de la comunidad.
- La cuantizacion de Whisper no está documentada por el autor; aplicar técnicas de cuantizacion genéricas puede degradar la precisión de las capas convolucionales del encoder.
- No se especifica si el trimming afecta a los tokens especiales de tarea e idioma; conviene validar el pipeline antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-large-v3-turbo-ydd-16384
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Whisper: https://arxiv.org/abs/2212.04356
