# csikasote/omniASR-CTC-300M-v2-Zulu-RDM-ANV

## Resumen

omniASR-CTC-300M-v2-Zulu-RDM-ANV es un modelo de reconocimiento automático del habla (ASR) basado en la arquitectura Wav2Vec2 con cabecera CTC, especializado en isiZulu, una de las lenguas bantúes de Sudáfrica. Lo publica el usuario csikasote (vinculado al repositorio uctnlp, Universidad de Ciudad del Cabo) como un fine-tuning del checkpoint facebook/omniASR-CTC-300M, que a su vez forma parte de la familia OmniLingual ASR de Meta. El modelo parte de un checkpoint original en fairseq2 y se ha convertido al formato de Hugging Face `transformers` para su uso con la clase `Wav2Vec2ForCTC`.

El problema que aborda es la escasez de sistemas ASR de calidad para lenguas africanas de bajos recursos. El autor ha entrenado sobre todos los datos de entrenamiento disponibles de isiZulu más un conjunto de aumento de datos denominado RDM-ANV. El resultado es un modelo de 325.983.920 parámetros (aproximadamente 326 M) con 24 capas de encoder, dimensión oculta 1024 y un vocabulario SentencePiece de 10.288 tokens, que reporta un WER de validación de 17,74 en el paso 690.000.

Es relevante porque ofrece una alternativa abierta (licencia Apache 2.0) para una lengua con poca cobertura comercial, y porque documenta explícitamente un fallo en la verificación de paridad numérica frente al checkpoint original, un dato crítico para quien lo evalúe en producción. El tamaño del repositorio es de 1,3 GB y el modelo tiene un uso muy bajo (17 descargas en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 con cabecera CTC (`Wav2Vec2ForCTC`) |
| Parametros totales | 325.983.920 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada no documentada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | isiZulu (zu) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

Detalles adicionales del encoder: 24 capas, hidden size 1024, 16 cabezas de atencion, FFN intermedio de 4096, vocabulario de 10.288 tokens. Frecuencia de muestreo de entrada esperada: 16.000 Hz. Marco de origen: fairseq2 (checkpoint `omniASR_CTC_300M_v2`).

## Arquitectura y entrenamiento

El modelo es un Wav2Vec2 estándar: un extractor de características convolucional que procesa la onda de audio a 16 kHz, seguido de un encoder transformer de 24 capas con atención multi-cabeza (16 cabezas, dimensión 1024) y una capa lineal de salida que proyecta a logits CTC sobre un vocabulario SentencePiece de 10.288 unidades. La decodificación es CTC greedy (argmax por frame), sin modelo de lenguaje externo en el pipeline de referencia.

El entrenamiento parte del checkpoint preentrenado facebook/omniASR-CTC-300M (familia OmniLingual de Meta, originalmente en fairseq2) y se hace fine-tuning supervisado sobre todos los datos de entrenamiento de ASR en isiZulu disponibles más el conjunto de aumento RDM-ANV. No se documentan en la información disponible el número de tokens de audio, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO (poco habituales en ASR). El autor reporta el mejor WER de validación (17,74) en el paso 690.000. Tras el fine-tuning, el checkpoint se convirtió de fairseq2 a `transformers`. La model card advierte que la verificación de paridad numérica entre la implementación original y la convertida falló, lo que constituye la innovación/caveat técnico más relevante del modelo.

## Capacidades

- Reconocimiento automático del habla (transcripción audio a texto) en isiZulu.
- Salida de logits CTC frame a frame sobre vocabulario SentencePiece, lo que permite decodificación greedy o con beam search externo.
- Procesamiento de audio mono a 16 kHz (el ejemplo de uso incluye remuestreo desde otras frecuencias).
- Manejo de vocabulario específico del isiZulu, incluyendo la morfología aglutinante de la lengua.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es multimodal más allá del audio de entrada; no procesa imagen ni vídeo.
- No dispone de modo de razonamiento (thinking mode) ni etiquetas think.
- Capacidad multilingüe: limitada al isiZulu según la model card.

## Casos de uso

- Transcripción de reuniones y actas en isiZulu: el modelo convierte grabaciones de audio en texto para documentación administrativa o judicial en regiones de Sudáfrica donde el isiZulu es lengua mayoritaria, con un WER de referencia de 17,74 en validación.
- Subtitulado automático de contenido audiovisual: generación de pistas de subtítulos para vídeo educativo o de medios públicos en isiZulu, usando la salida CTC y un decodificador con beam search para mejorar la legibilidad.
- Atención al cliente en centros de contacto: transcripción de llamadas en isiZulu para análisis de calidad, búsqueda de keywords y generación de resúmenes posteriores mediante un LLM de texto acoplado.
- Investigación lingüística y corpus: creación de corpus anotados de isiZulu a partir de archivos de audio de campo, aprovechando que el modelo es abierto (Apache 2.0) y puede ejecutarse en local sin dependencia de APIs.
- Accesibilidad: dictado y transcripción en tiempo casi real para personas con discapacidad auditiva en contextos donde se habla isiZulu, desplegando el modelo en servidor con `transformers` o exportándolo a un runtime optimizado.
- Evaluación comparativa de ASR de bajos recursos: servir como línea base reproducible para investigar aumento de datos (el conjunto RDM-ANV es parte del entrenamiento) y para comparar con otros sistemas en isiZulu.
- Integración en pipelines de datos: transcripción por lotes de archivos de audio en un pipeline ETL para alimentar índices de búsqueda o sistemas de recuperación de información en isiZulu.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| WER de validación | 17,74 | Mejor checkpoint, paso 690.000 |
| Verificación de paridad | Fallida | Comparación frente al checkpoint fairseq2 original |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) ni comparaciones con otros sistemas ASR en isiZulu. El único dato de rendimiento es el WER de validación reportado por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,3 GB solo para pesos (326 M parámetros × 4 bytes), más activaciones y buffers de audio; en la práctica, entre 2 y 4 GB según longitud del audio y batch.
- En FP16/BF16: alrededor de 0,65 GB para pesos; cabe holgadamente en cualquier GPU consumer con 8 GB o más.
- GPU recomendadas: cualquier GPU moderna con al menos 8 GB (RTX 3060, RTX 4060, RTX 4090) para inferencia; A100 o H100 no son necesarias para este tamaño, aunque pueden usarse para procesamiento por lotes a gran escala.
- Cabe en GPU consumer: sí, en todas las GPU con 8 GB o más; también puede ejecutarse en CPU para audio corto, con mayor latencia.
- Opciones de despliegue: `transformers` con `Wav2Vec2ForCTC` y `AutoProcessor` (ruta documentada por el autor); exportación a ONNX Runtime; `torchaudio` para el preprocesado. No se documenta soporte específico de vLLM, llama.cpp, Ollama o TGI (estas herramientas están orientadas a LLM de texto y no aplican directamente a este modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Contexto/entrada | Rendimiento |
|---|---|---|---|---|---|
| csikasote/omniASR-CTC-300M-v2-Zulu-RDM-ANV | 326 M | isiZulu | Apache 2.0 | audio 16 kHz | WER validación 17,74 |
| facebook/omniASR-CTC-300M | ~300 M (no confirmado en la información) | multilingüe (familia OmniLingual) | no disponible en la información | audio 16 kHz | no disponible |
| Wav2Vec2-base (facebook/wav2vec2-base-960h) | ~95 M | inglés | Apache 2.0 | audio 16 kHz | no comparable (inglés) |

La información disponible no permite una comparación cuantitativa con otros sistemas ASR en isiZulu. El modelo base facebook/omniASR-CTC-300M es la referencia natural, pero no se dispone de sus métricas en la información proporcionada.

## Limitaciones y advertencias

- Verificación de paridad fallida: el autor advierte explícitamente de un desajuste entre la implementación fairseq2 original y la conversión a `transformers`. Los resultados pueden diferir de los esperados; conviene validar con un conjunto propio antes de usar en producción.
- Sesgos: al entrenarse con datos de isiZulu de procedencia no documentada, puede presentar sesgos de dominio (registro formal/informal, variantes dialectales, acentos regionales) y peor rendimiento en hablantes no representados.
- Riesgo de alucinación: en ASR CTC, el riesgo se manifiesta como sustituciones, omisiones o inserciones de palabras; el WER de validación de 17,74 implica que aproximadamente una de cada seis palabras se transcribe incorrectamente en ese conjunto.
- Limitación de idioma: solo isiZulu; no debe usarse con otras lenguas bantúes o el inglés sin evaluación previa.
- Cobertura limitada: 17 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación comunitaria.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías; el fallo de paridad debe tenerse en cuenta en despliegues críticos.
- Sin datos de cuantización ni de despliegue optimizado documentados; el rendimiento en latencia y throughput no está caracterizado.
- El ejemplo de la model card referencia el repositorio `uctnlp/...` mientras que el ID del modelo es `csikasote/...`; conviene verificar el identificador correcto al cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/csikasote/omniASR-CTC-300M-v2-Zulu-RDM-ANV
- Modelo base: https://huggingface.co/facebook/omniASR-CTC-300M
- Repositorio OmniLingual ASR (Meta): https://github.com/facebookresearch/omnilingual-asr
