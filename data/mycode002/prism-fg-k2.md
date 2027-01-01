# mycode002/Prism-FG-K2

## Resumen

PRISM-FG K2 (PRFG v1) es un modelo neuronal de generacion de fotogramas intermedios (Multi-Frame Generation, MFG) desarrollado por mycode002 para el proyecto ChromaOS PRISM, una pila de renderizado basada en Vulkan compute (ChromaVK 27.0.7). Su objetivo es interpolar y sintetizar fotogramas intermedios a 2x, 3x y 4x en tiempo real sobre GPU de Qualcomm Adreno 830 (Snapdragon 8 Elite / Xiaomi Pad 8 Pro), sustituyendo los heuristicos tradicionales de warp e inpainting en piramide por una composicion neuronal fusionada a resolucion completa.

El modelo es extremadamente pequeno: 231.256 parametros en FP16 (0.442 MB), repartidos en una cabeza Track-A FlowHead de 9 capas con cache y una SynthHead de 11 capas condicionada temporalmente por un factor α en el intervalo (0, 1). Esto le permite generar fotogramas intermedios en 1,56-1,73 ms por fotograma en Adreno 830, con un consumo de placa de 5,70-7,94 W segun el multiplicador.

Su relevancia actual es acotada pero especifica: es un componente abierto (GPL-3.0-or-later) integrado en un stack grafico concreto (ChromaOS PRISM y el puente FidelityFX de DX12), no un modelo de proposito general. El repositorio de Hugging Face tiene 0 descargas y 1 like, y no incluye pesos en el momento de la consulta (tamano del repo 0.0 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ligera de dos cabezas: Track-A FlowHead (9 capas, con cache) + SynthHead (11 capas, condicionada por α) |
| Parametros totales | 231.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por fotograma, no secuencial) |
| Tipos de cuantizacion | FP16 |
| Idiomas soportados | no disponible (sin entrada/salida de texto) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | Binario propio consumido por ChromaVK (`prism_fg_k2_fp16.bin`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo se divide en dos modulos funcionales que operan sobre la imagen y, opcionalmente, sobre vectores de movimiento. El Track-A FlowHead de 9 capas almacena en cache la informacion de flujo y puede operar en modo "Zero-MV" (sin vectores de movimiento); el SynthHead de 11 capas recibe el flujo y un parametro temporal α en (0, 1) para sintetizar el fotograma en la posicion relativa solicitada. Con α = 0.5 se obtiene 2x; con α = 1/3 y 2/3 se obtiene 3x; con α = 0.25, 0.5 y 0.75 se obtiene 4x. La composicion final se realiza en un unico shader de computo Vulkan (`prism_fg_neural_comp.comp`) a resolucion completa, en lugar de las cuatro pasadas de warp heuristico y pyramid inpainting.

No se dispone de informacion sobre el numero de tokens o fotogramas de entrenamiento, la composicion del dataset, el uso de RLHF/DPO (no aplica a un modelo de vision de este tipo) ni innovaciones de decodificacion especulativa. La informacion publicada indica que se evalua sobre un benchmark de 8 juegos AAA no vistos con paralaje y oclusion (disocclusion) y HUD, y sobre gameplay real a 60 FPS de *Cyberpunk 2077* y *Black Myth: Wukong* en modo Zero-MV.

## Capacidades

- Generacion de fotogramas intermedios (frame interpolation y multi-frame generation) a factores 2x, 3x y 4x.
- Condicionamiento temporal continuo mediante α, lo que permite tasas de refresco fraccionarias arbitrarias dentro de los multiplos soportados.
- Modo Track-B con vectores de movimiento (MV) y modo Track-A Zero-MV sin vectores de movimiento.
- Composicion a resolucion completa en una sola pasada fusionada sobre Vulkan compute.
- Inferencia en FP16 optimizada para GPU Adreno 830 y Vulkan compute.
- Ejecucion en tiempo real con frametimes de 1,56-1,73 ms por fotograma generado en el hardware objetivo.
- Integracion con el stack ChromaOS PRISM (ChromaVK 27.0.7) y el puente FidelityFX de DX12 (`chromaos-prism-ffx 1.1.0`).
- No soporta generacion de texto, razonamiento, codigo, tool calling ni agentes.
- No dispone de capacidades multilingues ni de procesamiento de audio o texto.

## Casos de uso

- Interpolacion de fotogramas en juegos AAA sobre dispositivos moviles con Snapdragon 8 Elite: el modelo sintetiza fotogramas intermedios a 2x/3x/4x en 1,73-4,69 ms por subfotograma, lo que permite elevar la tasa percibida de un juego a 60 FPS base sin rehacer el motor de render.
- Sustitucion de heuristicos de warp e inpainting en un motor Vulkan: al integrarse como shader de computo (`prism_fg_neural_comp.comp`), reemplaza cuatro pasadas heuristicas por una sola pasada y mejora PSNR en disocclusion entre +3,5 y +8,5 dB en el benchmark de paralaje.
- Retrocompatibilidad en puente DX12 via FidelityFX: mediante `chromaos-prism-ffx 1.1.0`, se puede aplicar generacion de fotogramas a titulos DX12 sin modificar el pipeline del juego.
- Modo Zero-MV para juegos sin vectores de movimiento accesibles: el Track-A opera sin MV y aun asi supera al heuristico PyrSAD (+0,385 a +1,431 dB) en gameplay real, util en titulos o emuladores que no exponen motion vectors.
- Grabacion y streaming de gameplay en tablets con Adreno 830: el coste de 5,70-7,94 W de placa y temperaturas de 61-64 °C a 400 fotogramas sostenidos lo hacen viable en un dispositivo con enfriamiento pasivo.
- Compilacion de tasas de refresco personalizadas en ChromaVK: el parametro α continuo permite fijar factores como 1/3 o 2/3 para ajustar la tasa de salida a la frecuencia del panel.
- Prototipado de investigacion en interpolacion neuronal ultraligera: con 231.256 parametros y 0,442 MB en FP16, sirve como referencia ejecutable de arquitecturas de dos cabezas con condicionamiento temporal.

## Benchmarks y rendimiento

Los datos publicados en la model card se presentan a continuacion. Todos corresponden a evaluaciones del autor.

Benchmark de 8 juegos AAA no vistos con paralaje, disocclusion y HUD (FP16):

| Modo | Baseline GT-MV | PRISM-FG K2 Track B | Disocclusion PSNR (Track B) | PRISM-FG K2 Track A (Zero-MV) |
|---|---|---|---|---|
| 2x (α = 0.50) | 31.712 dB (disocc 25.642) | 36.738 dB (+5.025 dB), SSIM 0.9792 | 34.194 dB (+8.553 dB) | 31.969 dB |
| 3x (α = 1/3, 2/3) | 32.709 dB (disocc 27.071) | 35.445 dB (+2.736 dB), SSIM 0.9750 | 31.840 dB (+4.769 dB) | 31.517 dB (disocc 27.222) |
| 4x (α = 0.25..0.75) | 34.802 dB (disocc 29.935) | 37.033 dB (+2.231 dB), SSIM 0.9781 | 33.456 dB (+3.522 dB) | 32.669 dB (disocc 28.452) |

Gameplay real a 60 FPS (*Cyberpunk 2077* + *Black Myth: Wukong*), Track A Zero-MV:

| Multiplicador | Linear Blend | PyrSAD | PRISM-FG K2 Track A | Ganancia vs Linear | Ganancia vs PyrSAD | SSIM / Edge |
|---|---|---|---|---|---|---|
| 2x | 29.041 dB | 31.293 dB | 32.724 dB | +3.683 dB | +1.431 dB | 0.9202 / 0.881x |
| 3x | 29.261 dB | 31.882 dB | 32.542 dB | +3.281 dB | +0.661 dB | 0.9216 / 0.899x |
| 4x | 28.872 dB | 31.087 dB | 31.472 dB | +2.600 dB | +0.385 dB | 0.9141 / 0.910x |

Rendimiento en Adreno 830 a 540p → 1080p (ChromaVK 27.0.7, 1100 MHz, 400 fotogramas sostenidos):

| Modo | FG total (ms/subfotograma) | PRISM completo (P99) | Consumo de placa | Temperatura GPU | Latencia estimada (@50 fps base) |
|---|---|---|---|---|---|
| Track B 2x (256x160) | 1.73 ms (1.73 ms/sub) | 7.48 ms (4.99 ms @ INT=2, P99 7.58) | 5.70-6.41 W | 61.4 °C | 37.5-41.2 ms (+14.2 ms) |
| Track B 3x (224x144) | 3.13 ms (1.56 ms/sub) | 8.89 ms (6.39 ms @ INT=2, P99 9.00) | 6.19-7.94 W | 62.5 °C | 44.0-48.2 ms (+20.7 ms) |
| Track B 4x (224x144) | 4.69 ms (1.56 ms/sub) | 10.45 ms (P99 10.57) | 7.54 W | 64.1 °C | 53.3 ms (+27.5 ms) |
| Track A 2x (256x160, Zero-MV) | 2.35 ms (2.35 ms/sub) | 8.96 ms (P99 9.07) | 7.19 W | 61.0 °C | 43.4 ms |
| Track A 3x (224x144, Zero-MV) | 3.81 ms (1.90 ms/sub) | 10.42 ms (P99 10.57) | 5.96 W | 61.7 °C | 50.7 ms |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el peso en FP16 es de 0,442 MB, por lo que el coste dominante son los buffers de imagen a 1920x1080.
- GPU objetivo principal: Qualcomm Adreno 830 (Snapdragon 8 Elite / Xiaomi Pad 8 Pro) con Vulkan compute y ChromaVK 27.0.7.
- GPU compatibles: cualquier GPU con soporte de shaders de computo Vulkan, aunque el modelo esta optimizado para Adreno 830 y no se publican cifras en otras GPU.
- Encaje en GPU de consumo: no se aportan datos de escritorio (RTX 4090, etc.); la arquitectura esta disenada para GPU integrada de movil.
- Opciones de despliegue: pila propietaria ChromaOS PRISM (ChromaVK 27.0.7), daemon PRISM Tools y puente DX12 `chromaos-prism-ffx 1.1.0`. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de vision.
- Latencia y throughput: 1,56-1,73 ms por fotograma generado en Track B; latencia completa de 37,5-53,3 ms segun multiplicador y modo, a 50 fps base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modo | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PRISM-FG K2 | 231.256 | No secuencial; interpolacion 2x/3x/4x con α en (0,1) | Hasta 36.738 dB en el benchmark del autor | GPL-3.0-or-later | Hugging Face (0 descargas, 0.0 GB, sin pesos visibles) |
| Prism K2.5 Temporal-SR (PRSN v8) | no disponible | no disponible (SR temporal complementario) | no disponible | no disponible | https://huggingface.co/mycode002/Prism-K2.5-Temporal-SR |
| Heuristicos clasicos (GT-MV, PyrSAD, Linear Blend) | 0 (no neuronales) | Basados en warp e inpainting por piramide | 29.041-34.802 dB en el mismo benchmark | no aplica | Implementaciones multiples en motores y emuladores |

No se dispone de modelos de interpolacion neuronal comparables en tamano con datos publicados en la informacion proporcionada; la comparativa se limita al modelo complementario del mismo autor y a los heuristicos estadisticos que el modelo sustituye.

## Limitaciones y advertencias

- El modelo es un componente de un stack propietario (ChromaOS PRISM / ChromaVK 27.0.7); sin ese entorno no es directamente ejecutable.
- El repositorio de Hugging Face tiene 0 descargas, 0.0 GB y no se listan pesos; la disponibilidad efectiva de los archivos no esta garantizada.
- Licencia GPL-3.0-or-later: impone obligaciones copyleft (distribucion de codigo fuente derivado) que pueden ser incompatibles con cierres propietarios en produccion.
- La generacion de fotogramas intermedios introduce latencia adicional: entre +14,2 y +27,5 ms segun el multiplicador, lo que penaliza la respuesta a la entrada.
- Los benchmarks son autorreportados y se evaluan en un unico chip (Adreno 830) y dos juegos reales; no hay validacion independiente ni cifras en GPU de escritorio.
- La calidad cae con el multiplicador: en gameplay real, la ganancia frente a PyrSAD baja de +1,431 dB en 2x a +0,385 dB en 4x.
- Riesgo de artefactos en zonas de disocclusion y texto HUD: la metrica "Edge" permanece por debajo de 1,0 (0,881-0,910), lo que indica perdida de nitidez de bordes.
- El modelo no admite texto, audio ni instrucciones; no es aplicable a tareas de lenguaje.
- No se documentan sesgos, idiomas ni datos de entrenamiento, lo que impide auditoria de origen de datos y de posibles sesgos visuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mycode002/Prism-FG-K2
- Companion Temporal-SR: https://huggingface.co/mycode002/Prism-K2.5-Temporal-SR
- Driver y shaders (Mesa-Chromaos): https://github.com/Project-ChromaOS/Mesa-Chromaos
- Daemon y herramientas PRISM: https://github.com/Project-ChromaOS/Prism
- Repositorio del sistema (puente FidelityFX): https://github.com/Project-ChromaOS/OS
