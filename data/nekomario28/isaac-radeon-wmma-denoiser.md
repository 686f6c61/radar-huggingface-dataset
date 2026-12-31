# nekomario28/isaac-radeon-wmma-denoiser

## Resumen

`nekomario28/isaac-radeon-wmma-denoiser` (v2) es un denoiser neuronal para path tracing implementado como red MLP en FP16 y ejecutado mediante las instrucciones de matriz cooperativa de Vulkan (`VK_KHR_cooperative_matrix`) sobre GPU AMD Radeon. Lo desarrolla el usuario nekomario28 como parte del proyecto `isaac-radeon-bridge`, cuyo objetivo es habilitar renderizado path-traced en tiempo real con trazado de rayos por hardware en GPU Radeon dentro de NVIDIA Isaac Sim y Omniverse.

El modelo no sustituye a un U-Net de millones de parámetros: es un filtro híbrido muy compacto (2.128 pesos FP16, 4.256 bytes) que se aplica sobre un pre-filtrado Split-NRD y una pirámide bilateral de 4 escalas (1×1, 3×3, kernel de 13 taps con radio 3 y kernel de 17 taps con radio 7). La versión v2 añade estabilización temporal con reproyección por vectores de movimiento, comprobaciones de discontinuidad de normal y profundidad y una compuerta aprendida para evitar ghosting.

Su relevancia radica en dos factores: por un lado, demuestra que una red de apenas 2.128 parámetros puede reducir el ruido de 1 SPP en un factor de 21,41× manteniendo PSNR en el entorno de 31,5-37 dB; por otro, ofrece un shader WMMA para RDNA3/RDNA4 y un shader ALU portable para RDNA2 con resultados casi idénticos, lo que permite ejecutar el denoiser en GPUs Radeon de gama de escritorio como la RX 7800 XT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP denso 16 → 32 → 32 (skip residual) → 16, activación LeakyReLU(0.1), FP16, ejecutado con `VK_KHR_cooperative_matrix` (WMMA) o ALU portable |
| Parametros totales | 2.128 pesos FP16 (4.256 bytes); metadatos del Hub: 4.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen a imagen por píxel, con estado temporal de un frame) |
| Tipos de cuantizacion | FP16 únicamente; no se distribuyen versiones cuantizadas |
| Idiomas soportados | No disponible (no es un modelo de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (FP16), más cabecera C++20 `neural_denoise_weights.hpp` y shaders Vulkan SPIR-V/GLSL |

## Arquitectura y entrenamiento

La red es un perceptrón multicapa de tres capas con dimensión de entrada 16 y salida 16, un ensanchamiento intermedio a 32 y una conexión residual en la capa oculta. Las 8 operaciones `coopMatMulAdd` de 16×16×16 se ejecutan en el shader `shaders/radeon-pathtracer-neural-wmma.comp` sobre RDNA3 y RDNA4; para RDNA2 existe un shader equivalente (`shaders/radeon-pathtracer-neural-alu.comp`) con diferencias de 0,060/255 RMSE en Cornell y 0,064/255 en la prueba de ruido a 1 SPP respecto a la ruta WMMA. La estabilización temporal reproyecta el HDR denoisado del frame anterior con `motionVecBuf_`, descarta píxeles con discontinuidades de normal o profundidad, recorta el resultado al rango local de la envolvente espacial de 4 escalas y mezcla mediante una compuerta aprendida en el canal de salida 14 con un máximo de 0,65.

El entrenamiento se realizó con PyTorch sobre ROCm en una Radeon RX 7800 XT, sobre 25 pares de ruido y referencia a 128 SPP, con un total de 5.171.665 píxeles válidos extraídos de cinco escenas: `cornell_spheres`, `industrial_blocks`, `small_aperture_gi`, `warehouse_aisle` y `robotics_table`. No se indica en la model card el uso de RLHF, DPO ni datos sintéticos adicionales, ni el número de épocas o la función de pérdida exacta.

## Capacidades

- Eliminación de ruido de path tracing sobre buffers de color HDR, con entrada de 16 canales por píxel (color, guías de normal, profundidad, albedo y vectores de movimiento según la integración declarada).
- Filtrado espacial multiescala en combinación con un pre-filtrado Split-NRD y una pirámide bilateral de 4 escalas (1×1, 3×3, 13 taps con radio 3, 17 taps con radio 7).
- Estabilización temporal mediante reproyección con vectores de movimiento, comprobaciones de disco-oclusión y recorte al rango local para limitar el ghosting.
- Ejecución acelerada con matrices cooperativas de Vulkan en RDNA3 y RDNA4, y ejecución portable en ALU para RDNA2 con resultados prácticamente idénticos.
- Integración directa en C++20 mediante la cabecera `neural_denoise_weights.hpp` y en Vulkan 1.2 mediante los shaders del repositorio.
- No dispone de capacidades de texto, visión semántica, tool calling, agentes ni procesamiento de lenguaje natural.

## Casos de uso

- Previsualización en tiempo real en Isaac Sim y Omniverse: el denoiser se aplica en el pase de computo tras el trazado de 1 SPP para ofrecer una vista limpia en visores interactivos sobre GPU Radeon, manteniendo tiempos por frame compatibles con edición en directo.
- Renderizado final de escenas de robótica con presupuesto de muestras bajo: al combinar 1 SPP con la compuerta temporal se obtiene un ruido equivalente a 21,41× menor, útil en escenarios de `robotics_table` con movimiento de cámara controlado.
- Generación de datos sintéticos para entrenamiento de modelos de percepción: el pipeline genera pares ruidosos y limpios de forma rápida, lo que facilita la creación de datasets de imágenes HDR con ground truth para visión por computador.
- Simulación de escenas industriales con presupuesto de cómputo limitado: las escenas tipo `warehouse_aisle` se benefician de la reducción del 24,8% en métrica de agudeza 1:1 y del 17,3% en parpadeo respecto al filtrado puramente espacial.
- Validación y desarrollo de shaders en proyectos propios de Vulkan: la pareja de shaders WMMA y ALU sirve como referencia reproducible para implementar `VK_KHR_cooperative_matrix` en pipelines de cómputo con resultados contrastados por RMSE.
- Prototipado en estaciones de trabajo con GPU Radeon de consumo: la RX 7800 XT ejecuta el denoiser y los pases de path tracing completos en escenas de 960×540 y 1280×720, lo que permite desarrollar sin recurrir a GPUs de centro de datos.

## Benchmarks y rendimiento

| Benchmark | Split-NRD 5-pass À-Trous | WMMA v2 (RDNA3) | ALU v2 (RDNA2-portable) |
|---|---:|---:|---:|
| Cornell 1280×720 vs GT 256 SPP (PSNR) | 31,73 dB (floor -1,8) | 31,55 dB (floor -0,6; wall 0,22; glass 0,70) | 31,55 dB (0,060/255 RMSE frente a WMMA) |
| Escena tipo almacén 960×540 (Lap 1:1 / Blotch8 / Flicker) | 1,767 / 7,602 / 2,229 | 1,329 (-24,8%) / 7,547 / 1,842 (-17,3%) | 1,329 / 7,547 / 1,842 |
| Mesa de robótica 960×540 (PSNR / Lap 1:1 / Flicker) | 37,34 dB / 1,256 / 1,716 | 36,96 dB / 1,083 (-13,8%) / 1,506 | 36,96 dB / 1,083 / 1,507 |
| Reducción de ruido desde 1 SPP bruto (`dev.sh gpu`) | 18,0× | 21,41× (lap 13,52 → 0,63) | 21,41× (0,064/255 RMSE frente a WMMA) |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Inferencia en GPU AMD Radeon con soporte de Vulkan 1.2; la ruta WMMA requiere RDNA3 o RDNA4 (`VK_KHR_cooperative_matrix`), mientras la ruta ALU cubre RDNA2 y arquitecturas compatibles.
- Entrenamiento e inferencia de referencia probados en una AMD Radeon RX 7800 XT con PyTorch y ROCm; no se indica la VRAM exacta utilizada, solo que los pesos ocupan 4.256 bytes, por lo que el consumo está dominado por los búferes de la escena.
- La model card no proporciona requisitos de VRAM para inferencia ni suites de despliegue (vLLM, llama.cpp, Ollama o TGI); el despliegue es mediante Vulkan y los shaders del repositorio.
- El rendimiento se evalúa a 1280×720 y 960×540, con reducción de ruido de 21,41× a 1 SPP; no se publican latencias ni throughput en milisegundos por frame.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Ejecución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nekomario28/isaac-radeon-wmma-denoiser` v2 | 2.128 pesos FP16 | MLP + pirámide bilateral + estabilización temporal | Vulkan WMMA/ALU en Radeon RDNA2-4 | Apache-2.0 | Repo Hugging Face de 0,0 GB |
| Split-NRD 5-pass À-Trous (referencia en la model card) | No aplica (filtro no aprendido) | À-Trous multiescala | Vulkan | No disponible | Integrado en el mismo proyecto |
| DLSS Ray Reconstruction (comparado por el autor) | No disponible | Red neuronal de gran tamaño | RTX con NVIDIA | Propietaria | No disponible |
| U-Net denoisers de propósito general | Millones de parámetros (no disponible) | U-Net convolucional | Frameworks de aprendizaje profundo | Variable | No disponible |

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo no es un sustituto de un U-Net de millones de parámetros tipo DLSS Ray Reconstruction, sino un filtro híbrido sobre Split-NRD y una pirámide bilateral.
- La compuerta temporal tiene un máximo fijado en 0,65, por lo que la respuesta a cambios bruscos de iluminación o de geometría está acotada; el mecanismo mitiga el ghosting pero no lo elimina en situaciones extremas de movimiento.
- La reducción de ruido y el PSNR están medidos con escenas concretas (Cornell, almacén, mesa de robótica y `small_aperture_gi`); su generalización fuera de estos dominios no está documentada.
- Los benchmarks se han ejecutado en una RX 7800 XT; no hay datos para otras Radeon ni para integración con ViX de Intel o GPUs NVIDIA.
- La licencia Apache-2.0 permite uso comercial, pero el modelo depende de Splitt-NRD, shaders Vulkan propios y del proyecto `isaac-radeon-bridge`, cuyas condiciones de uso deben revisarse.
- No se documentan sesgos, alucinaciones ni idiomas, por no tratarse de un modelo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/nekomario28/isaac-radeon-wmma-denoiser
- Repositorio del proyecto: https://github.com/nekomario28/isaac-radeon-bridge
