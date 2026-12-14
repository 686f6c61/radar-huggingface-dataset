# alphaedge-ai/whisper-small-glg-32768

## Resumen

`alphaedge-ai/whisper-small-glg-32768` es una variante recortada (trimmed) de `openai/whisper-small` especializada en gallego (código ISO `gl`). El autor, alphaedge-ai, aplica la técnica de trimming de vocabulario publicada por el equipo de Hugging Face para reducir el vocabulario del tokenizer de 51.865 a 32.768 tokens, lo que se traduce en una reducción del 36,82% en el tamaño del vocabulario y del 6,07% en el número total de parámetros (de 241.734.912 a 227.068.416).

El modelo mantiene la arquitectura encoder-decoder transformer de Whisper, orientada a reconocimiento automático del habla (ASR), y se distribuye en formato safetensors bajo licencia Apache 2.0. Su relevancia radica en que ofrece una huella de memoria menor y un vocabulario más compacto para despliegues en gallego, a costa de perder cobertura en otros idiomas cuyos tokens fueron eliminados durante el recorte.

El recorte se realizó minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del gallego. El modelo está pensado para transcripción de audio a texto en gallego y no debe emplearse como modelo multilingüe general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 227.068.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | gallego (gl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,5 GB |
| Vocabulario | 32.768 tokens (frente a 51.865 del original) |
| Modelo base | openai/whisper-small |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`: un transformer encoder-decoder con atención estándar, entrenado originalmente por OpenAI mediante supervisión débil a gran escala sobre pares audio-transcripción (Radford et al., 2022). Whisper procesa audio remuestreado a 16 kHz y genera texto autorregresivamente.

La modificación respecto al modelo base consiste en un recorte del vocabulario del tokenizer a 32.768 tokens, seleccionados mediante minería sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para el idioma gallego. Este proceso elimina los tokens poco frecuentes en gallego, reduciendo el tamaño de la matriz de embeddings y de la capa de salida. No se ha realizado un reentrenamiento completo del modelo tras el recorte; el modelo resultante es una versión cuantizada/recortada del original, por lo que su rendimiento en gallego debería ser cercano al del base, pero puede degradarse en otros idiomas.

## Capacidades

- Reconocimiento automático del habla (ASR) en gallego: transcripción de audio a texto.
- Traducción de audio a texto (task `translate`) según la configuración estándar de Whisper, aunque el modelo está optimizado para transcripción en gallego.
- Procesamiento de audio de hasta 30 segundos por ventana, con la posibilidad de segmentación para audios más largos mediante pipelines.
- Integración con la librería `transformers` mediante `AutoModelForSpeechSeq2Seq`, `AutoProcessor` y `pipeline`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No dispone de tool calling, capacidades de agente, visión ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y entrevistas en gallego: el modelo convierte audio de hasta 30 segundos por segmento en texto, y mediante segmentación se pueden procesar grabaciones largas con un coste de memoria reducido gracias al vocabulario recortado.
- Subtitulado automático de vídeo en gallego: integrado en un pipeline de ASR, genera transcripciones que posteriormente se alinean con marcas de tiempo para producir subtítulos.
- Archivado y búsqueda de contenido audiovisual en gallego: transcripción masiva de archivos de audio para indexación y búsqueda textual posterior.
- Atención al cliente por voz en gallego: transcripción de llamadas o mensajes de voz para su posterior análisis o enrutamiento, aprovechando la menor huella de memoria del modelo recortado.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos en gallego.
- Investigación lingüística y corpus en gallego: extracción de texto a partir de grabaciones para construir o ampliar corpus lingüísticos.
- Despliegue en entornos con recursos limitados: al reducir el tamaño del vocabulario y de los parámetros, el modelo es adecuado para inferencia en CPU o GPU de gama media con menor consumo de memoria que el Whisper-small original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta estadísticas de tamaño (vocabulario y parámetros) y no incluye métricas de WER (Word Error Rate) ni comparativas de rendimiento frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,9 GB para los pesos (227 M de parámetros), más overhead de activaciones y buffers de audio; en fp16/bf16 se reduce a unos 0,45 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU de consumo: sí, en tarjetas de gama media y baja (por ejemplo, GTX 1650, RTX 3050) e incluso en CPU para inferencia en tiempo no real.
- Opciones de despliegue: `transformers` (pipeline de ASR), endpoints de Hugging Face; no se mencionan integraciones específicas con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto audio |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-small-glg-32768 | 227.068.416 | 32.768 | gallego | Apache 2.0 | 30 s por ventana |
| openai/whisper-small | 241.734.912 | 51.865 | multilingüe | Apache 2.0 | 30 s por ventana |
| openai/whisper-base | ~74 M | 51.865 | multilingüe | Apache 2.0 | 30 s por ventana |

Frente a `openai/whisper-small`, el modelo recortado reduce parámetros y vocabulario pero pierde cobertura multilingüe. Frente a `openai/whisper-base`, el recortado mantiene mayor capacidad (small) aunque con vocabulario restringido al gallego. No se dispone de datos de rendimiento comparativo (WER) en la información proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en gallego, por lo que el modelo puede degradarse significativamente en otros idiomas distintos del gallego.
- No se han publicado métricas de WER ni evaluaciones formales; el rendimiento real en gallego no está cuantificado en la información disponible.
- Riesgo de alucinación propio de los modelos Whisper en segmentos de audio con ruido, silencios o habla no gallega.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de las condiciones de la licencia.
- El modelo está pensado para audio remuestreado a 16 kHz; no procesar audio con otra frecuencia sin remuestreo previo.
- Ventana de audio limitada a 30 segundos por inferencia; para audios más largos es necesario segmentar.
- No dispone de cuantizaciones publicadas en el repositorio; el despliegue en formatos GGUF u otros requeriría conversión adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-glg-32768
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introducción a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
