# mycode002/Prism-FG-K2

## Resumen

PRISM-FG K2 (`PRFG v1`) es un modelo neuronal de generacion de fotogramas intermedios (multi-frame generation, MFG) en tiempo real, desarrollado por el usuario mycode002 dentro del proyecto ChromaOS. Su proposito es sustituir las tecnicas heuristicas de interpolacion de movimiento (warp + inpainting en piramide) por una sintesis neuronal fusionada que genera fotogramas intermedios a 2x, 3x y 4x sobre un fotograma real.

El modelo es extremadamente compacto: 231.256 parametros en FP16 (0,442 MB), divididos en un FlowHead de 9 capas con cache y un SynthHead de 11 capas condicionado por tiempo. Esta disenado especificamente para Qualcomm Adreno 830 (Snapdragon 8 Elite) y GPU con computo Vulkan, con latencias medidas de 1,65-1,95 ms por fotograma generado.

Su relevancia reside en que demuestra que la interpolacion neuronal de fotogramas a resolucion completa es viable en hardware movil de gama alta con un presupuesto de parametros minimo, y en que ofrece un modo dual (Track B con vectores de movimiento del motor, Track A sin vectores) con calidad medida en dB de PSNR y SSIM sobre juegos AAA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal dual: FlowHead de 9 capas (residual, con cache) + SynthHead de 11 capas condicionado por tiempo (`α ∈ (0, 1)`) |
| Parametros totales | 231.256 (0,442 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision/interpolacion, no de texto) |
| Tipos de cuantizacion | FP16 (unico formato reportado) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | Binario propietario `prism_fg_k2_fp16.bin` (cargado por ChromaVK PRISM); libreria PyTorch |

## Arquitectura y entrenamiento

PRISM-FG K2 sigue la llamada "Route F3 Dual-Mode" y opera en dos modos. En Track B, el FlowHead se omite por completo y se alimentan vectores de movimiento reales del motor grafico (via el puente `chromaos-prism-ffx 1.1.0` sobre DX12 FidelityFX) junto con una guarda de disoclusion basada en doble profundidad y una capa alfa de UI independiente, todo ello hacia el SynthHead y una composicion fusionada a resolucion completa (`prism_fg_neural_comp.comp`). En Track A (modo universal sin vectores de movimiento), el FlowHead de 9 capas se ejecuta una sola vez por fotograma real y se reutiliza en los subfotogramas intermedios de 3x y 4x, refinando el flujo optico grueso antes de la sintesis, con proteccion por pixel para HUD estatico.

El SynthHead predice, para cualquier `α ∈ (0, 1)`, un desplazamiento de logit de oclusion por pixel, micro-flujos residuales bidireccionales `(Δmv₀, Δmv₁)` y un residual de detalle RGB acotado. En Adreno 830 bajo ChromaVK 27.0.6, el SynthHead se ejecuta por defecto a `256×160` (2x) o `224×144` (3x/4x), con la variable `PRISM_FG_RES` para sobrescribir la resolucion; segun el autor, esto es entre 1,73x y 1,96x mas rapido que a `384×256` sin fallos de GPU. No se detallan en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de fotogramas intermedios a 2x (`α=0.5`), 3x (`α=1/3, 2/3`) y 4x (`α=0.25, 0.5, 0.75`) con condicionamiento temporal continuo.
- Interpolacion con vectores de movimiento del motor (Track B) y sin ellos (Track A).
- Guarda de disoclusion por doble profundidad y proteccion de HUD estatico por pixel.
- Composicion alfa de UI independiente (Slot 3 nativo en Track B).
- Ejecucion en tiempo real sobre Vulkan compute en Adreno 830 a 1100 MHz.
- Compatibilidad con el puente DX12 FidelityFX (`chromaos-prism-ffx 1.1.0`).
- No es un modelo de lenguaje: no tiene capacidades de texto, codigo, tool calling ni agentes.

## Casos de uso

- Interpolacion de fotogramas en juegos AAA en dispositivos moviles: con Track B y vectores del motor se obtienen 36,738 dB de PSNR a 2x en escenas con paralaje y disoclusion, con 1,84-1,95 ms por fotograma a 900p/1080p, lo que permite duplicar la tasa de refresco percibida en Snapdragon 8 Elite.
- Modo universal sin acceso a vectores del motor (Track A): para emuladores, capturas de video o juegos que no exponen movimiento; logra 32,724 dB a 2x sobre gameplay real a 60 FPS, superando la heuristica PyrSAD en 1,431 dB.
- 4x en paneles de alta frecuencia: la reutilizacion del FlowHead entre subfotogramas reduce el coste del modo 4x a 1,78 ms por fotograma a 1080p en Track B.
- Integracion en compositores de escritorio o shells de consola con ChromaOS: el modelo se distribuye por defecto en `chromaos-prism >= 2.1.0-1` y se controla con variables de entorno (`CHROMAPRISM_FG`, `PRISM_NN_FG`, `PRISM_FG_MODEL`).
- Pipeline de mejora temporal combinado con super-resolucion: el modelo tiene un companero temporal SR (`Prism K2.5 Temporal-SR`, `PRSN v8`) para encadenar interpolacion y reescalado.
- Prototipado de investigacion en interpolacion neuronal de bajo coste: con 231.256 parametros sirve como linea base reproducible para comparar heuristicas de warp frente a sintesis aprendida en hardware Vulkan.

## Benchmarks y rendimiento

Benchmark de paralaje, disoclusion y HUD sobre 8 juegos AAA no vistos (FP16):

| Modo / multiplicador | Baseline (GT-MV heuristico) | Track B | Track B PSNR disoclusion | Track A (sin MV) |
|---|---|---|---|---|
| 2x (`α = 0.50`) | 31,712 dB (disocc. 25,642) | 36,738 dB (+5,025 dB) / SSIM 0,9792 | 34,194 dB (+8,553 dB) | 31,969 dB |
| 3x (`α = 1/3, 2/3`) | 32,709 dB (disocc. 27,071) | 35,445 dB (+2,736 dB) / SSIM 0,9750 | 31,840 dB (+4,769 dB) | 31,517 dB (disocc. 27,222) |
| 4x (`α = 0.25..0.75`) | 34,802 dB (disocc. 29,935) | 37,033 dB (+2,231 dB) / SSIM 0,9781 | 33,456 dB (+3,522 dB) | 32,669 dB (disocc. 28,452) |

Benchmark sobre gameplay real a 60 FPS (*Cyberpunk 2077* y *Black Myth: Wukong*, Track A sin MV):

| Multiplicador | Mezcla lineal | Heuristica PyrSAD | Track A | Ganancia vs lineal | Ganancia vs PyrSAD | SSIM / borde |
|---|---|---|---|---|---|---|
| 2x | 29,041 dB | 31,293 dB | 32,724 dB | +3,683 dB | +1,431 dB | 0,9202 / 0,881x |
| 3x | 29,261 dB | 31,882 dB | 32,542 dB | +3,281 dB | +0,661 dB | 0,9216 / 0,899x |
| 4x | 28,872 dB | 31,087 dB | 31,472 dB | +2,600 dB | +0,385 dB | 0,9141 / 0,910x |

Latencia medida en silicio real (Adreno 830 a 1100 MHz, ChromaVK 27.0.6):

| Salida | Track B `256×160` (2x) | Track B `224×144` (3x/4x) | Track A `256×160` | Track A `224×144` |
|---|---|---|---|---|
| 1600×900 | 1,84 ms | 1,65 ms | 2,45 ms | 2,23 ms |
| 1920×1080 | 1,95 ms | 1,78 ms | 2,66 ms | 2,45 ms |

## Requisitos de hardware

- El modelo ocupa 0,442 MB en FP16, por lo que el cuello de botella es el computo de sombreadores, no la memoria.
- Hardware objetivo: Qualcomm Adreno 830 (Snapdragon 8 Elite / Xiaomi Pad 8 Pro) con Vulkan compute en ChromaVK 27.0.6.
- GPU de escritorio: no se reportan datos para A100, H100 ni RTX 4090; la informacion indica soporte generico para GPU con computo Vulkan.
- Despliegue: controlado desde Chroma Gaming 1.4.2 y `chromaos-prism >= 2.1.0-1`; el puente DX12 FidelityFX (`chromaos-prism-ffx 1.1.0`) cubre Track B.
- Latencias: 1,65-1,95 ms por fotograma en Track B y 2,23-2,66 ms en Track A a 900p y 1080p.
- Throughput estimado: no disponible de forma explicita, aunque las latencias por fotograma implican mas de 500 fotogramas por segundo en Track B a 1080p.

## Comparativa con modelos similares

No hay en la informacion disponible una comparativa con otros modelos de generacion de fotogramas neuronales (por ejemplo, RIFE, FILM o EMA-VFI). La comparativa proporcionada es contra lineas base no neuronales:

| Metodo | Tipo | PSNR 2x (juegos AAA vistos) | Licencia | Disponibilidad |
|---|---|---|---|---|
| PRISM-FG K2 | Neuronal, 231.256 parametros | 36,738 dB (Track B) / 31,969 dB (Track A) | GPL-3.0-or-later | Hugging Face + ChromaOS PRISM |
| GT-MV heuristico (baseline) | Heuristica | 31,712 dB | No aplica | No aplica |
| PyrSAD heuristico | Heuristica | 31,293 dB (gameplay real) | No aplica | No aplica |

## Limitaciones y advertencias

- Modelo de vision especializado: no procesa texto, codigo ni tiene capacidad conversacional; los campos de idiomas y contexto no aplican.
- La licencia GPL-3.0-or-later es copyleft: integrar el modelo o sus derivados en productos propietarios exige cumplir obligaciones de liberacion de codigo fuente.
- El rendimiento publicado corresponde al autor y a un entorno concreto (ChromaVK 27.0.6, Adreno 830 a 1100 MHz); no hay verificacion independiente ni resultados de terceros.
- El repositorio en Hugging Face aparece vacio (0,0 GB, sin ficheros de pesos visibles), por lo que el binario `prism_fg_k2_fp16.bin` debe obtenerse a traves de la distribucion de ChromaOS PRISM.
- Track B depende del puente DX12 FidelityFX y de vectores de movimiento del motor; sin ellos se degrada al modo Track A, con PSNR inferior (31,969 dB frente a 36,738 dB a 2x).
- En contenido generado puede aparecer desenfoque en bordes (SSIM de borde medido entre 0,881x y 0,910x en gameplay real) y artefactos en disoclusiones severas.
- No hay informacion sobre sesgos, datos de entrenamiento ni pruebas fuera del ambito de videojuegos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mycode002/Prism-FG-K2
- Modelo companero de super-resolucion temporal: https://huggingface.co/mycode002/Prism-K2.5-Temporal-SR
- Driver y sombreadores (`VK_CHROMA_prism` 27.0.6): https://github.com/Project-ChromaOS/Mesa-Chromaos
- Repositorio del sistema ChromaOS: https://github.com/Project-ChromaOS/OS
- Daemon y herramientas PRISM: https://github.com/Project-ChromaOS/Prism
- No se han encontrado papers ni demos adicionales en la informacion disponible.
