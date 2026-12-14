# alphaedge-ai/whisper-medium-por-32768

## Resumen

`alphaedge-ai/whisper-medium-por-32768` es una versión recortada (trimmed) del modelo de reconocimiento automático del habla `openai/whisper-medium`, optimizada específicamente para portugués mediante reducción del vocabulario. El recorte lleva el vocabulario de 51.865 a 32.768 tokens (una reducción del 36,82 %), lo que se traduce en una disminución del 2,56 % del número de parámetros (de 763.857.920 a 744.302.592). El autor del espacio en el Hub es `alphaedge-ai`, y el modelo se distribuye bajo licencia Apache 2.0.

La motivación es reducir la huella de memoria y el coste computacional del modelo sin alterar significativamente su comportamiento en portugués: los tokens raramente usados en ese idioma se eliminan del vocabulario, de modo que la matriz de embeddings y la capa de salida son más pequeñas. El modelo conserva la arquitectura encoder-decoder transformer original de Whisper (Radford et al., 2022) y se publica en formato `safetensors` para la librería `transformers`, con un tamaño de repositorio de 1,5 GB.

Es relevante para desarrolladores que despliegan transcripción en portugués en entornos con restricciones de memoria o latencia, ya que permite servir una variante más ligera del modelo medio manteniendo el pipeline estándar de `transformers`. La contrapartida es que el modelo pierde capacidad para otros idiomas distintos del portugués.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer, seq2seq de speech a texto) |
| Parametros totales | 744.302.592 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper; no se especifica en la información proporcionada) |
| Tipos de cuantizacion | no disponible (solo se indica el formato de pesos `safetensors`; no se listan cuantizaciones publicadas) |
| Idiomas soportados | portugués (`pt`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 32.768 tokens (frente a 51.865 del original) |
| Modelo base | openai/whisper-medium |
| Relación con el base | quantized (recorte de vocabulario) |
| Dataset de minado | lbourdois/fineweb-2-trimming (200.000 textos) |
| Tamaño del repositorio | 1,5 GB |
| Librería | transformers |
| Pipeline | automatic-speech-recognition |
| Región | eu |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura Whisper original: un encoder que procesa espectrogramas log-Mel de 80 canales y un decoder autorregresivo que genera tokens de texto, con atención encoder-decoder. Whisper fue entrenado con supervisión débil a gran escala (Radford et al., 2022, arXiv:2212.04356) sobre cientos de miles de horas de audio etiquetado de forma débil.

La modificación respecto al modelo base es puramente de vocabulario: se aplicó la técnica de *trimming* descrita en el blog de Hugging Face "Introduction to Trimming" (Bourdois et al., 2026). Para seleccionar qué tokens conservar se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` en portugués, y se eliminaron los tokens del vocabulario original que no aparecían o eran poco frecuentes en ese corpus. El resultado es un vocabulario de 32.768 tokens y una reducción del 2,56 % en parámetros. No se indica que se haya realizado un reentrenamiento adicional ni ajuste fino tras el recorte; el modelo se presenta como una versión recortada del original que "debería comportarse de forma similar" en portugués. No se mencionan datos de RLHF, DPO ni innovaciones adicionales como decodificación especulativa.

## Capacidades

- Reconocimiento automático del habla (ASR) en portugués: transcripción de audio a texto mediante el pipeline `automatic-speech-recognition`.
- Tarea de traducción y transcripción: el modelo base Whisper soporta ambas tareas, aunque la model card solo ejemplifica `task: "transcribe"` y no confirma el comportamiento de traducción tras el recorte.
- Entrada de audio a 16 kHz (requisito de Whisper, indicado en el ejemplo de uso con `librosa.load(..., sr=16000)`).
- Procesamiento de audio de hasta 30 segundos por ventana, característico de Whisper (no se detalla en la información proporcionada).
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso: no aplica a un modelo ASR.
- Capacidad multilingüe: limitada al portugués; la model card advierte explícitamente de que puede no funcionar bien en otros idiomas porque se eliminaron tokens no usados en el idioma seleccionado.
- No se documentan capacidades de visión, audio generativo ni modo de razonamiento (thinking).

## Casos de uso

- Transcripción de reuniones y llamadas en portugués: el modelo convierte audio de 16 kHz en texto mediante el pipeline de `transformers`; su menor huella de memoria frente al `whisper-medium` original lo hace adecuado para servir en instancias con VRAM limitada.
- Subtitulado automático de vídeo en portugués: integrado en un pipeline que extrae audio, lo remuestrea a 16 kHz y genera transcripciones por ventanas de 30 segundos; el vocabulario reducido acelera la decodificación al tener menos tokens candidatos en la capa de salida.
- Atención al cliente con voz en portugués: transcripción de grabaciones o llamadas para análisis de calidad y generación de resúmenes posteriores con un LLM; el modelo ASR se encarga solo de la conversión voz-texto.
- Generación de actas y notas de reuniones: transcripción de audio corporativo en portugués para alimentar sistemas de búsqueda o resumen; el recorte de vocabulario mantiene el pipeline estándar de Whisper sin cambios de código.
- Accesibilidad y dictado por voz: aplicaciones de escritorio o móvil que transcriben dictado en portugués; el tamaño de 1,5 GB y los 744 M de parámetros permiten despliegue en equipos con GPU consumer.
- Procesamiento por lotes de archivos de audio en servidores: uso con `transformers` o servidores de inferencia compatibles con endpoints; el modelo está marcado como `endpoints_compatible` en el Hub.
- Investigación sobre eficiencia de modelos ASR: el modelo sirve como caso de estudio de la técnica de trimming y de su impacto en el rendimiento por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma que el modelo recortado "debería comportarse de forma similar al original" en portugués, sin aportar métricas de WER (Word Error Rate) ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, el modelo base `whisper-medium` tiene 744 M de parámetros; en `float32` ocuparía unos 3 GB de pesos y en `float16`/`bfloat16` unos 1,5 GB, más memoria para activaciones y el encoder de audio (estimación orientativa, no confirmada por la model card).
- GPU recomendadas: no disponible. Por tamaño, cabría en GPU consumer como RTX 3060 (12 GB), RTX 4070, RTX 4090 y en GPU de datacenter como A100 o H100, pero la model card no especifica requisitos.
- Cabe en GPU consumer: sí, por el tamaño de parámetros (744 M), aunque no se documenta oficialmente.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`, confirmado en la model card); el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un modelo ASR seq2seq, las opciones habituales serían `transformers`, `faster-whisper` o servidores compatibles con Whisper, pero no se confirma en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-medium-por-32768 | 744.302.592 | 32.768 | portugués | Apache 2.0 | Versión recortada del medium para portugués |
| openai/whisper-medium | 763.857.920 | 51.865 | multilingüe | Apache 2.0 (según el modelo base) | Modelo original completo; mayor huella de memoria |
| openai/whisper-small | no disponible en la información proporcionada | no disponible | multilingüe | Apache 2.0 (según el modelo base) | Alternativa más ligera de la familia Whisper; no se comparan métricas |

La comparativa se limita a los datos disponibles: no se han publicado métricas de rendimiento (WER) que permitan comparar la calidad del modelo recortado frente al original o frente a otras variantes de Whisper.

## Limitaciones y advertencias

- El modelo está optimizado exclusivamente para portugués; la model card advierte de que puede no funcionar bien en otros idiomas porque se eliminaron tokens no comunes en el idioma seleccionado.
- La reducción de vocabulario puede degradar la transcripción de nombres propios, siglas, extranjerismos o términos técnicos poco frecuentes en el corpus de minado (200.000 textos de `fineweb-2-trimming`).
- No se han publicado benchmarks ni métricas de WER que respalden la afirmación de que el rendimiento es similar al original en portugués.
- Riesgo de alucinación: inherente a los modelos Whisper en segmentos de audio con ruido, silencios o habla no inteligible; no se documenta específicamente para esta variante.
- Sesgos conocidos: no se documentan en la información proporcionada; hereda los sesgos del modelo base `openai/whisper-medium`.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveat de producción: el modelo no indica haber sido reentrenado tras el recorte; la calidad depende de que los tokens eliminados no fueran necesarios para el dominio de aplicación.
- El modelo es de tipo ASR; no debe usarse para tareas de generación de texto, razonamiento o agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-medium-por-32768
- Modelo base: https://huggingface.co/openai/whisper-medium
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
