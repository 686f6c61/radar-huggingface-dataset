# chameleon-ai/cohere-transcribe-2.0

## Resumen

Cohere Transcribe 2 es un modelo de reconocimiento automatico del habla (ASR) de codigo abierto con 2.000 millones de parametros, desarrollado por Cohere y Cohere Labs. El repositorio analizado, `chameleon-ai/cohere-transcribe-2.0`, no contiene los pesos originales del modelo, sino una conversion de estos al formato `.oasr` del runtime OpenASR, que permite ejecutar la transcripcion de forma nativa en CPU y Apple Silicon sin necesidad de Python en tiempo de inferencia.

El modelo resuelve el problema de la transcripcion multilingue local: convierte audio en texto en 14 idiomas (arabe, chino, ingles, japones, coreano, vietnamita y las principales lenguas europeas) con un encoder FastConformer y un decoder Transformer ligero. Su relevancia actual radica en que combina un tamano moderado (2B), licencia Apache-2.0 y empaquetados cuantizados ligeros (desde 1,2 GB en q4_k) que caben en equipos de consumo, algo poco habitual en modelos ASR de calidad competitiva.

Esta ficha describe tanto el modelo base de Cohere como los empaquetados OpenASR publicados en este repositorio, ya que la model card disponible se centra en el proceso de conversion, las cuantizaciones y las mediciones de rendimiento del runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer encoder-decoder (encoder con RoPE, QK normalization, SwiGLU y RMSNorm; decoder Transformer con grouped-query attention) |
| Parametros totales | 2B (aproximadamente 2.000 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8_0, q4_k |
| Idiomas soportados | 14 idiomas: arabe, chino, ingles, japones, coreano, vietnamita y principales lenguas europeas |
| Licencia | Apache-2.0 |
| Formato de pesos | `.oasr` (contenedor respaldado por GGUF); el modelo original usa safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura FastConformer encoder-decoder. El encoder incorpora rotary position embeddings (RoPE), normalizacion QK, activaciones SwiGLU y RMSNorm, mientras que el decoder es un Transformer ligero con grouped-query attention encargado de generar la transcripcion. Esta combinacion esta disenada para reducir el coste computacional del encoder manteniendo la precision en tareas de reconocimiento del habla.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. El repositorio de `chameleon-ai` no entrena el modelo: convierte el checkpoint original fijado en la revision `48365bd792a8542f8a833ee468c261106a9dc80d` de `CohereLabs/cohere-transcribe-2.0` mediante el importador de OpenASR, aplicando unicamente conversion de formato y cuantizacion. Los empaquetados usan enlace de pesos por mmap de copia cero y reutilizacion de buffers de grafo para minimizar el pico de memoria.

## Capacidades

- Transcripcion de voz a texto multilingue en 14 idiomas: arabe, chino, ingles, japones, coreano, vietnamita y las principales lenguas europeas.
- Deteccion automatica del idioma (usada en las pruebas de FLEURS descritas en la model card).
- Ejecucion nativa en CPU y Apple Silicon (Metal) mediante el runtime OpenASR, sin Python en tiempo de inferencia.
- Tres niveles de cuantizacion (fp16, q8_0, q4_k) para ajustar memoria y calidad.
- Generacion de transcripciones con marcas de tiempo y puntuacion: no disponible en la informacion proporcionada.
- Soporte de tool calling, agentes o razonamiento multi-paso: no aplicable (modelo ASR).
- Capacidades de vision o audio mas alla de la transcripcion: no disponible.

## Casos de uso

- Transcripcion local de reuniones y entrevistas: el modelo procesa audio en CPU o Apple Silicon con un factor de tiempo real de 0,17x en q8_0 sobre M1, lo que permite transcribir una hora de audio en unos diez minutos sin GPU dedicada.
- Subtitulado de contenido audiovisual multilingue: al cubrir 14 idiomas con deteccion automatica, se puede usar para generar subtitulos en produccion de video con distintos idiomas de origen.
- Notas de voz en aplicaciones moviles o de escritorio: el empaquetado q4_k (1,2 GB) y el q8_0 (2,5 GB) caben en equipos de consumo, lo que facilita integrar transcripcion en apps sin depender de la nube.
- Archivado y busqueda de grabaciones: transcripcion por lotes de grandes volumenes de audio en servidores CPU, gracias al bajo pico de RAM (2,67 GB en q8_0) y a la ausencia de dependencias de Python en inferencia.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en entornos con recursos limitados, usando el build q8_0 como opcion por defecto.
- Investigacion en ASR: punto de partida para fine-tuning o evaluacion comparativa en 14 idiomas con licencia Apache-2.0, sin restricciones de uso comercial.
- Procesamiento de audio en el borde (edge computing): el runtime OpenASR sin Python y el bajo consumo de memoria permiten desplegar la transcripcion en dispositivos con CPU y Metal.

## Benchmarks y rendimiento

La model card proporciona mediciones del runtime OpenASR sobre el clip fijo JFK de 11 segundos y sobre 28 grabaciones de FLEURS en 14 idiomas:

| Metrica | fp16 | q8_0 | q4_k |
|---|---:|---:|---:|
| RAM pico | 4,45 GB | 2,67 GB | no disponible |
| RTF en CPU M1 | 0,19x | 0,17x | no disponible |
| RTF en GPU M1 (Metal) | 0,06x | 0,06x | no disponible |
| Delta WER vs fp16 (JFK) | 0,0% | 0,0% | no disponible |
| Coincidencia exacta con FP16 oficial (28 clips FLEURS) | 28/28 | 28/28 | 17/28 |
| CER normalizado vs referencias humanas (FLEURS) | 6,56% | no disponible | 6,41% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, LibriSpeech WER, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 4,45 GB en fp16, 2,67 GB en q8_0 y aproximadamente 1,2 GB de pesos en q4_k (pico de RAM de q4_k no disponible).
- GPU recomendadas: no se especifican GPU dedicadas; las mediciones oficiales se realizan en CPU y GPU (Metal) de Apple M1.
- Cabe en GPU de consumo: si, en tarjetas con al menos 3-5 GB de VRAM para q8_0 o fp16; q4_k reduce el requisito a unos 2 GB.
- Opciones de despliegue: runtime OpenASR (CLI `openasr`, version 0.2.1 o superior); otros runtimes como vLLM, llama.cpp, Ollama o TGI no estan documentados para este formato.
- Latencia y throughput: RTF de 0,17x en CPU M1 y 0,06x en GPU M1 con q8_0, es decir, entre 6 y 17 veces mas rapido que tiempo real en ese hardware.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables de otros modelos ASR en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con alternativas conocidas de la categoria, marcando como no disponible lo que no se puede verificar:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cohere Transcribe 2 (este) | 2B | no disponible | Apache-2.0 | `.oasr` (GGUF), safetensors en origen | 14 idiomas, runtime sin Python |
| Whisper large-v3 (OpenAI) | 1,55B | 30 s de audio | MIT | safetensors, GGUF, etc. | Referencia ASR multilingue; datos comparativos no disponibles aqui |
| Whisper large-v3-turbo | 809M | 30 s de audio | MIT | safetensors, GGUF, etc. | Version destilada mas rapida; datos comparativos no disponibles |
| Parakeet TDT (NVIDIA) | 0,6B | no disponible | CC-BY-4.0 | NeMo | Enfocado a ingles; datos comparativos no disponibles |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni el impacto de la cuantizacion q4_k en idiomas distintos del conjunto FLEURS evaluado; la evaluacion se limita a 28 clips.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en ASR, el decoder puede generar texto plausible en segmentos con ruido o silencio.
- El CER de 6,41% (q4_k) y 6,56% (fp16) se mide sobre un conjunto pequeno de FLEURS; no debe extrapolarse a dominios con acentos, ruido o jerga no representados.
- Limitacion de idioma: solo 14 idiomas; el rendimiento fuera de ellos no esta documentado.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio redistribuye pesos derivados de Cohere y Cohere Labs, por lo que se deben conservar los avisos de copyright y NOTICE del modelo original.
- El runtime OpenASR requiere la version 0.2.1 o superior; no hay soporte documentado en otros motores de inferencia.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad sobre estos empaquetados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chameleon-ai/cohere-transcribe-2.0
- Modelo original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio OpenASR: https://github.com/QuintinShaw/openasr
- Sitio web de OpenASR: https://openasr.org
- Revision del checkpoint original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/blob/48365bd792a8542f8a833ee468c261106a9dc80d/README.md
