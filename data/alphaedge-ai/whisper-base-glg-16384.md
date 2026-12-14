# alphaedge-ai/whisper-base-glg-16384

## Resumen

`alphaedge-ai/whisper-base-glg-16384` es una variante podada (trimmed) de `openai/whisper-base` especializada en gallego (código de idioma `gl`). El autor, alphaedge-ai, ha aplicado la técnica de trimming de vocabulario descrita por Loïck Bourdois y colaboradores en el blog de Hugging Face: se reduce el vocabulario del tokenizador de Whisper de 51.865 a 16.384 tokens, conservando los tokens más relevantes para el gallego y eliminando el resto.

El resultado es un modelo un 25,02 % más pequeño en parámetros (54.427.648 frente a 72.593.920 del original) y con una huella de memoria notablemente menor, lo que facilita su despliegue en entornos con recursos limitados. La contrapartida es que el modelo pierde cobertura multilingüe: los tokens eliminados eran los usados por otros idiomas, por lo que su rendimiento fuera del gallego se degrada de forma significativa.

Es relevante ahora porque demuestra una vía práctica de especialización de modelos ASR sin reentrenamiento completo: podar el vocabulario permite reducir tamaño y latencia manteniendo un comportamiento cercano al modelo base en el idioma objetivo, algo útil para despliegues en producción con presupuesto de memoria ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer con atención, ASR seq2seq) |
| Parametros totales | 54.427.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 0,1 GB) |
| Idiomas soportados | gallego (`gl`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-base`: un transformer encoder-decoder de aproximadamente 74 M de parámetros en su versión original, entrenado por OpenAI sobre 680.000 horas de audio etiquetado de forma débil (paper arXiv:2212.04356). No se ha reentrenado el modelo; la modificación consiste en la poda del vocabulario.

El proceso de trimming se realizó con el dataset `lbourdois/fineweb-2-trimming`, usando 200.000 textos para minar la frecuencia de tokens y seleccionar los 16.384 más relevantes para el gallego. Esto reduce el vocabulario un 68,41 % y el total de parámetros un 25,02 %. No se indica en la model card que se haya realizado fine-tuning adicional, RLHF ni DPO sobre el modelo podado; el autor afirma que el modelo podado "debería comportarse de forma similar al original" en el idioma objetivo.

## Capacidades

- Reconocimiento automático de voz (transcripción) en gallego.
- Generación de texto a partir de audio mediante el pipeline `automatic-speech-recognition` de transformers.
- Soporte de la tarea de transcripción (`task: transcribe`) con indicación explícita de idioma (`language: galician`).
- Entrada de audio a 16 kHz, como exige Whisper.
- Compatible con endpoints de inferencia (`endpoints_compatible` en los tags).
- No se documentan capacidades de traducción, tool calling, agentes ni visión.

## Casos de uso

- Transcripción de audio en gallego en entornos con memoria limitada: el modelo reduce el tamaño de pesos en un 25,02 % respecto a `whisper-base`, lo que permite desplegarlo en dispositivos con menos VRAM o RAM manteniendo el pipeline estándar de Whisper.
- Subtitulado de contenido audiovisual en gallego: se puede integrar en un pipeline que cargue audio a 16 kHz con `librosa` y genere transcripciones mediante el pipeline de transformers, útil para televisiones, radios o plataformas autonómicas.
- Servicio de transcripción en la nube con coste reducido: al ser un 25,02 % más pequeño, el modelo ocupa menos memoria por instancia, permitiendo mayor densidad de réplicas en servidores de inferencia.
- Aplicaciones de accesibilidad para hablantes de gallego: transcripción de voz a texto en tiempo cuasi-real para personas con discapacidad auditiva o para generación de actas de reuniones.
- Procesamiento de archivos de audio históricos o archivísticos en gallego: digitalización de fondos sonoros con un modelo especializado en el idioma y con requisitos de hardware modestos.
- Integración en aplicaciones móviles o de escritorio con inferencia local: el tamaño reducido (repo de 0,1 GB) facilita empaquetar el modelo en aplicaciones que transcriben audio sin conexión.
- Investigación en técnicas de trimming: sirve como caso de estudio reproducible para evaluar el impacto de la poda de vocabulario en modelos ASR, con dataset y método documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 54,4 M de parámetros, los pesos en fp32 ocupan aproximadamente 0,22 GB; en fp16 unos 0,11 GB. La memoria total dependerá del tamaño de lote y de la longitud del audio (Whisper procesa ventanas de 30 s).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el modelo está pensado para entornos modestos, por lo que no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1060, RTX 2060, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: transformers con `AutoModelForSpeechSeq2Seq` y `pipeline`, y endpoints de inferencia de Hugging Face (tag `endpoints_compatible`). No se documentan conversiones a GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-base-glg-16384` | 54,4 M | ventana de 30 s (Whisper) | gallego | apache-2.0 | Hugging Face |
| `openai/whisper-base` | 72,6 M | ventana de 30 s (Whisper) | multilingüe (99 idiomas) | apache-2.0 | Hugging Face |
| `openai/whisper-small` | 244 M | ventana de 30 s (Whisper) | multilingüe (99 idiomas) | apache-2.0 | Hugging Face |
| `openai/whisper-tiny` | 39 M | ventana de 30 s (Whisper) | multilingüe (99 idiomas) | apache-2.0 | Hugging Face |

El modelo podado se sitúa entre `whisper-tiny` y `whisper-base` en número de parámetros, pero conserva la arquitectura de `whisper-base` con un vocabulario reducido a 16.384 tokens. Frente a `whisper-base` original, gana un 25,02 % de reducción de tamaño a cambio de perder el soporte multilingüe.

## Limitaciones y advertencias

- El modelo está especializado en gallego; la model card advierte explícitamente de que puede no funcionar bien en otros idiomas porque se eliminaron tokens de su vocabulario.
- El rendimiento en gallego "debería ser similar" al original según el autor, pero no se aportan métricas que lo confirmen; existe riesgo de degradación en dominios o vocabulario poco representados en los 200.000 textos usados para el minado.
- No se documentan sesgos específicos, pero hereda los sesgos del modelo base `openai/whisper-base` entrenado con datos web a gran escala.
- Riesgo de alucinación en pasajes de audio ambiguos o con ruido, comportamiento conocido de la familia Whisper.
- La licencia Apache 2.0 permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.
- No se han publicado benchmarks ni evaluaciones comparativas en la información disponible, por lo que la decisión de uso en producción debería basarse en una evaluación propia en el dominio objetivo.
- El modelo tiene muy poca tracción en el Hub (34 descargas, 0 likes) y el autor no cuenta con un historial verificable en la información disponible; conviene auditar el repositorio antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-base-glg-16384
- Modelo base: https://huggingface.co/openai/whisper-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
