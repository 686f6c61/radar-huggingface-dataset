# MR-kartoshki/AniRes-v1

## Resumen

AniRes v1 es un modelo de superresolución (upscaling) especializado en anime y animación 2D, desarrollado por MR-kartoshki. Proporciona pesos preentrenados en tres escalas (2x, 3x y 4x) orientados a obtener 2160p en tiempo real sobre GPU NVIDIA RTX, con tamaños de fichero extremadamente reducidos (entre 297 KB y 641 KB según formato y escala). Se distribuye en dos formatos: `.asr` (FP16 nativo para un motor C++20/CUDA propio) y `.safetensors` (FP32 para PyTorch y el ecosistema habitual).

El modelo resuelve la restauración y ampliación de vídeo de animación 2D, cel animation y line-art limpio, con degradaciones realistas como compresión H.264/HEVC/AV1, blur y ruido. Su relevancia inmediata radica en combinar una arquitectura convolucional muy ligera con rendimiento verificado en hardware consumer: en una RTX 3060 Ti alcanza 63,39 FPS de inferencia en 1080p→4K (escala 2x) y hasta 197,33 FPS en 540p→4K (escala 4x).

La arquitectura es una red convolucional con backbone residual y cabeza PixelShuffle específica por escala. La publicación incluye métricas de PSNR, Y-SSIM y estabilidad temporal frente a alternativas como RealESR-AnimeVideo-v3 y RealESRGAN-plus-anime-x4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN convolucional: stem 3x3 (3→32 + ReLU), 5 bloques residuales (3 convoluciones 3x3 plegadas + gate residual 1x1 tanh) y cabeza PixelShuffle específica por escala con convolución 3x3 agrupada con salto nearest |
| Parametros totales | No disponibles de forma explícita; el tamaño de los pesos es de 297.032 B (2x ASR FP16) a 641.064 B (4x safetensors FP32), lo que implica del orden de cientos de miles de parámetros según el cálculo indirecto, aunque no se publica el recuento exacto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16 (formato `.asr` nativo) y FP32 (`.safetensors`); opción FP8 experimental en el motor (`--precision fp8` en Ada y Blackwell consumer) |
| Idiomas soportados | No aplica (procesamiento de imagen) |
| Licencia | MIT |
| Formato de pesos | `.asr` (ASR1 nativo, FP16) y `.safetensors` (FP32) |

## Arquitectura y entrenamiento

La red es una CNN compacta con un stem convolucional 3x3 que proyecta de 3 a 32 canales con activación ReLU, seguido de cinco bloques residuales compuestos por tres convoluciones 3x3 plegadas y una compuerta residual 1x1 con activación tanh. La cabeza de salida es un PixelShuffle específico por escala acompañado de una convolución 3x3 agrupada con salto de tipo nearest. Las convoluciones participan de técnicas de plegado (folded weights) pensadas para el motor CUDA nativo, y los metadatos de los `.safetensors` incluyen `architecture`, `version`, `format`, `scale`, `width`, `blocks`, `gate`, `step`, `dtype` y `license`.

El entrenamiento utilizó 12.250 fotogramas de anime curados (2.000 secuencias temporales, aisladas por título) más 72.412 ilustraciones 2D únicas de 33.970 artistas distintos, con particiones disjoint por artista. Se aplicaron degradaciones online aleatorias de resize, blur, ruido y roundtrip de códecs H.264/HEVC/AV1 intra-only. No se redistribuye material con copyright. Los ficheros publicados incluyen un `step` de entrenamiento (178.000 para 2x, 168.000 para 3x y 188.000 para 4x), lo que indica checkpoints intermedios en lugar de pasos finales de convergencia.

## Capacidades

- Superresolución de imagen y vídeo en escalas 2x, 3x y 4x (hasta 2160p).
- Restauración de animación 2D, cel animation y line-art con degradaciones de compresión, blur y ruido.
- Procesado de secuencias temporales con baja deriva entre fotogramas (Static Temp MAE de 0,00437 en 2x).
- Inferencia FP16 y FP8 experimental en el motor C++20/CUDA propio.
- Integración en PyTorch mediante la librería `anires`.
- Decodificación y codificación end-to-end con `hevc_nvenc` a través de la CLI (`anires upscale`).
- No incluye capacidades de generación de texto, visión semántica, tool calling ni agentes; es exclusivamente un modelo de superresolución.

## Casos de uso

- Reescalado de catálogo de anime a 4K: convertir episodios 1080p a 2160p con inferencia 2x a 63,39 FPS en RTX 3060 Ti, flujo adecuado para remasterizaciones no destructivas.
- Restauración de material con compresión previa: los datos de entrenamiento incluyen roundtrips H.264/HEVC/AV1, por lo que el modelo revierte artefactos de códecs en vídeo de animación.
- Upscaling de archivo 720p a 4K: la variante 3x procesa 1280x720→3840x2160 a 123,74 FPS de inferencia y unos 86,6 FPS end-to-end con NVENC.
- Upescalado de clips 540p a 4K: la variante 4x alcanza 197,33 FPS de inferencia y ~91,4 FPS end-to-end con `p4 bf=3 cq=23`, útil para material source de baja resolución.
- Pipeline de restauración en producción con el motor CUDA nativo: `anires upscale --model anires-v1-2x.asr input.mkv output.mkv` permite integrar el modelo en flujos de codificación con hevc_nvenc sin salir del ecosistema C++20/CUDA.
- Integración en scripts de Python: mediante `AniRes.from_safetensors` en CUDA se puede incrustar el modelo en pipelines de preprocesado de imagen o generación de assets para animación.
- Procesado de ilustraciones 2D: el modelo se entrenó con 72.412 ilustraciones, lo que lo hace aplicable a assets estáticos de fan-art, manga coloreado o portadas.

## Benchmarks y rendimiento

Evaluado sobre 65 secuencias temporales congeladas de 3 fotogramas de anime a frame completo y 708–727 parches texturizados de validación (excluyendo parches planos con `std < 0,255` en el interior).

| Escala | Modelo | Full-frame RGB PSNR | Full-frame Y-SSIM | Static Temp MAE | Val Patches RGB PSNR |
|---|---|---:|---:|---:|---:|
| 2x | RealESR-AnimeVideo-v3 | 32,50 dB | 0,9089 | 0,00499 | 31,35 dB |
| 2x | **AniRes v1 2x** | **35,79 dB** | **0,9191** | **0,00437** | **33,53 dB** |
| 3x | Bicubic | 31,29 dB | 0,8827 | 0,00561 | 29,87 dB |
| 3x | **AniRes v1 3x** | **32,64 dB** | **0,8939** | **0,00531** | **31,30 dB** |
| 4x | RealESRGAN-plus-anime-x4 | 28,20 dB | 0,8516 | 0,00532 | 27,09 dB |
| 4x | **AniRes v1 4x** | **31,96 dB** | **0,8930** | **0,00487** | **29,57 dB** |

Rendimiento verificado en RTX 3060 Ti (`sm_86`):

| Escala | Resolución | Inferencia (mediana 120f) | End-to-end (`hevc_nvenc p4 bf=3 cq=23`) |
|---|---|---:|---:|
| 2x | 1920x1080 → 3840x2160 | 15,77 ms (63,39 FPS) | 58,44–59,40 FPS |
| 3x | 1280x720 → 3840x2160 | 8,08 ms (123,74 FPS) | ~86,6 FPS (limitado por NVENC) |
| 4x | 960x540 → 3840x2160 | 5,07 ms (197,33 FPS) | ~91,4 FPS (`p3 bf=0`: ~157,9 FPS) |

Los objetivos de compilación para Turing (`sm_75`), Ampere A100 (`sm_80`), Ada (`sm_89`) y Blackwell (`sm_100`/`sm_120`) están verificados con `ptxas`/SASS pero no medidos en silicio físico.

## Requisitos de hardware

- VRAM: no disponible de forma explícita; los pesos de 297–641 KB hacen que el modelo quepa holgadamente en cualquier GPU CUDA. El cuello de botella es el cómputo de la convolución sobre frames 4K, no la memoria.
- GPU recomendadas: NVIDIA RTX con soporte CUDA; RTX 3060 Ti (`sm_86`) es el hardware verificado en benchmarks. Objetivos de compilación adicionales: `sm_75`, `sm_80`, `sm_89`, `sm_100`, `sm_120`.
- Cabe en cualquier GPU consumer NVIDIA con soporte CUDA y en Tensor Cores; no se han publicado requisitos mínimos ni pruebas en GPUs sin Tensor Cores.
- Despliegue: motor C++20/CUDA nativo (`.asr`) con CLI `anires upscale`, o PyTorch mediante la librería `anires` con `.safetensors`. No hay soporte documentado para vLLM, llama.cpp u Ollama (no aplican a este tipo de modelo).
- Latencia y throughput: ver tabla de benchmarks arriba; end-to-end limitado por NVENC en 3x y 4x.

## Comparativa con modelos similares

| Aspecto | AniRes v1 (2x/4x) | RealESR-AnimeVideo-v3 (2x) | RealESRGAN-plus-anime-x4 (4x) |
|---|---|---|---|
| Parametros | No publicados; pesos 297–641 KB | No disponible | No disponible |
| Escalas | 2x, 3x, 4x | 2x | 4x |
| Full-frame RGB PSNR | 35,79 dB (2x), 31,96 dB (4x) | 32,50 dB (2x) | 28,20 dB (4x) |
| Full-frame Y-SSIM | 0,9191 (2x), 0,8930 (4x) | 0,9089 (2x) | 0,8516 (4x) |
| Static Temp MAE | 0,00437 (2x), 0,00487 (4x) | 0,00499 (2x) | 0,00532 (4x) |
| Licencia | MIT | No disponible en la información | No disponible en la información |
| Formato | `.asr` (FP16) y `.safetensors` (FP32) | No disponible | No disponible |
| Disponibilidad | Hugging Face + GitHub | No disponible en la información | No disponible en la información |

## Limitaciones y advertencias

- Sesgos: el modelo se ha entrenado con anime y animación 2D; no está diseñado para imagen fotorrealista ni vídeo live-action, y puede producir artefactos fuera de dominio.
- No está pensado para denoising extremo de macrobloques de compresión severa.
- Riesgo de alucinación: como todo modelo de superresolución, inventa detalle plausible donde no hay información real; los datos de PSNR indican una reconstrucción fiel en el conjunto de validación, pero no hay garantía en materiales atípicos.
- La precisión por defecto del motor es FP16; la opción FP8 en Ada/Blackwell consumer degrada la calidad (39,40 dB frente a FP16 en simulación) y es un espacio experimental.
- Los benchmarks en Turing, A100, Ada y Blackwell no están verificados en hardware real; solo se ha validado compilación (`ptxas`/SASS).
- Los pesos publicados corresponden a checkpoints con `step` 168.000–188.000, no a pasos finales; puede haber margen de mejora no incluido.
- Los pesos `.safetensors` están en FP32 (598–641 KB); para inferencia en producción conviene convertir a FP16 o usar el `.asr` nativo.
- Licencia MIT permite uso comercial; los activos visuales de comparación derivan de *Sol Levante* (CC-BY-4.0, Netflix & Production I.G) y requieren atribución si se redistribuyen.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin comunidad ni soporte documentado más allá del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/MR-kartoshki/AniRes-v1
- Código fuente y motores (C++20/CUDA): https://github.com/MR-kartoshki/AniRes
- Release v1.0.0: https://github.com/MR-kartoshki/AniRes/releases/tag/v1.0.0
- Documentación de datos de entrenamiento: https://github.com/MR-kartoshki/AniRes/blob/main/docs/TRAINING_DATA.md
- Sol Levante (Netflix & Production I.G, CC-BY-4.0): https://creativecommons.org/licenses/by/4.0/
