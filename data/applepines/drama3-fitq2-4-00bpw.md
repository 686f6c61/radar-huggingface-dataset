# applepines/drama3-fitq2-4.00bpw

## Resumen

`applepines/drama3-fitq2-4.00bpw` es una cuantización mixta de precisión FITQ 2.0 (trellis quantization) del modelo de síntesis de voz Fish Audio Drama 3 (`fishaudio/drama-3`), un TTS de arquitectura híbrida Gated DeltaNet + GQA MoE con 35,39 mil millones de parámetros y 256 expertos enrutados por capa. El trabajo lo publica el usuario applepines y está pensado para su motor de inferencia independiente Say-A, escrito en CUDA y AMD HIP sin dependencias de Python, PyTorch ni BLAS.

El objetivo de esta versión es reducir el peso del trunk MoE a una tasa efectiva de 4,00 bits por peso (3,98 bpw reales) manteniendo el Audio Tower en BF16 exacto, de modo que el modelo completo (LLM más códec de audio) quepa residente en GPUs de 24 GB con unos 18,44-18,53 GiB de VRAM estimada y sin offload a CPU, a una velocidad aproximada de 5 veces tiempo real. La cuantización se calibra con Hessian multimodal de audio y texto, compensación secuencial de error y precisión mixta guiada por sensibilidad.

Su relevancia práctica es que permite ejecutar un TTS de 35B con clonación de voz multilingüe en hardware de consumo de gama alta (RTX 4090, 3090) con una fidelidad cercana a la referencia FP8 oficial: KL de 0,00609 en logits y SIM-o de 0,8710 en clonación de voz entre idiomas, empatando con FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet + GQA MoE, 40 capas, 256 expertos enrutados por capa |
| Parametros totales | 35,39B (modelo base `fishaudio/drama-3`) |
| Parametros activos | no disponible (MoE con 256 expertos enrutados; no se indica el número de expertos activos por token) |
| Longitud de contexto | no disponible (el informe de VRAM evalúa `ctx=2048` y `ctx=4096`) |
| Tipos de cuantizacion | FITQ 2.0 mixed-precision trellis: `fq3` (3,00 bpw), `fq3p5` (3,50 bpw), `fq4` (4,00 bpw), `fq4p5` (4,50 bpw), `fq5` (5,00 bpw), `fq5p5` (5,50 bpw), `plain8` (8,00 bpw), `int8row` (8,00 bpw), `exact BF16` (16,00 bpw) |
| Idiomas soportados | no disponible en la model card; las evaluaciones cubren coreano, japonés e inglés (KO/JA/EN) |
| Licencia | fish-audio-community-license-v1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (6 shards, todos por debajo de 4,00 GiB, `tile_order=input_major`, `slim_tts=true`); códec de audio incluido en `drama3_codec.safetensors` |

Datos adicionales de tamaño: LLM en disco 18,55 GiB (19,92 GB); códec de audio 1,46 GiB (1,57 GB); repositorio total 20,01 GiB (21,49 GB).

## Arquitectura y entrenamiento

El modelo base es un TTS de 40 capas que combina capas Gated DeltaNet (atención lineal con estado recurrente) con bloques GQA MoE de 256 expertos enrutados por capa, lo que da los 35,39B de parámetros. La cuantización FITQ 2.0 aplica trellis quantization con precisión mixta guiada por sensibilidad: el 28,06% del peso usa `fq3` (3,00 bpw), el 26,55% `fq3p5`, el 11,38% `fq4`, el 7,58% `fq4p5`, el 13,65% `fq5`, el 3,79% `fq5p5`, el 3,97% `plain8`, el 1,46% `int8row` y el 3,55% se mantiene en BF16 exacto.

La protección de capas no MoE deja 555 tensores en BF16 exacto (los 78 lineales del Audio Tower de 13 capas, normas, routers, embeddings de codebook y cabezas, sin `int8row_sym` personalizado), 250 tensores en `plain8` (atención, GDN y expertos compartidos) y 1 tensor en `int8row` (embedding de tokens). La calibración usa Hessian multimodal de audio y texto con compensación secuencial de error, y la ruta de activación es `A8` dinámica por bloques de 128. No se detallan en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) de alta fidelidad con el pipeline `text-to-speech`.
- Clonación de voz, tanto en el mismo idioma como entre idiomas (evaluada en coreano, japonés e inglés).
- Generación de audio multilingüe con el códec de audio incluido en el repositorio (`drama3_codec.safetensors`), lo que hace el paquete autocontenido.
- Soporte de susurros y transiciones de susurro a voz normal con acústica limpia (prueba de estrés de 24 clips KO/JA/EN).
- Ejecución en motor independiente Say-A (CUDA `sm_61+` y AMD ROCm/HIP) sin Python, PyTorch ni BLAS.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso ni visión.

## Casos de uso

- Doblaje y localización de contenido: el modelo genera voz en coreano, japonés e inglés con clonación entre idiomas (SIM-o cross-lang 0,8710), adecuado para doblar vídeo o audiolibros manteniendo la identidad de la voz original.
- Producción de audiolibros y podcast: con ~5× tiempo real en una RTX 4090 y 18,5 GiB de VRAM, se puede sintetizar horas de audio en local sin depender de APIs en la nube.
- Asistentes de voz en tiempo real: la velocidad de 5× tiempo real y la residencia completa en 24 GB permiten integrar el TTS en pipelines de baja latencia para atención al cliente o interfaces conversacionales.
- Prototipado de videojuegos y personajes: la clonación de voz y el soporte multilingüe permiten generar diálogos de personajes con voces consistentes sin grabar actores.
- Investigación en cuantización de modelos MoE: el repositorio publica métricas deterministas de fidelidad (KL, top-1/top-5, coseno oculto) frente a FP8 e INT8, útil como referencia para estudiar trellis quantization en modelos de audio.
- Despliegue en hardware de consumo: para equipos con 16 GB de VRAM existe la variante compañera `drama3-fitq2-2.73bpw` (13,68 GiB de LLM), que según el autor supera a GGUF Q4_K en todas las métricas.
- Generación de contenido accesible: la calidad UTMOS de 3,79 y DNSMOS OVRL de 3,39, sin clipping, son adecuadas para contenido para personas con discapacidad visual o para leer documentos en voz alta.

## Benchmarks y rendimiento

Fidelidad determinista frente a FP8 oficial (1.024 frames teacher-forced, sin ruido de muestreo):

| Modelo | Tamano LLM | c0_KL (↓) | tw_KL (↓) | Top-1 / Top-5 (↑) | Coseno oculto (↑) |
|---|---:|---:|---:|---:|---:|
| Official FP8 (referencia) | 36,88 GiB | 0,00000 | 0,00000 | 100,00% / 100,00% | 1,00000 |
| INT8 (ComfyUI-Drama3) | 36,04 GiB | 0,00432 | 0,00169 | 95,12% / 100,00% | 0,99956 |
| Say-A FITQ 2.0 4.00bpw (este repo) | 18,55 GiB | 0,00609 | 0,00262 | 93,75% / 100,00% | 0,99916 |
| Say-A FITQ 2.0 2.73bpw | 13,68 GiB | 0,01456 | 0,00611 | 91,70% / 100,00% | 0,99693 |
| GGUF Q4_K (audio.cpp) | 22,91 GiB | 0,01722 | 0,00696 | 90,33% / 100,00% | 0,99603 |

Calidad de audio extremo a extremo (`public_v1`, 36 clips KO/JA/EN, 2 semillas):

| Modelo | ERR All (↓) | SIM-o mismo idioma (↑) | SIM-o entre idiomas (↑) | SIM-o All (↑) | UTMOS (↑) | DNSMOS OVRL (↑) | Clipping (↓) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Official FP8 (referencia) | 9,11% | 0,9684 | 0,8710 | 0,9034 | 3,70 | 3,35 | 0,000% |
| Say-A FITQ 2.0 4.00bpw | 8,35% (p=0,230) | 0,9630 | 0,8710 (empate con FP8) | 0,9016 (p=0,734) | 3,79 (p nominal=0,029) | 3,39 (p=0,135) | 0,000% |
| Say-A FITQ 2.0 2.73bpw | 8,44% (p=0,247) | 0,9673 | 0,8558 | 0,8929 (p=0,163) | 3,76 (p=0,095) | 3,36 (p=0,519) | 0,000% |
| GGUF Q4_K (audio.cpp) | 8,32% (p=0,255) | 0,9650 | 0,8580 | 0,8937 (p=0,369) | 3,56 (p=0,139) | 3,37 (p=0,460) | 0,000% |

El autor señala que no hay degradación estadísticamente significativa frente a FP8 oficial en ninguna métrica (p > 0,05 en ERR, SIM-o y DNSMOS; el p=0,029 de UTMOS no está ajustado por comparaciones múltiples). Una prueba de estrés de 24 clips KO/JA/EN de bajo volumen y susurro confirmó acústica limpia de susurro sin artefactos metálicos y transiciones susurro-voz de +11,2 a +19,5 dB.

## Requisitos de hardware

- VRAM estimada: 18,44-18,53 GiB (`est_vram` con `ctx=2048/4096` y `enc=off`), con 40/40 capas residentes y unos 5,5 GiB de VRAM libre en GPUs de 24 GB, sin offload a CPU.
- GPU recomendadas: RTX 4090, RTX 3090 u otras GPUs de 24 GB para la versión completa; la variante `2.73bpw` (13,68 GiB de LLM, 15,14 GiB con códec) cabe en GPUs de 16 GB.
- Compatibilidad de motor: Say-A soporta NVIDIA CUDA `sm_61+` y AMD ROCm/HIP, sin dependencias de Python, PyTorch ni BLAS.
- Opciones de despliegue: motor Say-A (standalone, con Web Studio); no se documentan en la información disponible soporte para vLLM, llama.cpp, Ollama o TGI, al ser un modelo TTS con formato FITQ propietario. Existe una ruta alternativa GGUF Q4_K vía `audio.cpp`, pero con peor fidelidad y mayor tamaño (22,91 GiB).
- Rendimiento: aproximadamente 5× tiempo real en el hardware de referencia del autor; no se especifica el modelo exacto de GPU empleado.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamano en disco (LLM) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `applepines/drama3-fitq2-4.00bpw` (este repo) | 35,39B (MoE) | 18,55 GiB | no disponible | fish-audio-community-license-v1.0 | Hugging Face, motor Say-A |
| `fishaudio/drama-3` Official FP8 | 35,39B (MoE) | 36,88 GiB | no disponible | fish-audio-community-license-v1.0 | Hugging Face |
| `applepines/drama3-fitq2-2.73bpw` | 35,39B (MoE) | 13,68 GiB | no disponible | fish-audio-community-license-v1.0 | Hugging Face, motor Say-A |
| GGUF Q4_K (audio.cpp) | 35,39B (MoE) | 22,91 GiB | no disponible | fish-audio-community-license-v1.0 | Conversión GGUF |

Frente a la referencia FP8 oficial, esta versión ocupa la mitad de espacio y mantiene calidad estadísticamente equivalente en las métricas evaluadas. Frente a la variante 2,73bpw, gana en fidelidad (c0_KL 0,00609 frente a 0,01456) a cambio de 4,87 GiB más de VRAM. Frente a GGUF Q4_K, es más pequeña (18,55 frente a 22,91 GiB) y más fiel en todas las métricas deterministas.

## Limitaciones y advertencias

- Licencia `fish-audio-community-license-v1.0` (etiquetada como `other`): no es una licencia open source estándar; hay que revisar sus términos antes de cualquier uso comercial o redistribución.
- La model card no documenta sesgos conocidos ni riesgos de alucinación específicos; al ser un TTS, el riesgo relevante es la generación de audio erróneo o ininteligible en entradas fuera de distribución.
- Los idiomas soportados no están listados oficialmente; las evaluaciones solo cubren coreano, japonés e inglés, por lo que el rendimiento en castellano u otros idiomas no está verificado.
- El modelo depende de un motor específico (Say-A) y de un formato de cuantización propietario (FITQ 2.0); no hay soporte documentado en los runners habituales (vLLM, llama.cpp, TGI).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es inexistente.
- La longitud de contexto y el número de parámetros activos del MoE no están disponibles en la información proporcionada.
- El modelo base es de diciembre de 2026 según los metadatos; conviene verificar la vigencia de la licencia y de las dependencias del motor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/applepines/drama3-fitq2-4.00bpw
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Variante 2,73bpw: https://huggingface.co/applepines/drama3-fitq2-2.73bpw
- Motor Say-A: https://github.com/applepines/say-a
- Informe de benchmarks: https://github.com/applepines/say-a/blob/main/BENCHMARKS.md
- Proyecto FITQ: https://github.com/Morrowmake/fitq
- Integración ComfyUI-Drama3: https://github.com/PedroMarinhoDev/ComfyUI-Drama3
