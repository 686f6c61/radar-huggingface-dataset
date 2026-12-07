# coder543/cohere-transcribe-2.0-glade

## Resumen

Cohere Transcribe 2.0 for Glade es una conversión on-device del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, publicada por el usuario coder543 para el runtime Glade sobre Apple Silicon. El paquete contiene el encoder Conformer de 48 capas del modelo original junto con un decoder autorregresivo de ocho capas, adaptados para ejecutarse localmente en hardware Apple mediante grafos Core AI. Resuelve el problema de la transcripción de audio con marcas de tiempo a nivel de palabra sin depender de servicios en la nube.

La relevancia de esta ficha es doble: por un lado documenta un modelo ASR multilingüe con 14 idiomas soportados y modos de transcripción verbatim y clean; por otro, ilustra un patrón de despliegue on-device con cuantización mixta (encoder en FP16, decoder en W8A16) que mantiene una calidad competitiva. El bundle ocupa 4,2 GB en el repositorio y procesa audio mono a 16 kHz en fragmentos de hasta 35 segundos.

Se trata de una conversión cuantizada (base_model_relation: quantized) bajo licencia Apache 2.0, con un bundle hermano de menor tamaño (Nano) que ofrece los mismos modos de transcripción. No debe confundirse con el modelo base original de CohereLabs: las cifras de rendimiento y las capacidades descritas corresponden específicamente a esta variante para Glade.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Conformer de 48 capas + decoder autorregresivo de 8 capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | fragmentos de audio de hasta 35 segundos por chunk |
| Tipos de cuantizacion | encoder en FP16; decoder en W8A16 (grafos Core AI); cabezas de timing en FP16 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core AI graphs (runtime Glade); no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

La arquitectura combina un encoder Conformer de 48 capas, que procesa el audio de entrada y extrae representaciones acústicas, con un decoder autorregresivo de 8 capas que genera la transcripción token a token mediante muestreo greedy. El frontend acústico acepta audio mono a 16 kHz y lo divide en chunks de hasta 35 segundos; el decoder opera con lotes de hasta cuatro chunks simultáneos. Las cabezas de timing, en FP16, emplean CTC para localizar palabras y refinar sus límites sobre una rejilla de 10 ms, lo que permite obtener marcas de tiempo nativas a nivel de palabra.

El modelo deriva de CohereLabs/cohere-transcribe-2.0 (commit 2562dea0dd1c526a942d5e5c2b53a2af53d8b401), convertido bajo Apache 2.0. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. La innovación técnica destacable de esta conversión es la cuantización mixta: el encoder conserva FP16 mientras el decoder se ejecuta con grafos W8A16 de Core AI, lo que reduce el coste de decodificación sin degradar la representación acústica. Adicionalmente, el modelo puede alinear texto proporcionado con el audio usando el encoder y las cabezas de timing.

## Capacidades

- Transcripción automática del habla (ASR) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Dos modos de transcripción: verbatim (transcripción literal) y clean (transcripción normalizada).
- Detección automática de idioma o uso de pistas de idioma explícitas.
- Marcas de tiempo nativas a nivel de palabra con resolución de 10 ms mediante CTC.
- Alineación de texto suministrado con el audio (forced alignment) usando encoder y cabezas de timing.
- Procesamiento on-device en Apple Silicon, sin necesidad de conexión a servicios externos.
- Procesamiento por chunks de hasta 35 segundos con batching de hasta cuatro chunks.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo procesa audio mono a 16 kHz en chunks de 35 segundos y produce marcas de tiempo por palabra, lo que permite generar actas sincronizadas con el audio sin enviar datos a la nube.
- Subtitulado automático de vídeo: las marcas de tiempo a nivel de palabra con resolución de 10 ms facilitan la generación de subtítulos SRT/VTT ajustados, con modos verbatim o clean según el estilo deseado.
- Dictado y notas de voz en aplicaciones macOS/iOS: al ejecutarse on-device sobre Apple Silicon, permite dictado privado y con baja latencia en herramientas de productividad.
- Atención al cliente con grabaciones: transcripción local de llamadas en los 14 idiomas soportados para análisis de calidad y cumplimiento, evitando exponer conversaciones a terceros.
- Investigación lingüística y corpus: la alineación de texto con audio y el modo verbatim permiten construir corpus anotados con timing preciso para estudios fonéticos o de evaluación ASR.
- Accesibilidad: generación de transcripciones en tiempo real o diferido para personas con discapacidad auditiva en entornos donde no se permite el envío de audio a servidores externos.
- Benchmarking de ASR: el throughput de 45,8× tiempo real en M5 Max permite procesar grandes volúmenes de audio localmente para evaluar pipelines o comparar modelos.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Throughput | 45,8× tiempo real | MacBook Pro con M5 Max, macOS 27.2.1, mediana de tres ejecuciones en caliente |
| Word error rate (WER) | 1,98% | Discurso JFK Rice de 18 minutos, normalización inglesa de Whisper |

Las mediciones incluyen el frontend acústico, la decodificación y las marcas de tiempo nativas; la lectura de fichero, la planificación de chunks y la preparación del modelo quedan fuera del tiempo medido. La cualificación cubrió un fixture del publicador por idioma soportado, el modo clean en árabe, inglés y francés, y detección automática de idioma en japonés. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (el rendimiento reportado corresponde a un MacBook Pro con M5 Max).
- VRAM/unified memory estimada: el repositorio ocupa 4,2 GB; el encoder en FP16 y el decoder W8A16 requieren memoria unificada suficiente para cargar ambos componentes y procesar hasta cuatro chunks de 35 segundos en paralelo. No se especifica un mínimo exacto en la información disponible.
- GPU recomendadas: chips Apple Silicon (M-series); el rendimiento medido es en M5 Max. No se documenta soporte para GPU NVIDIA, AMD ni otros aceleradores.
- ¿Cabe en GPU de consumo? Sí, en equipos Apple Silicon con memoria unificada suficiente; no aplica a GPU de consumo NVIDIA porque el runtime es Core AI/Glade.
- Opciones de despliegue: runtime Glade con grafos Core AI sobre macOS 27.2.1. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 45,8× tiempo real en M5 Max con el pipeline completo (frontend, decodificación y timings).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 for Glade | no disponible | chunks de 35 s | 14 | Apache 2.0 | on-device Apple Silicon (Glade/Core AI) |
| Cohere Transcribe 2.0 (original) | no disponible | no disponible | 14 | Apache 2.0 | servidor/GPU (formato original) |
| Cohere Transcribe 2.0 Nano for Glade | menor que el bundle principal | chunks de 35 s | mismos modos | Apache 2.0 | on-device Apple Silicon |

No se dispone de datos de benchmarks comparativos con otros modelos ASR (por ejemplo, Whisper) en la información proporcionada, por lo que no se incluyen cifras de rendimiento relativas.

## Limitaciones y advertencias

- El rendimiento reportado (45,8× tiempo real, WER 1,98%) está medido únicamente en un MacBook Pro con M5 Max y macOS 27.2.1; en hardware inferior el throughput será menor.
- La validación por idioma se limitó a un fixture por idioma, modo clean solo en árabe, inglés y francés, y detección automática solo en japonés; la cobertura de calidad en el resto de idiomas es limitada.
- El procesamiento se realiza en chunks de hasta 35 segundos; audios más largos requieren planificación de chunks y pueden sufrir efectos de borde en las uniones.
- Solo acepta audio mono a 16 kHz; no se documenta soporte para otros formatos o frecuencias de muestreo sin preprocesado.
- No es un modelo de propósito general: no soporta tool calling, agentes, visión ni generación de texto libre.
- Riesgo de alucinación inherente a los modelos ASR en audio con ruido, acentos no representados o idiomas con poca cobertura; el modo verbatim puede reproducir disfluencias del habla.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribución al modelo base CohereLabs/cohere-transcribe-2.0 y verificar los términos del runtime Glade, que no se detallan en la información disponible.
- El repositorio no incluye pesos en safetensors ni GGUF, solo grafos Core AI, lo que limita su portabilidad a otros runtimes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/coder543/cohere-transcribe-2.0-glade
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Commit del modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/tree/2562dea0dd1c526a942d5e5c2b53a2af53d8b401
- Bundle Nano: https://huggingface.co/coder543/cohere-transcribe-2.0-nano-glade
- Repositorio de benchmarks STT: https://github.com/coder543/stt-bench-matrix
- Muestra de audio de referencia: https://github.com/coder543/stt-bench-matrix/blob/main/samples/jfk_rice_16k.wav
