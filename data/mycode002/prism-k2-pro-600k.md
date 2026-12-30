# mycode002/Prism-K2-Pro-600K

## Resumen

Prism K2 Pro-600k (nombre interno `PRSN v6`) es un modelo de super-resolution neuronal en tiempo real desarrollado por el proyecto Project ChromaOS para su pila de reescalado PRISM (`VK_CHROMA_prism`), orientada a GPUs Vulkan de Qualcomm Adreno 830 y tarjetas compatibles con Vulkan compute. No es un modelo de lenguaje: es un decodificador de reescalado de imagen/video que predice residuos de alta resolucion sub-pixel a partir de una textura de baja resolucion.

El modelo parte de una arquitectura denominada PRISM K2 True 2x2 Sub-Pixel HR Residual Decoder, con 19 capas y 593.276 parametros (1,13 MB en FP16). Se destila de un modelo profesor de 2,03 M de parametros (`K2-Ultra-2.0M`) con perdida perceptiva LPIPS y entrenamiento sintetico de HUD en CJK e ingles. Su interes actual radica en que ofrece la maxima fidelidad de la familia PRISM K2 para escalados de 1,5x a 2,25x, con refuerzo de residuos a resolucion completa y multi-escala.

El repositorio de Hugging Face no contiene pesos descargables: el artefacto (`prism_k2_pro_600k_fp16.bin`) se distribuye a traves del paquete del sistema `chromaos-prism >= 2.0.0-1`. El tamano del repositorio figura como 0,0 GB y no hay pipeline ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PRISM K2 True 2x2 Sub-Pixel HR Residual Decoder (`PRSN v6`), 19 capas, con bloques de refinado residual a resolucion completa y multi-escala (`enc0_r`, `enc1_r`, `enc2_r`, `up1_r`, `up0_r`) |
| Parametros totales | 593.276 (593K) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica / no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible; el autor solo publica pesos en FP16 |
| Idiomas soportados | No disponible como capacidades linguisticas; el modelo se entrena para texto HUD en CJK e ingles renderizado en imagen |
| Licencia | GNU General Public License v3.0 o posterior (GPL-3.0-or-later) |
| Formato de pesos | Binario propietario `prism_k2_pro_600k_fp16.bin` (empaqueteado en el paquete `chromaos-prism >= 2.0.0-1`); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una red convolucional de reescalado organizada en fases (encoder, refinado residual y decoder), con canales alineados a Vec4 en FP16 repartidos como 24 / 40 / 64 / 96 / 96 / 12. La salida es un decodificador sub-pixel 2x2 de 12 canales que predice cuatro residuos HR independientes por texel LR; el shader `prism_tsr_sr.comp` los decodifica en la fase HR exacta `(fx, fy)` utilizando solo tres fetch de textura, lo que mantiene el coste de muestreo bajo en hardware movil.

El entrenamiento emplea destilacion desde un profesor de 2,03 M de parametros (`K2-Ultra-2.0M`) con perdida perceptiva LPIPS y un conjunto sintetico de HUD y minimapa en CJK e ingles. No se documentan en la informacion disponible el numero de imagenes o tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO (no aplicables a un modelo de vision). El autor declara generalizacion zero-shot sobre ocho juegos AAA no vistos (`Cyberpunk 2077`, `Black Myth: Wukong`, `Red Dead Redemption 2`, `Elden Ring`, `Ghost of Tsushima`, `Forza Horizon 5`, `Kingdom Come: Deliverance II` y `Resident Evil 4`), superando al propio profesor a 1,5x con +0,156 dB.

## Capacidades

- Super-resolution neuronal en tiempo real con factores practicos de 1,5x a 2,25x sobre texturas de bajo muestreo.
- Generacion de salida sub-pixel 2x2 (12 canales) con decodificacion precisa de fase HR mediante tres fetch de textura.
- Refinado de residuos a resolucion completa y multi-escala, orientado a follaje, texturas finas y geometria de 3D con alta frecuencia.
- Preservacion de texto HUD renderizado, con entrenamiento especifico para caracteres CJK e ingles y minimapas.
- Composicion nativa de interfaz Alpha (mencionada en la descripcion de la pila K2.5 asociada, no en las capacidades verificadas de este checkpoint).
- Integracion con el subsistema `VK_CHROMA_prism` de Mesa-Chromaos mediante el pipeline `prism_tsr_sr.comp`.
- Amortizacion temporal opcional mediante `PRISM_NN_INTERVAL=2` (ejecucion cada dos fotogramas) y resolucion interna configurable con `PRISM_NN_RES`.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas.

## Casos de uso

- Escalado 2x en escritorio Linux con ChromaVK: instalar `prism_k2_pro_600k_fp16.bin` en `/usr/share/chromaos/prism/` y lanzar el juego con el preset `K2 Pro 1280p·2x`; el modelo reduce el coste de renderizado interno (por ejemplo 854x480) manteniendo salida a 1920x1080 con 29,40 dB PSNR (+5,09 dB frente a bilineal).
- Portatiles o moviles con Adreno 830 y presupuesto termico ajustado: con `PRISM_NN_INTERVAL=2` el coste amortizado cae a 5,43 ms por fotograma en 854x480 hacia 1920x1080, viable dentro de un presupuesto de 60 fps.
- Emulacion y juegos retro escalados a 1080p: al ser una red de 593K parametros con inferencia de 10,86 ms en Adreno 830 a 1100 MHz, puede aplicarse a resoluciones nativas bajas sin latencia perceptible.
- Mejora de texto de interfaz en juegos asiaticos: el entrenamiento con HUD CJK/e ingles eleva el PSNR de 18,578 a 19,424 dB a 2,0x (+0,846 dB frente a Catmull-Rom5), util para traducencias y minimapas legibles.
- Integracion en un compositor Wayland/ChromaOS que necesite reescalado a nivel de ventana completa, aprovechando el shader Vulkan ya existente en `Mesa-Chromaos`.
- Investigacion de destilacion de modelos de super-resolution: permite reproducir la comparativa entre el profesor de 2,03 M y el alumno de 593K con datos zero-shot publicados por el autor.
- Validacion de pipelines de video en directo con resolucion de entrada variable, usando `PRISM_NN_RES` para limitar el coste por fotograma antes de entregar la salida a 1080p.

## Benchmarks y rendimiento

Resultados zero-shot declarados por el autor sobre 8 juegos AAA no vistos, a 1536x864 en FP16 (PSNR en dB, con delta frente a Catmull-Rom5):

| Modelo | Parametros / tamano | 1,5x natural 3A | 2,0x natural 3A | 2,25x natural 3A | 1,5x HUD CJK/EN | 2,0x HUD CJK/EN | 2,25x HUD CJK/EN |
|---|---|---|---|---|---|---|---|
| Catmull-Rom5 (baseline) | — | 34,268 | 33,512 | 31,561 | 19,466 | 18,578 | 17,050 |
| PRISM K1.3-Flash (`PRSN v5`) | 401K / 0,77 MB | 34,827 (+0,559) | 33,906 (+0,394) | No disponible | 19,811 (+0,785) | 18,417 (+0,283) | No disponible |
| Prism K2 Flash-400K (`PRSN v7`) | 367K / 0,70 MB | 35,409 (+1,140) | 34,077 (+0,565) | 32,192 (+0,631) | 20,895 (+1,430) | 19,321 (+0,743) | 17,628 (+0,578) |
| Prism K2 Pro-600k (`PRSN v6`) | 593K / 1,13 MB | 35,541 (+1,273) | 34,210 (+0,698) | 32,180 (+0,619) | 21,034 (+1,568) | 19,424 (+0,846) | 17,597 (+0,547) |

Rendimiento en silicio real (Adreno 830 a 1100 MHz, ChromaVK 27.0.1, Track B MV):

| Resolucion | TSR+NN completo | Amortizado (`PRISM_NN_INTERVAL=2`) | PSNR smoke |
|---|---|---|---|
| 640x360 -> 1600x900 | 14,81 ms | 7,40 ms/fotograma | 27,06 dB (+2,95 vs bilineal) |
| 854x480 -> 1920x1080 (`PRISM_NN_RES=480x320`) | 10,86 ms | 5,43 ms/fotograma | 29,40 dB (+5,09 vs bilineal) |
| 854x480 -> 1920x1080 (resolucion completa) | 23,45 ms | 11,73 ms/fotograma | 29,89 dB (+5,58 vs bilineal) |

Metricas de bordes declaradas por el autor: `Edge 0,921x` a 2,0x natural y `UI-Edge 0,770x` a 2,0x HUD. No hay resultados de benchmarks academicos (Set5, Set14, Urban100 o DIV2K) en la informacion disponible.

## Requisitos de hardware

- Inferencia orientada a GPU con soporte Vulkan compute; el objetivo de referencia es Qualcomm Adreno 830 a 1100 MHz.
- Memoria: los pesos FP16 ocupan 1,13 MB, por lo que el consumo de VRAM es despreciable frente a los buffers de textura; no se publica un minimo oficial de VRAM.
- Latencia medida en Adreno 830: 10,86 ms para 854x480 -> 1920x1080 con `PRISM_NN_RES=480x320`; 23,45 ms a resolucion completa; 14,81 ms para 640x360 -> 1600x900.
- Con amortizacion (`PRISM_NN_INTERVAL=2`): 5,43 ms, 11,73 ms y 7,40 ms por fotograma respectivamente.
- No se han publicado mediciones en GPUs de escritorio (RTX 4090, A100, H100) ni en consumer GPU con CUDA.
- Opciones de despliegue: integracion mediante ChromaVK (`chromaos-prism >= 2.0.0-1`), el daemon y herramientas de `Project-ChromaOS/Prism` y los shaders de `Mesa-Chromaos`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Throughput: no disponible fuera de los tiempos por fotograma indicados.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Enfoque | Rendimiento 2,0x natural 3A | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prism K2 Pro-600k (`PRSN v6`) | 593K / 1,13 MB | Decodificador sub-pixel 2x2 con refinado residual multi-escala | 34,210 dB (+0,698) | GPL-3.0-or-later | Binario via `chromaos-prism >= 2.0.0-1` |
| Prism K2 Flash-400K (`PRSN v7`) | 367K / 0,70 MB | Misma familia, 4,85x menos FLOPs | 34,077 dB (+0,565) | GPL-3.0-or-later (segun el repositorio del autor) | Hugging Face (`mycode002/Prism-K2-Flash-400K`) |
| PRISM K1.3-Flash (`PRSN v5`) | 401K / 0,77 MB | Generacion anterior de la familia | 33,906 dB (+0,394) | No disponible | No disponible |
| K2-Ultra-2.0M (profesor) | 2,03 M | Modelo profesor de destilacion | Inferior a Pro-600k a 1,5x segun el autor (-0,156 dB) | No disponible | No disponible |
| Catmull-Rom5 (baseline clasico) | — | Filtro bicubico sin aprendizaje | 33,512 dB | No aplica | Implementaciones multiples |

No hay datos comparativos con modelos de super-resolution publicos (Real-ESRGAN, SwinIR, BSRGAN) en la informacion proporcionada; la unica comparativa disponible es interna a la familia PRISM.

## Limitaciones y advertencias

- El modelo es especifico del pipeline `VK_CHROMA_prism`: los pesos en `.bin` no son directamente utilizables fuera de ChromaVK sin reimplementar la carga y el shader `prism_tsr_sr.comp`.
- Licencia GPL-3.0-or-later: cualquier distribucion o integracion en producto derivado obliga a liberar el codigo bajo la misma licencia, con implicaciones para videojuegos o software propietario.
- Los resultados se miden sobre ocho juegos concretos; el comportamiento fuera de ese dominio (video, fotografia, contenido no 3D) no esta documentado.
- Existe un ligero retroceso frente a K2 Flash-400K en 2,25x (32,180 frente a 32,192 dB en natural; 17,597 frente a 17,628 dB en HUD), por lo que Pro-600k no domina en todos los factores de escala.
- Los benchmarks son PSNR frente a referencias, con metricas de perceptiva declaradas solo como LPIPS en entrenamiento; no se publican resultados de evaluacion subjetiva ni MOS.
- El rendimiento en GPU de escritorio (NVIDIA, AMD) es desconocido: las unicas cifras son de Adreno 830 con ChromaVK 27.0.1, version que puede cambiar el rendimiento en versiones posteriores (la descripcion menciona ChromaVK 27.0.6 para la pila K2.5).
- El repositorio de Hugging Face no contiene articulos de pesos descargables (tamano 0,0 GB), con 0 descargas y 1 like; el acceso al artefacto depende del paquete del sistema.
- No se documentan sesgos ni riesgos de alucinacion en el sentido de un modelo generativo de texto: el riesgo principal es la aparicion de artefactos visuales y sobre-enfoque en contenido HUD.
- No hay informacion sobre el idioma de la documentacion, la composicion exacta del dataset de entrenamiento ni el metodo de destilacion (temperatura, funcion de perdida de destilacion).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mycode002/Prism-K2-Pro-600K
- Modelo hermano de alto FPS (Prism K2 Flash-400K): https://huggingface.co/mycode002/Prism-K2-Flash-400K
- Modelo temporal SR de la pila K2.5 (Prism K2.5 Temporal-SR): https://huggingface.co/mycode002/Prism-K2.5-Temporal-SR
- Modelo Neural MFG de la pila K2.5 (Prism-FG K2): https://huggingface.co/mycode002/Prism-FG-K2
- Driver y shaders (`VK_CHROMA_prism`, Mesa-Chromaos): https://github.com/Project-ChromaOS/Mesa-Chromaos
- Daemon y herramientas PRISM: https://github.com/Project-ChromaOS/Prism
