# HelioAI/Helio-MiniMax-H3-Ultra

## Resumen

Helio-MiniMax-H3-Ultra es una release no oficial y experimental de MiniMax-H3, el modelo de generación de vídeo con audio sincronizado desarrollado por MiniMax. La publica HelioAI como un checkpoint comprimido de 6,74 GB (2,680 bits por peso) que empaqueta el DiT podado de 20,1B parámetros del pipeline FL2VA junto con un runtime CUDA de streaming autocontenido, kernels de desempaquetado NVRTC y un planificador de atención dispersa SOL-Attention. El objetivo declarado es hacer viable la inferencia de un modelo de vídeo-audio de escala 20B en GPUs consumer con un techo duro de 7,80 GB de VRAM.

El modelo no introduce pesos nuevos ni reentrena el backbone: aplica cuantización mixta mediante retículos D4 de 4 dimensiones combinados con escalares 1D, alcanzando 2,07 veces menos tamaño que un GGUF Q5_0 y 6,0 veces menos que BF16. Genera vídeo nativo a 1280×704 y 24 fps con audio estéreo sincronizado a 48 kHz, con duraciones de hasta 15,08 segundos (362 fotogramas), sin modificar la instalación upstream de ComfyUI.

Su relevancia actual es doble: por un lado demuestra que es posible llevar un modelo de generación audiovisual de 20B a hardware de gama media mediante compresión agresiva por debajo de 3 bits; por otro, expone un informe técnico con 17 rondas de ajuste de inferencia y resultados negativos que resulta útil para quien investigue cuantización extrema de DiTs. La licencia es la MiniMax H3 Community License Agreement, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) FL2VA podado, con atencion dispersa SOL-Attention |
| Parametros totales | 20,1B (DiT podado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (generacion de video; hasta 362 fotogramas, 15,08 s) |
| Tipos de cuantizacion | Mixta 4D D4-lattice / escalar 1D, 2,680 bpw; checkpoint unico `.mmh3s` |
| Idiomas soportados | en, ru (prompts de texto) |
| Licencia | minimax-h3-community-license-agreement |
| Formato de pesos | `.mmh3s` (checkpoint propietario empaquetado); runtime CUDA propio |
| Tamano del checkpoint | 6,74 GB (6,28 GiB) |
| Resolucion de salida | 1280×704 @ 24 fps (nativa); 960×544 en presets flash |
| Audio | 48 kHz estereo, AAC 256 kbps, master a -20,5 LUFS |
| Duracion maxima | 15,08 s (362 fotogramas) |
| VRAM pico medida | 6,16–7,80 GB (segun preset) |
| RAM de streaming (RSS) | 2,19–3,64 GB |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3 es un Diffusion Transformer (DiT) para generacion conjunta de video y audio. HelioAI parte de la variante FL2VA podada a 20,1B parametros y no reentrena: el trabajo consiste en compresion de pesos y un motor de inferencia. La cuantizacion combina un retículo D4 de 4 dimensiones (que explota la estructura geometrica de los bloques de pesos) con escalares 1D para los tensores mas sensibles, resultando en 2,680 bits por peso efectivos sobre los 20,11B parametros.

El runtime implementa desempaquetado de pesos en GPU mediante kernels NVRTC compilados en tiempo de ejecucion, un planificador de atencion dispersa SOL-Attention y un pipeline de postprocesado audio-video. Los presets `studio_*` usan una capa de alta fidelidad (`M17.8B`) con cabeza densa `ALL50`, `HZ9` HotZone intermedia y atencion SOL 3D alternante, tres pasadas de APG-CFG y VAE de video con acumulacion FP32. Los presets `ultra_hd*` reducen a 9 pasos con dos APG-CFG y `PB-CoreCache(B12..29)` en horizontes de 10 y 15 segundos. Los presets `flash4`/`flash6` emplean adaptadores destilados incluidos en `mmh3_compress/adapters/`. No se detalla en la informacion disponible el dataset de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto (text-to-video) a 1280×704 y 24 fps.
- Generacion de video a partir de imagen (image-to-video) mediante el pipeline FL2VA.
- Generacion de audio sincronizado con el video, estereo a 48 kHz.
- Generacion conjunta audio-video (audio-video-generation) con sincronizacion labial y de eventos sonoros.
- Control de duracion hasta 15,08 segundos (362 fotogramas) en un solo pase.
- Presets de previsualizacion rapida (`flash4`, `flash6`) para iteracion con pocos pasos.
- Integracion con ComfyUI sin modificar la instalacion upstream.
- Soporte de prompts en ingles y ruso.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Previsualizacion de storyboards en estudio pequeno: con el preset `flash6` se obtiene un clip de 5,88 s a 960×544 en 69 segundos sobre una GPU de 12 GB, lo que permite iterar sobre decenas de variantes de una escena antes de comprometer el render final.
- Produccion de clips cortos para redes sociales: el preset `ultra_hd` entrega 5,88 s a 1280×704 en 2,73 minutos con 6,16 GB de VRAM pico, adecuado para generar contenido vertical u horizontal en una estacion de trabajo consumer.
- Generacion de video con audio para prototipos de videojuego: el modelo produce audio sincronizado a 48 kHz, util para generar cinemáticas placeholder con dialogo y efectos sin departamento de sonido.
- Investigacion en cuantizacion extrema de DiTs: el checkpoint a 2,680 bpw y el informe tecnico con 17 rondas de ajuste y resultados negativos sirven como referencia reproducible para estudiar el limite practico de compresion en modelos de difusion.
- Render por lotes en hardware limitado: con un techo de 7,80 GB de VRAM y 2,19–3,64 GB de RAM de streaming, se pueden encadenar generaciones en una RTX 4080 Laptop o similar sin riesgo de OOM, algo inviable con BF16 (que requiere ~40,2 GB de checkpoint).
- Evaluacion comparativa de fidelidad: los escenarios OOD retenidos (`combat_a`, `combat_b`, `03_anime`) y las metricas de similitud coseno frente a Q5_0 (video 0,975–0,994, audio 0,967–0,999) permiten auditar la perdida de calidad introducida por la compresion antes de adoptar el modelo en produccion.
- Docencia y demostraciones: un modelo de video-audio de 20B ejecutable en una GPU de portatil facilita talleres practicos sin acceso a clusters.

## Benchmarks y rendimiento

Mediciones pareadas sobre NVIDIA RTX 4080 Laptop GPU (12 GB) con techo duro de 7,80 GB via `torch.cuda.set_per_process_memory_fraction`. Escenarios de evaluacion excluidos de la calibracion de cuantizacion.

| Metrica | BF16 | Q5_0.gguf | Helio-Ultra (2,68 bpw) |
|---|---:|---:|---:|
| Tamano del checkpoint | ~40,2 GB | 13,92 GB | 6,74 GB (6,28 GiB) |
| bpw efectivo (20,11B) | 16,0 | 5,538 | 2,680 |
| VRAM pico (243f HD) | OOM (12G) | >10,5 GB | 6,67–7,27 GB |
| RAM de streaming (RSS) | >42 GB | ~14,2 GB | 2,19–3,64 GB |
| DiT 10,13 s HD (243f) | — | 39,4 min | 5,74 min (ultra) / 9,1–10,4 min (studio) |
| DiT 5,88 s HD (141f) | — | 39,8 min* | 2,73 min (6,16 GB VRAM) |
| DiT 15,08 s HD (362f) | — | OOM / >60 min | ~10,2 min (<=7,80 GB VRAM) |
| Similitud coseno OOD 1-step vs Q5_0 | — | 1,0000 | Video 0,975–0,994; audio 0,967–0,999 |
| Integridad (532 tensores) | — | — | 0 NaN/Inf, carga 1,7–3,4 s |

\*Referencia Q5_0 upstream medida a 1344×768; Helio `ultra_hd` a 1280×704.

Presets de produccion medidos:

| Preset | Salida (24 fps) | Pasos | Tiempo DiT | VRAM pico |
|---|---|---:|---:|---:|
| `studio_10s` | 1280×704, 10,13 s (243f) | 11 (14p) | 9,1–10,4 min | 7,27 GB |
| `studio_hd` | 1280×704, 5,88 s (141f) | 11 (14p) | ~4,5 min | <=6,8 GB |
| `studio_15s` | 1280×704, 15,08 s (362f) | 11 (14p) | ~14–16 min | <=7,80 GB |
| `ultra_hd` | 1280×704, 5,88 s (141f) | 9 (11p) | 2,73 min | 6,16 GB |
| `ultra_hd_10s` | 1280×704, 10,13 s (243f) | 9 (11p) | 5,74 min | 6,67 GB |
| `ultra_hd_15s` | 1280×704, 15,08 s (362f) | 9 (11p) | ~10,2 min | <=7,80 GB |
| `flash6` / `flash4` | 960×544, 5,88 s (141f) | 6/20 / 4/12 | 69 s / 47 s | ~5,6 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, VBench) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,16 GB (`ultra_hd`), 6,67 GB (`ultra_hd_10s`), 7,27 GB (`studio_10s`), hasta 7,80 GB en horizontes de 15 s. Los presets flash operan con ~5,6 GB.
- RAM de sistema: 2,19–3,64 GB de RSS en streaming, muy por debajo de los >42 GB de BF16.
- GPU validadas: NVIDIA RTX 4080 Laptop (12 GB) como plataforma de referencia. No se documentan pruebas en A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti, 3070, 4060 Ti, 4070, 4080, 4090 y equivalentes). Requiere CUDA y compilacion NVRTC en tiempo de ejecucion.
- Opciones de despliegue: runtime CUDA propio del repositorio (`mmh3_compress/`), integracion con ComfyUI sin modificar la instalacion upstream. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un DiT de video).
- Latencia y throughput: 47 s (flash4, 141f a 960×544), 69 s (flash6), 2,73 min (`ultra_hd`, 141f HD), 5,74 min (`ultra_hd_10s`), 9,1–10,4 min (`studio_10s`), ~10,2 min (`ultra_hd_15s`), ~14–16 min (`studio_15s`).
- Almacenamiento: 6,74 GB para el checkpoint; el repo completo ocupa 6,9 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/duracion | Tamano checkpoint | VRAM pico | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Helio-MiniMax-H3-Ultra | 20,1B (DiT podado) | 15,08 s, 362f | 6,74 GB (2,680 bpw) | 6,16–7,80 GB | MiniMax H3 Community | Hugging Face (HelioAI) |
| MiniMax-H3 (BF16, upstream) | 20,1B | 15,08 s, 362f | ~40,2 GB | >12 GB (OOM en 12G) | MiniMax H3 Community | Hugging Face (MiniMaxAI) |
| MiniMax-H3 Q5_0.gguf | 20,1B | 15,08 s, 362f | 13,92 GB (5,538 bpw) | >10,5 GB | MiniMax H3 Community | GGUF comunitario |
| Alternativas de video-audio open source | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al propio modelo base y a su cuantizacion Q5_0, unicos puntos de referencia documentados en la informacion proporcionada. No se dispone de datos de otros modelos de generacion video-audio comparables en este repositorio.

## Limitaciones y advertencias

- Release no oficial y experimental: HelioAI declara explicitamente que no reclama propiedad del modelo base y que la release es no oficial; no debe confundirse con una publicacion de MiniMax.
- Licencia heredada: todo lo derivado de los pesos de MiniMax-H3 queda bajo la MiniMax H3 Community License Agreement, con posibles restricciones de uso comercial que deben revisarse en el archivo `LICENSE` antes de desplegar en produccion.
- Perdida de fidelidad por cuantizacion: la similitud coseno OOD frente a Q5_0 cae a 0,975–0,994 en video y 0,967–0,999 en audio; el propio autor senala que parte del trade-off velocidad-detalle proviene de la compresion de pasos (20 -> 11/9), no solo de la cuantizacion.
- Formato propietario: los pesos usan `.mmh3s`, no safetensors ni GGUF estandar, lo que ata el uso al runtime CUDA incluido y complica la portabilidad a otros frameworks.
- Dependencia de CUDA y NVRTC: requiere compilacion de kernels en tiempo de ejecucion; no hay soporte documentado para ROCm, Metal ni CPU.
- Idiomas limitados: solo ingles y ruso para prompts; no se documenta soporte de castellano ni de otros idiomas.
- Riesgo de alucinacion visual y artefactos: como todo modelo generativo de video, puede producir incoherencias temporales, deformaciones anatomicas y desincronizacion audio-video, especialmente en horizontes largos (15 s) y en escenas fuera de distribucion.
- Sesgos del modelo base: no se documenta ninguna evaluacion de sesgos en la informacion disponible; los sesgos de MiniMax-H3 se heredan sin mitigacion adicional.
- Sin benchmarks estandar: no hay resultados de VBench ni de metricas de calidad perceptual publicadas, solo comparaciones pareadas contra Q5_0.
- Cero traccion comunitaria: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion independiente.
- Rendimiento dependiente del hardware: todas las cifras se midieron en una RTX 4080 Laptop; en GPUs con menos VRAM o menor ancho de banda los tiempos pueden degradarse significativamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HelioAI/Helio-MiniMax-H3-Ultra
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Informe tecnico (ruso): `docs/TECHNICAL_REPORT.md` dentro del repositorio
- Benchmarks verificados: `benchmarks/verified_benchmarks.json`
- Comparativa OOD: `benchmarks/ood_single_step_vs_q5.json`
- Licencia: `LICENSE` dentro del repositorio
- Ejemplos renderizados: `examples/hollywood_rain_ambush_10s_studio.mp4`, `examples/sakuga_blade_duel_10s_studio.mp4`
- Adaptadores destilados: `mmh3_compress/adapters/`
