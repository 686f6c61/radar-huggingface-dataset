# alphaedge-ai/whisper-small-hun-16384

## Resumen

`whisper-small-hun-16384` es una variante recortada (trimmed) de `openai/whisper-small`, publicada por alphaedge-ai y especializada en reconocimiento automático del habla en húngaro. El modelo aplica la técnica de trimming de vocabulario: reduce el vocabulario del tokenizador de 51.865 a 16.384 tokens, lo que elimina el 68,41 % de las entradas y reduce el número total de parámetros de 241.734.912 a 214.485.504 (un 11,27 % menos), con un tamaño de repositorio de 0,4 GB.

El objetivo es obtener una huella de memoria menor manteniendo un rendimiento similar al modelo original para el idioma seleccionado. La selección de tokens se realizó minando 200.000 textos del conjunto de datos `lbourdois/fineweb-2-trimming`. Es relevante para despliegues de ASR en húngaro con recursos limitados, aunque el recorte implica que el modelo probablemente degrade su rendimiento en otros idiomas.

La arquitectura subyacente es la de Whisper (transformer encoder-decoder para secuencias de audio), con licencia Apache 2.0 y pesos en formato safetensors compatibles con la librería `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para secuencias de audio) |
| Parametros totales | 214.485.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | húngaro (hu); el resto de idiomas no está garantizado tras el recorte de vocabulario |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: pipeline `automatic-speech-recognition`, librería `transformers`, tamaño del repo 0,4 GB, 29 descargas, 0 likes, etiqueta de región `eu` y compatibilidad con endpoints.

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder entrenado por OpenAI para reconocimiento automático del habla mediante supervisión débil a gran escala (Radford et al., 2022, arXiv:2212.04356). Whisper procesa audio muestreado a 16 kHz y genera transcripciones de forma autorregresiva.

La modificación respecto al modelo base es exclusivamente de vocabulario: se aplicó el método de trimming descrito en el blog de Hugging Face "Introduction to Trimming", que elimina del tokenizador los tokens poco relevantes para el idioma objetivo. Para húngaro se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, reduciendo el vocabulario de 51.865 a 16.384 tokens. No se indica en la información disponible si hubo reentrenamiento adicional, ajuste fino o datos de RLHF/DPO tras el recorte; el modelo se presenta como una versión cuantizada/recortada del original.

## Capacidades

- Reconocimiento automático del habla (ASR) en húngaro, con audio de entrada a 16 kHz.
- Transcripción de audio mediante el pipeline `automatic-speech-recognition` de `transformers`, con `generate_kwargs={"language": "hungarian", "task": "transcribe"}`.
- Menor huella de memoria que el modelo original gracias a la reducción del vocabulario y de parámetros.
- Compatible con endpoints de Hugging Face.
- No se documentan capacidades de traducción, tool calling, agentes, visión ni audio más allá del ASR estándar de Whisper.

## Casos de uso

- Transcripción de reuniones y llamadas en húngaro: el modelo procesa audio a 16 kHz y devuelve texto mediante el pipeline de ASR, con un tamaño reducido que facilita su despliegue en servidores modestos.
- Subtitulado automático de vídeo en húngaro: integrable en pipelines de postproducción que convierten pistas de audio en subtítulos, aprovechando la ventana de audio de 30 s de Whisper.
- Atención al cliente con voz en húngaro: transcripción de grabaciones de llamadas para análisis de calidad o generación de actas, con menor consumo de memoria que `whisper-small` completo.
- Archivado y búsqueda de audio: conversión de archivos de audio históricos en húngaro a texto indexable, reduciendo el coste de almacenamiento del modelo en el entorno de inferencia.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos en húngaro, desplegable en entornos con GPU consumer.
- Investigación en ASR de bajo recurso: punto de partida para estudiar el impacto del trimming de vocabulario en el rendimiento de Whisper para húngaro, comparando contra el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 214.485.504 parámetros y pesos en safetensors (repo de 0,4 GB), la inferencia en precisión nativa requiere aproximadamente 1 GB de memoria, y menos con cuantización, aunque no se documentan tipos de cuantización soportados.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer con al menos 2-4 GB de VRAM debería poder ejecutarlo.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, dado el tamaño del modelo.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de `transformers`; compatible con endpoints de Hugging Face. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-small-hun-16384 | 214.485.504 | 16.384 | húngaro | apache-2.0 | Versión trimmed de whisper-small |
| openai/whisper-small | 241.734.912 | 51.865 | multilingüe | apache-2.0 | Modelo base original |
| openai/whisper-tiny | no disponible en la información | no disponible | multilingüe | apache-2.0 | Alternativa de menor tamaño de la familia Whisper |

El modelo trimmed reduce un 11,27 % los parámetros y un 68,41 % el vocabulario respecto a `openai/whisper-small`, a costa de perder cobertura multilingüe. No se dispone de datos de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco usados en húngaro; el modelo puede degradar su rendimiento en otros idiomas distintos del húngaro.
- No se han publicado benchmarks que confirmen que el rendimiento en húngaro sea equivalente al del modelo original; la model card indica que "debería" comportarse de forma similar, sin garantía.
- Riesgo de alucinación propio de los modelos Whisper en segmentos de audio con ruido, silencios o habla no húngara.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de sus términos.
- No se documentan sesgos específicos ni datos de evaluación de sesgo.
- El modelo tiene pocas descargas (29) y ningún like, por lo que su validación en producción es limitada.
- La fecha de creación (2026-05-29) y actualización (2026-12-14) indican un modelo reciente; conviene verificar su mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-hun-16384
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
