# alphaedge-ai/whisper-large-v3-turbo-tha-16384

## Resumen

`whisper-large-v3-turbo-tha-16384` es una variante podada (trimmed) de `openai/whisper-large-v3-turbo` publicada por alphaedge-ai, especializada en reconocimiento automático del habla en tailandés. La poda se realiza mediante reducción del vocabulario: se pasa de 51.865 tokens a 16.384 tokens, lo que elimina el 68,41 % de las entradas del vocabulario y reduce el número de parámetros un 5,61 %, hasta 763.461.120 parámetros.

El modelo conserva la arquitectura encoder-decoder transformer de Whisper (audio a texto) y se distribuye en formato safetensors compatible con la librería `transformers`. Su interés radica en que ofrece una huella de memoria menor y una salida de tokens más restringida para transcripción en tailandés, manteniendo un comportamiento esperado similar al modelo original en ese idioma.

La selección del vocabulario se hizo con 200.000 textos del conjunto de datos `lbourdois/fineweb-2-trimming`, filtrando los tokens relevantes para tailandés. Es un modelo de nicho, con 47 descargas y 0 likes en el momento de la consulta, orientado a despliegues de ASR en tailandés con requisitos de memoria ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper) |
| Parametros totales | 763.461.120 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | Tailandés (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una versión podada de `openai/whisper-large-v3-turbo`, que a su vez es una variante optimizada de Whisper large-v3 con menos capas en el decoder. La arquitectura es la de Whisper: un encoder que procesa espectrogramas de audio de 30 segundos a 16 kHz y un decoder autorregresivo que genera tokens de texto. La innovación de esta ficha no está en el entrenamiento, sino en la poda del vocabulario: se reduce la matriz de embeddings y la capa de salida a 16.384 tokens seleccionados para tailandés, lo que disminuye el tamaño del modelo un 5,61 % y el vocabulario un 68,41 %.

No se documenta un reentrenamiento adicional ni ajuste fino tras la poda; la model card indica que el modelo podado "debería comportarse de forma similar al original" en tailandés, pero advierte de que puede degradarse en otros idiomas porque se han eliminado tokens poco frecuentes en el idioma seleccionado. La minería de tokens se realizó sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se proporcionan datos sobre el número de horas de audio, composición del dataset de entrenamiento original ni si hubo etapas de RLHF o DPO (Whisper se entrena con supervisión débil a gran escala, según el paper arXiv:2212.04356).

## Capacidades

- Reconocimiento automático del habla (ASR) en tailandés, con salida de texto.
- Transcripción de audio de hasta 30 segundos por ventana, con la posibilidad de encadenar ventanas para audios más largos mediante el pipeline de `transformers`.
- Soporte de la tarea `transcribe` (y presumiblemente `translate`, aunque no se documenta explícitamente en la model card).
- Integración con el pipeline `automatic-speech-recognition` de `transformers`.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de audio en tailandés para atención al cliente: el modelo puede convertir grabaciones de llamadas o mensajes de voz en texto para su posterior análisis o enrutamiento, con una huella de memoria menor que el modelo original.
- Subtitulado automático de vídeo en tailandés: se usaría el pipeline de ASR sobre pistas de audio extraídas, generando transcripciones que después se sincronizan con el vídeo.
- Generación de actas y notas de reuniones en tailandés: el modelo transcribe audio de reuniones (procesado por ventanas de 30 s) para alimentar sistemas de resumen posteriores.
- Búsqueda y indexación de contenido audiovisual: transcripción previa de archivos de audio para construir índices de texto buscables en tailandés.
- Accesibilidad para personas con discapacidad auditiva: conversión de audio a texto en aplicaciones de subtitulado en tiempo casi real, siempre que la latencia del pipeline sea aceptable.
- Procesamiento por lotes de archivos de audio en entornos con VRAM limitada: al tener un 5,61 % menos de parámetros y un vocabulario mucho más pequeño, el modelo reduce el consumo de memoria frente a `whisper-large-v3-turbo` en despliegues con GPU modestas.
- Integración en pipelines de datos para investigación en PLN en tailandés: transcripción de corpus de audio para construir datasets de texto etiquetados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 763 millones de parámetros en precisión completa (fp32) se situaría en torno a 3 GB de pesos, y en fp16 alrededor de 1,5 GB, más el overhead de activaciones y del pipeline de audio.
- GPU recomendadas: no se especifican; por tamaño, cabría en GPUs consumer como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, así como en A100, H100 o L4 para despliegues en servidor.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM, aunque el dato no está confirmado en la model card.
- Opciones de despliegue: pipeline de `transformers`, endpoints de inferencia de Hugging Face (tag `endpoints_compatible`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-large-v3-turbo-tha-16384 | 763.461.120 | Ventana de audio de 30 s (Whisper) | Tailandés | Apache 2.0 | Hugging Face (47 descargas) |
| openai/whisper-large-v3-turbo | 808.878.080 | Ventana de audio de 30 s (Whisper) | Multilingüe | Apache 2.0 | Hugging Face (modelo base) |
| openai/whisper-large-v3 | No disponible en la información | Ventana de audio de 30 s (Whisper) | Multilingüe | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes de Whisper citadas en la información proporcionada; no se dispone de datos de rendimiento comparativo entre ellas.

## Limitaciones y advertencias

- El modelo está especializado en tailandés; la poda del vocabulario elimina tokens poco frecuentes en ese idioma, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- No se han publicado benchmarks que confirmen que el rendimiento en tailandés sea equivalente al del modelo original; la model card solo indica que "debería" comportarse de forma similar.
- Riesgo de alucinación inherente a los modelos Whisper, especialmente en audio con ruido, silencios largos o segmentos musicales.
- La ventana de audio de 30 segundos por inferencia obliga a segmentar audios largos, lo que puede introducir errores en las fronteras entre segmentos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de minería (`lbourdois/fineweb-2-trimming`) si se redistribuye.
- El modelo tiene muy poca tracción (47 descargas, 0 likes) y no hay evidencia de validación independiente; para producción conviene evaluar con un conjunto de prueba propio en tailandés.
- No se documentan cuantizaciones ni formatos alternativos (GGUF, ONNX), lo que limita las opciones de despliegue en entornos sin `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-large-v3-turbo-tha-16384
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
