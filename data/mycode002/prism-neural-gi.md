# mycode002/prism-neural-gi

## Resumen

PRISM Neural GI & Super-Resolution es un conjunto de pesos neuronales en FP16 (serie PRSN v3/v4/v5) y un enhancer INT8 para NPU Hexagon V79 (EnhNet v2) desarrollados por mycode002 dentro del proyecto Project ChromaOS. Su proposito es alimentar la extension `VK_CHROMA_prism` del driver Vulkan `ChromaVK`, orientado a GPUs Qualcomm Adreno 830 en Linux nativo ARM64, para realizar reconstruccion de iluminacion global (global illumination) y superresolucion temporal sobre renders path-traced de baja tasa de muestras.

El modelo resuelve un problema concreto: el path tracing de 1 SPP en tablets con GPU integrada es demasiado ruidoso y costoso. En lugar de denoising clasico, PRISM predice residuales aditivos de GI y denoising aprendidos frente a referencias de 64 SPP y 6 rebotes, y luego reescala la imagen hasta resoluciones de hasta 3200x2136 manteniendo tasas de 37 a 158 FPS segun escena y configuracion.

Es relevante ahora porque demuestra inferencia neuronal de baja latencia (post-proceso de 4,3 a 9,8 ms) en hardware movil ARM64 via Vulkan, publicada bajo GPL-3.0-or-later, sin firmware propietario ni blobs de Android. La version recomendada para produccion, `prism_dlss5_multi_400k_fp16.bin`, tiene 401 052 parametros (0,77 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional tipo U-Net (clase `PrismDLSS5UNet`), con cabezal de residuales GI; variantes PRSN v5 (15 capas), v4 (16 capas) y v3 (27 capas). Enhancer NPU EnhNet v2 INT8 para Hexagon V79 HVX |
| Parametros totales | 401 052 (PRSN v5), 1 181 404 (PRSN v4), 10 491 228 (PRSN v3), 24 116 (EnhNet v2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre tensores de imagen) |
| Tipos de cuantizacion | FP16 (pesos PRSN), INT8 (EnhNet v2 para NPU); paridad verificada bf16 vs fp16 (26,318 vs 26,316 dB) |
| Idiomas soportados | No disponible (modelo de vision/render, sin capacidades linguisticas) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | Binario propietario `PRSN` (cabecera little-endian + blob float16), `.pt` de PyTorch y cabecera C `prism_npu_weights.h` para INT8 |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional tipo U-Net de 15, 16 o 27 capas segun la variante (v5, v4, v3). Cada capa esta descrita en la cabecera del formato PRSN como `(out_c, in_c, k, stride, w_off_f16, b_off_f16)`, es decir, convoluciones con kernel y stride explicitos y tensores de peso/sesgo en float16 con alineacion de 4 medias. La entrada es una imagen de baja resolucion (por ejemplo 320x480) y la salida es un delta de GI que se aplica sobre el frame antes de la superresolucion temporal y el tonemapping. El componente EnhNet v2 (24 116 parametros, INT8) es una red auxiliar que se ejecuta de forma asincrona en el DSP Hexagon V79 (HVX 128B, 4 threads) con `ENHV2_RES_SCALE=0.26484335f`.

El entrenamiento se hizo frente a referencias path-traced de 64 SPP y 6 rebotes generadas con `chromart-bench` sobre cuatro escenas sinteticas (Solaris, CyberNeon, Crimson, Jade) y un total de 56 vistas GT. La variante v5 de 401 052 parametros se obtuvo por destilacion de la v4 de 1 181 404 parametros, que actua como teacher; la v3 de 10 491 228 parametros es el teacher de maxima capacidad (27 capas, 64 SPP). No se documenta uso de RLHF ni DPO, por tratarse de un modelo de vision y no de lenguaje. La innovacion tecnica reside en la integracion en el pipeline Vulkan: inferencia intercalada cada 2 frames (`PRISM_NN_INTERVAL=2`), frame generation 2x (`FG=2x`) y ejecucion hibrida GPU/NPU con el driver ChromaVK.

## Capacidades

- Prediccion de residuales de iluminacion global (GI) y denoising sobre imagenes path-traced de 1 SPP.
- Superresolucion temporal con factores de reescalado desde 864x576 hasta 1920x1280 (2,22x) y hasta 3200x2136 (3,01x) sobre panel completo.
- Generalizacion multi-escena: la variante Multi-400K cubre cuatro escenas de entrenamiento y mantiene 20,07 dB en una quinta escena no vista.
- Ejecucion hibrida GPU (Adreno 830) y NPU (Hexagon V79 HVX INT8) mediante el driver `VK_CHROMA_prism`.
- Compatibilidad de precision: inferencia en FP16 y paridad medida con BF16.
- Modo de generacion de frames intermedia (`FG=2x`) para doblar la tasa efectiva de FPS.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, math, tool calling, agentes ni multilingues.

## Casos de uso

- Renderizado en tiempo real en tablets ARM64: integration del binario `prism_dlss5_multi_400k_fp16.bin` via `PRISM_SR_MODEL` en `chromart-bench` o en cualquier aplicacion que use el driver ChromaVK; permite 58-79 FPS reales (116-158 FPS efectivos con FG 2x) partiendo de 1 SPP.
- Aplicaciones de visualizacion arquitectonica: subir de 1064x712 a 3200x2136 (3,01x) con 37,86 FPS reales y post-proceso de 9,75 ms, adecuado para visores interactivos en pantalla completa.
- Investigacion en reconstruccion neuronal de GI: usar la variante teacher `prism_dlss5_10m_pt64_fp16.bin` (10,5 M parametros) como referencia para destilacion o para experimentos de comparacion con denoisers clasicos como el joint-bilateral.
- Benchmarking de inferencia movil: ejecutar `chromart-bench --prism 1280p --prism-nn` para medir latencias y throughput en Adreno 830 bajo distintos `PRISM_NN_RES` (320x208 vs 480x320) y `INT` (1 vs 2).
- Evaluacion de superresolucion temporal: comparar las salidas neuronales frente a Hybrid TSR en las escenas disponibles (diferencias documentadas de 15,31 dB a 26,73 dB segun escena).
- Integracion en pipelines de emulacion o traduccion de capas: al exponerse como `VK_CHROMA_prism` en Vulkan, el modelo puede consumirse desde cualquier motor grafico que implemente dicha extension en Linux ARM64.
- Prototipado de denoising para entornos sinteticos propios: reentrenar la arquitectura U-Net partiendo de los pesos destilados y de las definiciones de cabecera PRSN para escenas fuera de las cuatro originales.

## Benchmarks y rendimiento

Evaluacion multi-escena en Adreno 830 con ChromaVK 27.0.1, `864x576 → 1920x1280`, `PRISM_NN_RES=480x320`, `INT=2`, `FG=2x`, frente a GT de 64 SPP y 6 rebotes (vista hero por escena):

| Escena | Hybrid TSR | Single-scene 400K | Multi-400K (PRSN v5) | Real / Eff. FPS |
|---|---:|---:|---:|---:|
| S0 Solaris Atrium | 15,31 dB | 23,93 dB (+8,63) | 23,46 dB (+8,16) | 58,04 / 116,09 |
| S1 Cyber Neon Hall | 20,17 dB | 14,72 dB (-5,46) | 22,38 dB (+2,21) | 70,34 / 140,67 |
| S2 Crimson Cathedral | 21,53 dB | 17,17 dB (-4,36) | 26,73 dB (+5,20) | 61,38 / 122,77 |
| S3 Jade Courtyard | 17,14 dB | 21,06 dB (+3,92) | 24,76 dB (+7,62) | 79,23 / 158,46 |
| S4 Nordic Gallery (100 % no vista) | 14,95 dB | 19,91 dB (+4,96) | 20,07 dB (+5,12) | 76,52 / 153,03 |
| Media 5 escenas | 17,82 dB | 19,36 dB | 23,48 dB (+5,66) | tonemap 4,97-5,13 ms |

Evaluacion PC con 16 vistas GT reales de 64 SPP en 5 escenas (`reports/eval_report_multiscene.json`):

| Conjunto | Hybrid HR | Single-scene 400K | Multi-1.18M | Multi-400K |
|---|---:|---:|---:|---:|
| seen4 (4 escenas de entrenamiento) | 18,18 dB | 21,32 dB | 26,48 dB | 26,32 dB (+8,14) |
| Paridad bf16 vs fp16 (vista de control) | — | — | 26,318 dB (bf16) | 26,316 dB (fp16) |

Throughput en Solaris con PRSN v5 (400K):

| Configuracion | FPS real / efectivo | Post-proceso |
|---|---:|---:|
| 864x576 → 1920x1280, 480x320, INT=1 | 52,07 / 104,14 | no disponible |
| 864x576 → 1920x1280, 480x320, INT=2 | 59,36 / 118,72 | 5,44 ms |
| 864x576 → 1920x1280, 320x208, INT=2 | 63,77 / 127,54 | 4,28 ms (-0,83 dB) |
| 1352x900 nativo 3:2, 480x320, INT=2 | 32,52 / 65,04 | 4,88 ms |
| 1064x712 → 3200x2136 (3,01x), INT=2 | 37,86 / 75,72 | 9,75 ms |

## Requisitos de hardware

- Inferencia en GPU Adreno 830 (Qualcomm) bajo Linux ARM64 nativo; requisito de extension `VK_CHROMA_prism` del driver ChromaVK (rama `Project-ChromaOS/Mesa-Chromaos`).
- Inferencia en PyTorch sobre GPU o CPU (probada en `todo caso` con tensor FP16 de entrada 1x3x320x480).
- Memoria de pesos: 0,77 MB (v5 Multi-400K), 2,25 MB (v4 Multi-1.18M), 20,01 MB (v3 10M) y 100 KB (EnhNet v2 INT8). No se documenta la VRAM total reservada; con el rango de pesos listado es inferior a 1 MB para el modelo recomendado en produccion.
- Encaja sin dificultad en GPU consumer y en SoC moviles, siempre que exista soporte de las extensiones Vulkan exigidas y del compilador de shaders correspondiente.
- Despliegue: driver ChromaVK en Vulkan, libreria `modeling_prism` para cargar pesos PRSN en PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que el modelo no es de lenguaje.
- Latencia y throughput documentados: tonemap 4,97-5,13 ms, post-proceso 4,28-9,75 ms; 37,86-79,23 FPS reales y 65,04-158,46 FPS efectivos segun resolucion y escena.
- Option NPU: Hexagon V79 HVX 128B, 4 threads, ejecucion asincrona mediante `prismd` (comando `cmd=4`).

## Comparativa con modelos similares

No se han publicado comparativas con modelos de terceros en la informacion disponible. El autor solo facilita comparaciones internas frente a su propio denoiser por joint-bilateral (`Hybrid TSR`) y sus variantes anteriores.

| Modelo | Parametros | Resolucion entrada → salida | Calidad media (5 escenas) | Licencia |
|---|---:|---|---:|---|
| PRISM Multi-400K (PRSN v5) | 401 052 | 864x576 → 1920x1280 | 23,48 dB | GPL-3.0 |
| PRISM Multi-1.18M (PRSN v4) | 1 181 404 | 864x576 → 1920x1280 | 26,48 dB en seen4 (no hay media de 5 escenas) | GPL-3.0 |
| PRISM Single-scene 400K | 401 052 | 864x576 → 1920x1280 | 19,36 dB | GPL-3.0 |
| Hybrid TSR (denoiser clasico de referencia) | 0 (no neuronal) | 864x576 → 1920x1280 | 17,82 dB | GPL-3.0 |

Alternativas comerciales de reconstruccion neuronal (DLSS, FSR, XeSS) no estan cubiertas en los datos proporcionados; su comparativa queda como no disponible.

## Limitaciones y advertencias

- La diversidad de entrenamiento se limita a 4 escenas ray-traced sinteticas (56 vistas GT reales de 64 SPP). En la escena 100 % no vista S4 Nordic Gallery, Multi-1.18M y Multi-400K alcanzaron 21,60 y 21,34 dB hacia las epocas 50-80, y bajaron a 19,04 y 19,87 dB en la epoca 200 por especializacion hacia las cuatro escenas de entrenamiento. Generalizar a juegos comerciales arbitrarios exige capturas de escenas e iluminacion mucho mas amplias.
- Los pesos predicen residuales aditivos de GI/denoising entrenados contra path tracing de 64 SPP y 6 rebotes sobre el pipeline Hybrid 1-SPP de `chromart-bench`; renderers fuera de distribucion con curvas de tonemapping o exposicion diferentes pueden requerir fine-tuning.
- No se incluye firmware propietario, binarios QNN ni blobs de Android en la liberacion.
- Licencia GPL-3.0-or-later: impone obligaciones de copyleft sobre el software derivado que integre estos pesos; en produccion cerrada, esto puede ser incompatible con distribucion propietaria.
- El modelo depende de la extension `VK_CHROMA_prism` y de driver ChromaVK; no se documenta compatibilidad con Vulkan estandar sin dicha extension.
- No hay datos publicados sobre sesgos (no es un modelo linguistico ni de vision general), riesgo de alucinacion en sentido clasico, ni sobre idiomas; no aplica.
- El repo tiene 0 descargas y 0 likes y fue creado el mismo dia de esta ficha (24 de diciembre de 2026): es un artefacto muy reciente sin validacion externa publicada.
- La variante Multi-400K solo se recomienda como despliegue en vivo; para investigacion o destilacion debe usarse la teacher de 10 M de parametros o la 1.18M.

## Enlaces

- Hugging Face: https://huggingface.co/mycode002/prism-neural-gi
- Repositorio Mesa-Chromaos (driver ChromaVK): https://github.com/Project-ChromaOS/Mesa-Chromaos
- Informe de evaluacion citado en la model card: `reports/eval_report_multiscene.json` (ruta dentro del repositorio del proyecto, no se enlaza URL directa en la informacion disponible)
- No se han encontrado papers, blogs, demos ni otros enlaces en la informacion proporcionada.
