# alphaedge-ai/whisper-small-fra-32768

## Resumen

`alphaedge-ai/whisper-small-fra-32768` es una versión reducida mediante la técnica de *trimming* de vocabulario del modelo `openai/whisper-small`, optimizada específicamente para el idioma francés. El modelo conserva la arquitectura original de Whisper (encoder-decoder transformer para reconocimiento automático del habla) pero reduce el vocabulario de 51.865 a 32.768 tokens, lo que se traduce en una disminución del 36,82% en el tamaño del vocabulario y del 6,07% en el número total de parámetros (de 241.734.912 a 227.068.416).

La reducción del vocabulario se realizó mediante minería sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, eliminando los tokens menos relevantes para el francés. El resultado es un modelo más ligero en memoria (repo de 0,5 GB en safetensors) que mantiene un rendimiento esperado similar al original para transcripción en francés, aunque degrada su capacidad en otros idiomas.

Es relevante para desarrolladores que despliegan ASR en producción para francés con restricciones de memoria o latencia, ya que reduce el footprint sin requerir cuantización adicional. Su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 227.068.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion posterior con herramientas estándar) |
| Idiomas soportados | fr |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI: un encoder transformer que procesa espectrogramas log-Mel de 80 canales (audio a 16 kHz, ventanas de 30 segundos) y un decoder autorregresivo que genera tokens de texto. El modelo base `openai/whisper-small` fue entrenado con 680.000 horas de audio débilmente supervisado según el paper original (arXiv:2212.04356).

La innovación de esta variante es el *trimming* de vocabulario: se analizaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens del vocabulario original (51.865) más frecuentes en francés, y se recortó el vocabulario a 32.768 tokens. Esto reduce las matrices de embeddings de entrada y de proyección de salida, disminuyendo parámetros y memoria. No se ha realizado un reentrenamiento completo documentado; el modelo es una versión cuantizada/recortada del original según los metadatos del Hub (`base_model_relation: quantized`).

## Capacidades

- Reconocimiento automático del habla (ASR) en francés con salida de texto.
- Transcripción de audio de hasta 30 segundos por ventana (característica nativa de Whisper).
- Soporte de tareas de transcripción y traducción mediante `generate_kwargs` (la traducción a inglés puede verse degradada por el recorte de vocabulario).
- Procesamiento de audio a 16 kHz (requiere resampleo previo).
- Integración con el pipeline `automatic-speech-recognition` de `transformers`.
- Compatible con endpoints de inferencia (`endpoints_compatible` en tags).
- No dispone de tool calling, capacidades de agente, visión ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y llamadas en francés: el modelo procesa audio en ventanas de 30 segundos y puede encadenarse para grabaciones largas, con menor huella de memoria que el Whisper-small original.
- Subtitulado automático de vídeo en francés: integrable en pipelines de postproducción donde el ahorro de 6% en parámetros y 36,8% en vocabulario reduce el coste de despliegue en CPU o GPU modestas.
- Atención al cliente con voz en francés: transcripción en tiempo casi real de llamadas entrantes para alimentar sistemas de análisis o agentes conversacionales, aprovechando la licencia Apache 2.0 para uso comercial.
- Archivado y búsqueda de contenido audiovisual: indexación de grabaciones en francés para búsqueda por texto posterior, con despliegue en servidores con VRAM limitada.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos en francés, con menor requisito de hardware que el modelo base.
- Evaluación comparativa de técnicas de compresión: útil como referencia para investigadores que estudian el impacto del trimming de vocabulario en ASR, ya que permite comparar directamente contra `openai/whisper-small`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,9 GB (227 M parámetros × 4 bytes); en fp16/bf16: aproximadamente 0,45 GB; en int8: aproximadamente 0,23 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16 (RTX 3050, GTX 1660, T4); A100/H100 no son necesarias pero funcionan.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, incluso iGPU con suficiente memoria compartida).
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face (`endpoints_compatible`), exportación a ONNX o cuantización con herramientas estándar; no se documenta soporte específico para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-small-fra-32768 | 227.068.416 | 32.768 | 30 s | Apache 2.0 | Hugging Face |
| openai/whisper-small | 241.734.912 | 51.865 | 30 s | Apache 2.0 | Hugging Face |
| openai/whisper-base | 74 M (aprox.) | 51.865 | 30 s | Apache 2.0 | Hugging Face |
| openai/whisper-medium | 769 M (aprox.) | 51.865 | 30 s | Apache 2.0 | Hugging Face |

El modelo trimmed ofrece un 6,07% menos de parámetros que `whisper-small` manteniendo la misma arquitectura, a costa de perder multilingüismo. Frente a `whisper-base` es más grande pero con mayor precisión esperada; frente a `whisper-medium` es mucho más ligero pero menos preciso.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en francés, por lo que el rendimiento en otros idiomas (incluido el español) puede degradarse notablemente.
- No se han publicado métricas de WER (word error rate) para verificar que el rendimiento en francés sea equivalente al original; la afirmación de "rendimiento similar" proviene de la model card y no está respaldada por benchmarks públicos.
- Riesgo de alucinación inherente a Whisper en segmentos de silencio o audio de baja calidad.
- La ventana de audio está limitada a 30 segundos por inferencia; audios más largos requieren segmentación manual o pipelines de chunking.
- El modelo está etiquetado como `quantized` respecto al base, pero no se detalla el método exacto de cuantización aplicado.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base Whisper de OpenAI tiene sus propios términos que conviene revisar.
- El modelo tiene muy pocas descargas (31) y ningún like, lo que sugiere poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-fra-32768
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
