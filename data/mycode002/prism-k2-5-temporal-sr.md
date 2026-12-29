# mycode002/Prism-K2.5-Temporal-SR

## Resumen

Prism K2.5 Temporal-SR (`PRSN v8`) es un modelo neuronal de superresolucion temporal en tiempo real desarrollado por el usuario mycode002 para Project ChromaOS PRISM, la pila de renderizado `VK_CHROMA_prism` sobre Vulkan compute. El modelo esta pensado para GPUs Qualcomm Adreno 830 (Snapdragon 8 Elite / Xiaomi Pad 8 Pro) y otras GPU con soporte de compute Vulkan, sustituyendo al modelo de un solo fotograma Prism K2 Flash-400K (`PRSN v7`).

Se trata de una UNet de 16 capas y 368.252 parametros (0,703 MB en FP16) que introduce un empaquetador de historial temporal de 12 canales con sub-pixeles HR 2x2, fusionando el RGB de baja resolucion actual con muestras de luma HR, croma `(Co, Cg)`, confianza, error temporal y alta frecuencia del historial directamente en la capa 0. El objetivo es reconstruir detalle sub-pixel y reducir artefactos de desoclusion en juegos AAA en movimiento.

Su relevancia radica en que ofrece una alternativa abierta (GPL-3.0) a FSR, DLSS y XeSS en el terreno del upscaling neuronal temporal, con un coste de apenas +0,4 ms respecto a su predecesor de un solo fotograma en Adreno 830. El repositorio de Hugging Face no contiene pesos publicados (tamano 0,0 GB) y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de 16 capas con fusion temporal de historial de 12 canales y decodificacion de residuos sub-pixel HR 2x2 |
| Parametros totales | 368.252 (368K) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision/superresolucion); ventana temporal de 3 fotogramas en modo recursivo |
| Tipos de cuantizacion | FP16 (deriva de cuantizacion <= 0,002 dB); no se documentan otras |
| Idiomas soportados | no aplica (procesamiento de imagen); HUD evaluado en CJK e ingles |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | no disponible (libreria PyTorch; tamano de repo 0,0 GB) |

## Arquitectura y entrenamiento

La arquitectura es una UNet de 16 capas disenada para superresolucion temporal. La innovacion principal es el empaquetador de entrada temporal de 12 canales (`prism_nn_in_temporal.comp`), que combina en tres slices `f16vec4` el RGB LR actual (3 canales), muestras de luma HR 2x2 del historial (4 canales), croma `Co/Cg` del historial (2 canales), confianza del historial (1 canal), error temporal (1 canal) y alta frecuencia del historial (1 canal). La red decodifica residuos sub-pixel HR 2x2 tambien en 12 canales.

El pipeline asociado en ChromaVK 27.0.6 incluye anti-desoclusion con doble profundidad (`u_currDepth` frente a `u_prevDepth`, compatible con `DEPTH_INVERTED`), dilatacion 3x3 de motion vectors al primer plano mas cercano, acumulacion adaptativa de historial por pixel con ponderacion por inestabilidad de luma en `hi_hist.a`, mascara reactiva de translucidez, emisivos y particulas sin pase extra, composicion independiente de UI alfa (`PRISM_FLAG_UI_OVERLAY`, slot 3) y Dynamic Resolution Scaling sin reseteo del historial.

No se detallan en la model card el numero de tokens o fotogramas de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. Los benchmarks se declaran como evaluacion estrictamente zero-shot sobre 8 juegos AAA no vistos durante el entrenamiento, en modo recursivo de 3 fotogramas con pesos FP16 a 1536x864.

## Capacidades

- Superresolucion neuronal temporal en tiempo real sobre frames LR, con reconstruccion de detalle sub-pixel 2x2.
- Fusion de historial temporal HR de 12 canales con informacion de luma, croma, confianza, error temporal y alta frecuencia.
- Anti-desoclusion mediante doble buffer de profundidad y dilatacion de motion vectors.
- Manejo de translucidez, particulas, lluvia, chispas, humo y hologramas mediante mascara reactiva automatica sin pase adicional.
- Composicion independiente de interfaz (UI) con overlay alfa; soporta HUDLess y bloqueo de HUD estatico.
- Dynamic Resolution Scaling sin reseteo del historial HR.
- Compatibilidad con motion vectors del motor (Track B FSR3 Bridge) y, como alternativa, optical flow (Track A).
- Aceleracion en precision reducida FP16 en Adreno 830, con NPU Hexagon HVX opcional.
- Integracion con generacion de fotogramas neuronales 2x, 3x y 4x mediante el modelo complementario PRISM-FG K2 (`PRFG v1`).
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni razonamiento simbolico.

## Casos de uso

- Upscaling en tiempo real en juegos AAA sobre GPUs moviles Adreno 830: el modelo toma frames a 640x360 o 854x480 y los lleva a 1600x900 o 1920x1080 en 7,21-11,14 ms, integrándose en la ruta de render de ChromaVK sin salir del presupuesto de fotograma.
- Reconstruccion de HUD y texto pequeno: con la composicion UI independiente y el empaquetado temporal de 12 canales, mejora el PSNR en HUD CJK/EN frente a Catmull-Rom5 (+1,478 dB a 1,5x, +1,041 dB a 2,0x).
- Interpolacion generacional 2x/3x/4x combinada con PRISM-FG K2: el flujo conjunto permite elevar la tasa de refresco efectiva (1,84-2,45 ms por fotograma generado a 256x160 o 224x144) manteniendo calidad temporal.
- Simulacion y visualizacion cientifica en tiempo real: cualquier escenario con motion vectors o flow disponible puede beneficiarse del pipeline temporal; util en visores de nubes de puntos, escenas volumetricas o render offline acelerado.
- Prototipado de tecnicas de TAAU en investigacion: la pila ChromaVK es de codigo abierto (GPL-3.0) y permite comparar variantes del empaquetador de historial y de anti-desoclusion sin reescribir el pipeline.
- Integracion en motores compatibles con Vulkan compute: al exponer motion vectors y profundidad, el modelo puede conectarse a pipelines propios mediante los shaders `prism_nn_in_temporal.comp` y los flags de ChromaVK.
- Evaluacion comparativa de upscalers neuronales: los benchmarks zero-shot publicados sobre 8 titulos AAA permiten usar el modelo como baseline reproducible en estudios de PSNR y nitidez de bordes.

## Benchmarks y rendimiento

Los datos proceden de la model card y corresponden a evaluacion zero-shot sobre 8 juegos AAA no vistos (Cyberpunk 2077, Black Myth: Wukong, Red Dead Redemption 2, Elden Ring, Ghost of Tsushima, Forza Horizon 5, Kingdom Come: Deliverance II y Resident Evil 4) a 1536x864, con 3 fotogramas recursivos en FP16. Las cifras son PSNR en dB; entre parentesis, la ganancia frente a Catmull-Rom5 y el ratio de nitidez de borde.

| Modelo | Parametros / tamano | 1,5x Natural | 2,0x Natural | 2,25x Natural | 1,5x HUD CJK/EN | 2,0x HUD CJK/EN | 2,25x HUD CJK/EN |
|---|---|---|---|---|---|---|---|
| Catmull-Rom5 (baseline) | — | 34,268 | 33,512 | 31,561 | 18,983 | 18,134 | 17,014 |
| Prism K2 Flash-400K (`PRSN v7`) | 367K / 0,70 MB | 35,403 (+1,134) | 34,077 (+0,565) | 32,190 (+0,629) | 20,207 (+1,224) | 18,608 (+0,474) | 17,400 (+0,386) |
| Prism K2.5 Temporal-SR (`PRSN v8`) | 368K / 0,70 MB | 35,556 (+1,288) | 34,357 (+0,845) | 32,249 (+0,688) | 20,461 (+1,478) | 19,175 (+1,041) | 17,438 (+0,424) |
| Delta K2.5 frente a K2-Flash | +1,3K (+0,003 MB) | +0,153 dB | +0,280 dB | +0,059 dB | +0,254 dB | +0,567 dB | +0,038 dB |

Rendimiento en silicio real (Adreno 830 a 1100 MHz, ChromaVK 27.0.6):

| Resolucion y ruta | TSR+NN | 2x FG neural | 3x FG neural | Smoke PSNR |
|---|---|---|---|---|
| 640x360 a 1600x900 (Track B MV) | 7,21 ms | 1,84 ms | 1,65 ms | 27,27 dB |
| 854x480 a 1920x1080 (Track B MV) | 11,14 ms | 1,95 ms | 1,78 ms | 29,73 dB |
| 640x360 a 1600x900 (Track A OF) | 7,69 ms | 2,45 ms | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: no se publica cifra explicita. Por el tamano (0,703 MB FP16) y el presupuesto temporal del pipeline, la huella de pesos es inferior a 1 MB; el consumo dominante corresponde a los buffers de historial HR y profundidad, no cuantificados en la model card.
- GPU recomendadas: Qualcomm Adreno 830 (Snapdragon 8 Elite, Xiaomi Pad 8 Pro) como objetivo principal; cualquier GPU con compute Vulkan y soporte FP16 es candidata segun la documentacion.
- Cabe en GPU de consumidor: si, siempre que exponga compute Vulkan y FP16; no se detallan pruebas en RTX, Radeon o Arc.
- Opciones de despliegue: ChromaVK 27.0.6 (shaders Vulkan compute), daemon y herramientas PRISM en el repositorio Project-ChromaOS/Prism; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen).
- Aceleracion adicional: NPU Hexagon HVX opcional en Adreno 830.
- Latencia y throughput: 7,21 ms (640x360 a 1600x900) y 11,14 ms (854x480 a 1920x1080) en TSR+NN; 1,65-2,45 ms por fotograma generado con PRISM-FG K2 segun resolucion y ruta.

## Comparativa con modelos similares

La comparativa se limita a los modelos de la propia familia Prism, ya que no se dispone de cifras de PRISM frente a FSR, DLSS o XeSS en la informacion proporcionada (la matriz de caracteristicas de la model card solo marca funcionalidades, no rendimiento).

| Modelo | Parametros / tamano | Tipo | PSNR 2,0x Natural (vs CR5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prism K2.5 Temporal-SR (`PRSN v8`) | 368K / 0,70 MB | Temporal (3 fotogramas) | 34,357 (+0,845) | GPL-3.0-or-later | Repo HF sin pesos publicados (0,0 GB) |
| Prism K2 Flash-400K (`PRSN v7`) | 367K / 0,70 MB | Un solo fotograma | 34,077 (+0,565) | no disponible en la card | Repo HF referenciado |
| Prism K2 Pro-600k (`PRSN v6`) | no disponible | Un solo fotograma | no disponible | no disponible en la card | Repo HF referenciado |
| PRISM-FG K2 (`PRFG v1`) | no disponible | Generacion de fotogramas | no aplica | no disponible en la card | Repo HF referenciado |

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene pesos (tamano 0,0 GB) y registra 0 descargas y 0 likes, por lo que no es instalable directamente desde esta ficha.
- La licencia GPL-3.0-or-later es copyleft: integrar el modelo o los shaders asociados en un producto propietario obliga a liberar el codigo derivado bajo la misma licencia.
- Los benchmarks publicados se evaluan en el propio pipeline de ChromaVK sobre juegos AAA concretos, con autorreporte; no constan evaluaciones independientes ni en otras GPU.
- El PSNR en HUD disminuye de forma clara al aumentar el factor de escala (20,461 dB a 1,5x frente a 17,438 dB a 2,25x), indicando perdida progresiva de nitidez en texto a escalas altas.
- El rendimiento depende de disponer de motion vectors del motor o, en su defecto, de optical flow, con la latencia mayor de la ruta Track A (7,69 ms frente a 7,21 ms a 640x360).
- No se documentan entrenamiento, composicion del dataset ni evaluacion de sesgos; como modelo de imagen, el riesgo de artefactos se concentra en texto, patrones de alta frecuencia y escenas con movimiento irregular.
- No es un modelo de lenguaje ni soporta texto, audio, tool calling o agentes.
- Los datos de rendimiento en Adreno 830 corresponden a una GPU concreta a 1100 MHz; no se garantizan en otros chips ni frecuencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mycode002/Prism-K2.5-Temporal-SR
- Driver y shaders (Mesa-Chromaos): https://github.com/Project-ChromaOS/Mesa-Chromaos
- Daemon y herramientas PRISM: https://github.com/Project-ChromaOS/Prism
- Modelo complementario de generacion de fotogramas: https://huggingface.co/mycode002/Prism-FG-K2
- Modelo hermano de un solo fotograma (K2 Flash-400K): https://huggingface.co/mycode002/Prism-K2-Flash-400K
- Modelo hermano de un solo fotograma (K2 Pro-600k): https://huggingface.co/mycode002/Prism-K2-Pro-600K
