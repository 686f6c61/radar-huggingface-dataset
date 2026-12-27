# mycode002/Prism-K2-Pro-600K

## Resumen

Prism K2 Pro-600k (nombre interno `PRSN v6`) es un modelo de superresolucion neuronal en tiempo real desarrollado por el proyecto Project ChromaOS para su pipeline PRISM (`VK_CHROMA_prism`) sobre GPU Qualcomm Adreno 830 y GPUs de computo Vulkan. No es un modelo de lenguaje: es un decodificador de imagen que reconstruye texels de alta resolucion a partir de entradas de baja resolucion en factores de 1,5× a 2,25×, orientado a videojuegos AAA con follaje 3D denso y texto de HUD en CJK e ingles.

La arquitectura es el PRISM K2 True 2×2 Sub-Pixel HR Residual Decoder, con 19 capas, 593.276 parametros y 1,13 MB en FP16. Predice cuatro residuales de subpixel HR independientes por cada texel LR, que se decodifican en la fase HR exacta `(fx, fy)` dentro del shader `prism_tsr_sr.comp` con solo tres lecturas de textura. Se ha destilado a partir de un profesor de 2,03M de parametros (`K2-Ultra-2.0M`) con perdida perceptual LPIPS y datos sinteticos de HUD CJK/EN y minimapas.

Su relevancia reside en el compromiso entre fidelidad y coste: con 1,13 MB de pesos y unos 5-15 ms por fotograma en Adreno 830, supera al profesor de 2,03M en el factor 1,5× y mejora la linea base Catmull-Rom5 entre +0,55 y +1,57 dB de PSNR en juegos no vistos durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PRISM K2 True 2×2 Sub-Pixel HR Residual Decoder (`PRSN v6`), 19 capas, con bloques de refinamiento residual a resolucion completa y multiescala (`enc0_r`, `enc1_r`, `enc2_r`, `up1_r`, `up0_r`) |
| Parametros totales | 593.276 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16 (unico formato publicado) |
| Idiomas soportados | no disponible como modelo de lenguaje; el entrenamiento incluye texto sintetico de HUD en CJK e ingles |
| Licencia | GNU General Public License v3.0 (`GPL-3.0-or-later`) |
| Formato de pesos | Binario FP16 (`prism_k2_pro_600k_fp16.bin`); el repositorio de Hugging Face figura con 0,0 GB y sin ficheros de pesos publicados en la informacion disponible |

Canales internos declarados: `24 / 40 / 64 / 96 / 96 / 12` en FP16, con salida de 12 canales (4 residuales HR de 3 canales cada uno).

## Arquitectura y entrenamiento

El modelo implementa un decodificador de subpixel 2×2 que, por cada texel de la imagen de baja resolucion, predice cuatro residuales independientes de alta resolucion. El shader `prism_tsr_sr.comp` decodifica esos residuales en la fase HR exacta `(fx, fy)` del píxel de salida, de modo que la reconstruccion se realiza con tres lecturas de textura por muestra, un coste muy bajo para un shader de postproceso. La red combina un tronco de extraccion con bloques de refinamiento residual tanto a resolucion completa como multiescala, lo que permite corregir detalle fino (follaje, texturas) sin perder coherencia global.

El entrenamiento parte de un profesor de 2,03M de parametros (`K2-Ultra-2.0M`) mediante destilacion, con perdida perceptual LPIPS ademas de la perdida de reconstruccion. El conjunto de datos incluye capturas de juegos AAA y datos sinteticos de HUD CJK/EN y minimapas, lo que explica el salto de calidad en texto de interfaz. La evaluacion se realizo estrictamente zero-shot sobre ocho juegos AAA no vistos durante el entrenamiento (Cyberpunk 2077, Black Myth: Wukong, Red Dead Redemption 2, Elden Ring, Ghost of Tsushima, Forza Horizon 5, Kingdom Come: Deliverance II y Resident Evil 4).

## Capacidades

- Superresolucion de imagen en tiempo real con factores de 1,5×, 2,0× y 2,25×.
- Prediccion de subpixel 2×2 con 12 canales de salida y decodificacion en fase HR exacta.
- Refinamiento residual a resolucion completa y multiescala para detalle fino (follaje 3D, texturas).
- Reconstruccion de texto de interfaz en CJK e ingles (HUD y minimapas).
- Generalizacion zero-shot a juegos no incluidos en el entrenamiento.
- Integracion como shader de computo Vulkan en el pipeline temporal de superresolucion (TSR+NN).
- Ejecucion en FP16 con 1,13 MB de pesos.
- No soporta generacion de texto, tool calling, agentes ni capacidades de lenguaje: es un modelo de vision puro.

## Casos de uso

- Reescalado en juego en GPUs integradas Adreno 830: el modelo se inserta en el pipeline TSR de ChromaVK y reconstruye 1920×1080 desde 854×480 en 10,86 ms por fotograma (5,43 ms con `PRISM_NN_INTERVAL=2`), lo que cabe en un presupuesto de 60 fps.
- Mejora de texto de HUD y minimapas en portes a dispositivos moviles: el entrenamiento con datos sinteticos CJK/EN proporciona +1,568 dB a 1,5× y +0,846 dB a 2,0× frente a Catmull-Rom5 en la categoria HUD, con un UI-Edge de 0,770× a 2,0×.
- Upscaling de follaje y vegetacion densa: los bloques residuales multiescala evitan el aliasing tipico de filtros bicubicos; el Edge a 2,0× es 0,921×, por debajo de 1, lo que indica menos artefactos de borde que la referencia.
- Emulacion y retrojuegos en resolucion nativa alta: permite lanzar juegos con render interno a 640×360 y salida a 1600×900 en 14,81 ms (7,40 ms amortizado), util en pantallas pequenas de alta densidad.
- Herramientas de captura y grabacion con sobremuestreo: al ser un modelo de un solo paso de red, puede aplicarse en postproceso de capturas o clips sin alterar el render del juego.
- Integracion en el daemon PRISM como preset `K2 Pro 1280p·2×`: el despliegue se hace copiando el binario a `/usr/share/chromaos/prism/` y activandolo por variables de entorno, lo que facilita distribucion en imagenes de sistema ChromaOS.
- Experimentos de destilacion de redes de superresolucion en shaders Vulkan: su tamano (593K, 19 capas) sirve como caso de estudio replicable para destilar profesores perceptuales en shaders de computo.

## Benchmarks y rendimiento

Evaluacion zero-shot sobre 8 juegos AAA no vistos, a 1536×864 en FP16. Los valores son PSNR en dB y, entre parentesis, la ganancia frente a la linea base Catmull-Rom5:

| Modelo | Parametros / Tamano | 1,5× Natural 3A | 2,0× Natural 3A | 2,25× Natural 3A | 1,5× HUD CJK/EN | 2,0× HUD CJK/EN | 2,25× HUD CJK/EN |
|---|---|---|---|---|---|---|---|
| Catmull-Rom5 (baseline) | — | 34,268 | 33,512 | 31,561 | 19,466 | 18,578 | 17,050 |
| PRISM K1.3-Flash (`PRSN v5`) | 401K / 0,77 MB | 34,827 (+0,559) | 33,906 (+0,394) | no disponible | 19,811 (+0,785) | 18,417 (+0,283) | no disponible |
| Prism K2 Flash-400K (`PRSN v7`) | 367K / 0,70 MB | 35,409 (+1,140) | 34,077 (+0,565) | 32,192 (+0,631) | 20,895 (+1,430) | 19,321 (+0,743) | 17,628 (+0,578) |
| **Prism K2 Pro-600k (`PRSN v6`)** | **593K / 1,13 MB** | **35,541 (+1,273)** | **34,210 (+0,698)**, Edge 0,921× | **32,180 (+0,619)** | **21,034 (+1,568)** | **19,424 (+0,846)**, UI-Edge 0,770× | **17,597 (+0,547)** |

Rendimiento en hardware real (Adreno 830 a 1100 MHz, ChromaVK 27.0.1, Track B MV):

| Resolucion | TSR+NN completo | Amortizado (`PRISM_NN_INTERVAL=2`) | PSNR Smoke |
|---|---|---|---|
| 640×360 → 1600×900 | 14,81 ms | 7,40 ms / fotograma | 27,06 dB (+2,95 vs bilineal) |
| 854×480 → 1920×1080 (`PRISM_NN_RES=480x320`) | 10,86 ms | 5,43 ms / fotograma | 29,40 dB (+5,09 vs bilineal) |
| 854×480 → 1920×1080 (resolucion completa) | 23,45 ms | 11,73 ms / fotograma | 29,89 dB (+5,58 vs bilineal) |

A 1,5× el modelo supera al profesor de 2,03M (+0,156 dB segun la model card). En 2,25× queda ligeramente por debajo del hermano Flash-400K (32,180 frente a 32,192 dB en natural, y 17,597 frente a 17,628 dB en HUD).

## Requisitos de hardware

- VRAM: 1,13 MB de pesos en FP16 mas las texturas intermedias del pipeline TSR; no se publica el pico de memoria del shader.
- GPU objetivo: Qualcomm Adreno 830 con stack Vulkan (ChromaVK 27.0.1); la model card menciona genericamente "Vulkan compute GPUs" sin listar modelos concretos.
- No se confirma soporte en GPU de escritorio consumer (NVIDIA, AMD, Intel) ni en RTX 4090, A100 o H100: el binario y los shaders son especificos de ChromaVK/Mesa-ChromaOS.
- Despliegue: copia del binario `prism_k2_pro_600k_fp16.bin` a `/usr/share/chromaos/prism/` (incluido en `chromaos-prism >= 2.0.0-1`), lanzamiento mediante Chroma Gaming con el preset `K2 Pro 1280p·2×` o mediante variables de entorno (`CHROMAPRISM`, `CHROMAPRISM_FG`, `CHROMAPRISM_SHARP`, `PRISM_NN_SR`, `PRISM_NN_RES`, `PRISM_NN_INTERVAL`, `PRISM_SR_MODEL`).
- Latencia medida: 10,86-23,45 ms por fotograma a 1080p segun resolucion de red; 5,43-11,73 ms con intervalo 2.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI: no aplica a este tipo de modelo.

## Comparativa con modelos similares

| Modelo | Parametros / Tamano | Arquitectura | 1,5× Natural 3A | 2,0× Natural 3A | 2,0× HUD | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Prism K2 Pro-600k | 593K / 1,13 MB | `PRSN v6`, 19 capas, subpixel 2×2 | 35,541 dB (+1,273) | 34,210 dB (+0,698) | 19,424 dB (+0,846) | GPL-3.0-or-later | repo de Hugging Face con 0,0 GB declarados |
| Prism K2 Flash-400K | 367K / 0,70 MB | `PRSN v7`, 4,85× menos FLOPs | 35,409 dB (+1,140) | 34,077 dB (+0,565) | 19,321 dB (+0,743) | no disponible | Hugging Face (`mycode002/Prism-K2-Flash-400K`) |
| PRISM K1.3-Flash | 401K / 0,77 MB | `PRSN v5` | 34,827 dB (+0,559) | 33,906 dB (+0,394) | 18,417 dB (+0,283) | no disponible | no disponible |
| K2-Ultra-2.0M (profesor) | 2,03M | no detallada | inferior en 0,156 dB a 1,5× | no disponible | no disponible | no disponible | no disponible |
| Catmull-Rom5 | — | filtro bicubico clasico | 34,268 dB | 33,512 dB | 18,578 dB | no aplica | estandar |

## Limitaciones y advertencias

- El repositorio de Hugging Face muestra 0,0 GB y no se listan ficheros de pesos en la informacion disponible: no se puede verificar la descarga directa del binario desde esa URL.
- La evaluacion se limita a juegos AAA y a factores de 1,5×-2,25×; no hay datos para otros dominios (fotografia, video comprimido, imagenes medicas) ni para factores superiores.
- Los PSNR de HUD (17-21 dB) son bajos en terminos absolutos, propios de texto de interfaz con mucho detalle de alta frecuencia; no deben compararse con PSNR de imagen natural.
- No hay datos publicados de sesgos, alucinacion perceptual (p. ej., texto inventado en HUD) ni de comportamiento ante entradas fuera de distribucion.
- Requiere el stack ChromaVK/Mesa-ChromaOS y shaders `VK_CHROMA_prism`: no es un modelo portable a otros runtimes sin portar el shader de decodificacion de subpixel.
- La licencia GPL-3.0 impone obligaciones de copyleft sobre el codigo distribuido; debe revisarse su compatibilidad con productos propietarios antes de integrarlo.
- El rendimiento declarado corresponde a Adreno 830 a 1100 MHz; no hay mediciones en otras GPUs ni bajo carga termica sostenida.
- A 2,25× el modelo rinde marginalmente por debajo de Flash-400K en las dos categorias medidas, por lo que su ventaja principal se concentra en 1,5× y 2,0×.

## Enlaces

- Hugging Face: https://huggingface.co/mycode002/Prism-K2-Pro-600K
- Modelo hermano (Flash-400K): https://huggingface.co/mycode002/Prism-K2-Flash-400K
- Driver y shaders (Mesa-ChromaOS): https://github.com/Project-ChromaOS/Mesa-Chromaos
- Daemon y herramientas PRISM: https://github.com/Project-ChromaOS/Prism
- No se han encontrado papers ni demos adicionales en la informacion disponible.
