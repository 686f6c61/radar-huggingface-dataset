# gtmpsky/cohere-transcribe-2.0-gguf

## Resumen
`gtmpsky/cohere-transcribe-2.0-gguf` es la conversion a formato GGUF del modelo de reconocimiento automatico del habla `CohereLabs/cohere-transcribe-2.0`, preparada por el usuario `gtmpsky` para su uso con el runtime `transcribe.cpp`. El modelo original lo desarrolla Cohere Labs y resuelve transcripcion de voz offline multilingue en 14 idiomas, con marcas de tiempo a nivel de palabra (resolucion de 10 ms) y dos estilos de transcripcion (verbatim o clean).

Se trata del miembro grande de la familia Cohere Transcribe 2, con aproximadamente 2.147 millones de parametros. La arquitectura es un encoder estilo FastConformer de 48 capas y anchura 1280, acoplado a un decoder Transformer autorregresivo de 8 capas con atencion GQA. La conversion GGUF permite ejecutar el modelo en CPU y GPU consumer sin depender de PyTorch, lo que lo hace relevante para aplicaciones de transcripcion en local con requisitos de privacidad o de despliegue ligero.

El repositorio se publico el 26 de diciembre de 2026 y ocupa 2.4 GB. El paquete de pesos GGUF individual mas pequeno (Q4_K_M) ocupa 1.40 GB y mantiene un WER de 1.38% en LibriSpeech test-clean, practicamente identico al BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder: encoder estilo FastConformer (48 capas, anchura 1280) + decoder Transformer GQA (8 capas), con cabezas CTC y word-boundary |
| Parametros totales | 2.147.302.279 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; audio > 35 s se trocea internamente en puntos de baja energia y se empalma |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | 14: en, fr, de, it, es, pt, el, nl, pl, zh, ja, ko, vi, ar |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria transcribe.cpp) |
| Entrada de audio | WAV mono a 16 kHz |
| Tamano de los GGUF | BF16/F16 4.34 GB; Q8_0 2.35 GB; Q6_K 1.84 GB; Q5_K_M 1.66 GB; Q4_K_M 1.40 GB |
| Estilo de transcripcion | verbatim (por defecto) y clean |
| Marcas de tiempo | marcas a nivel de palabra, resolucion de 10 ms |
| Deteccion de idioma | si (lang_detect: true) |
| Streaming | no |
| Traduccion | no |

## Arquitectura y entrenamiento
El modelo sigue un esquema encoder-decoder. El encoder, de estilo FastConformer, tiene 48 capas y una anchura de 1280; el decoder es un Transformer autorregresivo de 8 capas con atencion de query agrupada (GQA). Sobre capas intermedias del encoder se anaden dos cabezas auxiliares, una CTC y otra de deteccion de fronteras de palabra, que se utilizan para alinear y asignar marcas temporales con precision de 10 ms. La decodificacion del texto es autorregresiva, con decodificacion greedy en las evaluaciones publicadas y sin modelo de lenguaje externo.

El audio de entrada se procesa como WAV mono a 16 kHz. Para audios superiores a 35 segundos, el runtime trocea la senal en puntos de baja energia y empalma las transcripciones, de modo que no hay un limite duro de duracion. Los detalles concretos de entrenamiento del modelo base (numero de tokens de audio, composicion del dataset, si hubo fases de RLHF o DPO) no estan disponibles en la informacion proporcionada. La conversion se realizo a partir del commit upstream `2562dea`, fijado el 7 de diciembre de 2026, y se valido frente a la referencia de Transformers en el commit `4a4e08f9` de `transcribe.cpp`.

## Capacidades
- Transcripcion automatica multilingue en 14 idiomas, sin necesidad de conexion.
- Deteccion de idioma automatica, aunque el runtime no informa del idioma detectado cuando se usa modo automatico.
- Estilos de salida `verbatim` (conserva muletillas, repeticiones y falsos arranques) y `clean` (los elimina).
- Marcas de tiempo a nivel de palabra con resolucion de 10 ms, utiles para subtitulado y alineado.
- Gestion de audio de cualquier duracion mediante troceado interno en puntos de baja energia.
- No realiza traduccion de voz, solo transcripcion en el idioma original.
- No soporta streaming; la inferencia es offline por fichero.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de vision o audio generativo.

## Casos de uso
- **Transcripcion de reuniones y actas**: a partir de un WAV mono a 16 kHz generado con ffmpeg, el modelo produce texto en el idioma original con marcas por palabra, lo que permite asignar turnos y generar actas con referencias temporales.
- **Subtitulado automatizado**: las marcas de tiempo por palabra a 10 ms facilitan la generacion de ficheros SRT o VTT. Para procesos sensibles al sincronismo se recomienda Q8_0 o mejor, porque las marcas temporales son mas sensibles a la cuantizacion que el texto.
- **Atencion al cliente grabada y cumplimiento normativo**: con Q4_K_M (1.40 GB) se puede transcribir en local en un portatil con CPU, sin enviar grabaciones a terceros, lo que encaja con requisitos de privacidad en sectores regulados.
- **Accesibilidad y transcripcion de contenidos educativos**: grabaciones de clase en espanol, frances, aleman o portugues pueden transcribirse con el estilo `clean` para publicar apuntes legibles sin muletillas.
- **Extraccion de informacion en pipelines de audio**: el texto con marcas por palabra se puede indexar (por ejemplo, con un motor de busqueda) para localizar menciones y recuperar el fragmento exacto de audio donde aparecen.
- **Prototipado en entornos sin GPU**: el runtime transcribe.cpp permite desplegar en CPU con Vulkan o Metal. En un Ryzen 4750U medido con RTF 5.08 en CPU y 9.41 en Vulkan, un minuto de audio tarda aproximadamente 5 minutos en CPU y 9 en Vulkan, suficiente para procesos batch nocturnos.
- **Transcripcion de voces no occidentales**: cubre arabe, chino, japones, coreano y vietnamita con un unico modelo; para zh y ja conviene pasar el codigo de idioma explicitamente.

## Benchmarks y rendimiento

WER sobre LibriSpeech test-clean completo (2.620 emisiones), batch 8, sin marcas de tiempo, con hint de idioma `en` y decodificacion greedy en CUDA:

| Cuantizacion | Tamano | WER LibriSpeech test-clean |
|---|---:|---:|
| BF16 | 4.34 GB | 1.35% |
| F16 | 4.34 GB | 1.36% |
| Q8_0 | 2.35 GB | 1.37% |
| Q6_K | 1.84 GB | 1.37% |
| Q5_K_M | 1.66 GB | 1.36% |
| Q4_K_M | 1.40 GB | 1.38% |

WER/CER en FLEURS con Q8_0 (split de test completo, 9.911 emisiones):

| Idioma | Metrica | Valor |
|---|---|---:|
| Ingles (en) | WER | 3.27% |
| Frances (fr) | WER | 3.68% |
| Aleman (de) | WER | 3.31% |
| Italiano (it) | WER | 1.99% |
| Espanol (es) | WER | 2.92% |
| Portugues (pt) | WER | 3.54% |
| Griego (el) | WER | 5.32% |
| Neerlandes (nl) | WER | 4.48% |
| Polaco (pl) | WER | 3.72% |
| Chino (zh) | CER | 7.63% |
| Japones (ja) | CER | 3.14% |
| Coreano (ko) | CER | 4.05% |
| Vietnamita (vi) | WER | 4.15% |
| Arabe (ar) | WER | 9.19% |

Notas de validacion publicadas por el autor:
- La media de los 14 idiomas en FLEURS con Q8_0 es 4.31%, por encima del 3.00% que figura en la ficha de Cohere (pre validacion externa y con normalizacion no publicada; solo los diacriticos del arabe explican unos 0.4 pp de esa media).
- Cohere no publica cifra de LibriSpeech test-clean.
- En la ruta de paridad en CPU (BF16 promovido a F32, batch 1) las hipotesis coinciden con la referencia fp32 en las 2.620 emisiones; en CUDA BF16 difieren en 6.
- Cada cuantizacion queda a menos de 0.03 pp del BF16.

Rendimiento del runtime:

| Plataforma | Metric | Valor |
|---|---|---:|
| Ryzen 4750U (CPU) | RTF | 5.08 |
| Ryzen 4750U (Vulkan) | RTF | 9.41 |

## Requisitos de hardware
- **VRAM/RAM**: entre 1.40 GB (Q4_K_M) y 4.34 GB (BF16/F16) solo de pesos; hay que sumar el espacio de activaciones y del audio en memoria. En practica, Q8_0 (2.35 GB) es un punto de equilibrio razonable para GPUs consumer de 8 GB y para equipos con 8-16 GB de RAM.
- **GPU recomendadas**: apto para RTX 3060, RTX 4060 Ti, RTX 4090 y superiores; con Q4_K_M o Q5_K_M cabe holgadamente en GPUs con 6-8 GB de VRAM.
- **CPU**: funciona en CPU sin GPU. El autor midio RTF 5.08 en un Ryzen 7 4750U.
- **Opciones de despliegue**: `transcribe.cpp` (CLI `transcribe-cli` y libreria C++), con backend CUDA, Metal y Vulkan. No se mencionan soporte en vLLM, Ollama, llama.cpp ni TGI.
- **Latencia/throughput**: con RTF 5.08 en CPU, un minuto de audio tarda unos 5 minutos; en Vulkan sobre el mismo Ryzen 4750U el RTF es 9.41 (unos 9 minutos por minuto de audio). Los datos de CUDA no incluyen RTF en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Idiomas | Licencia | Runtime GGUF | Resultado publicado |
|---|---:|---|---|---|---|---|
| cohere-transcribe-2.0 (GGUF, este repo) | 2.147 M | Audio troceado automaticamente > 35 s | 14 | Apache 2.0 | transcribe.cpp | LibriSpeech test-clean 1.35-1.38% WER; media FLEURS 4.31% |
| CohereLabs/cohere-transcribe-2.0 (referencia Transformers) | 2.147 M | no disponible | 14 | Apache 2.0 | PyTorch / Transformers | 3.00% FLEURS de ficha (pre validacion externa) |
| Otros ASR (Whisper, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

En la informacion proporcionada solo consta el modelo base y su version GGUF; no hay datos de terceros (Whisper, wav2vec 2.0, Parakeet, etc.) para una comparativa numerica fiable.

## Limitaciones y advertencias
- **Errores de idioma y normalizacion**: la media FLEURS del port (4.31%) es 1.31 pp superior a la cifra de ficha de Cohere; parte de la diferencia proviene de la normalizacion no publicada y de los diacriticos del arabe. El WER del arabe en FLEURS es 9.19%, muy superior al del resto salvo chino (CER 7.63%).
- **Marcas de tiempo en zh/ja en modo auto**: hay un bug upstream (ya corregido en la version publica de Cohere) que hace que las marcas en chino y japones sean por palabra en lugar de por token cuando no se fija el idioma. Hay que pasar `-l zh` o `-l ja`.
- **Sensibilidad de las marcas temporales a la cuantizacion**: los tiempos por palabra son mas sensibles que el texto; para trabajos que dependan del sincronismo hay que usar Q8_0 o mejor.
- **Diferencia de resultados en Metal/Vulkan**: BF16/F16 se ejecutan nativamente en BF16 (Metal ademas usa tiles f16), por lo que los tiempos pueden diferir ligeramente del regimen CPU validado.
- **Sin streaming**: no admite transcripcion en tiempo real incremental; solo procesado por fichero.
- **Sin traduccion**: no traduce la voz; si se necesita traducir hay que encadenar un modelo de traduccion.
- **Deteccion de idioma muda**: el modo automatico no informa del idioma detectado.
- **Entrada restringida**: solo WAV mono a 16 kHz; hay que convertir con ffmpeg (`-ar 16000 -ac 1`) antes.
- **Comportamiento frente a ruido y audio musical/superpuesto**: no consta validacion en condiciones adversas en la informacion disponible.
- **Riesgo de alucinacion en segmentos no speech**: no consta informacion sobre el comportamiento del modelo ante silencio o ruido, por lo que conviene filtrar en produccion.
- **Licencia**: Apache 2.0 herencia del modelo base; permite uso comercial siempre que se respeten los terminos de la licencia (incluida la conservacion de avisos).
- **Madurez del repositorio**: 0 descargas y 0 likes en el momento de la consulta; la validacion inicial se hizo con un commit concreto de `transcribe.cpp`, por lo que conviene fijar version.

## Enlaces
- Repositorio GGUF: https://huggingface.co/gtmpsky/cohere-transcribe-2.0-gguf
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Commit base fijado: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/commit/2562dea
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validacion: https://github.com/handy-computer/transcribe.cpp/tree/4a4e08f9
- Pagina del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/cohere-transcribe-
- Pesos en HF (repositorio handy-computer): https://huggingface.co/handy-computer/cohere-transcribe-2.0-gguf<｜begin▁of▁sentence｜>镜像
