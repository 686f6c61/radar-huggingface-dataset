# alphaedge-ai/whisper-small-fra-16384

## Resumen

`whisper-small-fra-16384` es una variante podada (trimmed) de `openai/whisper-small`, desarrollada por el usuario `alphaedge-ai`, especializada en reconocimiento automático del habla (ASR) en francés. La poda se ha realizado mediante reducción del vocabulario del tokenizador, pasando de 51.865 a 16.384 tokens, lo que elimina el 68,41% de las entradas del vocabulario y reduce el número total de parámetros del modelo un 11,27% (de 241.734.912 a 214.485.504 parámetros).

El objetivo es obtener un modelo de transcripción más ligero en memoria y almacenamiento sin degradar significativamente el rendimiento en francés, a costa de perder cobertura en otros idiomas cuyos tokens fueron eliminados. Es relevante para despliegues en producción con restricciones de memoria o latencia donde solo se necesita transcripción en francés, y para investigaciones sobre técnicas de compresión de vocabulario en modelos de voz.

La arquitectura subyacente es la de Whisper (encoder-decoder transformer con espectrograma log-Mel como entrada), con una ventana de contexto de audio de 30 segundos y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 214.485.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio (ventana estándar de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización posterior vía transformers/bitsandbytes) |
| Idiomas soportados | fr (francés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`: un encoder-decoder transformer que procesa espectrogramas log-Mel de 80 canales a 16 kHz y genera tokens de texto de forma autorregresiva. El modelo base fue entrenado por OpenAI con supervisión débil a gran escala (paper arXiv:2212.04356) sobre datos de audio y transcripciones de múltiples idiomas.

La modificación respecto al modelo original consiste en una poda del vocabulario del tokenizador: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en francés y se recortó el vocabulario de 51.865 a 16.384 entradas. Esto reduce el tamaño de la matriz de embeddings y de la capa de salida del decoder, lo que explica la reducción del 11,27% en parámetros. No se ha realizado un reentrenamiento completo tras la poda (no disponible en la información proporcionada); la model card indica que el modelo "debería rendir de forma similar al original" en francés.

## Capacidades

- Reconocimiento automático del habla (ASR) en francés, con transcripción de audio de hasta 30 segundos por ventana.
- Traducción de voz a texto (task "translate" de Whisper), aunque la poda del vocabulario puede degradar la salida en idiomas distintos del francés.
- Detección de idioma y marcas de tiempo a nivel de segmento (capacidades heredadas de Whisper, sujetas a verificación tras la poda).
- Procesamiento de audio a 16 kHz con espectrograma log-Mel de 80 canales.
- No soporta tool calling, function calling ni capacidades de agente: es un modelo puramente ASR.
- Capacidad multilingüe limitada: solo francés garantizado; otros idiomas pueden fallar por tokens eliminados del vocabulario.

## Casos de uso

- Transcripción de reuniones y llamadas en francés: el modelo puede procesar audio de 16 kHz en ventanas de 30 segundos y generar transcripciones con un footprint de memoria menor que el whisper-small original, adecuado para servidores con GPU de gama media.
- Subtitulado automático de contenido audiovisual francófono: integrado en un pipeline con `transformers.pipeline("automatic-speech-recognition")`, permite generar subtítulos en francés con marcas de tiempo y menor uso de VRAM.
- Atención al cliente telefónica: transcripción de llamadas en francés en tiempo casi real en entornos con restricciones de memoria, gracias a la reducción de parámetros y a la compatibilidad con endpoints de Hugging Face.
- Archivado y búsqueda de audio histórico: indexación de grabaciones en francés para búsqueda por texto, aprovechando el menor tamaño del repositorio (0,4 GB) para despliegues embebidos.
- Investigación sobre compresión de vocabulario: como referencia reproducible de la técnica de trimming aplicada a modelos ASR, útil para estudiar el equilibrio entre tamaño y precisión en modelos de voz.
- Despliegue en dispositivos periféricos o edge con GPU modesta: la reducción del 11,27% en parámetros y del 68,41% en vocabulario facilita la inferencia en GPUs consumer con cuantización posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente reporta estadísticas de tamaño (vocabulario y parámetros) y afirma que el modelo "debería rendir de forma similar al original" en francés, sin cifras de WER, MMLU ni otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,86 GB solo para pesos (214,5 M parámetros × 4 bytes), más overhead de activaciones y espectrogramas; en fp16/bf16 alrededor de 0,43 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; RTX 3060, RTX 4090, A100 o H100 son sobradas para este tamaño.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (GTX 1060 6 GB en adelante) e incluso en CPU con latencia aceptable para audio corto.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face (tag `endpoints_compatible`), y exportación a ONNX o cuantización con bitsandbytes para reducir aún más el footprint. No se menciona soporte nativo de llama.cpp/Ollama (no aplica a ASR).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto audio |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-small-fra-16384 | 214.485.504 | 16.384 | fr | apache-2.0 | 30 s |
| openai/whisper-small | 241.734.912 | 51.865 | multilingüe | apache-2.0 | 30 s |
| openai/whisper-tiny | ~39 M | 51.865 | multilingüe | apache-2.0 | 30 s |
| openai/whisper-base | ~74 M | 51.865 | multilingüe | apache-2.0 | 30 s |

Frente a `openai/whisper-small`, la variante podada reduce parámetros un 11,27% y vocabulario un 68,41%, a cambio de perder cobertura multilingüe. Frente a `whisper-tiny` y `whisper-base`, el modelo podado mantiene la capacidad del tamaño "small" (encoder-decoder de mayor profundidad) con un footprint intermedio. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- La poda del vocabulario elimina tokens no frecuentes en francés; el rendimiento en otros idiomas puede degradarse severamente o producir salidas corruptas.
- No se han publicado métricas de WER ni evaluaciones formales tras la poda; la afirmación de rendimiento similar al original es una expectativa del autor, no un dato verificado.
- Riesgo de alucinación inherente a Whisper en segmentos de silencio o audio ruidoso, especialmente con vocabulario reducido.
- Ventana de contexto limitada a 30 segundos de audio por inferencia; audios más largos requieren segmentación y ensamblado manual.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero el modelo base Whisper tiene su propia licencia (MIT/Apache 2.0 según la versión); conviene revisar la cadena de licencias.
- El modelo tiene muy pocas descargas (27) y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación en producción.
- El tag `region:eu` sugiere un enfoque de despliegue en la Unión Europea, pero no se detallan implicaciones de cumplimiento normativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-fra-16384
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
