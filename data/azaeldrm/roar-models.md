# azaeldrm/roar-models

## Resumen

`azaeldrm/roar-models` es un repositorio espejo que reúne seis ficheros GGUF cuantizados a Q8_0 para [transcribe.cpp](https://github.com/handy-computer/transcribe.cpp), la librería de inferencia de voz que utiliza [Roar](https://github.com/azaeldrm/roar), un motor de speech-to-text que se ejecuta en el dispositivo. No es un modelo entrenado por el autor: los pesos son copias sin modificar de conversiones GGUF publicadas por `handy-computer` a partir de modelos de OpenAI (Whisper), Cohere (Cohere Transcribe 2.0) y NVIDIA/Moondream (Parakeet).

El paquete cubre un rango de 110M a ~800M parámetros en una única cuantización (Q8_0, sin pérdida apreciable frente a fp16 en la mayoría de casos), lo que permite elegir entre un modelo ligerísimo para transcripción en tiempo real en CPU y modelos grandes para dictado multilingüe de mayor calidad. Su relevancia es operativa: fija revisiones concretas y sumas SHA-256 para que el motor Roar descargue siempre los mismos binarios, y separa licencias (MIT, Apache 2.0, CC-BY-4.0) fichero por fichero.

El repositorio tiene ~919 descargas (última actualización: 25 de diciembre de 2026) y ocupa 4,9 GB. El total de parámetros reportado por el Hub (456.018.823) no corresponde a un único modelo, sino a la suma de los pesos presentes en el repositorio; cada fichero tiene su propio tamaño y uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de modelos de reconocimiento de voz: Whisper (encoder-decoder Transformer, OpenAI), Cohere Transcribe 2.0 (familia Cohere), Parakeet TDT/CTC (Conformer-TDT de NVIDIA, base de Parakeet Ultra) |
| Parámetros totales | No disponible como cifra única. Por fichero: 110M (parakeet-tdt_ctc-110m), ~119M (whisper-small), ~196M (cohere-transcribe-2.0-nano, nombre), ~277M (parakeet-ultra, nombre), ~729M (cohere-transcribe-2.0, nombre), ~809M (whisper-large-v3-turbo, nombre). El Hub reporta 456.018.823 para el conjunto |
| Parámetros activos | No aplica (no son MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 (8 bits) |
| Idiomas soportados | Multilingüe (según etiqueta `language: multilingual`; la lista concreta de idiomas por modelo no está detallada en el repositorio) |
| Licencia | Mixta por fichero: MIT (whisper-large-v3-turbo), Apache 2.0 (whisper-small, cohere-transcribe-2.0-nano, cohere-transcribe-2.0), CC-BY-4.0 (parakeet-ultra, parakeet-tdt_ctc-110m). Fichero `NOTICE` con atribuciones |
| Formato de pesos | GGUF (Q8_0), para transcribe.cpp |
| Tamaño de cada fichero | 886 MB, 270 MB, 528 MB, 2.352 MB, 740 MB y 135 MB respectivamente |
| Pipeline | automatic-speech-recognition |
| Librería | transcribe.cpp |

## Arquitectura y entrenamiento

El participación no se corresponde con un entrenamiento nuevo: el autor del repositorio declara explícitamente que los pesos son copias sin modificar de conversiones GGUF realizadas por `handy-computer` para transcribe.cpp, y que ningún modelo fue reentrenado. Las arquitecturas subyacentes son:

- **Whisper large-v3-turbo y Whisper small** (OpenAI): encoder-decoder Transformer con atención, entrenados por OpenAI; los pesos provienen de sus repositorios oficiales en Hugging Face.
- **Cohere Transcribe 2.0 y 2.0-nano** (Cohere Labs): familia de modelos de reconocimiento de voz de Cohere, pesos Apache 2.0.
- **Parakeet TDT-CTC 110M y Parakeet Ultra** (NVIDIA y Moondream): modelo TDT/CTC de NVIDIA, con Parakeet Ultra reentrenado a partir de `parakeet-tdt-0.6b-v3`. La familia Parakeet utiliza decodificación Transitividades de Tiempo (TDT), que predice directamente los timestamps de emisión, lo que reduce la longitud de las secuencias generadas frente a CTC puro.

Los detalles de datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO, etc.) no aparecen en el repositorio: son modelos de terceros cuyas model cards originales deberían consultarse. La única innovación destacable en este repositorio es la cuantización Q8_0 para transcribe.cpp, que reduce la huella de memoria sin retrain.

## Capacidades

- Reconocimiento automático de voz (ASR) multilingüe, caso de uso principal.
- Transcripción con marcas de tiempo (en Parakeet TDT/CTC y Whisper).
- Decodificación por lotes y en streaming según las características del motor transcribe.cpp y Roar.
- Cuantización Q8_0 con sumas de verificación SHA-256 publicadas para integridad de descargas.
- Separación de licencias por fichero, con atribuciones en `NOTICE` y textos legales adjuntos (`LICENSE-MIT`, `LICENSE-APACHE-2.0`, `LICENSE-CC-BY-4.0`).
- Soporte tool calling: no aplica (modelo de voz, no de texto generativo).
- Capacidades multimodales, agentes o multi-step: no disponibles.
- Modo de razonamiento (etiquetas think): no aplica.

## Casos de uso

- **Transcripción en dispositivos sin GPU**: el modelo `parakeet-tdt_ctc-110m` (135 MB en Q8_0) puede ejecutarse en CPU en portátiles o móviles con latencia baja, adecuado para dictado offline.
- **Dictado en tiempo real en portátiles**: `whisper-small` (270 MB) o `cohere-transcribe-2.0-nano` (528 MB) caben en RAM y permiten streaming continuo de micrófono a texto con un pipeline de captura y postprocesado.
- **Transcripción de alta calidad multilingüe en servidor modesto**: `whisper-large-v3-turbo` (886 MB en Q8_0) ofrece la calidad de la familia Whisper large de OpenAI sin requerir GPU dedicada ni fp16 de 1,5-3 GB.
- **Transcripción de reuniones y audiovisuales**: `cohere-transcribe-2.0` (2,3 GB) está pensado para grabaciones de mayor duración y calidad; conviene combinarlo con un VAD (detección de actividad de voz) para segmentar audio.
- **Subtitulado y generación de transcripciones con timestamps**: los modelos Parakeet TDT/CTC producen marcas de tiempo más precisas que CTC puro, útil para generar subtítulos SRT/VTT.
- **Pipelines de despliegue en un único ejecutable**: transcribe.cpp permite integrar inferencia de voz en aplicaciones C++ sin dependencias de Python, reduciendo el tamaño de la imagen de despliegue a la del fichero GGUF correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las cifras de precisión y otras cuantizaciones están en los repositorios originales de cada modelo (`openai/whisper-*`, `CohereLabs/cohere-transcribe-2.0*`, `nvidia/parakeet-*`, `moondream/parakeet-ultra`).

## Requisitos de hardware

- **VRAM/RAM estimada**: aproximadamente 0,14 GB (parakeet-tdt_ctc-110m), 0,27 GB (whisper-small), 0,53 GB (cohere-transcribe-2.0-nano), 0,74 GB (parakeet-ultra), 0,89 GB (whisper-large-v3-turbo) y 2,35 GB (cohere-transcribe-2.0) solo para los pesos. Añadir el overhead de contexto/audio y del runtime (~0,3-0,5 GB).
- **GPU recomendadas**: no requiere GPU. Todos los ficheros caben en GPU consumer (RTX 4060 8 GB, RTX 4070, RTX 4090) con margen; los modelos pequeños (110M, small, nano) pueden correr en iGPU o CPU moderna.
- **CPU**: microprocesadores con AVX2 o ARM NEON; los dos Parakeet y Whisper small funcionan razonablemente en CPU de gama media.
- **Opciones de despliegue**: transcribe.cpp (runtime de referencia para estos GGUF); el motor [Roar](https://github.com/azaeldrm/roar) los descarga y orquesta. No se ha anunciado compatibilidad directa con vLLM, llama.cpp, Ollama o TGI, al estar orientados al runtime específico.
- **Latencia y throughput**: no disponibles. Para modelos de 110M-889M en Q8_0 en CPU se espera tiempo real o cercano; el modelo large-v3-turbo y Cohere 2.0 se benefician claramente de GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Formato principal |
|---|---|---|---|---|---|
| `azaeldrm/roar-models` (paquete) | 110M a ~800M | No disponible | Mixta (MIT/Apache/CC-BY) | GGUF en Hub | GGUF Q8_0 |
| `openai/whisper-large-v3-turbo` | ~809M | No disponible | MIT | Hub | safetensors |
| `CohereLabs/cohere-transcribe-2.0` | ~729M (nombre) | No disponible | Apache 2.0 | Hub | no disponible |
| `nvidia/parakeet-tdt-0.6b-v3` | 600M | No disponible | CC-BY-4.0 | Hub | no disponible |

La diferencia principal del paquete es que ofrece un único formato (GGUF Q8_0) y una selección curada de seis modelos, con revisiones fijadas, orientados a transcribe.cpp; los modelos originales ofrecen otros formatos (safetensors, otras cuantizaciones) y, en el caso de Whisper, múltiples tamaños y variantes.

## Limitaciones y advertencias

- Repositorio espejo: no se ha entrenado ningún modelo nuevo. Los modelos no están afiliados a OpenAI, Cohere, NVIDIA, Moondream ni handy-computer; verificar origen y atribuciones antes de redistribuir.
- Licencia heterogénea por fichero: el usuario debe respetar la licencia de cada GGUF que descargue (`whisper-large-v3-turbo` MIT; `whisper-small`, `cohere-transcribe-2.0*` Apache 2.0; `parakeet*` CC-BY-4.0). Para uso comercial, revisar la `NOTICE` y los ficheros `LICENSE-*`.
- La cuantización Q8_0 introduce una degradación mínima pero no nula frente a fp16; si se necesita máxima precisión, usar los repositorios originales.
- Lista concreta de idiomas por modelo no publicada en este repositorio; consultar las model cards originales.
- Longitud de contexto y de audio máximo por inferencia no publicados aquí.
- Riesgo de alucinación característico de modelos ASR (inserciones, repeticiones, silencios transcritos como texto) especialmente en audio con ruido o música. No está documentado en el repositorio.
- Sesgos de reconocimiento de voz (acentos, variedades dialectales, voces infantiles, habla no estándar) no están documentados aquí; consultar los modelos base.
- No se especifican requisitos exactos de versión de transcribe.cpp para cada fichero; verificar compatibilidad con el motor Roar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/azaeldrm/roar-models
- Fichero de atribuciones: https://huggingface.co/azaeldrm/roar-models/blob/main/NOTICE
- Motor Roar: https://github.com/azaeldrm/roar
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Conversiones GGUF originales: https://huggingface.co/handy-computer
- Modelos base:
  - https://huggingface.co/openai/whisper-large-v3-turbo
  - https://huggingface.co/openai/whisper-small
  - https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
  - https://huggingface.co/CohereLabs/cohere-transcribe-2.0
  - https://huggingface.co/moondream/parakeet-ultra
  - https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
  - https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Licencias:
  - https://creativecommons.org/licenses/by/4.0/
  - https://huggingface.co/azaeldrm/roar-models/blob/main/LICENSE-MIT
  - https://huggingface.co/azaeldrm/roar-models/blob/main/LICENSE-APACHE-2.0
  - https://huggingface.co/azaeldrm/roar-models/blob/main/LICENSE-CC-BY-4.0
- Comprobación de integridad: guardar las líneas SHA-256 de la model card como `SHA256SUMS` y ejecutar `sha256sum -c SHA256SUMS`.
