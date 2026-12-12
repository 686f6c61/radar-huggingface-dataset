# aufklarer/Cohere-Transcribe-2-Nano-MLX-8bit

## Resumen

Cohere Transcribe 2 Nano MLX 8-bit es una conversión al framework MLX del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 Nano, desarrollado originalmente por CohereLabs. Se trata de un modelo de transcripción de aproximadamente 456 millones de parámetros que cubre 14 idiomas y que ha sido cuantizado a INT8 con pesos afines (tamano de grupo 64), manteniendo las cabezas de alineación de palabras en FP32. La conversión la firma el usuario aufklarer y está pensada para ejecutarse sobre silicio de Apple mediante la librería mlx-audio.

El modelo resuelve el problema de la transcripción de audio a texto multilingüe en hardware de consumo, un escenario donde los modelos ASR de gran tamano resultan inviables. Al estar cuantizado a 8 bits y empaquetado en MLX, el repositorio ocupa apenas 0,6 GB y puede cargarse en un Mac con memoria unificada modesta, lo que lo hace relevante para desarrolladores que quieren integrar ASR local sin depender de APIs en la nube.

La relevancia actual radica en la combinación de tres factores: licencia Apache 2.0 (uso comercial sin restricciones), soporte de 14 idiomas incluyendo español, y un rendimiento medido en un benchmark local sobre Apple M5 Pro con un WER del 4,59% en inglés FLEURS y un RTF de 0,0053, es decir, unas 190 veces más rápido que tiempo real en ese hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR Cohere Transcribe v2, detalle de capas no especificado) |
| Parametros totales | 455.985.527 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 afín con tamano de grupo 64; cabezas de alineacion en FP32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base Cohere Transcribe 2.0 Nano; únicamente se indica que es un modelo de reconocimiento automático del habla de 450 millones de parámetros orientado a 14 idiomas, identificado internamente con el tag `cohere_asr_v2`. Esta conversión concreta aplica cuantización afín INT8 sobre los pesos con tamano de grupo 64, dejando las cabezas de alineación de palabras en FP32 para preservar la precisión de los timestamps a nivel de palabra. El proceso de conversión se ancla a un commit concreto del repositorio original (bb5db01), lo que garantiza reproducibilidad.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o ajuste fino supervisado. La model card tampoco menciona innovaciones técnicas específicas más allá de la propia cuantización y el soporte de decodificación verbatim greedy empleado en el benchmark.

## Capacidades

- Transcripción de audio a texto en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Alineación de palabras (word alignment) gracias a las cabezas mantenidas en FP32, útil para subtitulado con marcas temporales.
- Decodificación verbatim y greedy documentada en el benchmark del autor.
- Selección explícita de idioma mediante el parámetro `language` en la llamada a `generate`.
- Ejecución local en Apple silicon a través de mlx-audio 0.6.10.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Subtitulado automático de vídeo: las cabezas de alineación en FP32 permiten generar marcas temporales por palabra, adecuadas para exportar subtítulos SRT o VTT con sincronización fina.
- Transcripción de reuniones en local: con 0,6 GB de pesos y un footprint pico de 1,88 GiB, cabe en un Mac portátil y permite procesar grabaciones sin enviar audio a servicios externos, lo que ayuda a cumplir requisitos de privacidad.
- Atención al cliente con análisis de llamadas: el soporte de 14 idiomas permite transcribir conversaciones telefónicas multilingües y alimentar sistemas de análisis de calidad o resumen posterior.
- Indexación y búsqueda de archivos de audio: al ser unas 190 veces más rápido que tiempo real en M5 Pro (RTF 0,0053), se pueden procesar grandes volúmenes de podcasts o archivos históricos en lotes.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en aplicaciones de escritorio macOS, con latencia de primer token de 24 ms de mediana.
- Investigación en ASR: al ser una conversión cuantizada reproducible anclada a un commit del modelo base, sirve como referencia para estudiar el impacto de la cuantización INT8 en la calidad de transcripción.
- Prototipado rápido en entornos Apple: integración en scripts de Python con mlx-audio para validar pipelines de voz antes de migrar a infraestructura de servidor.

## Benchmarks y rendimiento

El autor publica un benchmark local sobre 50 clips en inglés del dataset FLEURS, ejecutado en un Apple M5 Pro con decodificación greedy verbatim:

| Metrica | Valor |
|---|---:|
| WER | 4,59% |
| CER | 1,97% |
| RTF | 0,0053 |
| Primer token, mediana | 24 ms |
| Primer token, p95 | 31 ms |
| Footprint pico de proceso | 1,88 GiB |

No se han publicado resultados comparativos frente a otros modelos ASR en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el repositorio pesa 0,6 GB y el footprint pico medido es de 1,88 GiB, por lo que basta con unos 2 GiB de memoria unificada para inferencia.
- Hardware objetivo: Apple silicon (el benchmark se ejecutó en un M5 Pro). No está pensado para GPUs NVIDIA ni CUDA.
- GPU de consumo: cabe holgadamente en cualquier Mac con chip de la serie M; no aplica a RTX 4090 ni similares por la dependencia de MLX.
- Despliegue: mlx-audio 0.6.10 es la vía documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: RTF de 0,0053 y primer token de 24 ms de mediana en M5 Pro, según el benchmark del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cohere Transcribe 2 Nano MLX 8-bit (este) | 456 M | 14 | Apache 2.0 | safetensors MLX INT8 | Solo Apple silicon |
| CohereLabs/cohere-transcribe-2.0-nano | ~450 M | 14 | Apache 2.0 | no disponible | Modelo base sin cuantizar |
| Whisper large-v3 | 1.550 M | ~99 | MIT | safetensors, GGUF, etc. | Mayor cobertura de idiomas, mas pesado |
| Whisper small | 244 M | ~99 | MIT | safetensors, GGUF, etc. | Menor tamano, menor precision típica |

La comparación con Whisper se ofrece como referencia de categoría; no se dispone de resultados de benchmarks cruzados en la información proporcionada para validar diferencias de WER entre estos modelos.

## Limitaciones y advertencias

- Solo funciona en Apple silicon mediante MLX; no es desplegable en infraestructura CUDA sin reconversión.
- La cuantización INT8 puede degradar ligeramente la precisión frente al modelo base en dominios acústicos difíciles; no se han publicado comparativas directas.
- El benchmark publicado cubre únicamente inglés FLEURS; no hay datos de WER para el resto de los 14 idiomas, incluido el español.
- Riesgo de alucinación inherente a los modelos ASR en audio con ruido, silencios largos o habla solapada; no se documentan mecanismos de mitigación.
- No se especifican sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta evaluar coberturas dialectales.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original por si hubiera términos adicionales no reflejados en esta conversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/aufklarer/Cohere-Transcribe-2-Nano-MLX-8bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Commit anclado del modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/bb5db01cc62986c11ea68c7e141ca95a262cc35b
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
