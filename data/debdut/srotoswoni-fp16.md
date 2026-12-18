# debdut/srotoswoni-fp16

## Resumen

Srotoswoni 116M (MLX FP16) es un modelo de reconocimiento automático del habla (ASR) en bangla derivado del upstream `kazalbrur/Bangla-asr-fastconformer-116m-dialects`, publicado por el usuario `debdut` en Hugging Face. Se trata de una conversión a formato MLX en precisión FP16 de un modelo FastConformer-CTC de 116 millones de parámetros, orientado a la transcripción de audio en bengalí y sus dialectos regionales.

El modelo resuelve la tarea de transcripción de voz a texto con soporte de marcas temporales (`--timestamps`), lo que permite alinear segmentos de audio con el texto generado. Su relevancia práctica radica en que ofrece un pipeline ASR ligero (el repositorio ocupa 0,2 GB) con un rendimiento declarado de RTFx 455,4 y un consumo pico de memoria de 416,3 MB, lo que lo hace apto para entornos con recursos limitados.

La información pública disponible es escasa: no se documentan licencia, idiomas formales en metadatos del Hub ni pipeline declarado, y el modelo cuenta con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer-CTC (encoder convolucional aumentado con atención) |
| Parámetros totales | 115.618.817 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP16 (formato MLX); no se documentan otras cuantizaciones |
| Idiomas soportados | Bangla / bengalí (`bn`, dialectos regionales) |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (FP16) |
| Tamaño en disco | 231,3 MB |
| Memoria pico | 416,3 MB |
| Tiempo de carga | 0,01 s |
| RTFx | 455,4 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer-CTC, una variante del encoder Conformer que combina capas convolucionales con mecanismos de auto-atención y aplica subsampling para reducir la secuencia de entrada. La cabeza de salida es CTC (Connectionist Temporal Classification), lo que permite transcripción sin necesidad de un decodificador autoregresivo y facilita la obtención de alineamientos temporales.

El modelo original (upstream `kazalbrur/Bangla-asr-fastconformer-116m-dialects`) está orientado a bengalí y dialectos regionales, según indica la model card. No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas de ajuste como RLHF o DPO, ni innovaciones técnicas adicionales más allá del propio FastConformer-CTC y el soporte de timestamps. La conversión a MLX FP16 es obra del autor del repositorio (`debdut`), no del entrenamiento original.

## Capacidades

- Reconocimiento automático del habla (ASR) en bangla y dialectos regionales.
- Transcripción con marcas temporales mediante la opción `--timestamps`.
- Decodificación CTC sin componente autoregresivo, lo que reduce la latencia de inferencia.
- Inferencia en formato MLX, orientada a hardware Apple Silicon (según el formato declarado).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo fuera del bengalí.

## Casos de uso

- Transcripción de audio en bengalí para aplicaciones de accesibilidad: el modelo convierte grabaciones de voz en texto con marcas temporales, útil para subtitulado y lectores de pantalla en comunidades bengalí-parlantes.
- Subtitulado y anotación de contenido audiovisual: gracias al soporte de timestamps, permite generar subtítulos alineados temporalmente con el audio en dialectos regionales.
- Procesamiento de llamadas de atención al cliente en bengalí: el bajo consumo de memoria (416,3 MB pico) permite desplegar el modelo en servidores modestos para transcribir conversaciones y alimentar sistemas de análisis.
- Investigación lingüística sobre dialectos bengalíes: el modelo está entrenado específicamente para variantes dialectales, lo que facilita la recogida y estudio de corpus orales regionales.
- Integración en pipelines de transcripción offline en dispositivos Apple Silicon: el formato MLX FP16 y el tiempo de carga de 0,01 s lo hacen adecuado para aplicaciones locales de dictado o notas de voz.
- Generación de datasets etiquetados para entrenamiento de modelos ASR: las transcripciones con timestamps pueden servir como pseudo-etiquetas para ampliar corpus en bengalí.

## Benchmarks y rendimiento

Los datos de rendimiento publicados en la model card son los siguientes:

| Métrica | Valor |
|---|---|
| Tamaño en disco | 231,3 MB |
| Memoria pico | 416,3 MB |
| Tiempo de carga | 0,01 s |
| RTFx | 455,4 |
| WER global (%) | 21,05 % |
| CER global (%) | 6,21 % |
| WER/CER por idioma (`bn`) | 21,05 % WER / 6,21 % CER |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 416,3 MB de memoria pico según la model card, en FP16.
- GPU recomendadas: no se especifican; el formato MLX está orientado a Apple Silicon (chips M1/M2/M3/M4).
- Cabe en GPU de consumo: sí, dado el bajo consumo de memoria (menos de 0,5 GB en FP16).
- Opciones de despliegue: inferencia mediante MLX con el script `scripts/nemo_ctc_mlx_infer.py`; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 455,4 (factor de tiempo real), lo que indica que el modelo procesa audio mucho más rápido que tiempo real en el hardware de referencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los datos disponibles no permiten establecer una comparativa rigurosa con alternativas de la misma categoría (ASR en bengalí o FastConformer-CTC de tamaño similar).

## Limitaciones y advertencias

- La licencia no está disponible, por lo que no se puede confirmar si el uso comercial está permitido; debe verificarse con el autor o con el modelo upstream antes de usarlo en producción.
- El WER global del 21,05 % es relativamente alto, lo que sugiere precisión limitada en condiciones de audio difíciles o dialectos poco representados.
- Solo se documenta soporte para bengalí y sus dialectos; no hay evidencia de capacidades multilingües.
- El formato MLX limita el despliegue a entornos Apple Silicon; no se ofrecen pesos en GGUF, ONNX u otros formatos para otras plataformas.
- No se documentan sesgos conocidos ni riesgos específicos de alucinación, aunque al ser un modelo CTC puede producir transcripciones incorrectas en audio ruidoso.
- La información sobre el entrenamiento (datos, técnicas de ajuste) es inexistente, lo que dificulta evaluar su robustez y generalización.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/srotoswoni-fp16
- Modelo upstream: `kazalbrur/Bangla-asr-fastconformer-116m-dialects` (referenciado en la model card; no se proporciona URL directa en la información disponible)
