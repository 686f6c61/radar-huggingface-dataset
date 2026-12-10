# mau-cr/mayan_best_model

## Resumen

El modelo `mau-cr/mayan_best_model` es un ajuste fino de `facebook/mms-1b-all` para reconocimiento automático del habla (ASR) en maya yucateco (Maayat'aan, código ISO `yua`), una lengua indígena de México en situación de riesgo. Lo desarrolla Enrique Mauricio Carrillo Romero (usuario `mau-cr`) en el marco de un trabajo de tesis, y su relevancia radica en que aborda un escenario de recursos muy limitados: apenas unas 4 horas de audio y 34.154 palabras de transcripción.

Técnicamente es un modelo de la familia wav2vec2 (MMS, Massively Multilingual Speech de Meta), con 964.697.254 parámetros, adaptado mediante ajuste fino incremental sobre el corpus propio `mau-cr/mayan-voice`. El resultado más destacable es que, combinado con un modelo de lenguaje de 3-gramas incluido en el repositorio, el WER baja del 40 % (sin LM) al 17 % (con LM) sobre un conjunto de test de 222 minutos.

El modelo está pensado para segmentos de audio cortos (2-15 segundos) y se distribuye en formatos safetensors y ONNX dentro de un repositorio de 30,9 GB. Es una pieza útil para digitalización, preservación y aplicaciones de accesibilidad en maya yucateco, aunque con limitaciones claras de cobertura de hablantes y de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (familia MMS de Meta), ajuste fino de `facebook/mms-1b-all` |
| Parametros totales | 964.697.254 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; se recomiendan segmentos de 2-15 s) |
| Tipos de cuantizacion | no disponible (repo con safetensors y ONNX; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | yua (maya yucateco) |
| Licencia | no disponible |
| Formato de pesos | safetensors, ONNX |
| Libreria | transformers |
| Tamano del repositorio | 30,9 GB |
| Modelo base | facebook/mms-1b-all |
| Dataset de entrenamiento | mau-cr/mayan-voice |
| DOI | 10.57967/hf/12312 |

## Arquitectura y entrenamiento

El modelo parte de `facebook/mms-1b-all`, un checkpoint de la familia wav2vec2 de Meta entrenado de forma masiva y multilingüe para ASR. El ajuste fino conserva esa arquitectura de codificador convolucional más transformer sobre representaciones de audio, y adapta los pesos al maya yucateco. No se documentan innovaciones arquitectónicas propias: la contribución es el corpus y el procedimiento de ajuste.

El entrenamiento se realizó de forma incremental, partiendo de 20 minutos de audio y añadiendo bloques de 20 minutos hasta alcanzar 222 minutos. El corpus `mau-cr/mayan-voice` combina unas 4 horas de audio en dos subcorpus: grabaciones propias y vídeos de YouTube (1 hora, con mayor diversidad de hablantes) y las Narraciones Mayas de Campeche del INALI (3 horas de material narrativo continuo). En total son 34.154 palabras, 5.802 únicas, con segmentos de 2 a 15 segundos. El cómputo se hizo en Google Colab con una A100 SXM4 (80 GB) o una RTX PRO 6000 Blackwell. No se especifica el uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en un modelo ASR.

## Capacidades

- Reconocimiento automático del habla en maya yucateco (transcripción de audio a texto).
- Funciona mejor con audio segmentado a nivel de enunciado (2-15 segundos).
- Integración con el modelo de lenguaje de 3-gramas incluido en el repositorio, que reduce el WER hasta 30 puntos porcentuales.
- Uso directo mediante `pipeline("automatic-speech-recognition")` de transformers.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- Disponibilidad de pesos en ONNX, lo que facilita despliegue en entornos no-PyTorch.
- No soporta tool calling, agentes, visión, audio generation ni razonamiento multi-paso: es un modelo puramente ASR.
- Capacidad multilingüe: únicamente `yua` (no se documenta transferencia a otras lenguas mayenses).

## Casos de uso

- Transcripción de archivos de audio etnográfico: el modelo permite convertir grabaciones de campo en maya yucateco a texto para su catalogación y análisis lingüístico, con segmentos de 2-15 segundos y el LM de 3-gramas para reducir errores.
- Preservación y digitalización de patrimonio oral: las Narraciones Mayas de Campeche del INALI y materiales similares pueden transcribirse de forma automática para alimentar archivos digitales accesibles.
- Subtitulado y accesibilidad: generación de subtítulos en maya para vídeos y contenidos audiovisuales, usando el pipeline de transformers sobre pistas de audio segmentadas.
- Herramientas educativas para revitalización lingüística: aplicaciones de aprendizaje de maya que transcriben la pronunciación del alumno y la comparan con la forma escrita, aprovechando el ajuste fino sobre habla real.
- Investigación en lingüística de bajos recursos: punto de partida para experimentos de adaptación, comparación de LM y evaluación de ASR en lenguas indígenas, con un corpus y un código públicos.
- Prototipado de asistentes de voz en maya: integración en demos o servicios de atención en comunidades maya-hablantes, siempre con revisión humana dada la tasa de error.
- Análisis de corpus orales a escala: transcripción masiva de entrevistas para estudios sociolingüísticos, con el LM de 3-gramas como post-proceso para mejorar la legibilidad.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), sobre el split `test` de `mau-cr/mayan-voice` (222 minutos):

| Configuracion | WER |
|---|---|
| Sin LM | 40 % |
| Con LM de 3-gramas | 17 % |

Evolución del WER según minutos de entrenamiento (datos del autor):

| Minutos de entrenamiento | WER (sin LM) | WER (con LM 3-gramas) |
|:---:|:---:|:---:|
| 20 | ~53 % | ~24 % |
| 120 | ~45 % | ~20 % |
| 222 | ~40 % | ~17 % |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible, algo lógico al tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: con 964,7 M de parámetros, en FP32 serían unos 3,9 GB de pesos; en FP16 unos 1,9 GB. A ello hay que sumar memoria para activaciones y el LM de 3-gramas.
- GPU recomendadas: A100 SXM4 (80 GB) o RTX PRO 6000 Blackwell fueron las usadas para entrenamiento; para inferencia basta con una GPU consumer moderna.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090), siempre que se use FP16 o cuantización.
- Opciones de despliegue: `transformers` (pipeline de ASR), ONNX Runtime (hay pesos ONNX en el repo), y endpoints de Hugging Face. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI (no son adecuados para wav2vec2).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER maya yucateco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mau-cr/mayan_best_model | 964,7 M | segmentos 2-15 s | 40 % sin LM / 17 % con LM | no disponible | Hugging Face, ONNX |
| facebook/mms-1b-all | ~1 B | multilingüe, segmentos cortos | no disponible (modelo base, sin ajuste a yua) | CC-BY-NC 4.0 (la del modelo base, a confirmar) | Hugging Face |
| Whisper large-v3 | 1,55 B | 30 s por ventana | no disponible (no cubre yua de forma específica) | MIT (pesos) | Hugging Face, OpenAI |

La comparación con Whisper es orientativa: no se han publicado resultados de Whisper sobre `mau-cr/mayan-voice` en la información disponible. El principal diferencial de este modelo es el ajuste específico a `yua` y el LM de 3-gramas incluido.

## Limitaciones y advertencias

- Desbalance de género en el corpus: 66,9 % de voces masculinas frente a 33,1 % femeninas, lo que puede degradar el rendimiento en voces femeninas.
- El material narrativo está concentrado en pocos hablantes, lo que reduce la variabilidad y puede provocar sobreajuste a esos registros.
- Registros conversacionales y habla espontánea están poco representados; el modelo está optimizado para narración y lectura.
- Riesgo de alucinación y de transcripciones incorrectas: con un WER del 17 % en el mejor caso, requiere revisión humana en producción.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base (`facebook/mms-1b-all`) antes de desplegar.
- Solo cubre `yua`; no se documenta soporte para otras lenguas mayenses ni para code-switching con español.
- El repositorio ocupa 30,9 GB, lo que complica su descarga y despliegue en entornos con almacenamiento limitado.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mau-cr/mayan_best_model
- Modelo base: https://huggingface.co/facebook/mms-1b-all
- Dataset: https://huggingface.co/datasets/mau-cr/mayan-voice
- Demo en Spaces: https://huggingface.co/spaces/mau-cr/asr-maya-yucateco
- Código (tesis): https://github.com/Mauriciocr207/thesis-mayan-ai
- DOI: https://doi.org/10.57967/hf/12312
