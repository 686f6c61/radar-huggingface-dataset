# Lucasgitguy-co/Rumble-2.1

## Resumen

Rumble-2.1 es un modelo de reconocimiento automático del habla (ASR) desarrollado por Lucasgitguy-co, consistente en el modelo base Reson8/Rumble-2-Flash (basado en la arquitectura Qwen3-ASR) más dos adaptadores LoRA de decodificador específicos para galés (cy) y suajili (sw). Su objetivo es reducir de forma sustancial el error de transcripción en idiomas de bajos recursos sin degradar el rendimiento en inglés y neerlandés.

El modelo resuelve principalemente el problema de la baja precisión de un ASR multilingüe en lenguas con pocos datos: los adaptadores LoRA se entrenan únicamente sobre el split de entrenamiento de FLEURS para cada idioma, lo que permite rebajar el WER de referencia del 44,66% al 38,04% en galés y del 65,86% al 26,65% en suajili, manteniendo los valores de inglés (3,67%) y neerlandés (4,89%) sin cambios. El repositorio ocupa solo 0,1 GB, lo que lo hace adecuado para despliegue ligero.

Es relevante ahora porque los adaptadores se publican con resultados verificables (recuentos de clips, predicciones por enunciado y hashes), se distribuyen en formatos GGUF y MLX además del original, y su licencia Apache 2.0 permite uso comercial. El modelo se orienta a la transcripción de habla leída en grabaciones de longitud de enunciado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen3-ASR con adaptadores LoRA en el decodificador (PEFT) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Versiones GGUF y MLX publicadas; el original en safetensors. No se especifican niveles concretos de cuantizacion |
| Idiomas soportados | Galés (cy), suajili (sw), inglés (en), neerlandés (nl). Selección explícita de galés o suajili por nombre o código ISO; el resto de idiomas usa el modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT); también GGUF (Rumble-2.1-GGUF) y MLX (Rumble-2.1-MLX) |
| Tamano del repositorio | 0,1 GB |
| Pipeline | automatic-speech-recognition |
| Entrada de audio | Mono a 16 kHz, grabaciones de longitud de enunciado |
| Precisión de inferencia | BF16 en CUDA, FP32 en CPU (fallback) |
| Modelo base | Reson8/Rumble-2-Flash |

## Arquitectura y entrenamiento

Rumble-2.1 no es un modelo entrenado desde cero, sino un modelo base Qwen3-ASR (Reson8/Rumble-2-Flash) al que se añaden dos adaptadores LoRA aplicados al decodificador, uno por idioma (galés y suajili). La biblioteca de referencia es PEFT y los pesos se distribuyen en safetensors; el tamaño del repositorio (0,1 GB) es coherente con el almacenamiento de adaptadores y no de los pesos completos del modelo base.

Cada adaptador se entrena durante dos épocas sobre el split de entrenamiento de FLEURS del idioma correspondiente. El checkpoint se selecciona con una muestra fija de 72 enunciados de validación, eligiendo el de menor WER. Después, tanto el modelo original como el checkpoint seleccionado transcriben el split de test completo con la misma indicación de idioma y decodificación greedy. El corpus WER se calcula como total de ediciones de palabra dividido entre el total de palabras de referencia; el scoring pliega mayúsculas y minúsculas en Unicode, normaliza apóstrofos, sustituye el resto de puntuación por espacios y tokeniza por espacios en blanco. El entrenamiento y la evaluación se reproducen en Modal (volumen `rumble-2-1-artifacts`) y los scripts están en el repositorio de GitHub. Para inglés y neerlandés se seleccionan 32 enunciados aleatorios de test para comprobar el enrutamiento.

## Capacidades

- Reconocimiento automático del habla en galés, suajili, inglés y neerlandés; otros idiomas reciben el enrutamiento del modelo base.
- Selección explícita de idioma mediante nombre ("Welsh") o código ISO ("sw"); si no se selecciona galés o suajili o se pide detección automática, se usa el modelo original.
- Transcripción de grabaciones de habla leída de longitud de enunciado, decodificadas a mono 16 kHz.
- No se describen capacidades de tool calling, agentes, razonamiento multimodal ni visión.
- No se describe un modo de razonamiento ni etiquetas think.
- Salida orientada a transcripción; no se documentan tareas de traducción ni corrección ortográfica.

## Casos de uso

- Transcripción de habla suajili para servicios de atención pública: con un WER de 26,65% en FLEURS, el adaptador permite transcribir llamadas o grabaciones de habla leída con una precisión mucho mayor que el modelo base (65,86%), útil en centros de atención en Kenia o Tanzania donde este idioma es oficial.
- Archivado y accesibilidad de contenido en galés: el adaptador reduce el WER de 44,66% a 38,04%, por lo que resulta adecuado para generar subtítulos y transcripciones de material educativo o administrativo grabado en galés, seleccionando `--language Welsh`.
- Pruebas de conformidad de enrutamiento multilingüe: el modelo permite verificar que el enrutamiento por idioma devuelve transcripciones idénticas a las del modelo base en inglés y neerlandés, lo que sirve como prueba de regresión en pipelines de despliegue.
- Evaluación de ASR en idiomas de bajos recursos: el modelo y sus scripts reproducen experimentos sobre FLEURS con métricas verificadas (recuentos, predicciones JSONL y hashes de adaptadores), útil para investigadores que desean comparar nuevas técnicas de adaptación LoRA frente a esta línea base.
- Despliegue en dispositivos consumer mediante GGUF o MLX: al distribuirse versiones GGUF (llama.cpp) y MLX, puede integrarse en aplicaciones locales en macOS o en equipos con CPU/GPU modestas para transcripción de dictado o notas de voz.
- Procesamiento por lotes de grabaciones en Modal: los scripts de preparación y ejecución (`cloud.py::prepare`, `cloud.py::run`) permiten ejecutar transcripciones masivas de habla leída en la nube con BF16 en CUDA.
- Integración en asistentes de voz multilingües: al mantener el soporte de inglés y neerlandés sin regresión (3,67% y 4,89% de WER) y añadir rutas para galés y suajili, el modelo puede actuar como componente ASR en un sistema que cambia de idioma según la indicación del usuario.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (todos con `verified: false`):

| Idioma | Dataset (config) | Recortes de test | WER Rumble-2-Flash | WER Rumble-2.1 |
|---|---|---:|---:|---:|
| Galés | FLEURS (cy_gb) | 1.021 | 44,66% | 38,04% |
| Suajili | FLEURS (sw_ke) | 487 | 65,86% | 26,65% |
| Inglés | FLEURS (en_us) | 32 | 3,67% | 3,67% |
| Neerlandés | FLEURS (nl_nl) | 32 | 4,89% | 4,89% |

Notas del autor: en inglés y neerlandés las comprobaciones produjeron transcripciones idénticas para cada grabación. El resto de idiomas originales usa los pesos base y quedó fuera de esta evaluación. Los nuevos adaptadores requieren una selección explícita de idioma. Las mediciones cubren habla leída.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- No se especifica la VRAM necesaria para inferencia. El repositorio de adaptadores ocupa 0,1 GB, pero el modelo base Reson8/Rumble-2-Flash debe cargarse aparte y su tamaño no está disponible en la información proporcionada.
- Se documenta el uso de BF16 en CUDA y un fallback a FP32 en CPU; no se indican GPU concretas (A100, H100, RTX 4090, etc.).
- La existencia de versiones GGUF y MLX indica despliegue viable en CPUs y Apple Silicon, pero no se publican estimaciones de latencia ni throughput.
- Opciones de despliegue documentadas: código Python propio (`rumble.py` con `--language`), entorno Python 3.11, y repositorios alternativos en GGUF y MLX. No se mencionan vLLM, Ollama ni TGI.
- Ejecución en la nube mediante Modal para entrenamiento y evaluación.

## Comparativa con modelos similares

| Modelo | Entorno base | Idiomas evaluados | WER galés | WER suajili | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Rumble-2.1 | Reson8/Rumble-2-Flash + LoRA galés/suajili | cy, sw, en, nl | 38,04% | 26,65% | Apache 2.0 | HF (safetensors, GGUF, MLX) |
| Rumble-2-Flash | Modelo base Qwen3-ASR | cy, sw, en, nl | 44,66% | 65,86% | Apache 2.0 | HF (Reson8/Rumble-2-Flash) |
| Rumble-2.2 | Modelo único fusionado con versiones GGUF, ONNX y OpenVINO | cy, sw, en, nl | Mejor que Rumble-2.1 en galés (según la model card) | Peor que Rumble-2.1 en suajili (según la model card) | No disponible en esta ficha | HF (Lucasgitguy-co/Rumble-2.2) |

El autor indica que Rumble-2.2 es mejor para galés en la misma remedición y que Rumble-2.1 sigue siendo la mejor opción para suajili. No se dispone de otros modelos comparables dentro de la información proporcionada.

## Limitaciones y advertencias

- Rendimiento limitado en galés: un WER del 38,04% implica un error elevado para producción en ese idioma.
- El suajili mejora sustancialmente, pero 26,65% de WER sigue siendo un error considerable para transcripción comercial sin revisión.
- Las evaluaciones de inglés y neerlandés se basan en solo 32 enunciados cada una, muestra pequeña, por lo que los valores de 3,67% y 4,89% tienen alta incertidumbre.
- Las métricas declaradas en la model card tienen `verified: false` (no verificadas de forma independiente).
- Las mediciones corresponden a habla leída; no se documenta rendimiento en habla espontánea, ruido de fondo, acentos o audio telefónico.
- Los adaptadores de galés y suajili requieren selección explícita de idioma; sin ella, o con detección automática, se decodifica con el modelo original.
- Los resultados de inglés y neerlandés son idénticos al modelo base, por lo que no hay mejora adicional en esos idiomas.
- Riesgo de alucinación o transcripciones incorrectas propio de ASR: no se documentan salvaguardas de contenido.
- Sesgos no evaluados: no se publica análise de sesgos por género, dialecto o dominio.
- La información sobre el modelo base (número de parámetros y contexto) no está disponible en esta ficha, lo que impide estimar con precisión los requisitos de cómputo.
- El uso en producción debe contemplar la exposición de audio y datos de voz; no se detalla ningún procesamiento de datos en la model card.
- La licencia Apache 2.0 cubre el modelo base según la card, pero conviene verificar que los adaptadores se mantienen bajo esa misma licencia en el repositorio de PEFT.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/Rumble-2.1
- Versión GGUF: https://huggingface.co/Lucasgitguy-co/Rumble-2.1-GGUF
- Versión MLX: https://huggingface.co/Lucasgitguy-co/Rumble-2.1-MLX
- Versión posterior Rumble-2.2: https://huggingface.co/Lucasgitguy-co/Rumble-2.2
- Modelo base: https://huggingface.co/Reson8/Rumble-2-Flash
- Repositorio de código y scripts: https://github.com/Gitguy268/rumble-2.1
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
