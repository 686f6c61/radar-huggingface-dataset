# applepines/drama3-fitq2-2.13bpw

## Resumen

Drama 3 FITQ 2.0 (2.13 bpw) es un checkpoint cuantizado de forma agresiva del modelo de síntesis de voz y clonación de voz Fish Audio Drama 3 (`fishaudio/s2-pro`), publicado por el usuario applepines. No es un modelo de texto: es un modelo de TTS conversacional que genera audio a partir de texto y referencias de voz, con capacidad de diálogo multilingüe y sin referencia de hablante ("zero-reference"). Su relevancia radica en que reduce el requisito de memoria de 36-42 GiB del FP8 oficial a unos 10,3-11,2 GiB en modo totalmente residente, manteniendo fidelidad cercana al modelo original (coseno de estados ocultos 0,99496 y top-1 del 87,79 % en la evaluación determinista de 1.024 fotogramas frente al profesor).

El checkpoint está pensado para ejecutarse en el motor nativo Say-A (`applepines/say-a`), sin Python ni PyTorch, sobre NVIDIA CUDA (sm_75 o superior) y AMD ROCm/HIP. Incluye el códec `drama3_codec.safetensors` (1,46 GiB) dentro del propio repositorio, de modo que la instalación es autocontenida: 11,89 GiB en disco en total (10,43 GiB del LLM cuantizado más el códec).

Las mediciones del autor sitúan la decodificación en tiempo real en una RTX 3050 de 8 GB (1,27× RTx con 6,51 GiB de VRAM y offload automático), con 5,09× RTx en una RTX 3090 y 2,60× RTx en una AMD RX 9060 XT 16G. El modelo se distribuye bajo la Fish Audio Community License v1.0, no bajo una licencia permisiva estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: `fishaudio/s2-pro`, familia Fish Audio Drama 3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 a 2,13 bits por peso (bpw); el mismo formato existe como checkpoint hermano a 3,20 bpw |
| Idiomas soportados | no disponible en metadatos; los demos del repositorio cubren coreano, japonés e inglés |
| Licencia | fish-audio-community-license-v1.0 (`other`) |
| Formato de pesos | safetensors (incluye `drama3_codec.safetensors` de 1,46 GiB) |
| Tamano en disco | 11,89 GiB autocontenido (10,43 GiB LLM + 1,46 GiB códec) |
| VRAM residente (recomendado) | 12 GB o más (pico medido de 10,3 a 11,2 GiB) |
| VRAM minima con offload | 4 GB (3,65 GiB en ejecución) |
| RAM del sistema recomendada | 16 GB (VRAM completa); 16-24 GB con offload de 4-8 GB |
| Motores compatibles | Say-A Native Engine (CUDA sm_75+ y ROCm/HIP); otros motores, no disponibles |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base (`fishaudio/s2-pro`): no hay datos sobre si es un transformer autoregresivo de códecs de audio, un modelo de difusión, ni sobre el número de capas, atención o mecanismo de condicionamiento por referencia de voz. Tampoco se ha publicado información sobre el entrenamiento: número de tokens o horas de audio, composición del dataset, uso de RLHF, DPO o preferencias humanas.

Lo que sí documenta el autor es el proceso de cuantización. FITQ 2.0 es un esquema de cuantización propio orientado a pesos de baja precisión (2,13 y 3,20 bits por peso), validado contra la referencia FP8 oficial mediante una evaluación determinista de 1.024 fotogramas con teacher forcing, midiendo divergencia KL de los códigos (`c0_KL`, `tw_KL`), precisión top-1/top-5 y coseno de estados ocultos. El autor reporta también que la ejecución con offload de baja VRAM produce WAV idénticos bit a bit (SHA-256) a la ejecución con VRAM completa, y que en el conjunto `public_v1` de 36 clips en coreano, japonés e inglés (WavLM SIM-o, UTMOS, DNSMOS, Whisper) ambos checkpoints FITQ 2.0 se mantienen dentro del intervalo de confianza del 95 % del FP8 oficial, con 0,000 % de clipping. Los 24 clips de demo pasaron la verificación ASR con `whisper-large-v3-turbo`, con EOS limpio.

## Capacidades

- Síntesis de voz (TTS) a partir de texto, con decodificación en códecs de audio.
- Clonación de voz y síntesis "zero-reference" (sin referencia de hablante) según los demos publicados.
- Generación de diálogo multilingüe; los ejemplos del repositorio cubren coreano (frases cortas y largas), japonés (cortas y largas) e inglés, con parámetros de muestreo fijos (temperatura 0,8, top_k 30, top_p 0,8, semilla 42).
- Control de la reproducción por parámetros de muestreo deterministas: el autor reporta salidas SHA-256 idénticas al comparar ejecución con VRAM completa y con offload.
- Decodificación en tiempo real: entre 1,27× y 5,09× RTx según GPU, con un caso verificado en GPU de gama de entrada.
- No hay información sobre tool calling, function calling, razonamiento multi-paso, visión, audio de entrada (ASR) ni modo "thinking". Etiquetas think: no mencionadas.

## Casos de uso

- Locución y audiolibros en varios idiomas: el checkpoint permite generar narraciones largas (los demos incluyen pasajes largos en coreano y japonés) con 10-11 GiB de VRAM, lo que hace viable la producción en una estación de trabajo con una RTX 3090 o incluso con una GPU de 12 GB en modo residente.
- Doblaje y voces de personajes en videojuegos o animación: la variante de clonación de voz permite mantener timbres consistentes entre frases cortas y largas generadas con la misma semilla y parámetros de muestreo.
- Prototipado en Google Colab T4 gratuita: el autor indica que es totalmente residente en las 16 GB (realmente 15 GB utilizables) de una T4 de Colab, con 10,3-11,2 GiB de pico, lo que facilita experimentar sin hardware local.
- Asistentes de voz interactivos en tiempo real: con 1,27× RTx verificado en una RTX 3050 de 8 GB y 36,44 ms por paso, el modelo es apto para diálogo de baja latencia en equipos modestos con offload automático.
- Despliegue en entornos con AMD ROCm/HIP: la misma arquitectura cuantizada funciona en GPUs RDNA2/3/4, CDNA2/3 y Strix Halo UMA, con 2,60× RTx medidos en una RX 9060 XT de 16 GB, útil para talleres o equipos sin CUDA.
- Generación de audio en contenedores o pipelines sin Python: el motor Say-A no depende de Python ni PyTorch, lo que permite empaquetar el modelo en servicios nativos ligeros de bajo consumo de VRAM (mínimo 4 GB con offload) para tareas por lotes.
- Evaluación y regresión de calidad de voz: el repositorio aporta métricas deterministas (KL, top-1/top-5, coseno) y un procedimiento reproducible con teacher forcing de 1.024 fotogramas, reutilizable como protocolo interno de validación de cuantizaciones.

## Benchmarks y rendimiento

Fidelidad determinista frente al FP8 oficial (1.024 fotogramas, teacher forcing):

| Modelo | VRAM pico | c0_KL (↓) | tw_KL (↓) | Top-1 / Top-5 (↑) | Coseno de estados ocultos (↑) |
|---|---:|---:|---:|---:|---:|
| FP8 oficial (referencia) | 36,0-42,2 GiB | 0,00000 | 0,00000 | 100,0 % / 100,0 % | 1,00000 |
| INT8 (ComfyUI) | 21,74 GiB (offload) | 0,00432 | 0,00169 | 95,12 % / 100,00 % | 0,99956 |
| FITQ 2.0 3,20 bpw | 14,5-15,4 GiB | 0,01487 | 0,00754 | 91,89 % / 100,00 % | 0,99808 |
| GGUF Q4_K (audio.cpp) | 20,7-23,1 GiB | 0,01722 | 0,00696 | 90,33 % / 100,00 % | 0,99603 |
| **FITQ 2.0 2,13 bpw** | **10,3-11,2 GiB** | **0,02580** | **0,01091** | **87,79 % / 100,00 %** | **0,99496** |

Velocidad medida con el motor Say-A:

| Hardware | Modo | VRAM pico | Velocidad de decodificación |
|---|---|---:|---:|
| RTX 3090 24G (CUDA) | Residente completo | 10,94 GiB | 5,09× RTx (9,12 ms/paso) |
| AMD RX 9060 XT 16G (HIP) | Residente completo | 10,90 GiB | 2,60× RTx (17,88 ms/paso) |
| RTX 3050 8GB (CUDA) | Offload automático | 6,51 GiB | 1,27× RTx (36,44 ms/paso) |

Evaluación subjetiva y perceptual reportada por el autor: 36 clips `public_v1` (coreano, japonés e inglés) evaluados con WavLM SIM-o, UTMOS, DNSMOS y Whisper, con FITQ 2.0 2,13 bpw dentro del intervalo de confianza del 95 % del FP8 oficial y 0,000 % de clipping. Los 24 clips de comparación (4 variantes por cada una de las 6 muestras de diálogo) pasaron ASR con `whisper-large-v3-turbo` y EOS limpio, con ganancia lineal normalizada a -18 dBFS de RMS activo. No se publican puntuaciones numéricas individuales de SIM-o, UTMOS o DNSMOS en la información disponible.

## Requisitos de hardware

- VRAM recomendada: 12 GB o más para ejecución totalmente residente (pico medido de 10,3 a 11,2 GiB). Una RTX 3060 12 GB, RTX 4070 12 GB, RTX 3090, L4 o T4 (Colab) caben en este modo.
- Mínimo para tiempo real: RTX 3050 de 8 GB con offload automático (6,51 GiB pico, 1,27× RTx).
- Mínimo absoluto con offload: 4 GB de VRAM (3,65 GiB en ejecución), con 16-24 GB de RAM del sistema cuando el offload es de 4-8 GB.
- GPUs compatibles: NVIDIA CUDA sm_75 o superior (GTX 16xx hasta RTX 50xx, T4, L4, A100) y AMD ROCm/HIP (RDNA2/3/4, CDNA2/3, Strix Halo UMA).
- Opciones de despliegue: Say-A Native Engine (sin Python ni PyTorch). La model card no menciona soporte propio para vLLM, llama.cpp, Ollama o TGI; sí compara contra GGUF Q4_K vía audio.cpp como referencia externa.
- Latencia y throughput: 9,12 ms/paso (5,09× RTx) en RTX 3090, 17,88 ms/paso (2,60× RTx) en RX 9060 XT 16G y 36,44 ms/paso (1,27× RTx) en RTX 3050 8 GB.
- Almacenamiento: 11,89 GiB en disco para el repositorio autocontenido.

## Comparativa con modelos similares

Comparativa frente a las otras variantes de cuantización del mismo modelo base documentadas por el autor:

| Modelo | VRAM pico | Calidad relativa (top-1 frente a FP8) | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| FP8 oficial (`fishaudio/s2-pro`) | 36,0-42,2 GiB | 100,0 % (referencia) | Fish Audio Community License v1.0 (según base) | Hugging Face |
| INT8 (ComfyUI) | 21,74 GiB (offload) | 95,12 % | no disponible | ComfyUI |
| FITQ 2.0 3,20 bpw | 14,5-15,4 GiB | 91,89 % | Fish Audio Community License v1.0 | Hugging Face |
| GGUF Q4_K (audio.cpp) | 20,7-23,1 GiB | 90,33 % | no disponible | audio.cpp |
| FITQ 2.0 2,13 bpw (este) | 10,3-11,2 GiB | 87,79 % | Fish Audio Community License v1.0 | Hugging Face |

No se dispone de datos de modelos TTS alternativos de otros proveedores en la información proporcionada, por lo que no es posible una comparativa fuera de la familia Drama 3.

## Limitaciones y advertencias

- La licencia es la Fish Audio Community License v1.0, marcada como `other`. Es imprescindible revisar sus términos antes de cualquier uso comercial, de redistribución o de producción; no es una licencia permisiva estándar.
- La cuantización a 2,13 bpw introduce una degradación medible frente al FP8 oficial: 87,79 % de top-1 y coseno de estados ocultos de 0,99496, con `c0_KL` de 0,02580 (unas 6 veces la divergencia del INT8). En voces o idiomas no cubiertos por los demos, el impacto podría ser mayor y no está medido.
- La evaluación perceptual se limita a 36 clips en coreano, japonés e inglés y a 24 clips de demo; no hay datos para español ni para otros idiomas, ni tampoco sobre acentos, ruido de fondo o emociones específicas.
- El modelo es de síntesis de voz y clonación: puede utilizarse para suplantación de identidad o deepfakes. Debe aplicarse consentimiento explícito de las voces de referencia y marcado de audio generado.
- El checkpoint depende del motor Say-A, que implementa el formato FITQ 2.0. La model card no garantiza compatibilidad con llama.cpp, vLLM, Ollama u otros motores; el repositorio incluye su propio códec y los pesos no son GGUF.
- El autor reporta 0 descargas y 0 "likes" en el momento de la consulta y el repositorio se creó el 2026-12-28, por lo que no existe validación independiente de terceros de las cifras publicadas.
- No hay información sobre sesgos del modelo base, robustez ante texto adversarial o límites de longitud de entrada en caracteres; la longitud de contexto del condicionamiento de texto no está publicada.
- En ejecución con offload de 4 GB el rendimiento en tiempo real no está medido: la cifra de 1,27× RTx corresponde a 6,51 GiB en una RTX 3050, no al mínimo de 3,65 GiB.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/applepines/drama3-fitq2-2.13bpw
- Modelo base: https://huggingface.co/fishaudio/s2-pro
- Motor Say-A (GitHub): https://github.com/applepines/say-a
- Demos de audio (rutas dentro del repositorio): https://huggingface.co/applepines/drama3-fitq2-2.13bpw/tree/main/demos
