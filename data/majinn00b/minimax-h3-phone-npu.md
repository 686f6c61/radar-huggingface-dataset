# majinN00b/MiniMax-H3-Phone-NPU

## Resumen

MiniMax-H3-Phone-NPU es una conversión no oficial de los pesos de MiniMax H3 (generación conjunta de vídeo y audio) empaquetados y cuantizados para ejecutarse íntegramente en la NPU Qualcomm Hexagon de teléfonos Android Snapdragon, dentro de la aplicación Neuralnautica. El autor del repositorio es majinN00b y el modelo se construye a partir de MiniMaxAI/MiniMax-H3 (transformer DiT FL2VA de vídeo y audio, codificador de texto y visión Qwen3-VL de 32B, y VAEs de vídeo y audio) más el adaptador destilado de 2 pasos pi-H3 de Lakonik.

La relevancia de esta conversión radica en que lleva un modelo generativo de audio-vídeo de gran tamaño a inferencia 100 % offline en un smartphone, sin PC ni API en la nube. Los pesos están preempaquetados en el formato tiled de `ggml-hexagon` para `llama.cpp` b12898 y en ncnn para el decodificador de audio, con dos tamaños de descarga (Q8_0 de 53,1 GB y Q5_0 de 45,9 GB) y un paquete opcional de referencias Ref2VA de 14,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT de vídeo-audio (MiniMax H3 FL2VA / Ref2VA) con codificador de texto y visión Qwen3-VL 32B, VAE de vídeo y VAE de audio |
| Parametros totales | No disponible de forma agregada; el codificador Qwen3-VL es de 32B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (8 bits), Q5_0 (5 bits); torre de visión y codificador 2D en FP16 |
| Idiomas soportados | No disponible |
| Licencia | MiniMax H3 Community License (`other`) |
| Formato de pesos | Pesos preempaquetados para `ggml-hexagon` (`llama.cpp` b12898) y ncnn; no compatible con safetensors estándar ni GGUF genérico |
| Tamano del repositorio | 80,8 GB |
| Resoluciones soportadas | 512×288, 288×512, 640×352, 352×640 |
| Duracion maxima | 5,2 s (124 fotogramas a 24 fps) |

## Arquitectura y entrenamiento

La conversión combina el transformer DiT FL2VA de MiniMax H3 para generación conjunta de vídeo y audio con el adaptador destilado pi-H3 (2 pasos) para texto-a-vídeo rápido y condicionamiento por primer/último fotograma. Opcionalmente se incluye el pack Ref2VA más Minimax-H3-Turbo (adaptador de 4 pasos) para generación con imágenes de referencia. El codificador de texto y visión es Qwen3-VL de 32B en 8 bits, acompañado de una torre de visión FP16 y un codificador 2D VAE FP16 para condicionamiento por fotogramas.

Los bloques del transformer están preempaquetados en el layout de memoria tiled de `ggml-hexagon` para `llama.cpp` b12898 y el motor NPU nativo de Neuralnautica. El decodificador de audio se distribuye en formato ncnn. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada; estos datos corresponden al modelo original MiniMax H3, no a esta conversión.

## Capacidades

- Generación conjunta de vídeo y audio sincronizado (voz, efectos de sonido, ambiente) completamente offline en un teléfono Snapdragon.
- Texto-a-vídeo con audio (T2V) en 2 pasadas de NPU mediante pi-H3.
- Imagen-a-vídeo (I2V) con fotograma inicial, final o ambos, usando la torre de visión Qwen3-VL y el codificador 2D VAE en el dispositivo.
- Continuación desde el último fotograma para encadenar escenas multi-plano.
- Imágenes de referencia (Ref2VA, pack opcional de 14,3 GB): hasta 3 imágenes de sujeto o escena (`<Picture 1>`–`<Picture 3>`) en 4 pasadas.
- Películas multi-plano: integración con el planificador de películas Gemma 4 E2B en el dispositivo para generar y unir 2–6 planos con audio AAC sincronizado.
- Resoluciones de 512×288, 288×512, 640×352 y 352×640 hasta 5,2 segundos (124 fotogramas a 24 fps).
- No se indica soporte de tool calling, agentes ni capacidades multilingües explícitas.

## Casos de uso

- Generación de clips cortos en el propio teléfono sin conexión: el modelo produce vídeo de hasta 5,2 s con audio sincronizado en resoluciones de 512×288 a 640×352, útil para creadores que necesitan borradores rápidos en movilidad sin depender de la nube.
- Creación de vídeos con primer y último fotograma: usando la torre de visión Qwen3-VL y el codificador 2D VAE, se puede interpolar una transición entre dos imágenes fijas, adecuado para animar fotos o generar transiciones en edición móvil.
- Películas multi-plano encadenadas: la continuación desde el último fotograma y el planificador Gemma 4 E2B permiten unir 2–6 planos con audio AAC sincronizado, útil para narrativas cortas generadas íntegramente en el dispositivo.
- Generación con imágenes de referencia de sujeto: el pack Ref2VA admite hasta 3 imágenes de referencia (`<Picture 1>`–`<Picture 3>`) para mantener la consistencia de un personaje o escena entre planos, aplicable a prototipado de storyboards.
- Demostraciones offline en dispositivos sin conectividad: al ejecutarse 100 % en la NPU Hexagon sin PC ni API, es adecuado para entornos aislados, pruebas de campo o escenarios de privacidad donde no se pueden enviar datos a servicios externos.
- Investigación sobre inferencia de modelos generativos en NPU móvil: el repositorio sirve como referencia para estudiar el empaquetado tiled de `ggml-hexagon`, la cuantización Q5_0/Q8_0 y el reparto de memoria en NPUs Hexagon de distintas generaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Sí se incluyen mediciones de rendimiento en dispositivos reales:

| Dispositivo | SoC / NPU | RAM | Resultado medido |
|---|---|---|---|
| Motorola Razr Fold | Snapdragon SM8845 (`v81`) | 16 GB | Clip de 5,2 s en frío: ~3,7 min (512×288), ~5,3 min (640×352); Ref2VA con 3 referencias ~5,8 min; 43/43 ejecuciones repetibles verificadas |
| Samsung Galaxy S24 Ultra | Snapdragon 8 Gen 3, SM8650 (`v75`) | 12 GB | Autotest NPU 15,5 TFLOP/s; clip 5,2 s en 5 bits a 512×288 con sonido en ~12 min cargando (~7,5 min en pausas térmicas) |
| Snapdragon 8 Gen 2 / 8 Elite / posteriores | `v73`, `v79`, `v85` | 12–16 GB+ | No probado; bibliotecas NPU incluidas, requiere superar el autotest NPU de la app |

## Requisitos de hardware

- NPU Qualcomm Hexagon exclusivamente: teléfono Android de 64 bits con Snapdragon y Android 13 o superior. No funciona en Google Tensor (Pixel), Exynos, MediaTek ni Apple silicon.
- RAM: ~6,5 GB libres durante la generación; dispositivos probados con 12 GB y 16 GB.
- Almacenamiento: 46–68 GB libres según el pack descargado (Q8_0 53,1 GB, Q5_0 45,9 GB, pack Ref2VA opcional +14,3 GB).
- Límite de memoria de la NPU: ~3,35 GB de `max_vmem`, lo que restringe la resolución máxima expuesta en la app a 640×352.
- Despliegue: únicamente mediante la app Neuralnautica, que descarga los pesos por Wi-Fi y verifica el SHA-256 de cada archivo. No es compatible con vLLM, llama.cpp estándar, TGI, Ollama, ComfyUI ni Diffusers.
- Latencia medida: ~3,7 min para un clip de 5,2 s a 512×288 en un Razr Fold; ~12 min en un Galaxy S24 Ultra con 5 bits. La decodificación VAE en el dispositivo consume actualmente ~30–35 % del tiempo del clip.
- Limitación térmica: los teléfonos con límites térmicos ajustados pausan entre bloques para enfriarse en lugar de fallar.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la misma categoría (generación de vídeo-audio en NPU móvil) en la información disponible.

## Limitaciones y advertencias

- Solo funciona en NPU Qualcomm Hexagon de teléfonos Snapdragon Android 13+; no es compatible con Tensor, Exynos, MediaTek ni Apple silicon.
- No son pesos de propósito general para PC ni ComfyUI: las matrices del transformer están preempaquetadas en el layout tiled de `ggml-hexagon` b12898 y del motor NPU de Neuralnautica.
- No admite carga de LoRA ni combinar Ref2VA con fotogramas inicial/final en el mismo plano.
- Resolución máxima expuesta en la app limitada a 640×352 por el límite de ~3,35 GB de `max_vmem` de la NPU; resoluciones de 832×480 o superiores se probaron por CLI pero no están disponibles en la interfaz.
- Requiere ~6,5 GB de RAM libre y 46–68 GB de almacenamiento; el rendimiento puede degradarse por estrangulamiento térmico.
- Generaciones Hexagon `v73`, `v79` y `v85` no probadas en hardware físico; solo `v81` y `v75` verificadas.
- En el Galaxy S24 Ultra se observó variación en las huellas de la pasada 1 entre ejecuciones idénticas, aunque los clips se renderizaron correctamente.
- Licencia MiniMax H3 Community License: es necesario revisar sus restricciones para uso comercial antes de desplegar en producción.
- Conversión no oficial, sin afiliación ni respaldo de MiniMax, Lakonik, lightx2v ni Qualcomm.
- Riesgo de alucinación y sesgos: no se dispone de información específica en la documentación proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/majinN00b/MiniMax-H3-Phone-NPU
- Repositorio Neuralnautica en GitHub: https://github.com/MajinN00b/Neuralnautica
- Modelo base MiniMaxAI/MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base Lakonik/pi-H3: https://huggingface.co/Lakonik/pi-H3
