# cattworks/kiita-nano

## Resumen

Kiita Nano v1.7.0 es un modelo de reconocimiento automático del habla (ASR) multilingüe de 450 millones de parámetros, desarrollado por cattworks como un ajuste fino (finetune) de CohereLabs/cohere-transcribe-2.0-nano (licencia Apache-2.0). Su especialidad es el sesgo contextual (contextual biasing) y el reconocimiento de entidades de vocabulario personalizado en 14 idiomas, funcionando como un modelo puramente acústico sin dependencia de un LLM externo.

La propuesta técnica del modelo se centra en dos objetivos: mantener la precisión del modelo base cuando no se proporciona contexto personalizado (lo que el autor denomina "zero drift") y mejorar el reconocimiento de entidades cuando se adjunta un diccionario personalizado. Para ello emplea una arquitectura de LoRA condicionada por contexto (context-gated LoRA), con dos variantes de despliegue: una ruta con pesos cuantizados sin modificar y LoRA aplicada en tiempo de ejecución, y otra con el adaptador fusionado en los pesos mediante OPTQ.

El modelo se distribuye en formato safetensors (checkpoint BF16 fusionado de unos 942 MiB) y dispone de una versión GGUF de 350,2 MiB para despliegue local en GPU de consumo y Apple Silicon, con un runtime C++ propio (CrispASR). Es relevante ahora porque ofrece una alternativa ligera y sin LLM para transcripción con vocabulario especializado, con velocidades declaradas de 21 a 85 veces el tiempo real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo ASR acústico derivado de Cohere Transcribe 2.0 Nano, con adaptadores LoRA condicionados por contexto (context-gated LoRA) y cabeza CTC de reconocimiento de entidades (rec_ctc v3, capa 18) |
| Parámetros totales | 450 millones (según la model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q5_K_M (versión recomendada de 350,2 MiB); checkpoint BF16 nativo; mezcla de tensores BF16 (880), F32 (33) e I64 (24) en el checkpoint raíz |
| Idiomas soportados | 14: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF |

## Arquitectura y entrenamiento

Kiita Nano parte de CohereLabs/cohere-transcribe-2.0-nano y añade un adaptador LoRA de 36 capas lineales (denominado v7, que excluye encoder_attn.{k,v}_proj) junto con una cabeza CTC de reconocimiento de entidades en la capa 18 (rec_ctc v3). El adaptador se entrena desde B=0 con una función de pérdida KL de modo dual en 4 celdas, usando 5.512 anclas espontáneas de espnet/yodas2 (licencia CC-BY-4.0) en 14 idiomas, regularización K-FAC en fp64 y una fusión OPTQ con Hessiana amortiguada mediante Cholesky (err_ratio=0,5096). Los datasets citados en la model card incluyen google/fleurs, openslr/librispeech_asr, edinburghcstr/ami, facebook/voxpopuli y espnet/yodas2.

La innovación principal es la doble ruta de despliegue. La ruta A (Track A) almacena los pesos cuantizados originales del modelo base sin modificar (915/915 tensores con SHA-256 idéntico a v0-R2) y aplica el LoRA solo cuando hay tokens de contexto presentes; si el contexto está vacío, el LoRA se omite estructuralmente, logrando identidad bit a bit (0.000e+00) con el modelo base en los 14 idiomas (1.680/1.680 coincidencias exactas en Apple M4 Metal). La ruta B (Track B) fusiona el adaptador en los pesos mediante OPTQ para usuarios de transformers estándar, reduciendo el drift en contexto vacío de +0,70 pp a +0,11 pp en MonsoonASR-pt-BR. No se especifica la composición completa del dataset de entrenamiento ni detalles del preentrenamiento del modelo base.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en 14 idiomas.
- Sesgo contextual (contextual biasing) y reconocimiento de entidades con diccionario personalizado.
- Detección CTC de entidades (ctc-spotting) mediante la cabeza rec_ctc v3.
- Modos de transcripción verbatim y clean (etiquetas verbatim y clean).
- Detección automática de idioma (language=auto).
- Funcionamiento sin LLM externo (modelo puramente acústico).
- Decodificación verificada con dos pasadas (Pass-1 con LoRA desactivada, scoring de candidatos con LoRA activada).
- Compatibilidad con endpoints (endpoints_compatible) y la librería transformers.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y llamadas con nombres propios y jerga técnica: el modelo permite adjuntar un diccionario de entidades para que términos específicos de la organización se transcriban correctamente, manteniendo el rendimiento del modelo base cuando no hay contexto.
- Subtitulado multilingüe en tiempo real: con velocidades declaradas de 21 a 85 veces el tiempo real en GPU de consumo y Apple Silicon, es adecuado para generar subtítulos en directo en 14 idiomas sin infraestructura de servidor.
- Atención al cliente con transcripción de llamadas: el sesgo contextual permite reconocer nombres de productos, números de pedido y referencias de clientes incluidos en un diccionario, algo crítico para sistemas de postventa.
- Documentación clínica o legal dictada: el modo verbatim y el reconocimiento de entidades facilitan la transcripción fiel de terminología especializada y nombres de fármacos o partes, reduciendo la corrección manual posterior.
- Despliegue en dispositivos de borde: la versión GGUF de 350,2 MiB con runtime C++ CrispASR permite ejecutar ASR local en Apple Metal, Vulkan (NVIDIA/AMD/Intel) y CPU AVX2 sin conexión a la nube.
- Pipelines de análisis de audio a gran escala: al no depender de un LLM externo, el coste por hora de audio es bajo y predecible, adecuado para procesar archivos de podcast, entrevistas o archivos de medios.
- Evaluación y anotación de datasets de voz: la identidad bit a bit con el modelo base en contexto vacío permite usar el modelo como transcripción de referencia reproducible en investigaciones.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card y se midieron con la versión GGUF Q5_K_M de 350,2 MiB mediante CrispASR en RTX 3060 Ti (Vulkan) o Apple M4 (Metal).

| Benchmark y alcance | Métrica | Upstream v0-R2 (vacío) | Kiita Nano v1.6.0 | Kiita Nano v1.7.0 (vp5 strict) |
|---|---|---|---|---|
| FLEURS 14 idiomas sin prompt (420 clips × 4 celdas, M4) | Drift vs v0-R2 (dWER) | 0,00 % (5,72 % macro) | 0,80–0,89 % dWER (HF BF16) | 0,000 % (1.680/1.680 bit a bit) |
| MonsoonASR en-IN (2.102 clips, 5,62 h, M4) | OpenASR v1.18 / WN | 2,84 % / 3,63 % | 2,95 % / 3,74 % (Vulkan) | 2,84 % / 3,63 % (85,5×) |
| MonsoonASR pt-BR (513 clips, 1,00 h, vacío) | VA-WER / CER | 12,37 % / 6,72 % | 13,15 % / 7,40 % (+0,78 pp) | 12,37 % / 6,72 % |
| Voice Arena Entity ASR (931 clips, 7 acentos, 3.619 entidades) | EntAcc / TSR / WER | 53,6 % / 9,8 % / 11,73 % | 90,61 % / 68,53 % (strict) | 91,66 % (dato parcial) |

La model card indica además 0 falsos positivos en 5.559 clips de LibriSpeech (N=1000) y una mejora en la preservación verbatim-vs-clean en 14 idiomas del 57,3 % al 72,7 %. Los datos de la tabla de Voice Arena para v1.7.0 están parcialmente cortados en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint BF16 ocupa 942,2 MiB en disco; la versión GGUF Q5_K_M ocupa 350,2 MiB. La VRAM de inferencia exacta no está disponible en la información proporcionada.
- GPU recomendadas: el autor reporta mediciones en RTX 3060 Ti (Vulkan) y Apple M4 (Metal); el runtime CrispASR soporta GPU NVIDIA, AMD e Intel vía Vulkan, además de CPU con AVX2.
- GPU de consumo: cabe holgadamente en GPU de consumo y Apple Silicon (el formato GGUF de 350,2 MiB está diseñado para despliegue local).
- Opciones de despliegue: transformers (AutoModelForSpeechSeq2Seq) con el checkpoint safetensors; runtime C++ CrispASR (rama kiita-vp5) con GGUF; no se mencionan vLLM, llama.cpp, Ollama ni TGI (el modelo no es un LLM).
- Latencia y throughput: 21–85× tiempo real en GPU de consumo y Apple Silicon; 85,5× en MonsoonASR en-IN sobre M4; el scoring LoRA en la decodificación verificada añade un +2,42 % de latencia en Metal M4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kiita Nano v1.7.0 | 450 M | No disponible | FLEURS macro 5,72 % WER; MonsoonASR en-IN 2,84 % | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| CohereLabs/cohere-transcribe-2.0-nano | No disponible | No disponible | Base; FLEURS macro 5,72 % WER (v0-R2) | Apache-2.0 | Hugging Face |
| Whisper (OpenAI) | No disponible en la información | No disponible | No disponible en la información | No disponible en la información | No disponible en la información |

La comparación con Whisper u otros ASR ligeros no puede detallarse porque la información proporcionada no incluye sus cifras. Frente a su modelo base, Kiita Nano mantiene el rendimiento en contexto vacío y mejora el reconocimiento de entidades (EntAcc de 53,6 % a más del 90 % en Voice Arena Entity ASR).

## Limitaciones y advertencias

- El recuento de parámetros (450 M) aparece sin verificar según la información de Hugging Face; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- El drift en contexto vacío es cero solo en la ruta A (GGUF + CrispASR con gating); en la ruta B (safetensors fusionado con OPTQ) persiste un drift residual de +0,11 pp en MonsoonASR-pt-BR y +0,035 pp en en-US.
- El modelo es acústico y no incluye un LLM: no realiza razonamiento semántico ni corrección de estilo más allá de los modos verbatim y clean.
- La longitud máxima de contexto de audio no está especificada en la información disponible.
- Los benchmarks publicados se midieron con el runtime C++ propio del autor; los resultados con transformers estándar pueden diferir.
- Solo se soportan los 14 idiomas listados; no hay información sobre idiomas adicionales.
- Licencia Apache-2.0: permite uso comercial, pero deben cumplirse las condiciones de atribución y aviso de la licencia.
- El modelo tiene 103 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es limitada.
- Los datos de la tabla de Voice Arena para v1.7.0 están incompletos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cattworks/kiita-nano
- Versión GGUF: https://huggingface.co/cattworks/kiita-nano-gguf
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Runtime CrispASR (rama kiita-vp5): https://github.com/cattworks-studio/CrispASR/tree/kiita-vp5
