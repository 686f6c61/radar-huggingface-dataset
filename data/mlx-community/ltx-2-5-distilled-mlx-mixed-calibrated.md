# mlx-community/LTX-2.5-Distilled-MLX-Mixed-Calibrated

## Resumen

LTX-2.5-Distilled-MLX-Mixed-Calibrated es una cuantización mixta de precisión del modelo de difusión LTX-2.5 (22B, destilado) desarrollado por Lightricks, adaptada por mlx-community para ejecutarse en Apple Silicon mediante la librería MLX. El modelo base es un DiT (Diffusion Transformer) orientado a generación de vídeo con audio sincronizado a partir de texto o imagen, y esta variante empaqueta capas en MXFP4, Q6 y Q8 en un único archivo safetensors de 13,20 GB, frente a los ~42 GB del BF16 original.

La relevancia de esta release radica en la combinación de calibración por activaciones y asignación greedy de presupuesto de bits: en lugar de cuantizar de forma uniforme, distribuye la precisión según el error ponderado por segundas derivadas diagonales (`H_diag`) medido sobre 24 pasadas BF16 del DiT. El resultado reduce el error de cuantización un 31 % respecto a Q6 uniforme con 2,76 GB menos de peso, manteniendo una similitud coseno de vídeo de 0,9877 y de audio de 0,9894 frente a BF16.

Está pensado para desarrolladores que quieran ejecutar generación texto-a-vídeo (y variantes con audio) en equipos Apple con memoria unificada, usando el runtime `ltx-2-mlx` con soporte de precisión mixta y `BlockStreamer`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) destilado, 1.632 lineales en `transformer_blocks` |
| Parametros totales | 22B (modelo base LTX-2.5 destilado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión, no de lenguaje) |
| Tipos de cuantizacion | Mixta: MXFP4 (bits=4, group_size=32), Q6 (bits=6, group_size=64, affine), Q8 (bits=8, group_size=64, affine); embeddings, norms, AdaLN y proyecciones de salida en BF16 |
| Idiomas soportados | en, de, es, fr, ja, ko, zh, it, pt |
| Licencia | ltx-2.x-community-license (derivada de Lightricks/LTX-2.5) |
| Formato de pesos | safetensors (MLX), 13,20 GB |
| Libreria / runtime | mlx (requiere `ltx-2-mlx` con loader MXFP4 y `BlockStreamer`) |
| Pipeline | text-to-video (tags: image-to-video, audio-video, text-to-audio-video, image-to-audio-video) |
| Repositorio | 13,2 GB |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer (DiT) destilado de 22B parámetros orientado a generación de vídeo con audio. La cuantización se realizó en tres fases sobre el archivo `transformer-distilled.safetensors` del modelo base `Lightricks/LTX-2.5` (commit `49b093a39c19`):

1. Calibración de activaciones en BF16: 24 pasadas del DiT sobre 8 prompts audiovisuales fuera de muestra, en timesteps temprano (`sigma=0.90`), medio (`0.50`) y tardío (`0.15`), acumulando segundas derivadas diagonales `H_diag = E[x^2]` para las 1.632 capas lineales.
2. Asignación greedy de presupuesto (objetivo 13,20 GB): partiendo de MXFP4 uniforme, se promocionaron capas (`mxfp4 -> q6 -> q8`) según la reducción de error ponderada por `H_diag` por byte. Resultado: 584 capas en MXFP4, 807 en Q6 y 241 en Q8; embeddings de frontera, norms, modulaciones AdaLN/timestep y proyecciones de salida se mantienen en BF16.
3. Refinamiento de clipping affine: búsqueda en rejilla por grupo (`alpha in {1.0, 0.98, 0.95, 0.92}`) sobre 19 capas affine antes del empaquetado MLX estándar. Se ejecuta sobre kernels Metal `nn.QuantizedLinear` sin dequantizador personalizado.

El error total ponderado por `H_diag` baja de `6.400e5` (MXFP4 uniforme) y `2.421e4` (Q6 uniforme) a `1.664e4`, un 31 % menos que Q6 con 2,76 GB menos de peso. El mapa completo de capas está en `quantization_policy.json`. Se recomienda emparejar con los componentes no-DiT de `dgrauet/ltx-2.5-mlx-q8`.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con resolución configurable (p. ej. 768x512, 1280x704, 1152x768) y número de frames variable (p. ej. 97, 121).
- Generación de vídeo a partir de imagen (image-to-video).
- Generación conjunta de vídeo y audio (text-to-audio-video, image-to-audio-video), con audio sincronizado.
- Control de prompt negativo y guiado NAG (`--nag --negative-prompt`) para suprimir artefactos como música de fondo o texturas plásticas.
- Decodificador de vídeo en modo difusión (`--video-decoder diffusion`) con soporte de tiles para resoluciones altas.
- Ejecución con `--distilled` para inferencia destilada de pocos pasos.
- Soporte multilingüe de prompts en 9 idiomas (en, de, es, fr, ja, ko, zh, it, pt).
- No es un modelo de lenguaje: no hace tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Generación de clips publicitarios cortos: prompts en texto con resolución 768x512 y 97 frames a 24 fps, aprovechando el modo `--distilled` para reducir pasos de denoising y el audio sincronizado para piezas con narración o ambiente.
- Previsualización de guiones y storyboards: image-to-video a partir de keyframes para validar encuadres y movimiento de cámara antes de producción, con la ventana de 13,2 GB que cabe en Apple Silicon de 32-64 GB.
- Creación de contenido para redes sociales con audio integrado: text-to-audio-video en 1280x704 con 2 tiles, usando prompt negativo y NAG para evitar música no deseada.
- Prototipado de escenas con diálogo: el modelo mantiene estructura de manos y layout de escena comparable a Q6/Q8 en planos de diálogo, útil para iteración rápida en estudios pequeños.
- Investigación en destilación y cuantización de modelos de difusión: el repo publica `quantization_policy.json` y métricas de paridad BF16, sirviendo como referencia reproducible para experimentos de precisión mixta.
- Evaluación de pipelines MLX en Apple Silicon: benchmark end-to-end de 48 clips (6 escenarios x 2 semillas) con métricas de wall time, denoise, swap y clips silenciosos, útil para dimensionar hardware.
- Generación de fondos y B-roll con tone de sala: prompts tipo retrato o interior con `natural room tone`, usando `--low-ram` para reducir huella de memoria.

## Benchmarks y rendimiento

Paridad de una pasada del DiT frente a BF16 (Apple M5 Pro, 64 GiB RAM unificada, macOS 27.2.1, Python 3.13.18, `mlx 0.32.2`, componentes no-DiT en `dgrauet/ltx-2.5-mlx-q8`):

| Variante | Tamano DiT | Video Cos | Video RMSE | Audio Cos | Audio RMSE |
|---|---:|---:|---:|---:|---:|
| Q8 (affine g64) | 20,59 GB | 0,999805 | 0,02390 | 0,999681 | 0,01574 |
| MXFP8 (g32) | 20,02 GB | 0,992870 | 0,14793 | 0,994663 | 0,06530 |
| Mixed Calibrated (este repo) | 13,20 GB | 0,987724 | 0,21676 | 0,989421 | 0,09092 |
| Q6 (affine g64) | 15,96 GB | 0,986826 | 0,20015 | 0,996734 | 0,05065 |
| MXFP4 (g32) | 10,74 GB | 0,984554 | 0,21650 | 0,970633 | 0,15176 |
| Q4 (affine g64) | 11,32 GB | 0,816431 | 0,71769 | 0,968157 | 0,15504 |

Benchmark end-to-end de 48 clips (6 escenarios x 2 semillas, 12 clips por variante):

| Variante | Avg Wall | Avg Denoise | Sec/Step | Peak MLX | Max Swap Delta | Silent Clips |
|---|---:|---:|---:|---:|---:|---:|
| Mixed Calibrated (este repo) | 70,28s | 57,38s | 5,216s | 29,45 GB | 0,0 MB | 0 |
| Q8 | 74,19s | 60,88s | 5,535s | 29,45 GB | 0,0 MB | 0 |
| Q6 | 74,69s | 61,12s | 5,557s | 29,45 GB | 0,0 MB | 0 |
| Q4 | 75,17s | 61,32s | 5,575s | 29,45 GB | 0,0 MB | 0 |

Notas visuales del autor: frente a Q4, Mixed Calibrated es más nítido en piel, ojos y superficies mojadas, y conserva el layout de escena y la estructura de manos de Q6/Q8 en planos de diálogo; en algunas semillas puede desplazar el encuadre u orientación del sujeto respecto a Q8.

## Requisitos de hardware

- VRAM/RAM estimada: 13,20 GB de pesos del DiT; el pico medido en MLX es de 29,45 GB de memoria unificada para el pipeline completo con componentes no-DiT en Q8.
- GPU recomendadas: Apple Silicon con memoria unificada; el autor midió sobre Apple M5 Pro con 64 GiB. No se han publicado mediciones en GPU NVIDIA/AMD en la información disponible.
- Cabe en GPU de consumo: sí, en Apple Silicon de 32 GB o superior en configuración `--low-ram`; el pico de 29,45 GB sugiere al menos 32 GB de memoria unificada para el pipeline completo.
- Opciones de despliegue: `ltx-2-mlx` (requiere soporte de precisión mixta, loader MXFP4 y `BlockStreamer`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 5,216 s por paso de denoising y 70,28 s de wall time medio en el benchmark de 12 clips por variante. Casos concretos: `768x512x97` en 162,5 s (sin tiles), `1280x704x97` en 416,1 s (2 tiles), `1152x768x121` en 551,6 s (3 tiles), todos con 0,0 MB de swap.

## Comparativa con modelos similares

| Modelo | Tamano DiT | Video Cos | Audio Cos | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Mixed Calibrated (este repo) | 13,20 GB | 0,987724 | 0,989421 | ltx-2.x-community-license | Hugging Face (mlx-community) |
| LTX-2.5-22B-Distilled-DiT-6bit | 15,96 GB | 0,986826 | 0,996734 | ltx-2.x-community-license | Hugging Face (mlx-community) |
| Q8 (affine g64) | 20,59 GB | 0,999805 | 0,999681 | ltx-2.x-community-license | Hugging Face |
| MXFP4 (g32) | 10,74 GB | 0,984554 | 0,970633 | ltx-2.x-community-license | Hugging Face |
| Q4 (affine g64) | 11,32 GB | 0,816431 | 0,968157 | ltx-2.x-community-license | Hugging Face |

Todas las variantes derivan de `Lightricks/LTX-2.5` y comparten arquitectura y licencia. La diferencia clave es el compromiso tamaño/paridad: Mixed Calibrated es 2,76 GB menor que Q6 con error de cuantización un 31 % menor, y 7,39 GB menor que Q8 con paridad ligeramente inferior.

## Limitaciones y advertencias

- Modelo de difusión, no de lenguaje: no tiene capacidades de razonamiento simbólico, tool calling ni agentes.
- Riesgo de deriva visual: en algunas semillas puede cambiar el encuadre o la orientación del sujeto respecto a Q8; si se necesita paridad exacta con Q8, el autor recomienda Q6.
- Dependencia de runtime específico: requiere `ltx-2-mlx` con soporte de precisión mixta, loader MXFP4 y `BlockStreamer`; no funciona en otros runtimes MLX sin esos componentes.
- Dependencia de componentes externos: los componentes no-DiT deben tomarse de un pack LTX-2.5 MLX (p. ej. `dgrauet/ltx-2.5-mlx-q8`), lo que añade memoria y tamaño efectivo.
- Licencia comunitaria: `ltx-2.x-community-license` con restricciones; al emparejar con el text encoder Gemma de un pack LTX-2.5 aplican además los Terms of Use y la Prohibited Use Policy de Gemma.
- Rendimiento medido solo en Apple M5 Pro 64 GiB; no hay datos publicados en otras configuraciones de hardware.
- Sin datos de sesgos, tasas de alucinación visual o evaluación cualitativa sistemática más allá de las notas del autor.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es una release reciente (creada y actualizada el 2026-11-22).

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/LTX-2.5-Distilled-MLX-Mixed-Calibrated
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Release compañera Q6: https://huggingface.co/mlx-community/LTX-2.5-22B-Distilled-DiT-6bit
- Pack MLX Q8 de componentes no-DiT: https://huggingface.co/dgrauet/ltx-2.5-mlx-q8
- Paper referenciado en tags: arxiv:2601.03233
- Licencia: archivo `LICENSE` en el repositorio del modelo
