# mycode002/prism-neural-gi

## Resumen

PRISM Neural GI es un conjunto de pesos de inferencia para renderizado neuronal publicado por el usuario mycode002 dentro de Project ChromaOS. El paquete contiene modelos residuales de iluminación global (global illumination) en precisión FP16 —familias PRSN v3, v4 y v5— y un módulo enhancer INT8 para la NPU Hexagon V79. No es un modelo de lenguaje: es un modelo de gráficos pensado para integrarse en el driver Vulkan `VK_CHROMA_prism` de Mesa-ChromaOS sobre Qualcomm Adreno 830 con ARM64 Linux.

Su relevancia reside en que aplica superresolución espacial y reconstrucción de iluminación global en tiempo real sobre hardware móvil (una tablet Xiaomi Pad 8 Pro), con modelos de tan solo 401 052 parámetros (0,77 MB en FP16) que superan a un profesor de 1,18 M de parámetros en las escenas vistas. La arquitectura es una red convolucional ligera (denominada PRSN, con variantes de 15, 16 y 27 capas) entrenada en PyTorch mediante destilación de un profesor de trazado de caminos a 64 SPP y de un profesor FSR 4.1.2.

El repositorio ocupa 0,1 GB e incluye pesos en binario y `.pt`, además de una cabecera C con los pesos INT8 del enhancer de NPU. La licencia es GPL-3.0-or-later y no se redistribuye ningún binario propietario de AMD ni tablas de shaders de FSR 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional residual PRSN (variantes v3 de 27 capas, v4 de 16 capas y v5 de 15 capas) para reconstruccion de iluminacion global y superresolucion espacial |
| Parametros totales | 401 052 (PRSN v5) / 1 181 404 (PRSN v4) / 10 491 228 (PRSN v3) / 24 116 (EnhNet v2 INT8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP16 (pesos principales), BF16 (paridad verificada), INT8 (EnhNet v2 para NPU Hexagon) |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | Binario propio (`.bin`), PyTorch (`.pt`) y cabecera C (`.h`) para INT8 |

## Arquitectura y entrenamiento

Los pesos principales pertenecen a la familia PRSN (PRISM Residual Network), una red convolucional residual de 15 a 27 capas segun la version. Las variantes v5 (15 capas) tienen 401 052 parametros y 0,77 MB en FP16; las v4 (16 capas) alcanzan 1 181 404 parametros y 2,25 MB; y la v3 (27 capas) llega a 10 491 228 parametros y 20,01 MB. El modulo EnhNet v2 es una red INT8 de 24 116 parametros (100 KB) disenada para ejecutarse en la NPU Hexagon V79 con HVX de 128 bytes y 4 hilos.

El entrenamiento se realizo desde cero en PyTorch mediante destilacion. El modelo `PRISM K1 Flash` (PRSN v5) se entreno con un esquema de doble profesor: un trazado de caminos a 64 SPP como referencia de iluminacion global y FSR 4.1.2 como profesor de superresolucion espacial, sobre cuatro escenas (Solaris, CyberNeon, Crimson y Jade). El modelo `PRISM K1 Flash SR` es un estudiante puro de superresolucion espacial destilado unicamente de FSR 4.1.2. La evaluacion se hace contra GT de trazado de caminos a 64 SPP con 6 rebotes y denoising joint-bilateral. No se redistribuye ningun DLL propietario de AMD ni tablas de shaders o pesos extraidos de FSR 4; solo los pesos estudiantes PRSN v5 entrenados en PyTorch.

## Capacidades

- Reconstruccion de iluminacion global (global illumination) en tiempo real mediante pesos residuales FP16.
- Superresolucion espacial destilada de FSR 4.1.2 (modelo `PRISM K1 Flash SR`).
- Integracion en el driver Vulkan `VK_CHROMA_prism` de Mesa-ChromaOS sobre Adreno 830 y ARM64 Linux.
- Ejecucion en NPU Hexagon V79 mediante el enhancer INT8 EnhNet v2 (comando `cmd=4`, `ENHV2_RES_SCALE=0.26484335f`).
- Soporte de precision FP16 y paridad verificada con BF16 (diferencia de 0,001 dB).
- Funcionamiento asincrono en la NPU para el enhancer y en GPU para los pesos PRSN.
- No dispone de capacidades de texto, codigo, razonamiento, tool calling, agentes, vision generica, audio ni multilingue.

## Casos de uso

- Renderizado en tiempo real en tablets Android/ARM64: los pesos PRSN v5 de 0,77 MB permiten reconstruir iluminacion global a 58-79 FPS reales (116-158 FPS efectivos) en una Xiaomi Pad 8 Pro con Adreno 830, lo que hace viable el trazado de caminos aproximado en movilidad.
- Integracion en drivers Vulkan personalizados: el paquete esta pensado para el driver `VK_CHROMA_prism` de Mesa-ChromaOS, de modo que un desarrollador de drivers puede enlazar los pesos en el pipeline de post-proceso sin dependencias propietarias.
- Superresolucion espacial en juegos y demos: el modelo `PRISM K1 Flash SR` alcanza 32,19-32,87 dB frente al profesor FSR 4.1.2 en escenas vistas y 39,49 dB en la escena no vista Nordic, por lo que sirve como estudiante de bajo coste para reescalado 864x576 a 1920x1280.
- Investigacion en destilacion de modelos de graficos: el profesor PRSN v3 de 10,49 M de parametros (27 capas, 20,01 MB) permite reproducir experimentos de destilacion hacia estudiantes de 401 K y comparar regimenes de capacidad.
- Aceleracion en NPU para movil: el enhancer EnhNet v2 INT8 (100 KB) se ejecuta de forma asincrona en la NPU Hexagon V79 con HVX y libera a la GPU del post-proceso, util en dispositivos de gama alta con Snapdragon.
- Evaluacion de generalizacion de modelos de renderizado: los informes incluidos (`eval_report_fsr4.json`, `eval_report_multiscene.json`) permiten reproducir la medicion PSNR/SSIM contra GT a 64 SPP en escenas vistas y no vistas.

## Benchmarks y rendimiento

Evaluacion `v1.1-fsr4` en PC (FP16 frente a GT a 64 SPP):

| Escena | Base hibrida | `v1.0` multi_400k | `v1.1-fsr4` PRISM-GI | Delta vs v1.0 |
|---|---:|---:|---:|---:|
| Solaris | 15,38 dB | 25,23 dB (0,9489 SSIM) | 25,74 dB (0,9513 SSIM) | +0,51 dB |
| CyberNeon | 21,22 dB | 24,63 dB (0,9313 SSIM) | 24,83 dB (0,9330 SSIM) | +0,20 dB |
| Crimson | 21,72 dB | 28,93 dB (0,9587 SSIM) | 29,20 dB (0,9596 SSIM) | +0,27 dB |
| Jade | 17,18 dB | 27,55 dB (0,9648 SSIM) | 27,77 dB (0,9667 SSIM) | +0,22 dB |
| Media seen4 | 18,18 dB | 26,32 dB (0,9505 SSIM) | 26,66 dB (0,9524 SSIM) | +0,34 dB |
| Nordic (no vista) | 15,21 dB | 19,87 dB (0,9539 SSIM) | 19,71 dB (0,9538 SSIM) | -0,16 dB |

Estudiante puro de superresolucion (`PRISM-SR v1.1-fsr4`): 32,19 dB (@480) y 32,87 dB (@864) frente a FSR 4.1.2 en `seen4`; 39,49 dB frente a FSR 4.1.2 en Nordic (no vista). Frente a HR: 23,11 dB frente a Catmull-Rom 23,01 dB (+0,10 dB), y 28,11 dB frente a Catmull-Rom 28,00 dB en Nordic (+0,11 dB).

Benchmarks en Adreno 830 / ChromaVK 27.0.1 (864x576 a 1920x1280, `PRISM_NN_RES=480x320`, `INT=2`, `FG=2x`, Xiaomi Pad 8 Pro):

| Escena | Hybrid TSR | Old single-scene 400K | Multi-400K (PRSN v5) | FPS real / efectivo |
|---|---:|---:|---:|---:|
| S0 Solaris Atrium | 15,31 dB | 23,93 dB (+8,63) | 23,46 dB (+8,16) | 58,04 / 116,09 |
| S1 Cyber Neon Hall | 20,17 dB | 14,72 dB (-5,46) | 22,38 dB (+2,21) | 70,34 / 140,67 |
| S2 Crimson Cathedral | 21,53 dB | 17,17 dB (-4,36) | 26,73 dB (+5,20) | 61,38 / 122,77 |
| S3 Jade Courtyard | 17,14 dB | 21,06 dB (+3,92) | 24,76 dB (+7,62) | 79,23 / 158,46 |
| S4 Nordic Gallery (no vista) | 14,95 dB | 19,91 dB (+4,96) | 20,07 dB (+5,12) | 76,52 / 153,03 |
| Media 5 escenas | 17,82 dB | 19,36 dB | 23,48 dB (+5,66) | tonemap 4,97-5,13 ms |

Evaluacion PC en 16 vistas reales a 64 SPP sobre 5 escenas: `seen4` pasa de 18,18 dB (Hybrid HR) a 21,32 dB (Old 400K) y a 26,48 dB (Multi-1.18M).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP16 de PRSN v5 ocupan 0,77 MB; los de PRSN v4, 2,25 MB; los de PRSN v3, 20,01 MB. El enhancer INT8 ocupa 100 KB.
- GPU objetivo principal: Qualcomm Adreno 830 (integrada en Snapdragon 8 Elite, utilizada en Xiaomi Pad 8 Pro).
- NPU: Hexagon V79 con HVX de 128 bytes y 4 hilos para EnhNet v2.
- Cabe en GPUs de consumo con holgura: los pesos de 0,77-20 MB son triviales para cualquier GPU consumer; la evaluacion publicada se hizo en PC con FP16 y BF16.
- Opciones de despliegue: driver Vulkan `VK_CHROMA_prism` de Mesa-ChromaOS (ruta principal), ejecucion en PyTorch para las variantes `.pt`, y cabecera C para la NPU (`prismd`).
- Latencia y throughput: en la Xiaomi Pad 8 Pro se miden 58-79 FPS reales y 116-158 FPS efectivos por escena, con tonemap de 4,97-5,13 ms. No se publican latencias para PC ni para GPU dedicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (visto) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| PRISM Neural GI v1.1-fsr4 (este) | 401 052 (v5) | No aplica | 26,66 dB seen4 (64 SPP GT) | GPL-3.0-or-later | Hugging Face mycode002/prism-neural-gi |
| PRISM v1.0 multi_400k | 401 052 (v5) | No aplica | 26,32 dB seen4 | GPL-3.0-or-later | Hugging Face mycode002/prism-neural-gi |
| PRISM v1.0 multi_1m | 1 181 404 (v4) | No aplica | 26,48 dB seen4 (PC held-out) | GPL-3.0-or-later | Hugging Face mycode002/prism-neural-gi |
| FSR 4.1.2 (profesor SR) | No disponible | No aplica | Referencia de destilacion (32,87 dB @864) | Propietaria | No redistribuida en este repo |
| Hybrid TSR (base) | No disponible | No aplica | 18,18 dB seen4 / 17,82 dB 5 escenas | No disponible | Integrado en ChromaVK |

No se identifican en la informacion disponible otros modelos publicos comparables de renderizado neuronal con pesos GPL-3.0-or-later; la comparativa se limita a las variantes del propio proyecto y a la referencia FSR 4.1.2.

## Limitaciones y advertencias

- Entrenado sobre cuatro escenas (Solaris, CyberNeon, Crimson y Jade); la generalizacion a escenas no vistas degrada el PSNR (Nordic: 19,71 dB frente a 26,66 dB seen4 en PC, y -0,16 dB respecto a v1.0).
- La version `v1.1-fsr4` empeora ligeramente el resultado en la escena no vista Nordic respecto a `v1.0` (-0,16 dB).
- El modelo antiguo de una sola escena (`400K` de Solaris) cae -5,46 dB y -4,36 dB en Cyber Neon Hall y Crimson Cathedral, lo que advierte contra mezclar pesos de un solo escenario en produccion.
- La licencia GPL-3.0-or-later impone obligaciones de copyleft para uso comercial y modificacion; no es una licencia permisiva.
- No se redistribuye ningun DLL propietario de AMD ni tablas de shaders o pesos extraidos de FSR 4, por lo que no se puede sustituir directamente un pipeline FSR 4 propietario sin los pesos del profesor.
- Depende de hardware concreto (Adreno 830, Hexagon V79, ARM64 Linux) y del driver `VK_CHROMA_prism`; el soporte en otras GPU o drivers no esta documentado.
- El enhancer INT8 de NPU tiene un parametro de escala concreto (`ENHV2_RES_SCALE=0.26484335f`) y no se documentan rangos de tolerancia si se cambia la configuracion.
- No hay informacion sobre sesgos, alucinacion ni idiomas porque no es un modelo linguistico.
- El repositorio tiene 0 descargas y 0 likes, y no cuenta con un pipeline oficial declarado; la documentacion disponible es la model card del autor.
- No se publican requisitos de VRAM ni latencias para PC o GPU dedicada; las cifras de rendimiento corresponden unicamente a la tablet Xiaomi Pad 8 Pro.

## Enlaces

- Hugging Face: https://huggingface.co/mycode002/prism-neural-gi
- Repositorio Mesa-ChromaOS: https://github.com/Project-ChromaOS/Mesa-Chromaos
- Variante K1 Flash standalone: https://huggingface.co/mycode002/prism-k1-flash
- Informes de evaluacion citados en la model card (rutas del repositorio): `reports/eval_report_fsr4.json`, `reports/eval_report_multiscene.json`
- No se proporcionan enlaces a papers, blogs ni demos adicionales en la informacion disponible.
