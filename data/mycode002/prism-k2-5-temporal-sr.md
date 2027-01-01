# mycode002/Prism-K2.5-Temporal-SR

## Resumen

Prism K2.5 Temporal-SR (nombre interno `PRSN v8`) es un modelo neuronal de superresolucion temporal en tiempo real desarrollado por el usuario mycode002, pensado como pieza por defecto del stack Project ChromaOS PRISM sobre Vulkan Compute y GPUs Qualcomm Adreno. Resuelve el problema de reescalar una senal de baja resolucion (tipicamente 540p) a 1080p aprovechando informacion temporal entre fotogramas consecutivos, algo critico en videojuegos donde el coste por fotograma en movil es muy ajustado.

El modelo tiene 16 capas y 368.252 parametros en FP16 (0.703 MB), lo que lo convierte en una red extremadamente compacta disenada para ejecutarse en shaders de computo Vulkan (`prism_nn_in_temporal.comp`) dentro de ChromaVK 27.0.7. Su innovacion principal es un empaquetador de historial temporal de 12 canales con subpixeles 2x2 de alta resolucion, que fusiona RGB de baja resolucion, luma subpixel, croma (Co, Cg), confianza, error temporal e historial de alta frecuencia directamente en la capa 0.

Es relevante ahora porque, segun la documentacion del autor, iguala o supera en PSNR y SSIM a FSR 3.1-TSR y a AMD FSR 4.1.2 en modo temporal sobre 88 juegos AAA no vistos, con un coste de 5,75 ms por fotograma a 540p→1080p y 4,93 W de consumo total de placa en un Xiaomi Pad 8 Pro con Snapdragon 8 Elite. El repositorio de Hugging Face aparece con 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de 16 capas para superresolucion temporal, ejecutada como shader de computo Vulkan (kernel `prism_nn_in_temporal.comp`) |
| Parametros totales | 368.252 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP16 (0.703 MB); no se documentan otras precisiones |
| Idiomas soportados | No disponible (modelo de imagen/video, sin texto) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | No disponible (se menciona GPU shader / kernel Vulkan y libreria PyTorch en los metadatos, pero no el formato exacto de los pesos) |

## Arquitectura y entrenamiento

Prism K2.5 Temporal-SR es una red convolucional de 16 capas y 368.252 parametros en FP16. La entrada no es una imagen unica, sino un paquete temporal de 12 canales construido por el empaquetador `prism_nn_in_temporal.comp`: RGB de baja resolucion del fotograma actual, cuatro tomas de luma subpixel 2x2 de alta resolucion, croma (Co, Cg), un canal de confianza, un canal de error temporal y un canal de historial de alta frecuencia. Todo ello se fusiona en la capa 0 y se procesa con convoluciones que se ejecutan sobre Vulkan Compute.

El despliegue real se apoya en ChromaVK 27.0.7, que aporta una ventana deslizante de registros LDS de 4 filas (`prism_conv_v7`) y una cache batcheada de pesos 1x1 en LDS, junto con una rejilla movil inteligente de 576x320 que preserva la relacion de aspecto. El modelo se evalua con jitter subpixel Halton y vectores de movimiento en el modo temporal de 3 fotogramas. La documentacion no detalla el numero de tokens ni la composicion del dataset de entrenamiento, ni si se empleo RLHF o DPO (no aplica en un problema de regresion de imagen), ni el pipeline exacto de generacion de pares baja/alta resolucion. Tampoco se especifica si la cuantizacion a FP16 se realizo mediante entrenamiento con precision mixta o post-entrenamiento.

## Capacidades

- Superresolucion temporal 2x (y por extension 2x/3x/4x segun el stack), con resolucion nominal 960x540 -> 1920x1080 en el dispositivo de referencia.
- Fusion de informacion temporal entre fotogramas utilizando vectores de movimiento y flujo optico PyrSAD de 2 niveles.
- Estabilizacion temporal recursiva documentada durante 300 fotogramas continuos a 60 FPS sin divergencia de deriva cromatica.
- Integracion con generacion de fotogramas intermedios (MFG) mediante el modelo complementario PRISM-FG K2 (`PRFG v1`), lo que permite multiplicar la tasa de refresco efectiva.
- Ejecucion en tiempo real en Vulkan Compute sobre Qualcomm Adreno 830, con variantes de intervalo (`PRISM_NN_INTERVAL=2`) que amortizan el coste a 3,26 ms por fotograma.
- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Superresolucion en movil para videojuegos AAA: reescalar 540p a 1080p en un Xiaomi Pad 8 Pro con Snapdragon 8 Elite con un coste de 5,75 ms por fotograma y 4,93 W totales, lo que permite sostener 50 FPS con el presupuesto termico de un dispositivo pasivo.
- Generacion de fotogramas intermedios combinada con PRISM-FG K2: encadenar la superresolucion temporal con un modelo de interpolacion para pasar de 1x a 2x o 3x en la tasa de refresco, con plazos documentados de 7,48 ms (2x, INT=1) y 8,89 ms (3x, INT=1).
- Motor de reescalado en emuladores o portatiles con GPU Vulkan: al ser un kernel de computo Vulkan con una red de 0,7 MB, se puede integrar en cualquier pipeline grafico que use Vulkan Compute, no solo en el stack ChromaOS completo.
- Prototipado de pipelines de superresolucion neuronal temporal para investigacion en vision por computador, dado que los pesos y la descripcion del empaquetador de entrada estan disponibles en Hugging Face.
- Procesado offline de grabaciones de juego con calidad sub-1080p: aplicar el modelo como etapa de postprocesado sobre capturas 540p para evaluar la tasa PSNR/SSIM frente a FSR 3.1 o FSR 4.1.2 en un conjunto propio de juegos.
- Comparativa de algoritmos de upscaling en entornos academicos: usar los datos publicados de 88 juegos AAA y las curvas de estabilidad de 300 fotogramas como linea base para nuevos metodos de superresolucion temporal.

## Benchmarks y rendimiento

Evaluacion head-to-head en 2,0x (768x432 -> 1536x864) sobre 8 juegos AAA no vistos, con jitter Halton y vectores de movimiento identicos:

| Metodo | Parametros / Precision | PSNR (dB) | SSIM | Edge Ratio | Delta vs AMD FSR 4.1.2 (3f) |
|---|---|---|---|---|---|
| Bilinear | — | 32,355 | 0,9090 | 0,6855x | -1,297 dB |
| Catmull-Rom 5-tap (CR5) | — | 33,523 | 0,9290 | 0,8208x | -0,129 dB |
| FSR 3.1-style Analytical TSR (3f) | 0 (YCoCg Clip + RCAS) | 33,091 | 0,9188 | 0,7129x | -0,561 dB |
| AMD FSR 4.1.2 (1-Frame) | INT8 U-Net | 32,666 | 0,9144 | 0,7287x | -0,986 dB |
| AMD FSR 4.1.2 (3-Frame Temporal) | INT8 U-Net | 33,652 | 0,9280 | 0,7225x | 0,000 dB |
| Prism K2 Flash-400K (PRSN v7, 1f) | 367K / FP16 | 33,870 | 0,9370 | 1,0077x | +0,218 dB |
| Prism K2 Pro-600k (PRSN v6, 1f) | 593K / FP16 | 34,009 | 0,9380 | 0,9982x | +0,357 dB |
| Prism K2.5 Temporal-SR (PRSN v8, 3f) | 368K / FP16 (0,70 MB) | 34,617 | 0,9431 | 0,9149x | +0,965 dB |

Estabilidad temporal recursiva en 300 fotogramas continuos a 60 FPS (540p -> 1080p, sin vectores de movimiento):

| Secuencia (300f, 540p -> 1080p) | Metodo | PSNR medio | Deriva sesgo RGB (/255) | Retencion de bordes | Parpadeo temporal (/255) |
|---|---|---|---|---|---|
| Cyberpunk 2077 (conduccion/pan/neon) | FSR 3.1-TSR | 42,16 dB | 0,05 / 255 | 0,810x | 0,65 |
| Cyberpunk 2077 (conduccion/pan/neon) | PRISM K2.5 (27.0.7) | 42,01 dB | 0,04 / 255 | 0,978x | 0,66 |
| Cyberpunk 2077 (conduccion/pan/neon) | AMD FSR 4.1.2 | 44,57 dB | 0,03 / 255 | 0,837x | 0,54 |
| Black Myth: Wukong (follaje/pelo/orbita) | FSR 3.1-TSR | 28,01 dB | 0,07 / 255 | 0,773x | 1,11 |
| Black Myth: Wukong (follaje/pelo/orbita) | PRISM K2.5 (27.0.7) | 28,46 dB | 0,13 / 255 | 1,002x | 1,52 |
| Black Myth: Wukong (follaje/pelo/orbita) | AMD FSR 4.1.2 | 28,99 dB | 0,10 / 255 | 0,791x | 1,07 |

Rendimiento en Adreno 830 (Snapdragon 8 Elite, Xiaomi Pad 8 Pro), 1100 MHz, 400 fotogramas sostenidos, 960x540 -> 1920x1080:

| Modo | TSR+NN medio | FG total (ms/sub) | Total PRISM (P95 / P99) | Consumo placa | Temp GPU | Latencia estimada (@50fps base) |
|---|---|---|---|---|---|---|
| Track B 1x SR (INT=1) | 5,75 ms | — | 5,75 ms (5,82 / 5,85) | 4,93 W | 55,6 °C | 25,8 ms |
| Track B 1x SR (INT=2) | 3,26 ms | — | 3,26 ms (5,78 / 5,82) | 6,50 W | 67,5 °C | 23,3 ms |
| Track B 2x MFG (INT=1 / INT=2) | 5,75 / 3,26 ms | 1,73 ms | 7,48 / 4,99 ms (P99 7,58) | 5,70-6,41 W | 61,4 °C | 37,5-41,2 ms (+14,2 ms) |
| Track B 3x MFG (INT=1 / INT=2) | 5,76 / 3,26 ms | 3,13 ms (1,56 sub) | 8,89 / 6,39 ms | No disponible | No disponible | No disponible |

## Requisitos de hardware

- Inferencia medida sobre Qualcomm Adreno 830 (Snapdragon 8 Elite, Xiaomi Pad 8 Pro) a 1100 MHz, con 368.252 parametros en FP16 y 0,703 MB de pesos; no se especifica VRAM o memoria compartida exacta requerida.
- Compatibilidad declarada con GPUs Vulkan Compute en general, no solo Adreno; no se listan modelos de GPU de escritorio concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Al ser un modelo de 0,7 MB, el requisito de memoria es minimo; la limitacion practica proviene del soporte Vulkan Compute y de la integracion con ChromaVK 27.0.7 y sus shaders.
- Opciones de despliegue documentadas: ChromaVK 27.0.7 (driver/shaders `VK_CHROMA_prism`), PRISM Daemon & Tools (repositorio Project-ChromaOS/Prism); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision.
- Latencia y throughput medidos: 5,75 ms por fotograma a 1x con INT=1 (P99 5,85 ms), 3,26 ms con INT=2, y hasta 8,89 ms por fotograma en modo 3x MFG.

## Comparativa con modelos similares

| Modelo | Parametros / Precision | Contexto | PSNR (2x, 8 juegos) | SSIM (2x) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Prism K2.5 Temporal-SR (PRSN v8, 3f) | 368K / FP16 | Temporal 3 fotogramas | 34,617 dB | 0,9431 | GPL-3.0-or-later | Hugging Face (0 descargas) |
| Prism K2 Flash-400K (PRSN v7, 1f) | 367K / FP16 | 1 fotograma | 33,870 dB | 0,9370 | No disponible | Hugging Face |
| Prism K2 Pro-600k (PRSN v6, 1f) | 593K / FP16 | 1 fotograma | 34,009 dB | 0,9380 | No disponible | Hugging Face |
| AMD FSR 4.1.2 (3-Frame Temporal) | INT8 U-Net (no especificado) | Temporal 3 fotogramas | 33,652 dB | 0,9280 | Propietaria | Solo en productos AMD |
| FSR 3.1-style Analytical TSR (3f) | 0 (analitico) | Temporal 3 fotogramas | 33,091 dB | 0,9188 | No disponible | Implementacion analitica |

## Limitaciones y advertencias

- Modelo de vision dedicado a superresolucion temporal: no procesa texto, no tiene capacidades de lenguaje ni de razonamiento y no sirve para tareas fuera del reescalado de imagen.
- La licencia GPL-3.0-or-later es copyleft: cualquier distribucion de software que lo integre debe liberar tambien el codigo fuente bajo la misma licencia, lo que limita su uso en productos propietarios cerrados.
- Los datos de rendimiento y calidad provienen del propio autor, sobre un dispositivo concreto (Xiaomi Pad 8 Pro, Snapdragon 8 Elite) y un conjunto de juegos seleccionado; no hay evaluacion independiente disponible.
- En la comparativa de estabilidad de 300 fotogramas, en Black Myth: Wukong el modelo muestra mayor parpadeo temporal (1,52 frente a 1,11 de FSR 3.1-TSR) y mayor deriva de sesgo RGB (0,13/255 frente a 0,07/255), por lo que la ventaja en PSNR no se traduce necesariamente en mejor estabilidad perceptual.
- Requiere el stack ChromaVK 27.0.7 y los shaders `prism_nn_in_temporal.comp` y `prism_conv_v7`; fuera de ese entorno la ejecucion no esta documentada.
- El repositorio de Hugging Face tiene 0 descargas y 1 like, sin issues ni historial de uso comunitario; el proyecto depende de un unico autor y de dos repositorios de GitHub vinculados.
- No se documentan sesgos conocidos, comportamiento en escenas con oclusiones severas ni limites de resolucion distintos de 540p -> 1080p, por lo que su uso en otras resoluciones o relaciones de aspecto no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/mycode002/Prism-K2.5-Temporal-SR
- Driver y shaders ChromaVK (`VK_CHROMA_prism` 27.0.7): https://github.com/Project-ChromaOS/Mesa-Chromaos
- Modelo complementario de generacion de fotogramas (PRISM-FG K2, `PRFG v1`): https://huggingface.co/mycode002/Prism-FG-K2
- Modelo hermano de un fotograma Prism K2 Flash-400K (PRSN v7): https://huggingface.co/mycode002/Prism-K2-Flash-400K
- Modelo hermano de un fotograma Prism K2 Pro-600k (PRSN v6): https://huggingface.co/mycode002/Prism-K2-Pro-600K
- PRISM Daemon y herramientas: https://github.com/Project-ChromaOS/Prism
