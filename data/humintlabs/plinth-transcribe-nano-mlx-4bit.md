# humintlabs/plinth-transcribe-nano-mlx-4bit

## Resumen

Plinth Transcribe Nano MLX 4-bit es una conversión cuantizada del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 Nano, desarrollado originalmente por Cohere y Cohere Labs (Toronto, Canadá) y adaptado por Humint Labs para su ejecución en dispositivos con Apple Silicon mediante el framework MLX. El modelo original es un sistema ASR de pesos abiertos con soporte para marcas de tiempo a nivel de palabra en 14 idiomas, y esta versión lo comprime a 4 bits para hacerlo viable en hardware de consumo dentro de la aplicación Plinth.

La relevancia de esta ficha radica en que se trata de una conversión de precisión reducida (4-bit affine, group size 64) realizada con mlx-audio 0.6.10, sin fine-tuning adicional sobre los pesos. El modelo conserva 455.985.527 parámetros (aproximadamente 0,45B) y un tamaño de repositorio de solo 0,4 GB, lo que lo sitúa en la categoría de modelos ASR ligeros orientados a inferencia local. Su licencia Apache 2.0 facilita la integración en productos comerciales.

El modelo no está pensado como un servicio general de transcripción, sino como un componente embebido en Plinth para retranscribir reuniones tras una llamada y para una pasada opcional de precisión sobre dictado. Esta especialización condiciona tanto sus capacidades como sus limitaciones, que se detallan a continuación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para ASR (arquitectura exacta no disponible en la informacion proporcionada; heredada de Cohere Transcribe 2.0 Nano) |
| Parametros totales | 455.985.527 (aproximadamente 0,45B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine, group size 64 (unica variante publicada en este repo) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx |
| Tamano del repositorio | 0,4 GB |
| Modelo base | CohereLabs/cohere-transcribe-2.0-nano (commit 5c711e69110b7a9759876fe2e1ad4d831ab7bdc8) |
| Convertidor | mlx-audio 0.6.10 |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Cohere Transcribe 2.0 Nano, un modelo de reconocimiento automático del habla con capacidad de generar marcas de tiempo a nivel de palabra. La información disponible no detalla la topología interna exacta (si es un encoder-decoder clásico, un modelo tipo Whisper, Conformer o similar), por lo que este dato debe consultarse en la model card del modelo base. Lo que sí se especifica es que la conversión a MLX no altera ni reentrena los pesos: se trata exclusivamente de una cuantización a 4 bits con tamaño de grupo 64.

Respecto a los datos de entrenamiento, Cohere no ha publicado la composición del dataset del modelo original, por lo que no se dispone de información sobre número de tokens, horas de audio, mezcla lingüística ni si hubo etapas de RLHF o DPO. La model card de esta conversión indica explícitamente que los datos de entrenamiento no se describen porque el autor original no los ha divulgado. La innovación técnica destacable de esta versión es la propia cuantización 4-bit en MLX, que reduce el peso a 0,4 GB y permite ejecución on-device en Apple Silicon, con un impacto medido en la tasa de error de palabras que se detalla en la sección de benchmarks.

## Capacidades

- Transcripción de audio a texto en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Generación de marcas de tiempo a nivel de palabra (word timestamps), útil para alineación y subtitulado.
- Dos modos de transcripción controlables: `clean` y `verbatim`.
- Selección de idioma como parámetro de control en la generación.
- Ejecución local en dispositivos Apple Silicon mediante MLX.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de vocabulary biasing ni prompting libre: los únicos controles son idioma y modo de transcripción.
- No es un modelo multimodal más allá del audio de entrada; no procesa visión ni genera audio.

## Casos de uso

- Retranscripción de reuniones tras una llamada: el modelo se integra en Plinth para volver a procesar el audio grabado de una reunión finalizada, aprovechando las marcas de tiempo por palabra para generar actas alineadas con el audio y permitir navegación por segmentos.
- Pasada de precisión sobre dictado: tras una transcripción rápida en el dispositivo, el modelo se ejecuta como segunda pasada opcional para corregir errores, gracias a su reducido tamaño (0,4 GB) que permite mantenerlo cargado en memoria.
- Subtitulado local con timestamps: las marcas de tiempo a nivel de palabra permiten generar ficheros de subtítulos (SRT/VTT) sin depender de servicios en la nube, adecuado para contenido en cualquiera de los 14 idiomas soportados.
- Transcripción multilingüe en dispositivos de consumo: usuarios con audio en japonés, coreano, árabe o griego pueden transcribir localmente en un Mac con Apple Silicon, sin enviar datos a servidores externos.
- Procesamiento de audio sensible con privacidad: al ejecutarse on-device, es adecuado para entrevistas, notas clínicas o reuniones confidenciales donde no se permite salida de datos.
- Integración en aplicaciones de notas de voz: el modelo puede alimentar funciones de búsqueda y resumen sobre transcripciones con timestamps, aprovechando el modo `clean` para texto legible y el modo `verbatim` para fidelidad literal.
- Normalización de transcripciones para pipelines posteriores: la salida en inglés sigue convenciones ortográficas y de puntuación estadounidenses, y Plinth aplica un localizador después, lo que permite encadenar el modelo con etapas de postprocesado lingüístico.

## Benchmarks y rendimiento

La model card de esta conversión reporta un smoke test con tasa de error de palabras (WER, menor es mejor). La métrica "folded" aplica un plegado ortográfico que mapea ortografía estadounidense a británica y algunas formas numéricas y de títulos, tanto a la referencia como a la salida.

| Conjunto | Strict | Folded |
|---|---:|---:|
| Voces con acento (AU, GB, IN, US), sintéticas | 4,32% | 0,23% |
| Muestra de LibriSpeech dev-clean, 30 utterances | 3,42% | 1,44% |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR. Tampoco se dispone de comparación con otros modelos ASR en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 0,45B en 4 bits con un repositorio de 0,4 GB, la huella en memoria es reducida; una estimación razonable es inferior a 1 GB de memoria unificada, aunque no se proporciona una cifra exacta en la información disponible.
- GPU recomendadas: el modelo está diseñado para Apple Silicon mediante MLX; no se especifican GPU NVIDIA ni AMD en la información disponible.
- Compatibilidad con GPU de consumo: sí, en equipos Apple con chip de la serie M (M1 en adelante) gracias a MLX; no se documenta compatibilidad con RTX 4090 u otras GPU de consumo NVIDIA.
- Opciones de despliegue: MLX con la librería mlx-audio (versión 0.6.10 usada en la conversión); no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones de modelos alternativos comparables (por ejemplo, otras conversiones MLX de modelos ASR o el propio modelo base sin cuantizar) que permitan una comparación rigurosa. La única referencia directa es el modelo base CohereLabs/cohere-transcribe-2.0-nano, del que esta versión difiere únicamente por la cuantización 4-bit y el formato MLX.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Plinth Transcribe Nano MLX 4-bit | 0,45B | No disponible | Apache 2.0 | safetensors MLX | Hugging Face |
| Cohere Transcribe 2.0 Nano (base) | 0,45B (aproximado) | No disponible | Apache 2.0 | No disponible | Hugging Face |
| Alternativas ASR comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La salida sigue convenciones ortográficas y de puntuación estadounidenses; Plinth aplica un localizador después, pero el modelo por sí solo no respeta variantes regionales.
- No admite vocabulary biasing ni prompting libre: los únicos controles son el idioma y el modo de transcripción (`clean` o `verbatim`), lo que limita la adaptación a dominios con jerga específica.
- La decodificación greedy puede generar texto sobre silencios o audio no vocal; se recomienda aplicar una detección de voz (VAD) previa en producción.
- La cuantización a 4 bits puede alterar salidas individuales respecto a los pesos originales, por lo que no debe asumirse equivalencia exacta con el modelo base.
- La precisión varía según idioma, acento y condiciones de grabación; la evaluación original debe consultarse en la model card del modelo base.
- No se han publicado los datos de entrenamiento, lo que impide auditar sesgos demográficos, lingüísticos o de acento.
- Riesgo de alucinación de texto en pasajes de audio ambiguos o con ruido, inherente a la decodificación greedy mencionada por el autor.
- Aunque la licencia es Apache 2.0, el uso previsto declarado es dentro de Plinth; no está diseñado como servicio general de transcripción, y su integración en otros productos requiere validación propia.
- El modelo solo está disponible en formato MLX, lo que restringe su despliegue a entornos Apple Silicon.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/humintlabs/plinth-transcribe-nano-mlx-4bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Commit del modelo base referenciado: 5c711e69110b7a9759876fe2e1ad4d831ab7bdc8
- Librería mlx-audio (usada para la conversión, versión 0.6.10): no se proporciona URL en la información disponible
- Paper, blog o demo del modelo original: no disponibles en la información proporcionada
