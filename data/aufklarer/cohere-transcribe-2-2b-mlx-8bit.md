# aufklarer/Cohere-Transcribe-2-2B-MLX-8bit

## Resumen

Cohere Transcribe 2 2B MLX 8-bit es una conversión del modelo de reconocimiento automático del habla (ASR) CohereLabs/cohere-transcribe-2.0 de Cohere, realizada por el usuario aufklarer. Se trata de un modelo de 2.147 millones de parámetros (aproximadamente 2B) especializado en transcripción de audio a texto en 14 idiomas, convertido al formato MLX con cuantización afín INT8 de pesos y tamaño de grupo 64. Las cabezas de alineación de palabras se mantienen en FP32 para preservar la precisión de los timestamps.

La relevancia de esta ficha radica en que permite ejecutar un modelo ASR de 2B parámetros en hardware Apple Silicon mediante la librería mlx-audio, con un peso de repositorio de solo 2,6 GB. El modelo base es propiedad de Cohere y esta conversión facilita el despliegue local en Macs con chip M-series, algo especialmente útil para aplicaciones de transcripción en tiempo real o procesamiento por lotes sin depender de la nube.

La licencia Apache 2.0 del modelo base se mantiene en esta conversión, lo que permite uso comercial sin restricciones adicionales. El modelo cubre un espectro amplio de idiomas, incluyendo español, inglés, alemán, francés, árabe, griego, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino, entre otros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para ASR (modelo base Cohere Transcribe 2.0), convertido a MLX |
| Parametros totales | 2.147.268.983 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 afín con group size 64; cabezas de alineación en FP32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo Cohere Transcribe 2.0 de Cohere, un transformer encoder-decoder diseñado para reconocimiento automático del habla. Esta conversión concreta aplica cuantización afín INT8 a los pesos del modelo con un tamaño de grupo de 64, lo que reduce el footprint de memoria a aproximadamente 2,6 GB en disco. Las cabezas de alineación de palabras, responsables de generar timestamps a nivel de palabra, se mantienen en precisión FP32 para no degradar la calidad del alineamiento temporal.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base, ya que la model card de esta conversión no incluye esos datos. La innovación técnica principal de esta versión es la conversión a MLX con cuantización INT8, que permite ejecutar inferencia en Apple Silicon de forma eficiente, con un RTF (real-time factor) de 0,0125 medido en un Apple M5 Pro, lo que indica que procesa audio aproximadamente 80 veces más rápido que tiempo real.

## Capacidades

- Transcripción de audio a texto en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Alineación de palabras con timestamps: las cabezas de alineación en FP32 permiten obtener marcas temporales por palabra.
- Decodificación greedy verbatim: el modo de decodificación utilizado en el benchmark local produce transcripciones literales.
- Reconocimiento automático del habla (pipeline automatic-speech-recognition).
- Ejecución local en Apple Silicon mediante mlx-audio.
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso, dado que es un modelo especializado en ASR.
- No se ha documentado soporte de visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y entrevistas en local: el modelo puede procesar grabaciones de audio en cualquiera de los 14 idiomas soportados directamente en un Mac con Apple Silicon, sin enviar datos a la nube, lo que es adecuado para entornos con requisitos de privacidad.
- Generación de subtítulos con timestamps: gracias a las cabezas de alineación en FP32, se pueden obtener marcas temporales por palabra para generar subtítulos sincronizados en vídeos o podcasts.
- Atención al cliente basada en voz: integrado en un pipeline de ASR, el modelo transcribe llamadas o mensajes de voz de clientes en español, inglés, francés y otros idiomas para su posterior análisis o enrutamiento.
- Investigación lingüística y análisis de corpus orales: la cobertura de 14 idiomas permite transcribir corpus multilingües de forma homogénea, facilitando estudios comparativos.
- Procesamiento por lotes de archivos de audio: con un RTF de 0,0125 en M5 Pro, el modelo es adecuado para transcribir grandes volúmenes de audio en poco tiempo en hardware de consumo.
- Accesibilidad: transcripción automática de contenido audiovisual para personas con discapacidad auditiva, con la ventaja de ejecutarse localmente y sin costes de API.
- Prototipado rápido en macOS: la integración con mlx-audio permite a desarrolladores probar funcionalidades de ASR en sus aplicaciones Mac con unas pocas líneas de código.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen del benchmark local publicado en la model card, ejecutado sobre 50 clips en inglés del dataset FLEURS con decodificación greedy verbatim en un Apple M5 Pro:

| Metrica | Valor |
|---|---|
| WER | 4,14% |
| CER | 1,67% |
| RTF | 0,0125 |
| Primer token (mediana / p95) | 74 ms / 96 ms |
| Peak process footprint | 3,82 GiB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo especializado en ASR y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,82 GiB de footprint máximo de proceso medido en el benchmark local con cuantización INT8.
- GPU recomendadas: Apple Silicon (M-series) con soporte MLX; el benchmark se ejecutó en un Apple M5 Pro.
- Cabe en GPU de consumo: sí, en cualquier Mac con chip Apple Silicon con al menos 8 GB de memoria unificada; no está diseñado para GPUs NVIDIA.
- Opciones de despliegue: mlx-audio 0.6.10 o superior (requerido), ejecutándose en macOS con Apple Silicon.
- Latencia y throughput: RTF de 0,0125, primer token con mediana de 74 ms y p95 de 96 ms en M5 Pro; el throughput exacto en tokens por segundo no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2 2B MLX 8-bit (este) | 2,147B | no disponible | 14 | Apache 2.0 | safetensors MLX INT8 |
| CohereLabs/cohere-transcribe-2.0 (base) | 2B (aprox.) | no disponible | 14 | Apache 2.0 | safetensors |
| Whisper large-v3 (OpenAI) | 1,55B | no disponible | ~99 | MIT | safetensors, GGUF, etc. |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de WER o RTF entre ellos. La comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El benchmark local solo cubre 50 clips en inglés del dataset FLEURS, por lo que el WER de 4,14% no es necesariamente representativo de otros idiomas ni de condiciones acústicas diversas.
- No se han publicado métricas de rendimiento para los 13 idiomas restantes, lo que impide evaluar su calidad en ellos.
- Riesgo de alucinación en transcripciones: como todo modelo ASR, puede generar texto que no corresponde al audio en segmentos con ruido, silencios o habla solapada.
- Sesgos conocidos: no documentados en la información disponible; el modelo base puede heredar sesgos de sus datos de entrenamiento.
- Limitaciones de contexto: la longitud máxima de audio procesable no está especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribuir al modelo base de Cohere.
- Dependencia de hardware: requiere Apple Silicon y mlx-audio 0.6.10; no es desplegable en GPUs NVIDIA ni en entornos Linux estándar sin adaptación.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que es una conversión reciente y poco validada por la comunidad.

## Enlaces

- [Hugging Face: aufklarer/Cohere-Transcribe-2-2B-MLX-8bit](https://huggingface.co/aufklarer/Cohere-Transcribe-2-2B-MLX-8bit)
- [Modelo base: CohereLabs/cohere-transcribe-2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)
- [Revisión fijada del modelo base](https://huggingface.co/CohereLabs/cohere-transcribe-2.0/tree/e317dfd3fbb332e2478a9d8f6672a5a73731ce6b)
- [Dataset FLEURS](https://huggingface.co/datasets/google/fleurs)
- [Licencia Apache 2.0](https://huggingface.co/aufklarer/Cohere-Transcribe-2-2B-MLX-8bit/blob/main/LICENSE)
