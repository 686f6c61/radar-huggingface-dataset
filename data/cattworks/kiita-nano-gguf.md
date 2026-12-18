# cattworks/kiita-nano-gguf

## Resumen

Kiita Nano GGUF es la distribucion cuantizada en formato GGUF de Kiita Nano v1.6.0, un modelo de reconocimiento automatico del habla (ASR) multilingue de aproximadamente 450 millones de parametros desarrollado por cattworks. Deriva del modelo CohereLabs/cohere-transcribe-2.0-nano y anade un sistema de sesgo contextual (contextual biasing) que permite introducir vocabularios personalizados de cientos de terminos sin que la decodificacion colapse, un fallo que en el modelo original produce un WER del 111 % con 60 terminos.

La aportacion principal es resolver el reconocimiento de entidades y vocabulario propio de forma totalmente acustica y en dispositivo, sin depender de un LLM externo. Para ello combina un encoder FastConformer congelado bit a bit, una cabeza CTC de spotting en la capa 18 del encoder, un LoRA de contexto en el decodificador y un decodificador C++ nativo con verificacion de precision. El resultado son pesos GGUF calibrados con imatrix, pensados para inferencia nativa en Metal, Vulkan y CPU AVX2.

Es relevante porque demuestra que un modelo ASR de menos de 500 millones de parametros puede alcanzar un 91,66 % de precision de entidades y un WER de 4,09 % en dominios con jerga, ejecutandose en una GPU de consumo de 8 GB con un factor de tiempo real de 35,4x.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer + decodificador AED, con cabeza CTC de spotting (arquitectura derivada de cohere-transcribe-2.0-nano) |
| Parametros totales | 456.018.823 (aproximadamente 450M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 35 s por pasada (ventana nativa de Cohere); no es un contexto de texto |
| Tipos de cuantizacion | GGUF con calibracion imatrix; el archivo de referencia es Q5_K_M (343,5 MiB); el LoRA de contexto se cuantiza a Q8_0 (12,8 MiB) |
| Idiomas soportados | 14: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ggml) |

## Arquitectura y entrenamiento

El modelo parte de CohereLabs/cohere-transcribe-2.0-nano, un ASR multilingue de 450M con encoder FastConformer y decodificador AED. Kiita Nano congela completamente el encoder (24 capas, puente encoder-decoder, cabeza CTC de alineamiento de la capa 8 con resolucion de 80 ms y cabeza de fronteras de palabra de la capa 18 con 10 ms; 865 tensores verificados con diferencia maxima absoluta de 0,0 respecto al modelo original) y anade tres componentes entrenados.

El primero es un spotter CTC de reconocimiento full-AED en la capa 18 del encoder, con 12,6M de parametros, entrenado sobre 81.392 clips multilingues sin fuga de datos, con BPE-dropout de 0,15 y case-folding de 0,40. Ejecuta un Viterbi CTC en dos etapas con refinamiento de fronteras de palabra de 10 ms en 8-19 ms sobre cientos o miles de terminos. El segundo es un LoRA de contexto de rango 32 solo en el decodificador, fusionado como mezcla (blend_a65: 0,65 de v5b para OOV multilingue y homofonos CJK, mas 0,35 de v6.1 con peso de entidades por KL), aplicado sobre 44 capas lineales del decodificador con 3,54M de parametros de adaptador y sin truncado SVD. El tercero es la capa de inferencia vp5 en C++ nativo, que genera candidatos de glosario mediante spotting CTC y recuperacion fonetica/ortografica y solo los acepta tras pasar una puntuacion teacher-forced del AED con reutilizacion de prefijo KV y gather de logprobs en GPU, evidencia acustica CTC local y comprobaciones de gramaticalidad con contexto derecho. Incluye ademas normalizacion inversa de texto (ITN) estructurada y anclada al diccionario para email_url, date_time, digit_sequence, alnum_code, number_amount y address.

## Capacidades

- Transcripcion de voz a texto multilingue en 14 idiomas, con marcas de tiempo de 10 ms (fronteras de palabra) y 80 ms (alineamiento CTC).
- Sesgo contextual con vocabularios personalizados de cientos o miles de terminos, con hasta 570/570 identificaciones correctas en la puerta de cero regresion.
- Reconocimiento de entidades (entity recognition) integrado acusticamente, sin LLM externo.
- Normalizacion inversa de texto (ITN) estructurada: correos, URLs, fechas, horas, secuencias de digitos, codigos alfanumericos, importes y direcciones.
- Deteccion de fronteras de palabra y alineamiento temporal para subtitulado y diarizacion posterior.
- Decodificacion verificada por precision: la salida sin condicionar es autoritativa y las ediciones de glosario solo se aceptan si superan verificacion acustica y gramatical.
- No soporta generacion de texto libre, razonamiento, codigo ni vision; es un modelo exclusivamente ASR.

## Casos de uso

- Atencion al cliente automatizada: transcribir llamadas con nombres de producto, marcas y codigos internos usando un glosario de hasta cientos de terminos, con un B-WER del 21,54 % en Earnings-22 contextual frente al 24,44 % de la version anterior.
- Generacion de subtitulos y actas de reunion: las marcas de tiempo de 10 ms permiten alinear transcripcion con video y soportar flujos de subtitulado en 14 idiomas.
- Dictado medico o legal: la puerta de cero regresion (0 danos en 893 clips emparejados) garantiza que la introduccion de terminologia especializada no degrade la transcripcion general.
- Extraccion de entidades en call centers: el ITN estructurado convierte expresiones habladas como "john dot smith at acme dot com" en john.smith@acme.com sin postprocesado adicional.
- Asistentes de voz en dispositivo: con 343,5 MiB de pesos Q5_K_M cabe en GPU de consumo (RTX 3060 Ti de 8 GB) y en CPU AVX2, con 35,4x de tiempo real en Vulkan.
- Pipeline de transcripcion masiva: el factor de tiempo real de 35,4x sobre 11 llamadas y 10,32 horas en Earnings-21 permite procesar horas de audio en minutos en una sola GPU.
- Reconocimiento de nombres propios y jerga en entornos multilingues: el blend LoRA cubre OOV multilingue y homofonos CJK, con un WER macro de 5,54 % en FLEURS de 14 idiomas sin prompt.

## Benchmarks y rendimiento

Datos medidos sobre el GGUF imatrix de 343,5 MiB en una RTX 3060 Ti (8 GB, Vulkan) con CrispASR kiita-vp5:

| Benchmark y alcance | Metrica | Nano v0 original | Kiita Nano v1.5.0 (313 MiB) | Kiita Nano v1.6.0 vp5 strict | Kiita Nano v1.6.0 vp5 balanced |
|---|---|---|---|---|---|
| Voice Arena Entity ASR (931 clips, 7 acentos, 3.619 entidades) | Precision entidad / TSR / WER | Colapsa (111 % WER con 60 terminos) | 68,5 % / 24,0 % / 10,59 % | 90,61 % / 68,53 % / 4,31 % | 91,66 % / 71,11 % / 4,09 % |
| Contextual Earnings-22 (772 clips, 3,22 h) | B-WER / F1 | No disponible | 24,44 % / 83,9 % (35,5x) | 23,09 % / 84,6 % (49,0x) | 21,54 % / 85,8 % (49,1x) |
| Earnings-21 eval10 (11 llamadas, 10,32 h, 1.762 distractores) | B-WER / F1 / RTFx | No disponible | 13,66 % / 87,6 % (17,9x Metal, 14,3x Vulkan) | 11,39 % / 89,2 % (35,4x Vulkan) | No ejecutado |
| LibriSpeech test-other (2.939 utts, N=1000) | WER / B-WER (precision) | No disponible | 3,39 % / 12,34 % (99,94 %) | 3,23 % / 11,44 % (99,96 %) | No ejecutado |
| Puerta de cero regresion (893 clips emparejados, 4 suites) | Danos / identificaciones erroneas | No disponible | 0 / 520 de 520 (n=843) | 0 / 570 de 570 (100 %) | 0 / 570 de 570 (100 %) |
| FLEURS 14 idiomas sin prompt (420 clips) | WER/CER macro | 5,72 % (v0-R2) | 5,68 % (Metal) | 5,54 % (-0,18 pp) | 5,54 % |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 343,5 MiB para el archivo Q5_K_M de referencia, mas el adaptador LoRA cuantizado a Q8_0 (12,8 MiB) y las estructuras de estado del decoder.
- GPU recomendadas: RTX 3060 Ti (8 GB, Vulkan) es la plataforma de referencia medida; Apple M4 (Metal) tambien medida; cualquier GPU NVIDIA, AMD o Intel con soporte Vulkan.
- Cabe en GPU de consumo: si, con amplio margen en tarjetas de 8 GB o superiores.
- Opciones de despliegue: CrispASR (kiita-vp5) con ggml en C++ nativo, con backends Metal, Vulkan y CPU AVX2. No es compatible con vLLM, TGI ni llama.cpp estandar al no ser un modelo de lenguaje.
- Latencia y throughput estimados: 35,4x de tiempo real en RTX 3060 Ti con Vulkan (chunk de 35 s, reutilizacion de prefijo KV y gather en GPU); 17,9x en Apple M4 Metal con chunk de 15 s para v1.5.0. El spotter CTC tarda 8-19 ms sobre cientos o miles de terminos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Licencia | Rendimiento clave | Disponibilidad |
|---|---|---|---|---|---|
| Kiita Nano v1.6.0 GGUF | 456M | 35 s por pasada | Apache 2.0 | 91,66 % precision entidad; 3,23 % WER LibriSpeech test-other | GGUF en Hugging Face |
| CohereLabs/cohere-transcribe-2.0-nano | 450M | 35 s por pasada | No disponible en la informacion | 5,72 % WER macro FLEURS (v0-R2); colapsa con 60 terminos de contexto | Hugging Face |
| Kiita Nano v1.5.0 (vp4.1) | 450M | 15 s con chunking | Apache 2.0 | 68,5 % precision entidad; 3,39 % WER LibriSpeech test-other | Tag git v1.5.0 |

## Limitaciones y advertencias

- El modelo es exclusivamente ASR: no genera texto libre, no razona ni ejecuta codigo.
- La ventana de audio es de 35 s por pasada; audios mas largos requieren segmentacion con chunking, lo que puede afectar a la coherencia entre segmentos.
- La puerta de cero regresion se midio sobre 893 clips emparejados; no garantiza ausencia de regresiones en dominios o acentos no cubiertos.
- El rendimiento en entidades depende de la calidad del glosario y del tipo de entidad: el ITN estructurado solo cubre email_url, date_time, digit_sequence, alnum_code, number_amount y address.
- Los benchmarks se midieron en una unica configuracion de hardware (RTX 3060 Ti Vulkan) y con el decodificador CrispASR kiita-vp5; otras implementaciones pueden diferir.
- El modelo base Cohere no detalla en la informacion disponible la composicion de su dataset de entrenamiento ni si hubo RLHF/DPO.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base CohereLabs/cohere-transcribe-2.0-nano.
- Riesgo de alucinacion en audio con ruido o silencios largos, comun en modelos ASR; la decodificacion verificada mitiga ediciones de glosario pero no la transcripcion base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/cattworks/kiita-nano-gguf
- Modelo base Kiita Nano: https://huggingface.co/cattworks/kiita-nano
- Modelo upstream Cohere: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Motor de inferencia CrispASR (rama kiita-vp5): https://github.com/cattworks-studio/CrispASR/tree/kiita-vp5
