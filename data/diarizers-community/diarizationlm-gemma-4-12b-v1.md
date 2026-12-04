# diarizers-community/DiarizationLM-Gemma-4-12B-v1

## Resumen

DiarizationLM-Gemma-4-12B-v1 es un modelo de lenguaje especializado en el posprocesamiento de salidas de reconocimiento automático de voz (ASR) y diarización de hablantes. Lo desarrolla la comunidad diarizers-community y se construye sobre el modelo base google/gemma-4-12B, un transformer denso de 12B parámetros. Su función es corregir y optimizar transcripciones con etiquetas de hablante, un paso conocido como DiarizationLM, descrito en el paper arXiv:2401.03506.

El modelo resuelve un problema concreto: los sistemas de ASR y diarización cometen errores en la atribución de turnos y en la transcripción de palabras, especialmente en conversaciones multi-hablante. DiarizationLM aplica un LLM sobre la salida combinada para reducir la tasa de error de diarización de palabras (WDER) y la tasa de error de palabras concatenadas (cpWER). Esta versión de 12B es la variante de mayor calidad de la familia, con variantes de 4B (E4B-v1 y E4B-v2) para perfiles de menor coste.

La relevancia actual radica en que se integra como modelo por defecto en los perfiles best-quality, max y balanced de la herramienta diarizers v1.2.0, que ofrece un pipeline completo y abierto de ASR, diarización y DiarizationLM. Incluye pesos en bfloat16 y una cuantización GGUF Q4_K_M lista para usar, y su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (gemma4_unified), multimodal image-text-to-text |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (etiquetado como long-context) |
| Tipos de cuantizacion | bfloat16 (16 bits) y GGUF Q4_K_M (4 bits) |
| Idiomas soportados | multilingue (entrenado con datos sinteticos no ingleses); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B, un transformer denso de aproximadamente 12B parámetros con pipeline image-text-to-text y etiqueta de familia gemma4_unified. Sobre esa base se aplica un ajuste específico para la tarea DiarizationLM: recibir una transcripción ASR con etiquetas de hablante y devolver una versión corregida. El entrenamiento sigue el mismo procedimiento que la variante diarizers-community/DiarizationLM-Gemma-4-E4B-v2, empleando datos sintéticos no ingleses para dotar al modelo de soporte multilingüe.

La innovación principal no reside en la arquitectura del transformer, sino en el paradigma DiarizationLM: usar un LLM como posprocesador de la salida de un frontend de diarización (USM + Turn-to-Diarize, o el frontend open source de diarizers con powerset_ward y encoders FlaxSpeaker/ECAPA). El modelo se distribuye con configuración de tokenizer, processor y plantilla de chat, y se ejecuta tanto en transformers como en llama.cpp u Ollama mediante el GGUF incluido. No se detallan en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Posprocesamiento de transcripciones ASR con etiquetas de hablante: corrige atribuciones de turno y errores de palabra.
- Diarización de hablantes asistida por LLM: reduce WDER y cpWER sobre la salida del frontend.
- Procesamiento de conversaciones multi-hablante con contexto largo (etiqueta long-context).
- Soporte multilingüe gracias al entrenamiento con datos sintéticos no ingleses.
- Entrada multimodal image-text-to-text heredada del modelo base Gemma 4.
- Ejecución en transformers (safetensors) y en llama.cpp, Ollama y llama-cpp-python (GGUF Q4_K_M).
- Integración con la librería diarizationlm de Google y con el pipeline diarizers.
- No se documenta en la información disponible soporte explícito de tool calling ni de agentes multi-paso.

## Casos de uso

- Transcripción de reuniones corporativas: se aplica sobre la salida de un sistema ASR y diarización para corregir turnos y palabras, mejorando la precisión de las actas en entornos con varios participantes.
- Subtitulado de entrevistas y podcasts: el modelo refina las etiquetas de hablante y el texto antes de publicar, reduciendo la confusión entre interlocutores en audio solapado.
- Análisis de llamadas de atención al cliente: en conversaciones de dos hablantes (agente y cliente), corrige la atribución de turnos, lo que facilita métricas por rol y auditoría de calidad.
- Investigación en diarización: sirve como referencia de 12B para comparar con las variantes de 4B y con DiarizationLM-8b-Fisher-v2 en conjuntos como Fisher, Callhome, ICSI y AMI.
- Despliegue en producción con recursos limitados: la cuantización Q4_K_M (~7,38 GB) permite ejecutar el modelo en GPU de consumo mediante llama.cpp u Ollama, integrándolo en pipelines de transcripción.
- Procesamiento multilingüe de audio: al haberse entrenado con datos sintéticos no ingleses, es adecuado para pipelines de transcripción en varios idiomas que necesiten corrección de hablante.
- Integración en la herramienta diarizers: se usa como modelo por defecto en los perfiles best-quality, max y balanced para obtener la máxima calidad del pipeline completo.

## Benchmarks y rendimiento

Resultados sobre el frontend USM + Turn-to-Diarize (intervalos de confianza bootstrap al 95 %):

| Benchmark | Sistema | WDER (%) | cpWER (%) | SpkCntMAE |
|---|---|---|---|---|
| Fisher (TEST FULL, 172 sesiones) | Baseline | 5,32 [4,93; 5,74] | 20,88 [19,97; 21,88] | 0,215 [0,151; 0,291] |
| Fisher | DiarizationLM-8b-Fisher-v2 (Llama 3 8B) | 3,28 | 18,37 | no disponible |
| Fisher | Gemma-4-E4B-v1 (4B) | 2,99 [2,65; 3,37] | 17,62 [16,76; 18,56] | 0,093 [0,047; 0,145] |
| Fisher | Gemma-4-E4B-v2 (4B) | 3,03 [2,70; 3,40] | 17,63 [16,77; 18,55] | 0,105 [0,058; 0,157] |
| Fisher | **Gemma-4-12B-v1** | **2,89 [2,56; 3,27]** | **17,44 [16,57; 18,36]** | **0,087 [0,041; 0,140]** |
| Callhome (TEST FULL, 20 llamadas) | Baseline | 7,74 [6,07; 9,65] | 24,31 [21,27; 27,43] | 0,050 [0,000; 0,150] |
| Callhome | Gemma-4-E4B-v1 (4B) | **4,92 [3,46; 6,75]** | **20,69 [17,98; 23,66]** | **0,000 [0,000; 0,000]** |
| Callhome | Gemma-4-E4B-v2 (4B) | 5,20 [3,58; 7,15] | 21,03 [18,19; 24,08] | **0,000 [0,000; 0,000]** |
| Callhome | **Gemma-4-12B-v1** | 5,01 [3,64; 6,53] | 20,70 [18,11; 23,38] | **0,000 [0,000; 0,000]** |
| ICSI (TEST FULL, 3 sesiones) | Baseline | 14,70 [11,65; 20,29] | 43,90 [39,10; 51,67] | 0,333 [0,000; 1,000] |
| ICSI | Gemma-4-E4B-v2 (4B) | 13,96 [10,70; 19,26] | 43,28 [38,41; 50,57] | **0,333 [0,000; 1,000]** |
| ICSI | **Gemma-4-12B-v1** | **13,93 [10,49; 19,70]** | **43,21 [38,17; 51,04]** | **0,333 [0,000; 1,000]** |
| AMI (TEST WORD FULL, 16 sesiones) | Baseline | 15,68 [10,64; 21,11] | 40,32 [32,43; 48,00] | 0,500 [0,188; 0,812] |
| AMI | Gemma-4-E4B-v2 (4B) | 14,82 [9,80; 20,04] | 39,54 [31,63; 46,95] | 0,500 [0,188; 0,812] |
| AMI | **Gemma-4-12B-v1** | **14,44 [9,27; 19,88]** | **39,09 [31,00; 46,66]** | **0,438 [0,188; 0,750]** |

Mejoras de WDER frente al baseline: -2,43 % en Fisher, -2,73 % en Callhome, -0,77 % en ICSI y -1,24 % en AMI, todas con p < 0,0001 salvo ICSI (n = 3 sesiones). En Callhome la variante 4B E4B-v1 obtiene un WDER ligeramente mejor que la de 12B.

## Requisitos de hardware

- Pesos bfloat16: ~23,9 GB, por lo que la inferencia en 16 bits requiere alrededor de 24 GB de VRAM más overhead de activaciones y contexto.
- GGUF Q4_K_M: ~7,38 GB, apto para GPU de consumo con 8-12 GB de VRAM.
- GPU recomendadas para 16 bits: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB, ajustada).
- GPU de consumo: el GGUF Q4_K_M cabe en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090; con cuantizaciones menores podría caber en 8 GB.
- Opciones de despliegue: transformers, llama.cpp, Ollama, llama-cpp-python y el pipeline diarizers (pip install -U "diarizers[audio,llm]").
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WDER Fisher (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiarizationLM-Gemma-4-12B-v1 | ~12B | no disponible | 2,89 | Apache 2.0 | Hugging Face, GGUF |
| DiarizationLM-Gemma-4-E4B-v2 | ~4B | no disponible | 3,03 | Apache 2.0 | Hugging Face |
| DiarizationLM-Gemma-4-E4B-v1 | ~4B | no disponible | 2,99 | Apache 2.0 | Hugging Face |
| DiarizationLM-8b-Fisher-v2 (Llama 3 8B) | ~8B | no disponible | 3,28 | no disponible | Hugging Face |

La variante de 12B lidera en Fisher, ICSI y AMI, mientras que las de 4B compiten muy de cerca y ganan en Callhome con E4B-v1. El modelo de 8B basado en Llama 3 queda por detrás en Fisher.

## Limitaciones y advertencias

- No es un producto oficialmente soportado por Google, según indica la propia model card.
- No es un modelo de propósito general: está especializado en posprocesar salidas ASR/diarización y su rendimiento fuera de esa tarea no está documentado.
- Riesgo de alucinación inherente a los LLM: podría introducir o alterar palabras al corregir transcripciones.
- En Callhome, la variante 4B E4B-v1 supera ligeramente a la de 12B en WDER, por lo que el mayor tamaño no garantiza mejor resultado en todos los dominios.
- Los resultados en ICSI se basan en solo 3 sesiones, con intervalos de confianza amplios.
- La lista concreta de idiomas soportados no está disponible; el multilingüismo se basa en datos sintéticos.
- El contexto máximo no está especificado, aunque el modelo se etiqueta como long-context.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar los términos del modelo base google/gemma-4-12B.
- La cuantización Q4_K_M puede degradar la calidad respecto a bfloat16; no se publican métricas de esa degradación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diarizers-community/DiarizationLM-Gemma-4-12B-v1
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Variante 4B v2: https://huggingface.co/diarizers-community/DiarizationLM-Gemma-4-E4B-v2
- Variante 4B v1: https://huggingface.co/diarizers-community/DiarizationLM-Gemma-4-E4B-v1
- Paper DiarizationLM: https://arxiv.org/abs/2401.03506
- Repositorio diarizers: https://github.com/diarizers-community/diarizers
- Librería diarizationlm (Google speaker-id): https://github.com/google/speaker-id/tree/master/DiarizationLM
- Demo de pipeline de audio: https://huggingface.co/spaces/diarizers-community/diarizers
- Demo de texto GGUF: https://huggingface.co/spaces/diarizers-community/DiarizationLM-GGUF
- Colección FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
