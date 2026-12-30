# applepines/drama3-fitq2-2.73bpw

## Resumen

`applepines/drama3-fitq2-2.73bpw` es una cuantización mixta de precisión FITQ 2.0 del modelo de síntesis de voz Fish Audio Drama 3 (`fishaudio/drama-3`), un transformer híbrido Gated DeltaNet + GQA MoE de 35,39B parámetros orientado a text-to-speech y clonación de voz. La ficha la publica el usuario `applepines` como artefacto derivado del modelo base, con un peso efectivo de 2,73 bits por peso (bpw) sobre el tronco MoE y una torre de audio en BF16 exacto.

El interés de esta versión está en la relación tamaño-calidad: reduce el LLM de 36,88 GiB (FP8 oficial) a 13,68 GiB, un 63% menos, manteniendo métricas de fidelidad determinista y calidad perceptual estadísticamente indistinguibles del FP8 de referencia según la evaluación del autor. Está pensada para ejecutarse completamente residente en GPUs de 16 GB y con niveles de offload verificados hasta 6 GB, mediante el motor independiente Say-A (CUDA e HIP, sin Python ni PyTorch).

La relevancia actual es práctica: permite desplegar un modelo TTS de 35B en hardware de consumo y en GPUs de gama media, algo inviable con el FP8 oficial o con GGUF Q4_K (22,91 GiB), que además obtiene peores métricas de fidelidad que esta cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet + GQA MoE, 40 capas, 256 expertos enrutados por capa |
| Parametros totales | 35,39B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 (ctx=4096 auto-habilitado en GPU de 16 GB); también validado con ctx=2048 |
| Tipos de cuantizacion | FITQ 2.0 mixed-precision trellis: `fq2` (2,00 bpw), `fq2p5` (2,50 bpw), `fq3` (3,00 bpw), `plain8` (8,00 bpw), `int8row` (8,00 bpw), BF16 exacto (16,00 bpw); activaciones A8 dinámicas por bloque de 128 |
| Idiomas soportados | Evaluado en KO, JA y EN (36 clips); lista completa de idiomas no disponible |
| Licencia | fish-audio-community-license-v1.0 (etiqueta `other`) |
| Formato de pesos | safetensors (5 shards, todos < 4,00 GiB), más `drama3_codec.safetensors` incluido |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de 40 capas que combina capas Gated DeltaNet (atención lineal recurrente) con capas de atención GQA y un tronco MoE con 256 expertos enrutados por capa, sumando 35,39B parámetros. El pipeline es text-to-speech con clonación de voz: un LLM genera tokens de audio que después decodifica un códec de audio empaquetado (`drama3_codec.safetensors`, 1,46 GiB).

La cuantización FITQ 2.0 se aplica solo al tronco MoE cuantizado y protege las capas no-MoE: 555 tensores en BF16 exacto (torre de audio de las capas 13, normas, routers, embeddings de codebook y cabezas), 250 en `plain8` (atención, GDN, expertos compartidos) y 1 en `int8row` (embedding de tokens). No se usa `int8row_sym` personalizado, de modo que la torre de audio coincide con el FP8 oficial. La calibración emplea Hessian multimodal de audio y texto, compensación secuencial de error y asignación de precisión mixta guiada por sensibilidad. La distribución de pesos cuantizados es: `fq2p5` 59,16%, `fq2` 15,93%, `fq3` 15,93%, `plain8` 3,97%, `int8row` 1,46% y BF16 exacto 3,55%.

## Capacidades

- Generación de voz a partir de texto (text-to-speech) en coreano, japonés e inglés según la evaluación publicada.
- Clonación de voz: las métricas SIM-o (similitud de hablante) miden la preservación de la identidad vocal, incluyendo escenarios entre idiomas distintos.
- Transiciones entre susurro y voz normal, con acústica de susurro limpia y sin artefactos metálicos según la prueba de estrés del autor.
- Salida de audio decodificada de forma autocontenida gracias al códec incluido en el repositorio.
- Ejecución en motor propio Say-A (CUDA e HIP) sin dependencias de Python, PyTorch ni BLAS.
- Soporte de contexto de 4096 tokens, habilitado automáticamente en GPUs de 16 GB.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento explícito.

## Casos de uso

- Clonación de voz para audiolibros y narración: el modelo mantiene SIM-o de 0,9673 en mismo idioma y 0,8558 entre idiomas, suficiente para doblar o narrar textos largos con una voz de referencia.
- Locución multilingüe en coreano, japonés e inglés: las métricas de ERR (8,44%) y UTMOS (3,76) son estadísticamente equivalentes al FP8 oficial, por lo que sirve para producir locuciones en esos tres idiomas sin degradación perceptible.
- Despliegue en estaciones de trabajo con GPU de 16 GB: con `est_vram` de 13,56–13,65 GiB, el modelo cabe completo en una RTX 4080 o RTX 4090, evitando el offload constante a RAM.
- Integración en servidores de gama media con 8 o 6 GB de VRAM: los niveles de offload verificados (hasta 5,51 GiB) permiten servir TTS en GPUs modestas o en instancias compartidas.
- Generación de audio de susurro y voz suave: la prueba de estrés de 24 clips confirma transiciones limpias de susurro a voz alta (+11,2 a +19,5 dB), útil en ASMR, audiodescripción o contenido de relajación.
- Producción sin pila Python: el motor Say-A con CUDA/HIP y cero dependencias de PyTorch reduce la superficie de ataque y simplifica el empaquetado en contenedores o sistemas embebidos.
- Evaluación comparativa de cuantizaciones: como referencia reproducible frente a GGUF Q4_K y FP8 oficial, con métricas deterministas KL y de coincidencia Top-1/Top-5 publicadas.

## Benchmarks y rendimiento

Fidelidad determinista frente al FP8 oficial (1.024 frames con teacher-forcing, sin ruido de muestreo). El tamaño del LLM excluye el códec compartido de 1,46 GiB.

| Modelo | Tamano LLM | c0_KL (↓) | tw_KL (↓) | Top-1 / Top-5 (↑) | Hidden cosine (↑) |
|---|---:|---:|---:|---:|---:|
| Official FP8 (referencia) | 36,88 GiB | 0,00000 | 0,00000 | 100,00% / 100,00% | 1,00000 |
| INT8 (ComfyUI-Drama3) | 36,04 GiB | 0,00432 | 0,00169 | 95,12% / 100,00% | 0,99956 |
| Say-A FITQ 2.0 4,00bpw | 18,55 GiB | 0,00609 | 0,00262 | 93,75% / 100,00% | 0,99916 |
| Say-A FITQ 2.0 2,73bpw (este repo) | 13,68 GiB | 0,01456 | 0,00611 | 91,70% / 100,00% | 0,99693 |
| GGUF Q4_K (audio.cpp) | 22,91 GiB | 0,01722 | 0,00696 | 90,33% / 100,00% | 0,99603 |

Calidad de audio multilingüe de extremo a extremo (`public_v1`, 36 clips KO/JA/EN, 18 prompts × 2 semillas):

| Modelo | ERR all (↓) | SIM-o mismo idioma (↑) | SIM-o entre idiomas (↑) | SIM-o all (↑) | UTMOS (↑) | DNSMOS OVRL (↑) | Clipping (↓) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Official FP8 (referencia) | 9,11% | 0,9684 | 0,8710 | 0,9034 | 3,70 | 3,35 | 0,000% |
| Say-A FITQ 2.0 4,00bpw | 8,35% (p=0,230) | 0,9630 | 0,8710 | 0,9016 (p=0,734) | 3,79 (p=0,029 nominal) | 3,39 (p=0,135) | 0,000% |
| Say-A FITQ 2.0 2,73bpw | 8,44% (p=0,247) | 0,9673 | 0,8558 | 0,8929 (p=0,163) | 3,76 (p=0,095) | 3,36 (p=0,519) | 0,000% |
| GGUF Q4_K (audio.cpp) | 8,32% (p=0,255) | 0,9650 | 0,8580 | 0,8937 (p=0,369) | 3,56 (p=0,139) | 3,37 (p=0,460) | 0,000% |

El autor no reporta diferencias estadísticamente significativas frente al FP8 oficial en ERR, SIM-o, UTMOS ni DNSMOS (p > 0,05). No hay datos de MMLU, HumanEval ni GSM8K por tratarse de un modelo de voz.

## Requisitos de hardware

- VRAM estimada para inferencia completa: 13,56–13,65 GiB (`est_vram`, ctx=2048 o 4096, encoder desactivado), lo que permite tener el modelo 40/40 residente en GPUs de 16 GB.
- Niveles de offload verificados con límites de 12 GB, 8 GB y 6 GB de VRAM; el mínimo verificado es un límite de 6 GB con 5,51 GiB residentes.
- GPUs recomendadas: cualquier NVIDIA con CUDA `sm_61+` o AMD con ROCm/HIP; en gama de consumo, RTX 4080 o RTX 4090 (16 GB o más) para ejecución completa residente.
- Opciones de despliegue: motor Say-A (CUDA/HIP, sin Python); también es compatible con el ecosistema GGUF/audio.cpp en su formato equivalente, aunque los benchmarks comparan ambos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; la model card menciona una sección de velocidad y memoria en hardware real con memoria privada del proceso (`RssAnon`), pero el contenido está truncado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `applepines/drama3-fitq2-2.73bpw` | 35,39B (base) | 4096 | 13,68 GiB LLM + 1,46 GiB códec | fish-audio-community-license-v1.0 | Hugging Face, 0 descargas |
| `applepines/drama3-fitq2-4.00bpw` | 35,39B (base) | no disponible | 18,55 GiB LLM + códec (20,01 GiB) | fish-audio-community-license-v1.0 | Hugging Face |
| `fishaudio/drama-3` FP8 oficial | 35,39B | no disponible | 36,88 GiB LLM | fish-audio-community-license-v1.0 | Hugging Face |
| GGUF Q4_K (`audio.cpp`) | 35,39B (base) | no disponible | 22,91 GiB LLM | no disponible | conversión GGUF |

El modelo de este repositorio ocupa un 40% menos que GGUF Q4_K con mejores métricas deterministas y perceptuales, y es un 63% más pequeño que el FP8 oficial con degradación no significativa. Frente a su hermano de 4,00bpw, sacrifica algo de fidelidad (c0_KL 0,01456 frente a 0,00609) a cambio de 4,87 GiB menos.

## Limitaciones y advertencias

- Licencia `fish-audio-community-license-v1.0`: es una licencia comunitaria con condiciones específicas; no se dispone del texto completo en la información proporcionada, por lo que el uso comercial debe verificarse antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (30 de diciembre de 2026): es un artefacto reciente sin validación independiente.
- Las métricas de calidad proceden del propio autor del repositorio y de su motor Say-A; no hay evaluación de terceros.
- La evaluación multilingüe cubre solo KO, JA y EN; el comportamiento en otros idiomas no está documentado.
- El contexto máximo validado es 4096 tokens; no hay datos para secuencias más largas.
- La cuantización a 2,73 bpw introduce un error de fidelidad medible (c0_KL 0,01456, Top-1 91,70%): en producciones sensibles a la fidelidad exacta de logits conviene usar el tier de 4,00bpw.
- No se documentan sesgos del modelo base en la información disponible.
- La model card está truncada en la sección de velocidad y memoria, de modo que faltan datos de latencia y throughput.
- El motor recomendado (Say-A) es un proyecto del mismo autor; no hay garantía de soporte de la comunidad ni de integración con frameworks estándar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/applepines/drama3-fitq2-2.73bpw
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Tier hermano de 4,00bpw: https://huggingface.co/applepines/drama3-fitq2-4.00bpw
- Motor Say-A: https://github.com/applepines/say-a
- Informe de benchmarks: https://github.com/applepines/say-a/blob/main/BENCHMARKS.md
- Formato FITQ: https://github.com/Morrowmake/fitq
- Conversión INT8 comparada (ComfyUI-Drama3): https://github.com/PedroMarinhoDev/ComfyUI-Drama3
