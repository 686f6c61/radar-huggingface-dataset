# malaiwah/acestep-v15-xl-turbo-FLARE

## Resumen

acestep-v15-xl-turbo-FLARE es un paquete de "cores" de ejecución Hyperflare (formato `flare`) que sirven el modelo ACE-Step v1.5 XL Turbo para generación de música a partir de texto y letra, con salida de audio estéreo a 48 kHz. Lo publica el usuario `malaiwah` y parte del modelo base ACE-Music/acestep-v15-xl-turbo-diffusers (MIT), del que hereda licencia y pesos.

El interés del modelo radica en la ingeniería de despliegue más que en la arquitectura: el paquete captura grafos CUDA sin sincronización con el host para las tres fases del pipeline (codificación de condición, denoising por flujo rectificado y decodificación de audio), de modo que puede exponerse una API compatible con OpenAI (`POST /v1/audio/speech`) en un único binario `flare`. Se publican dos ramas: `gb202`, en BF16 completo con 14,72 GiB de VRAM en reposo, y `gb202-compact`, con los bloques del transformer en MXFP8 que reduce el pico a 11,09 GiB.

La arquitectura subyacente suma un encoder de condición Qwen3 de 0,6 B y un transformer 1D de 4,2 B con 32 bloques, más un decodificador Oobleck a 48 kHz. El contexto de texto es el propio de Qwen3 (no disponible en la ficha) y el modelo está orientado explícitamente a GPU NVIDIA Blackwell SM120 (RTX PRO 6000 y RTX 5090).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusión (flujo rectificado, Euler) con encoder de condición Qwen3 de 0,6 B, transformer 1D AceStep de 4,2 B (32 bloques) y decodificador de audio AutoencoderOobleck a 48 kHz estéreo |
| Parametros totales | 4,2 B en el transformer más 0,6 B en el encoder de condición; el resto del pipeline (condition encoder, Oobleck) no desglosado |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (corresponde al contexto del encoder Qwen3, no especificado) |
| Tipos de cuantizacion | BF16 completo (rama `gb202`); bloques MXFP8 (`b12x` blockscaled) en el transformer con encoders y decodificador en BF16 (rama `gb202-compact`) |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada de ACE-Music/acestep-v15-xl-turbo-diffusers) |
| Formato de pesos | cores propietarios del runtime `flare` (Hyperflare), no safetensors ni GGUF; repo de 0,1 GB |

## Arquitectura y entrenamiento

El sistema combina tres componentes. Primero, un encoder de estilo y letra: un `Qwen3Model` de 0,6 B ajustado con SFT que procesa un prompt formateado con plantilla Jinja, donde la cadena `\n[Lyrics]\n` separa la descripción de estilo de la letra cantada. Segundo, un `AceStepTransformer1DModel` de 4,2 B con 32 bloques que actúa como denoiser de flujo rectificado y Euler, con 8 pasos por defecto (rango configurable de 1 a 32) y un parámetro de `shift` de 1,0 a 10,0. Tercero, un decodificador `AutoencoderOobleck` a 48 kHz en estéreo con Snake1d, `weight_norm` plegado y un sobremuestreo de 1.920x (de 25 Hz a 48 kHz).

El aporte de esta publicación no es el entrenamiento, sino la captura de grafos CUDA para `DIFFUSION_ENCODE`, `DIFFUSION_DENOISE` y `DIFFUSION_DECODE` sin sincronización con el host, firmados por el publicador (`malaiwah`) y ejecutados sobre el binario oficial NVIDIA/hyperflare-inference (commit `457614a1`). No se detallan en la información disponible el volumen de tokens, la composición del dataset ni si hubo fases de RLHF o DPO; los pesos son un fine-tuning del modelo base ACE-Music/acestep-v15-xl-turbo-diffusers.

## Capacidades

- Generación de música instrumental a partir de una descripción textual de estilo, tempo y timbres.
- Generación de canciones con voz y letra estructurada (etiquetas tipo `[Verse]`), separando estilo y letra mediante `\n[Lyrics]\n`.
- Control del número de pasos de difusión (1–32, 8 por defecto) y del parámetro `shift` (1,0–10,0) para ajustar el compromiso calidad/velocidad.
- Salida de audio estéreo a 48 kHz con formatos `wav`, `pcm`, `flac`, `mp3`, `opus` y `aac`.
- Reproducibilidad mediante semilla (`seed`).
- Servicio compatible con OpenAI a través de `POST /v1/audio/speech`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni multilingüismo.

## Casos de uso

- Generación de bandas sonoras para vídeo y publicidad: el modelo produce pistas estéreo a 48 kHz directamente, sin re-muestrear, lo que permite insertarlas en montajes a esa frecuencia.
- Prototipado musical rápido: con 8 pasos y tiempos de generación de unos 0,33–0,40 s para 30 s de audio (factor de tiempo real de 75x a 90x), se pueden iterar decenas de variantes de estilo en minutos.
- Generación de canciones con letra para demo de artistas: el encoder Qwen3 procesa la letra junto al estilo y el modelo es capaz de cantarla con estructura de versos.
- Integración en pipelines de producción mediante la API compatible con OpenAI: cualquier cliente ya compatible con `/v1/audio/speech` puede apuntar al servidor `flare` sin cambios de código.
- Música de fondo procedural para videojuegos o aplicaciones interactivas, fijando `seed` para obtener resultados reproducibles.
- Investigación sobre cuantización en inferencia: la rama `gb202-compact` usa MXFP8 en los 32 bloques del transformer y permite medir la degradación frente a BF16 (similitud coseno de Log-STFT de 0,935 a 0,969 según el caso).
- Autogeneración de contenido instrumental en entornos con una sola GPU RTX 5090, dado que el pico de VRAM de la rama compacta es de 11,09 GiB.

## Benchmarks y rendimiento

La model card incluye una comparación en vivo frente a la `AceStepPipeline` oficial de diffusers, con 30 s de audio a 48 kHz, 8 pasos y mismas semillas, ejecutada en RTX PRO 6000 (SM120):

| Carga de trabajo | Diffusers BF16 | Flare gb202 BF16 | Flare gb202-compact MXFP8 | Similitud coseno Log-STFT BF16 vs MXFP8 |
|---|---:|---:|---:|---:|
| Synthwave instrumental (30 s, 8 pasos) | 0,36 s | 0,40 s (0,90x, 75,1x RTF) | 0,33 s (1,08x, 89,8x RTF) | 0,9351 |
| Canción indie folk con voz y letra (30 s, 8 pasos) | 0,37 s | 0,40 s (0,92x, 75,7x RTF) | 0,34 s (1,09x, 89,5x RTF) | 0,9624 |
| Banda sonora orquestal épica (30 s, 8 pasos, shift=3,5) | 0,36 s | 0,40 s (0,90x, 75,5x RTF) | 0,33 s (1,07x, 90,3x RTF) | 0,9687 |

No se han publicado resultados de benchmarks de referencia ML en la información disponible (no hay MMLU, HumanEval ni equivalentes, al no ser un modelo de lenguajee general).

## Requisitos de hardware

- VRAM en reposo y pico sirviendo 30 s estéreo a 48 kHz: 14,72 GiB (15.076 MiB) para `gb202` y 11,09 GiB (11.360 MiB) para `gb202-compact`.
- Tamaño del core almacenado: 10,20 GiB para `gb202` y 6,53 GiB para `gb202-compact`.
- GPU objetivo: NVIDIA Blackwell SM120. La rama `gb202` está pensada para RTX PRO 6000 Blackwell (96 GB); la rama `gb202-compact` para RTX 5090 (32 GB).
- Cabe con holgura en una RTX 5090; no se documenta compatibilidad con GPU anteriores ni con tarjetas de menos de 32 GB.
- Los cores publicados son de GPU única (`tp=1`).
- Despliegue: binario oficial `flare` (NVIDIA/hyperflare-inference), lanzado con `flare run` y sirviendo por HTTP en el puerto indicado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 0,33 s (MXFP8) y 0,40 s (BF16) para generar 30 s de audio, es decir, entre 75x y 90x en tiempo real, según las mediciones de la propia model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento de generación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| acestep-v15-xl-turbo-FLARE (gb202-compact) | 4,2 B transformer + 0,6 B encoder | no disponible | 0,33–0,34 s por 30 s de audio (89,5–90,3x RTF) | MIT | 0 descargas, 0 likes; cores `flare` |
| ACE-Music/acestep-v15-xl-turbo-diffusers (base) | 4,2 B transformer + 0,6 B encoder | no disponible | 0,36–0,37 s por 30 s de audio (diffusers BF16) | MIT | Modelo base en Hugging Face |
| acestep-v15-xl-turbo-FLARE (gb202) | 4,2 B transformer + 0,6 B encoder | no disponible | 0,40 s por 30 s de audio (75,1–75,7x RTF) | MIT | Cores `flare` |

No se dispone de modelos alternativos comparables con datos en la información disponible.

## Limitaciones y advertencias

- Los cores publicados corresponden a la duración por defecto de 30 s (750 fotogramas a 25 Hz); otras duraciones pares entre 2 y 120 s requieren re-exportar con `--durations`.
- Solo se soporta una GPU (`tp=1`) y SM120 (`gb202`); no hay variantes para arquitecturas anteriores o multi-GPU.
- La cuantización MXFP8 reduce la fidelidad espectral frente a BF16: la similitud coseno Log-STFT más baja registrada es 0,9351 en el caso instrumental.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación de audio; la generación musical puede producir artefactos no medidos en la ficha.
- Repositorio recién creado (2026-12-31) con 0 descargas y 0 likes; no hay evidencia de uso en producción.
- Dependencia de un binario y formato de cores específicos (`flare`), lo que limita la portabilidad a otros runtimes.
- Los cores están firmados por un publicador individual (`malaiwah`), por lo que conviene verificar la clave antes de ejecutarlos.
- Licencia MIT heredada, que permite uso comercial, pero el modelo base debe cumplir sus propios términos.

## Enlaces

- Hugging Face: https://huggingface.co/malaiwah/acestep-v15-xl-turbo-FLARE
- Modelo base: https://huggingface.co/ACE-Music/acestep-v15-xl-turbo-diffusers
- Ejemplos y métricas: https://huggingface.co/malaiwah/acestep-v15-xl-turbo-FLARE/tree/main/examples
- Clave del publicador: https://huggingface.co/malaiwah/acestep-v15-xl-turbo-FLARE/raw/gb202/publisher.json
- Runtime oficial: NVIDIA/hyperflare-inference (referenciado en la model card; no se proporciona URL)
