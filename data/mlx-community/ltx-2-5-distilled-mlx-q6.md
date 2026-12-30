# mlx-community/LTX-2.5-Distilled-MLX-Q6

## Resumen

LTX-2.5-Distilled-MLX-Q6 es una cuantizacion de 6 bits en MLX del transformer DiT destilado de 22B de Lightricks (LTX-2.5), preparada por la comunidad mlx-community para su ejecucion en Apple Silicon. Se distribuye como un unico archivo safetensors ("transformer-distilled.safetensors", 15,96 GB) pensado como sustituto directo del DiT original en un pack MLX de LTX-2.5 que incluya VAE, vocoder, upscalers, conector y el codificador de texto Gemma.

El modelo resuelve un problema practico de despliegue: el DiT completo en BF16 ocupa demasiado para flujos de trabajo en memoria unificada de Apple Silicon, y las cuantizaciones agresivas a 4 bits degradan de forma visible la coherencia temporal del video. Con `bits=6, group_size=64` en modo affine sobre las 1.632 capas lineales 2D del bloque transformer, la variante Q6 reduce 4,63 GB respecto a Q8 (un 22,5 %) manteniendo una paridad por semilla cercana a Q8 en caras, manos, iluminacion y geometria de fondo.

Es relevante ahora porque LTX-2.5 es una arquitectura de generacion conjunta de video y audio con modo destilado de pocos pasos, y esta cuantizacion permite ejecutarla en un portatil o equipos de escritorio Apple M-series con 29,45 GB de pico real medidos, sin swap ni clips silenciosos en el benchmark de 48 clips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (transformer de difusion) destilado, cuantizado en MLX |
| Parametros totales | 22B (transformer DiT, segun la denominacion del checkpoint base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo generativo de video/audio, no de texto) |
| Tipos de cuantizacion | 6-bit affine, `bits=6, group_size=64`; 1.632 lineares 2D `.weight` cuantizados, 7.355 tensores totales; fronteras, norms, AdaLN/timestep y proyecciones de salida en BF16 |
| Idiomas soportados | Ingles, aleman, espanol, frances, japones, coreano, chino, italiano y portugues (segun la model card del repo base) |
| Licencia | LTX-2.x Community License |
| Formato de pesos | safetensors (MLX), 15,96 GB, 7.355 tensores |
| Libreria | mlx (requiere `ltx-2-mlx` >= 0.19.0) |
| Pipeline | text-to-video (con soporte de image-to-video y audio-video) |
| Tamano del repo | 16,0 GB |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion de un unico componente: el transformer DiT destilado de `Lightricks/LTX-2.5` (revision `49b093a39c19`, archivo original `ltx-2.5-22b-distilled-transformer-bf16.safetensors`). La receta aplica cuantizacion affine de 6 bits con grupo de 64 a todas las capas lineales 2D `.weight` dentro de `transformer_blocks`, sin excepciones de empaquetado. Permanecen en BF16 los embeddings de frontera, las normas, las modulaciones AdaLN/timestep y las proyecciones de salida. El archivo resultante contiene 7.355 tensores y un `quantization_policy.json` con el mapa completo por tensor.

El modelo generativo base es un DiT de 22B en variante destilada, que permite inferencia con pocos pasos de denoising y sin necesidad de guia clasica; en la practica se usa con Negative-Aware Guidance (`--nag` y prompt negativo) para suprimir musica de fondo y artefactos. No se dispone de informacion detalada sobre el dataset de entrenamiento, el numero de tokens ni si hubo tecnicas de alineacion (RLHF/DPO, que tampoco son habituales en modelos de difusion de esta categoria). Si figura la referencia al articulo arXiv 2601.03233 en las etiquetas del repo.

## Capacidades

- Generacion de video texto-a-video (768x512x97 fotogramas a 24 fps en las pruebas documentadas).
- Image-to-video: soportado en el pipeline base (`image-to-video`, `image-to-audio-video`).
- Generacion conjunta de audio y video: el modelo produce pista de audio sincronizada, no solo frames (las metricas de paridad incluyen `Audio Cos` y `Audio RMSE`).
- Texto-a-audio-video y audio-video con el pack completo de LTX-2.5.
- Control de negativos mediante Negative-Aware Guidance: supresion fiable de musica u otros elementos no deseados.
- Decodificacion de alta fidelidad opcional con `--video-decoder diffusion`, que mejora la definicion en piel y tejidos.
- Prompts multilingues: la model card base declara ingles, aleman, espanol, frances, japones, coreano, chino, italiano y portugues.
- Entrada de latentes y embeddings de texto arbitrarios con posiciones RoPE, util para benchmarking reproducible por semilla.
- Flujo destilado de pocos pasos (`--distilled`) con prediccion en un forward por paso.

## Casos de uso

- Generacion de clips cortos en equipos Apple Silicon: con `--low-ram`, `--distilled` y 97 fotogramas a 24 fps, el modelo produce un video sincronizado con audio en torno a 74,69 s de media (5,557 s por paso de denoising) y 29,45 GB de pico MLX en M5 Pro de 64 GB. Apropiado para prototipado y edicion sin GPU dedicada.
- Efecto de postproduccion por lotes: el archivo Q6 reduce el peso en disco a 15,96 GB (frente a 20,59 GB del Q8), lo que facilita mantener varios packs y versiones en almacenamiento de maquina unica sin sacrificar coherencia temporal.
- Creacion de clips con audio ambiente: la pista de audio se genera de forma conjunta con el video; el uso de `--nag` con prompts negativos como "background music, soundtrack, piano, score" permite generar escenas con sonido ambiente natural en vez de musica.
- Retratos y planos de piel: con `--video-decoder diffusion` (416,1 s en 1280x704x97 con 2 tiles; 551,6 s en 1152x768x121 con 3 tiles, cero swap) se obtiene mas nitidez en caras, piel y tejidos, util para prototipos de contenido de personajes.
- Reproducibilidad e investigacion: comparar variantes de cuantizacion sobre latentes aleatorios fijos, embeddings de texto y semillas deterministas (2026, 7, 99) permite medir la perdida de fidelidad de cada cuantizacion por semilla frente a BF16.
- Integracion en herramientas creativas locales: al ser un archivo DiT de sustitucion directa, se puede montar sobre un pack LTX-2.5 MLX existente (`dgrauet/ltx-2.5-mlx-q8`) sin cambiar el resto del pipeline.
- Generacion de escenas con prompt negativo controlado: combinacion de prompts positivos neutros con terminos vetados permite evitar artefactos concretos (musica, piel plasticosa) sin reentrenar.

## Benchmarks y rendimiento

Paridad en una sola pasada del DiT frente a BF16 (latentes aleatorios fijos y embeddings de texto, sigma=0,72, semilla 2026, medidas en Apple M5 Pro 64 GiB, macOS 27.2.1, Python 3.13.18, mlx 0.32.2):

| Variante | Tamano DiT | Video Cos | Video RMSE | Audio Cos | Audio RMSE |
|---|---:|---:|---:|---:|---:|
| Q8 (affine g64) | 20,59 GB | 0,998559 | 0,05783 | 0,999828 | 0,01231 |
| MXFP8 (g32) | 20,02 GB | 0,988055 | 0,16601 | 0,997458 | 0,04764 |
| Mixed Calibrated | 13,20 GB | 0,895729 | 0,48357 | 0,990567 | 0,09083 |
| **Q6 (este repo)** | **15,96 GB** | **0,987388** | **0,17152** | **0,998246** | **0,03940** |
| MXFP4 (g32) | 10,74 GB | 0,876412 | 0,52283 | 0,964224 | 0,17626 |
| Q4 (affine g64) | 11,32 GB | 0,894526 | 0,49041 | 0,971729 | 0,15998 |

Promedio de video cosine sobre las semillas 2026, 7 y 99: 0,970 para Q6, 0,838 para Mixed Calibrated y 0,830 para Q4, segun la model card.

Benchmark extremo a extremo de 48 clips (6 escenarios x 2 semillas, 12 clips por variante):

| Variante | Tiempo medio total | Denoise medio | Segundos por paso | Pico MLX | Delta max swap | Clips silenciosos |
|---|---:|---:|---:|---:|---:|---:|
| Mixed Calibrated | 70,28 s | 57,38 s | 5,216 s | 29,45 GB | 0,0 MB | 0 |
| Q8 | 74,19 s | 60,88 s | 5,535 s | 29,45 GB | 0,0 MB | 0 |
| **Q6 (este repo)** | **74,69 s** | **61,12 s** | **5,557 s** | **29,45 GB** | **0,0 MB** | **0** |
| Q4 | 75,17 s | 61,32 s | 5,575 s | 29,45 GB | 0,0 MB | 0 |

No se han publicado resultados de benchmarks en la informacion disponible para metricas clasicas tipo MMLU, HumanEval o GSM8K; al tratarse de un modelo de difusion de video/audio, las magnitudes relevantes son coseno, RMSE y tiempos de inferencia, que si aparecen arriba.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 29,45 GB de pico MLX medidos en el benchmark de 48 clips con `--low-ram`, Q6 como DiT y el resto del pack en Q8; el archivo DiT solo ocupa 15,96 GB.
- Hardware de referencia: Apple M5 Pro con 64 GiB de memoria unificada; no hay datos de otras configuraciones Apple.
- Cabida en GPU de consumo: no es un destino para GPU NVIDIA/AMD; el formato MLX solo se ejecuta en Apple Silicon. Con 32 GiB de memoria unificada habria margen limitado, aunque no hay mediciones publicadas.
- Opciones de despliegue: `ltx-2-mlx` 0.19.0 o posterior; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI porque el checkpoint es MLX y es un DiT de difusion, no un modelo autoregresivo.
- Consumo de memoria anadido: la model card indica 29,45 GB de pico con swap 0,0 MB en los 12 clips por variante de cada escenario.
- Latencia y throughput: 5,557 s por paso de denoising en M5 Pro; 74,69 s de media total por clip; 162,5 s en 768x512x97 sin tiles, 416,1 s en 1280x704x97 con 2 tiles y 551,6 s en 1152x768x121 con 3 tiles usando `--video-decoder diffusion`.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Coseno video (semilla 2026) | Media por clip | Pico MLX | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| LTX-2.5 Q8 (affine g64) | 22B | 20,59 GB | 0,998559 | 74,19 s | 29,45 GB | LTX-2.x Community License | MLX, `dgrauet/ltx-2.5-mlx-q8` |
| **LTX-2.5 Q6 (este repo)** | **22B** | **15,96 GB** | **0,987388** | **74,69 s** | **29,45 GB** | **LTX-2.x Community License** | **MLX, mlx-community** |
| LTX-2.5 MXFP4-6bit-8bit Calibrated | 22B | 13,20 GB | 0,895729 | 70,28 s | 29,45 GB | LTX-2.x Community License | MLX, mlx-community |
| LTX-2.5 Q4 (affine g64) | 22B | 11,32 GB | 0,894526 | 75,17 s | 29,45 GB | LTX-2.x Community License | MLX, no disponible en la informacion dada |

Comparativa de modelos equivalentes en otros ecosistemas: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint solo contiene el DiT destilado: no es ejecutable por si solo. Necesita VAE, vocoder, upscalers, conector y el codificador de texto Gemma de un pack LTX-2.5 MLX, y funciona con `ltx-2-mlx` 0.19.0 o superior.
- La cuantizacion Q6 pierde algo de fidelidad frente a Q8: coseno de video 0,987388 frente a 0,998559 y RMSE 0,17152 frente a 0,05783 en la evalucion por semilla. En promedio de tres semillas el coseno baja a 0,970.
- La documentacion advierte de que el Q4 affine uniforme deriva visiblemente con las mismas semillas; no es una alternativa valida para escenas con caras o manos.
- Las semillas no son intercambiables entre variantes de cuantizacion: la paridad por semilla solo esta garantizada para Q6 y Q8; Mixed Calibrated tiene menor uno-a-uno aunque pueda ser mas rapido.
- Requiere comprobar el uso de `--nag --negative-prompt` en modo `--distilled`; escribir "no music" en el prompt positivo no sirve segun las notas del autor.
- La licencia es la LTX-2.x Community License, no una licencia permisiva abierta. Cuando se combina con el codificador de texto Gemma de un pack LTX-2.5, se aplican tambien los Terminos de Uso y la Politica de Uso Prohibido de Gemma.
- Los datos de rendimiento provienen de una unica plataforma (Apple M5 Pro, 64 GiB, macOS 27.2.1, Python 3.13.18, mlx 0.32.2); no hay mediciones publicadas en M4, M3, M2, M1 ni en configuraciones con menos de 64 GiB.
- No hay informacion sobre sesgos, composicion del dataset ni evaluacion de seguridad; no se puede asumir calidad uniforme en contenido sensible o idiomas distintos del ingles.
- La model card no detalla el numero de pasos, la duracion maxima de clip ni los limites de resolucion soportados por el DiT; la evidencia son los ejemplos probados (768x512x97, 1280x704x97 y 1152x768x121).
- El repositorio no tiene descargas ni likes registrados en el momento de redactar esta ficha; conviene verificar la vigencia del pack base de `dgrauet/ltx-2.5-mlx-q8` antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/LTX-2.5-Distilled-MLX-Q6
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Variante mixta calibrada (13,20 GB, MXFP4 + Q6 + Q8): https://huggingface.co/mlx-community/LTX-2.5-22B-Distilled-DiT-MXFP4-6bit-8bit-Calibrated
- Pack MLX de referencia con los componentes no-DiT: https://huggingface.co/dgrauet/ltx-2.5-mlx-q8
- Licencia: archivo `LICENSE` en el repositorio del modelo
- Articulo: arXiv 2601.03233 (referenciado en las etiquetas del repo; no hay URL directa en la informacion disponible)
