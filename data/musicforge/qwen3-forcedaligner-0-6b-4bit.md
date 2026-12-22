# MusicForge/Qwen3-ForcedAligner-0.6B-4bit

## Resumen

Qwen3-ForcedAligner-0.6B-4bit es una version cuantizada a 4 bits del modelo Qwen/Qwen3-ForcedAligner-0.6B, un alineador forzado (forced aligner) de audio y texto desarrollado por Qwen y redistribuido por el usuario MusicForge para su ejecucion en Apple Silicon mediante MLX. Su funcion es asignar marcas de tiempo a nivel de palabra a un par audio-transcripcion, es decir, determinar en que instante exacto del audio se pronuncia cada palabra del texto proporcionado.

A diferencia de un modelo ASR, que genera texto de forma autorregresiva token a token, este alineador procesa toda la secuencia en una unica pasada no autorregresiva: un codificador de audio de 24 capas (d_model 1024, 16 cabezas) alimenta a un decodificador de texto de 28 capas que predice, en cada posicion de token de tipo timestamp, una clase entre 0 y 4999 que se traduce a tiempo mediante `indice × 80 ms`, con una resolucion de 80 ms y un maximo de 400 segundos.

La relevancia de esta ficha radica en que ofrece una variante compacta (979 MB frente a 1,84 GB en bf16) con licencia Apache 2.0 y soporte para nueve idiomas (ingles, chino, japones, coreano, aleman, frances, espanol, italiano y ruso), pensada para entornos de inferencia local en Mac con chips Apple Silicon. El repositorio tiene un uso muy bajo (1 descarga, 0 likes) y fue creado en diciembre de 2026, por lo que debe considerarse una conversion comunitaria no oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio (24 capas, d_model=1024, 16 cabezas, FFN=4096) + decodificador de texto (28 capas, hidden=1024, 16 cabezas Q / 8 cabezas KV) + cabeza de clasificacion Linear(1024, 5000) |
| Parametros totales | 414.756.480 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits con cuantizacion por grupos (group_size=64) en el decodificador de texto; codificador de audio y cabeza de clasificacion en float16 |
| Idiomas soportados | Ingles, chino, japones, coreano, aleman, frances, espanol, italiano y ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder no autorregresiva disenada especificamente para alineamiento forzado. El codificador de audio procesa la senal acustica en float16 y produce representaciones que el decodificador de texto consume junto con la transcripcion. El decodificador, cuantizado a 4 bits con group_size=64 en sus proyecciones de atencion, MLP y embeddings, emite en una sola pasada una prediccion por posicion de token de tipo timestamp; la cabeza de clasificacion de 5000 clases (Linear(1024, 5000)) convierte esa prediccion en un indice que, multiplicado por 80 ms, da el instante correspondiente. El rango de 5000 clases cubre hasta 400 segundos de audio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de tecnicas como RLHF o DPO, ya que la model card no los detalla. La innovacion tecnica destacable es el caracter no autorregresivo del alineamiento: al procesar toda la secuencia en un unico forward pass, se evita la generacion token a token y se reduce la latencia frente a enfoques autoregresivos. La cuantizacion se aplica solo al decodificador de texto, manteniendo el codificador de audio y la cabeza de clasificacion en float16 para preservar la precision del alineamiento.

## Capacidades

- Alineamiento forzado de audio y texto con marcas de tiempo a nivel de palabra.
- Prediccion de timestamps en una sola pasada no autorregresiva (sin generacion token a token).
- Resolucion temporal de 80 ms por clase, con un maximo de 400 segundos de audio por secuencia.
- Soporte multilingue en nueve idiomas: ingles, chino, japones, coreano, aleman, frances, espanol, italiano y ruso.
- Integracion con la libreria Swift `speech-swift` (modulo `Qwen3ASR`) y con una CLI (`qwen3-asr-cli`) que permite alinear directamente o transcribir primero y alinear despues.
- Compatibilidad con el ecosistema MLX para inferencia en Apple Silicon.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso, al tratarse de un modelo especializado en alineamiento.

## Casos de uso

- Subtitulado y sincronizacion de subtitulos: dado un audio y su transcripcion, el modelo devuelve el intervalo de inicio y fin de cada palabra, lo que permite generar subtitulos con marcas temporales precisas (resolucion de 80 ms) sin necesidad de un ASR autorregresivo.
- Edicion de audio basada en texto: al conocer el instante exacto de cada palabra, se pueden aplicar cortes, silencios o sustituciones sobre segmentos concretos de una grabacion en un editor o pipeline de postproduccion.
- Corpus de voz para entrenamiento de TTS: la alineacion palabra a nivel permite segmentar grabaciones largas en fragmentos etiquetados, utiles para construir datasets de sintesis de voz.
- Analisis de diccion en idiomas: en aplicaciones de aprendizaje de idiomas, el modelo puede resaltar la palabra que se esta pronunciando en tiempo real y medir pausas o velocidad de habla a partir de los timestamps.
- Control de calidad de transcripciones: comparar la transcripcion de un ASR con el audio y detectar palabras mal transcritas o desalineadas (por ejemplo, timestamps imposibles o duraciones anormalmente largas) en un pipeline de verificacion.
- Busqueda y navegacion dentro de audio: indexar grabaciones (podcasts, entrevistas, clases) por palabra y permitir saltar al instante en que se menciona un termino concreto.
- Inferencia local en Apple Silicon: al ocupar 979 MB en 4 bits, el modelo se puede ejecutar en un Mac con chip de la serie M mediante MLX y la libreria `speech-swift`, sin GPU dedicada ni conexion a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento estimado: el repositorio ocupa 1,0 GB y el modelo cuantizado pesa 979 MB (frente a 1,84 GB en bf16), por lo que la huella en memoria es inferior a 1 GB.
- GPU recomendadas: no se especifican GPU de NVIDIA ni AMD; el modelo esta disenado para Apple Silicon mediante MLX.
- Cabe en consumer GPU: si, en equipos Apple Silicon (Mac con chip M) gracias a MLX; no se documenta soporte para GPU de consumo de NVIDIA en esta ficha.
- Opciones de despliegue: MLX (libreria `mlx`), la libreria Swift `speech-swift` (modulo `Qwen3ASR`) y la CLI `qwen3-asr-cli`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la model card solo indica que el alineamiento se realiza en un unico forward pass no autorregresivo.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MusicForge/Qwen3-ForcedAligner-0.6B-4bit | 414.756.480 | 4 bits (decodificador) | No disponible | 9 idiomas | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen3-ForcedAligner-0.6B (base) | No disponible | bf16 original | No disponible | 9 idiomas | Apache 2.0 | Hugging Face |
| mlx-community/Qwen3-ForcedAligner-0.6B-bf16 | No disponible | bf16 | No disponible | 9 idiomas | Apache 2.0 | Hugging Face (MLX) |

Las tres variantes comparten arquitectura y licencia; la diferencia principal es el formato y la cuantizacion. La version 4bit de MusicForge reduce el tamano a 979 MB frente a 1,84 GB en bf16, a cambio de una posible perdida de precision en el decodificador de texto. No se dispone de datos de rendimiento comparativo entre ellas.

## Limitaciones y advertencias

- Conversion comunitaria no oficial: el repositorio pertenece al usuario MusicForge y no a Qwen; no hay garantia de soporte ni de validacion por parte del autor original.
- Uso muy bajo y sin validacion publica: 1 descarga y 0 likes en el momento de la consulta, lo que limita la evidencia de su calidad en produccion.
- Resolucion temporal limitada a 80 ms y longitud maxima de 400 segundos por secuencia; audios mas largos requeriran segmentacion previa.
- La cuantizacion a 4 bits del decodificador puede introducir errores de alineamiento, especialmente en pasajes con ruido o habla rapida; no se han publicado metricas de precision.
- Riesgo de alucinacion o desalineacion: como todo alineador forzado, si el texto proporcionado no coincide con el audio, el modelo forzara una correspondencia y devolvera timestamps potencialmente erroneos sin senalar el desajuste.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3-ForcedAligner-0.6B.
- Limitaciones de plataforma: la libreria MLX restringe la ejecucion a Apple Silicon; no se documenta despliegue en entornos Linux con GPU.
- No se dispone de informacion sobre sesgos conocidos, composicion del dataset de entrenamiento ni evaluacion por idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MusicForge/Qwen3-ForcedAligner-0.6B-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
- Variante bf16 en MLX: https://huggingface.co/mlx-community/Qwen3-ForcedAligner-0.6B-bf16
- Libreria MLX: https://github.com/ml-explore/mlx
- Libreria Swift speech-swift: https://github.com/soniqo/speech-swift
- Guia de alineamiento: https://soniqo.audio/guides/align
- Documentacion: https://soniqo.audio
