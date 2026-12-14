# mlx-community/LTX-2.5-Distilled-MLX-Q6

## Resumen

LTX-2.5-Distilled-MLX-Q6 es una cuantización de 6 bits en formato affine (bits=6, group_size=64) del DiT destilado de 22B de parámetros de Lightricks/LTX-2.5, preparada por mlx-community para su ejecución con la librería MLX en Apple Silicon. El modelo base es un transformer de difusión (DiT) orientado a generación de vídeo con audio sincronizado a partir de texto o imagen, en su variante destilada (menos pasos de denoising que la versión completa).

El repositorio contiene únicamente el fichero `transformer-distilled.safetensors` (15,96 GB, 7.355 tensores), pensado como reemplazo directo dentro de un pack MLX de LTX-2.5 que incluya VAE, vocoder, upscalers, connector y el codificador de texto Gemma. La cuantización reduce un 22,5% el tamaño frente a la versión Q8 (20,59 GB) manteniendo una paridad visual y de audio muy alta con BF16 (coseno de vídeo 0,9868 y coseno de audio 0,9967 en una pasada única del DiT), lo que lo convierte en una opción equilibrada para equipos Apple con memoria unificada de 64 GB o superior.

Su relevancia radica en que permite ejecutar localmente un modelo de generación de vídeo-audio de 22B en hardware de consumo Apple, con tiempos de generación de alrededor de 75 segundos por clip en un M5 Pro de 64 GB y sin swap de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) destilado, cuantizado en MLX |
| Parametros totales | 22B (modelo base); fichero DiT cuantizado de 15,96 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine (bits=6, group_size=64); capas boundary, norms, AdaLN y proyecciones de salida en BF16 |
| Idiomas soportados | en, de, es, fr, ja, ko, zh, it, pt |
| Licencia | ltx-2.x-community-license (other) |
| Formato de pesos | safetensors (MLX, 7.355 tensores) |
| Pipeline | text-to-video (también image-to-video, text-to-audio-video, image-to-audio-video) |
| Libreria | mlx |
| Tamano del repo | 16,0 GB |
| Modelo base | Lightricks/LTX-2.5 |

## Arquitectura y entrenamiento

El componente cuantizado es el transformer de difusión (DiT) destilado de LTX-2.5, con 1.632 capas lineales 2D `.weight` dentro de `transformer_blocks` cuantizadas a 6 bits en modo affine con grupo de 64. Se mantienen en BF16 los embeddings de frontera, las normas, las modulaciones AdaLN/timestep y las proyecciones de salida. El resultado son 7.355 tensores y 15,958 GB, con un mapa por tensor en `quantization_policy.json`.

La variante destilada reduce el número de pasos de denoising respecto al modelo completo, lo que acelera la inferencia a costa de requerir el modo `--distilled` en `ltx-2-mlx`. El modelo genera vídeo y audio de forma conjunta (text-to-audio-video e image-to-audio-video), e incluye soporte de negative prompting con NAG (negative-aware guidance) para suprimir audio no deseado. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) e imagen (image-to-video).
- Generación conjunta de vídeo y audio (text-to-audio-video, image-to-audio-video).
- Modo destilado con menos pasos de denoising.
- Negative prompting con NAG para controlar audio de fondo no deseado.
- Decodificador de vídeo opcional en modo diffusion para mayor nitidez en piel y tejidos.
- Multilingüe en prompts: en, de, es, fr, ja, ko, zh, it, pt.
- Resoluciones y duraciones configurables (por ejemplo 768x512x97 frames a 24 fps, 1280x704x97 con 2 tiles, 1152x768x121 con 3 tiles).
- Soporte de tiles para resoluciones altas.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.

## Casos de uso

- Generación de clips publicitarios cortos en local: con 97 frames a 24 fps (unos 4 segundos) y resolución 768x512, el modelo produce vídeo con audio sincronizado en torno a 75 segundos por clip en un M5 Pro de 64 GB, adecuado para prototipado rápido de piezas sin depender de la nube.
- Creación de vídeo a partir de una imagen fija (image-to-video): útil para animar fotografías de producto, retratos o ilustraciones con audio ambiental generado, manteniendo coherencia de geometría y luz entre frames.
- Doblaje y audio ambiental automático: el pipeline text-to-audio-video permite generar bandas sonoras y room tone junto al vídeo, y el uso de `--nag --negative-prompt` suprime música de fondo no deseada de forma más fiable que escribir "no music" en el prompt positivo.
- Prototipado de escenas para cine o animación: la paridad con Q8 en caras, manos, iluminación y geometría de fondo permite usar Q6 como checkpoint de trabajo en Apple Silicon antes de renderizar en BF16 en un clúster.
- Generación multilingüe de contenido: al aceptar prompts en nueve idiomas, se pueden producir clips con descripciones en español, alemán, francés, japonés, coreano, chino, italiano o portugués sin traducir al inglés.
- Evaluación de modelos de vídeo en investigación: el repositorio incluye benchmarks de paridad (coseno y RMSE de vídeo y audio) frente a BF16, Q8, MXFP8, MXFP4 y Q4, lo que facilita reproducir comparativas de cuantización en hardware Apple.
- Integración en pipelines de postproducción con tiles: para resoluciones altas (1280x704 o 1152x768) se usa decodificación por tiles, con tiempos de 416 s y 552 s respectivamente, adecuado para renderizado por lotes en estaciones de trabajo Mac.

## Benchmarks y rendimiento

Paridad de una pasada del DiT frente a BF16 (medido en Apple M5 Pro, 64 GiB de RAM unificada, macOS 27.2.1, Python 3.13.18, mlx 0.32.2):

| Variante | Tamano DiT | Video Cos | Video RMSE | Audio Cos | Audio RMSE |
|---|---:|---:|---:|---:|---:|
| Q8 (affine g64) | 20,59 GB | 0,999805 | 0,02390 | 0,999681 | 0,01574 |
| MXFP8 (g32) | 20,02 GB | 0,992870 | 0,14793 | 0,994663 | 0,06530 |
| Mixed Calibrated | 13,20 GB | 0,987724 | 0,21676 | 0,989421 | 0,09092 |
| Q6 (este repo) | 15,96 GB | 0,986826 | 0,20015 | 0,996734 | 0,05065 |
| MXFP4 (g32) | 10,74 GB | 0,984554 | 0,21650 | 0,970633 | 0,15176 |
| Q4 (affine g64) | 11,32 GB | 0,816431 | 0,71769 | 0,968157 | 0,15504 |

Benchmark end-to-end de 48 clips (6 escenarios x 2 semillas, 12 clips por variante):

| Variante | Avg Wall | Avg Denoise | Sec/Step | Peak MLX | Max Swap Delta | Silent Clips |
|---|---:|---:|---:|---:|---:|---:|
| Mixed Calibrated | 70,28 s | 57,38 s | 5,216 s | 29,45 GB | 0,0 MB | 0 |
| Q8 | 74,19 s | 60,88 s | 5,535 s | 29,45 GB | 0,0 MB | 0 |
| Q6 (este repo) | 74,69 s | 61,12 s | 5,557 s | 29,45 GB | 0,0 MB | 0 |
| Q4 | 75,17 s | 61,32 s | 5,575 s | 29,45 GB | 0,0 MB | 0 |

Tiempos de decodificación con `--video-decoder diffusion` verificados con 0,0 MB de swap: 162,5 s para 768x512x97 sin tiles, 416,1 s para 1280x704x97 con 2 tiles y 551,6 s para 1152x768x121 con 3 tiles.

## Requisitos de hardware

- VRAM/RAM unificada estimada: pico de 29,45 GB en MLX durante la generación end-to-end; el fichero DiT ocupa 15,96 GB, más VAE, vocoder, upscalers, connector y el codificador de texto Gemma del pack.
- Hardware de referencia: Apple M5 Pro con 64 GiB de RAM unificada; no se han publicado medidas en otros chips.
- Cabe en Apple Silicon de gama alta (M-series con 64 GB o más de memoria unificada); no está pensado para GPU NVIDIA ni consumer GPU x86.
- Opciones de despliegue: `ltx-2-mlx` con soporte nativo de cuantización de 6 bits y por capa; requiere un pack MLX de LTX-2.5 (por ejemplo `dgrauet/ltx-2.5-mlx-q8`) para el resto de componentes.
- Latencia y throughput: alrededor de 74,69 s por clip de media en el benchmark de 48 clips (5,557 s por paso de denoising) en M5 Pro de 64 GB.
- Modo `--low-ram` disponible en el comando de generación.

## Comparativa con modelos similares

| Variante | Tamano DiT | Video Cos | Audio Cos | Avg Wall | Notas |
|---|---:|---:|---:|---:|---|
| Q8 (affine g64) | 20,59 GB | 0,999805 | 0,999681 | 74,19 s | Máxima fidelidad; 22,5% más grande que Q6 |
| Mixed Calibrated | 13,20 GB | 0,987724 | 0,989421 | 70,28 s | Más pequeño y rápido; menor paridad seed-a-seed con Q8 |
| Q6 (este repo) | 15,96 GB | 0,986826 | 0,996734 | 74,69 s | Equilibrio entre tamaño, paridad visual y audio |
| MXFP4 (g32) | 10,74 GB | 0,984554 | 0,970633 | no disponible | El más pequeño; audio más degradado |
| Q4 (affine g64) | 11,32 GB | 0,816431 | 0,968157 | 75,17 s | Deriva visual visible en las mismas semillas |

No se dispone de comparativas con modelos de vídeo de otros fabricantes (por ejemplo, familias de vídeo de OpenAI, Google o Runway) en la información proporcionada.

## Limitaciones y advertencias

- La licencia `ltx-2.x-community-license` (other) impone restricciones que deben revisarse antes de uso comercial; al combinarse con el codificador de texto Gemma de un pack LTX-2.5 se aplican también los términos de uso y la política de uso prohibido de Gemma.
- Es un fichero DiT aislado: no funciona por sí solo, requiere VAE, vocoder, upscalers, connector y codificador de texto de un pack LTX-2.5 compatible.
- Requiere `ltx-2-mlx` con soporte nativo de cuantización de 6 bits y por capa; versiones anteriores pueden no cargar el checkpoint.
- La cuantización Q4 uniforme muestra deriva visual clara (coseno 0,8164 frente a 0,9868 de Q6); no se recomienda Q4 si se busca paridad con Q8.
- Las medidas de rendimiento proceden únicamente de un M5 Pro de 64 GB; el comportamiento en otros chips Apple o con menos memoria no está documentado.
- El modelo es de generación de vídeo y audio, no de texto; no tiene tool calling, agentes ni razonamiento multi-paso.
- Riesgo de artefactos en caras, manos y texto en escenas complejas, aunque Q6 mantiene paridad alta con Q8; se recomienda revisar clips antes de uso en producción.
- No se han publicado datos sobre sesgos, composición del dataset de entrenamiento ni número de tokens; no es posible evaluar sesgos conocidos con la información disponible.
- El modo destilado reduce pasos de denoising, lo que puede limitar la calidad máxima alcanzable frente a la variante no destilada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/LTX-2.5-Distilled-MLX-Q6
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Variante Mixed Calibrated: https://huggingface.co/mlx-community/LTX-2.5-22B-Distilled-DiT-MXFP4-6bit-8bit-Calibrated
- Pack MLX de referencia (componentes no DiT): https://huggingface.co/dgrauet/ltx-2.5-mlx-q8
- Paper referenciado en tags: arxiv:2601.03233 (no se proporciona URL directa en la información disponible)
- Licencia: fichero `LICENSE` dentro del repositorio
