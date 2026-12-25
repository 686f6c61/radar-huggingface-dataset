# muyleanging/Sota-ASR-Khmer-26M-ONNX

## Resumen

Sota-ASR-Khmer-26M-ONNX es un modelo de reconocimiento automático del habla (ASR) en jemer (khmer) con aproximadamente 26 millones de parámetros, desarrollado por el usuario muyleanging. Se publica en formato ONNX cuantizado a int8, pensado para inferencia en dispositivo (on-device), y emplea una arquitectura conformer con decodificación CTC. El modelo se distribuye bajo acceso restringido (gated) en Hugging Face, con una licencia propia denominada sota-free-use.

El modelo concretiza una ventana poco cubierta: ASR preciso para jemer, un idioma de bajos recursos, con un dato declarado de CER de 3,33 sobre un conjunto de test propio retenido de 12 horas (6.513 clips y 16 hablantes no vistos) y CER de 7,81 en FLEURS Khmer. Su relevancia radica en el reducido tamaño (26M de parámetros) combinado con la cuantización int8, lo que lo hace candidato a aplicaciones en móvil o embebido sin GPU dedicada.

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni detalles del proceso de alineación o regularización; la model card no aclara la base de arquitectura más allá de "conformer".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (transformer convolucional), decodificación CTC |
| Parametros totales | 26M (según nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | km (jemer), en (inglés) |
| Licencia | sota-free-use (licencia personalizada) |
| Formato de pesos | ONNX (repo de 0,7 GB) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo es un conformer, una arquitectura que combina bloques convolucionales y capas de self-attention con codificación posicional relativa, y que utiliza una cabeza CTC para la transcripción de audio a texto en jemer. El nombre y la publicación apuntan a un modelo de 26M de parámetros, coherente con los modelos conformer compactos para ASR de dispositivos.

No se han publicado en la información disponible el número de tokens de audio, la composición del dataset de entrenamiento, ni si se empleó GTTS, especulación, RLHF (poco habitual en ASR) u otras técnicas de entrenamiento. La model card enlaza un dataset de previsualización propio (muyleanging/Sota-ASR-Khmer-Data-Preview) y dos artículos arXiv: 2509.24650 (no identificado en esta ficha) y 2205.12446 (referencia clásica de Conformer). No consta confirmación de que el modelo haya sido entrenado desde cero o ajustado sobre otro.

## Capacidades

- Transcripción de voz a texto en jemer mediante CTC, con decodificación en modo beam (se reporta beam 5 para los resultados de referencia).
- Reconocimiento de audio en clips cortos; no se indica soporte de audio streaming ni chunking.
- Reconocimiento de inglés (tag de idioma en), aunque no se detallan resultados específicos ni tareas multilingües combinadas.
- Capacidad de inferencia en ONNX en CPU/GPU, con cuantización int8 para despliegue en dispositivo.
- No se mencionan soporte de tool calling, function calling, capacidades de agentes, visión, audio de entrada en multimodal ni modos de razonamiento (thinking mode).
- No se documentan marcas de tiempo a nivel de palabra ni puntuación; solo transcripción.

## Casos de uso

- Transcripción offline en apps móviles para usuarios jemers: la cuantización int8 sobre un modelo de 26M permite ejecutar ASR local sin conexión ni servidor, con el CER de 3,33 reportado en test propio como referencia.
- Atención al cliente telefónica en jemer: transcripción de llamadas grabadas o en tiempo real mediante procesamiento por lotes y posterior análisis; el tamaño reducido facilita desplegar instancias en CPU.
- Indexación y búsqueda de audio y vídeo en jemer: pasar los audios por el modelo para generar transcripciones que alimenten un buscador interno de contenidos.
- Subtitulados accesibles en jemer: generación de subtítulos para vídeos educativos y de medios locales; el modelo encaja en pipelines con un postprocesado de segmentación por fragmentos.
- Asistencia en centros de salud o administración pública en Camboya: dictado en jemer para crear notas; conviene revisar manualmente por limitaciones de vocabulario y ruido.
- Investigación sobre ASR de bajos recursos: modelo base para eliminar y validar pipelines de creación de datos en jemer, o como referencia de CER en comparativas.
- Despliegue en dispositivos embebidos / IoT con ONNX Runtime: inferencia en Raspberry Pi o similar con una cuantización int8 y sin GPU.
- Benchmark interno de conformers compactos: uso como baseline de 26M frente a modelos más grandes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Conjunto | Metrica | Valor | Detalle |
|---|---|---|---|
| Sota held-out test (12,0 h, 6.513 clips, 16 hablantes no vistos) | CER | 3,33 | beam 5, v4b |
| FLEURS Khmer test | CER | 7,81 | beam 5, v4b |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El METRICO oficial es CER y no automáticamente WER (no se reporta WER).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información. Con 26M de parámetros en int8, el peso ocuparía del orden de decenas de MB, pero no se confirma.
- GPU recomendadas: no disponibles. Al ser ONNX int8 con 26M, no se precisa GPU de datacenter; no se recomienda una GPU específica sin datos.
- Cabe en consumer GPU y en CPU: por el tamaño, el modelo está orientado a dispositivo; es compatible con CPU en portátiles y embebidos. No se dan cifras de latencia ni throughput.
- Opciones de despliegue: ONNX Runtime (portátil y de servidor), con la cuantización int8 incluida. No se mencionan vLLM (no aplica a ASR CTC), llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Lenguas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sota-ASR-Khmer-26M-ONNX | 26M | segmento corto (no disponible) | km, en | sota-free-use | Hugging Face, gated |
| Whisper small (OpenAI) | 244M | hasta 30 s | 99+ idiomas, khmer incluido | MIT | Hugging Face |
| Whisper large-v3 (OpenAI) | 1.550M | hasta 30 s | 99+ idiomas, khmer incluido | MIT | Hugging Face |
| MMS (Meta) - ASR multilingüe | 300M-1B | no disponible | 1.000+ idiomas, khmer incluido | CC-BY-NC (en la variante MMS) | Hugging Face |
| NVIDIA Conformer-CTC / NeMo | variable | variable | inglés principalmente (los jemeres no siempre cubiertos) | según configuración | NeMo / Hugging Face |

No se han publicado CER comparativos de estos modelos en FLEURS Khmer en la información disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y están marcados como no verificados; conviene re-evaluarlos de forma independiente.
- El acceso está restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar, y debe respetarse la licencia sota-free-use, cuyos términos no están definidos en la información disponible (podría no ser apta para uso comercial sin revisión legal).
- Riesgo de alucinación en ASR: aunque los errores se manifiestan como sustituciones, inserciones y borradores, no se documentan.
- No hay información sobre el ruido, la diarización, dialectos jemeres regionales, code-switching km-en, ni el comportamiento fuera de dominio (música, ruido de fondo).
- El formato recalca sobre 26M int8, lo que implica mayor presión sobre la precisión; no se reporta la diferencia entre fp32 y int8.
- No hay garantía de tokenizer o normalización de texto jemer; se recomienda revisar el preprocesado de entrada/salida para integrarlo en producción.
- Límite de duración del audio y tamaño de ventana: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/muyleanging/Sota-ASR-Khmer-26M-ONNX
- Dataset de previsualización: https://huggingface.co/datasets/muyleanging/Sota-ASR-Khmer-Data-Preview
- Paper Conformer (arXiv:2205.12446): https://arxiv.org/abs/2205.12446
- Paper asociado (arXiv:2509.24650, no verificado el título): https://arxiv.org/abs/2509.24650
- Model-index y detalles adicionales: https://huggingface.co/muyleanging/Sota-ASR-Khmer-26M-ONNX/blob/main/README.md
