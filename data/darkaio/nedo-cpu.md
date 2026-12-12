# darkaIO/nedo-cpu

## Resumen

NeDO (Neural Deformable Objects) es un simulador de tela basado en aprendizaje que combina un solver físico con redes neuronales para predecir la deformación de tejidos y objetos deformables. Este repositorio, `darkaIO/nedo-cpu`, es un port no oficial del proyecto original [zhojyu/nedo](https://github.com/zhojyu/nedo) (commit `5f9e94f`) que permite ejecutar los modelos y el solver upstream sin necesidad de GPU, usando únicamente CPU mediante NVIDIA Warp en modo CPU y PyTorch.

El modelo resuelve el problema de simular tela de forma realista y estable a velocidades interactivas sin depender de hardware CUDA. Incluye los checkpoints originales sin modificar (`2026-12-05.pt` y `2026-12-08.pt`) y reemplaza únicamente las partes específicas de dispositivo (kernel de colisión, lanzamientos de Warp, guardas de CUDA). La arquitectura combina un optimizador aprendido con energías físicas y pasos de solver, no es un transformer de lenguaje.

Es relevante porque democratiza la simulación neuronal de tela en hardware convencional y añade un runtime WebAssembly para ejecutarlo en el navegador. No obstante, los pesos están restringidos a uso no comercial (investigación), ya que derivan de datos AMASS y SMPL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Simulador neuronal híbrido: red neuronal + solver físico con energías, sobre NVIDIA Warp |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es modelo de lenguaje) |
| Tipos de cuantizacion | fp32 (eager), `torch.compile` (exacto por defecto), bf16 (opt-in, ~2x más deriva) |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | Código Apache-2.0; pesos solo uso no comercial / investigación |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El sistema combina un solver de simulación de tela con energías físicas (estiramiento, flexión, colisión) y una red neuronal que actúa como optimizador aprendido para acelerar la convergencia del solver. La parte de colisión usa una broad phase tipo hash, originalmente implementada en Triton para GPU y reimplementada en este port como un gemelo Warp para CPU (`nedo/collision/hash_cpu.py`). El port añade paralelización por hilos de los kernels CPU de Warp (`nedo/cpu_parallel.py`), un parche de atomicidad real para Warp 1.18 (`tools/patch_warp_cpu_atomics.py`) y guardas de dispositivo en el solver y la configuración.

Los pesos son los checkpoints upstream sin cambios. Según la model card, el entrenamiento original usa movimientos del VTO-Dataset, que a su vez emplea AMASS (no comercial), y cuerpos de ejemplo convertidos desde SMPL. No se detalla en la información proporcionada el número de tokens, la composición exacta del dataset ni si hubo RLHF/DPO, ya que no es un modelo de lenguaje. La innovación técnica destacable es la ejecución 1:1 del solver y la red en CPU, más un runtime WebAssembly con SIMD y hasta 8 hilos para navegador.

## Capacidades

- Simulación de tela y objetos deformables con dinámica caótica realista.
- Ejecución del solver y la red neuronal sin GPU, en CPU x86-64.
- Modos de red en CPU: `compile` (exacto y más rápido), `fp32` (eager) y `bf16` (más rápido, ~2x más deriva).
- Paralelización multihilo de kernels Warp CPU (hasta `min(cores, 16)` hilos por defecto).
- Comparación de rollouts contra salida GPU (`tools/compare_rollouts.py`).
- Autocomprobación de paralelización CPU (`tools/check_cpu_parallel.py`).
- Ejecución en navegador vía WebAssembly con SIMD y hasta 8 hilos (1 sin aislamiento cross-origin).
- Renderizado de resultados con PyVista e ImageIO-FFmpeg.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Investigación en simulación de tela sin GPU: laboratorios con estaciones de trabajo CPU pueden reproducir los experimentos upstream usando los mismos pesos y solver, sin adquirir hardware CUDA.
- Validación de ports y reproducibilidad: `tools/compare_rollouts.py` permite comparar la deriva por vértice frente a la ejecución GPU (7 mm media, 41 mm p99) y verificar que el port es fiel.
- Demostraciones interactivas en navegador: el build WebAssembly en `wasm/` permite mostrar simulaciones de tela en una página web sin servidor ni GPU, útil para divulgación o docencia.
- Prototipado de escenas de ropa: los configs `rumba`, `two-layers`, `basketball`, etc. permiten probar prendas y parámetros físicos antes de llevar la simulación a producción.
- Benchmarking de CPUs para cargas Warp: las tablas de rendimiento (Ryzen 7 7840HS a 158 ms/paso, Xeon E5-2683 v3 a ~875 ms/paso) sirven para dimensionar hardware en pipelines de simulación.
- Integración en pipelines de render offline: `infer.py` + `render.py` generan secuencias de simulación y vídeo en máquinas sin GPU, adecuado para previsualización de animaciones.
- Experimentación con modos de red (bf16 vs compile): permite medir el compromiso entre velocidad y precisión en dinámicas caóticas.

## Benchmarks y rendimiento

Resultados medidos el 2026-12-09 con el checkpoint `2026-12-08.pt`:

| Hardware | rumba (1452 pasos) | two-layers (4040 pasos) |
|---|---|---|
| RTX 4090 (ruta CUDA upstream, referencia) | 3,5 ms/paso (5,0 s) | 2,6 ms/paso (10,45 s) |
| Ryzen 7 7840HS, 8C/16T, en reposo | 158 ms/paso | ~330 ms/paso |
| Ryzen 7 7840HS con otra carga | 205–228 ms/paso (bf16: 153) | no disponible |
| Xeon E5-2683 v3 (WSL) | ~875 ms/paso serie, ~940 con hilos | no disponible |

Precisión frente a la ejecución GPU: el p99 de estiramiento de aristas es 1,14 en ambas, con cero penetraciones de cuerpo y cero aristas defectuosas en ambas. La deriva por vértice respecto a GPU es 7 mm de media y 41 mm p99; dos ejecuciones CPU difieren entre sí de forma similar (5,4 mm / 32 mm), lo que indica que la deriva proviene de la dinámica caótica de la tela, no del port.

## Requisitos de hardware

- VRAM estimada: no aplica; el port está diseñado para ejecutarse sin GPU.
- GPU recomendadas: no requeridas. La ruta CUDA upstream funciona en RTX 4090 (referencia de 3,5 ms/paso en rumba); el port CPU no necesita GPU.
- Cabe en cualquier CPU x86-64 moderna; probado en Ryzen 7 7840HS (8C/16T) y Xeon E5-2683 v3.
- En CPUs de servidor antiguas el multihilo apenas ayuda; se recomienda `NEDO_CPU_THREADS=1`.
- Despliegue: entorno Python 3.12 con `torch==2.14.1+cpu`, `warp-lang==1.18.0`, `pyvista`, `imageio-ffmpeg`; también runtime WebAssembly en navegador.
- Latencia: 158 ms/paso en Ryzen 7 7840HS en reposo; ~330 ms/paso en two-layers; ~875 ms/paso en Xeon E5-2683 v3.
- Variables de entorno: `NEDO_DEVICE` (auto/cpu), `NEDO_CPU_THREADS` (por defecto `min(cores, 16)`), `NEDO_CPU_MIN_ROWS` (2048), `NEDO_CPU_NET` (compile/fp32/bf16).

## Comparativa con modelos similares

| Modelo | Tipo | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|
| nedo-cpu (este repo) | Port CPU de NeDO completo | CPU x86-64, WebAssembly | Código Apache-2.0; pesos no comercial | Hugging Face, GitHub |
| NeDO upstream (zhojyu/nedo) | Simulador neuronal de tela original | GPU CUDA | Código Apache-2.0; pesos no comercial | GitHub |
| TinyNeDO | Versión reducida reentrenada, tiempo real | WebGPU | no disponible | GitHub |

No se dispone de datos de benchmarks comparativos entre TinyNeDO y este port en la información proporcionada.

## Limitaciones y advertencias

- Los pesos están restringidos a uso no comercial / investigación; derivan de AMASS (no comercial) y SMPL. El repositorio no concede derechos más allá de los del upstream.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni capacidades multilingües.
- La deriva por vértice frente a GPU es de 7 mm media y 41 mm p99, atribuida a la dinámica caótica de la tela.
- El modo bf16 introduce aproximadamente el doble de deriva que `compile`.
- En CPUs de servidor antiguas el multihilo apenas mejora el rendimiento; puede requerir `NEDO_CPU_THREADS=1`.
- El parche de atomicidad `patch_warp_cpu_atomics.py` solo soporta Warp 1.18.0 y debe aplicarse una vez por instalación.
- Las escenas de prendas (rumba, two-layers, basketball, etc.) requieren descargar los assets de ejemplo upstream (`nedo-examples.zip`) y descomprimirlos en `../nedo-examples/`.
- En navegador, sin aislamiento cross-origin solo se usa 1 hilo.
- No afiliado ni respaldado por los autores de NeDO.

## Enlaces

- Hugging Face: https://huggingface.co/darkaIO/nedo-cpu
- Demo en navegador: https://darka.io/nedo/
- Repositorio upstream NeDO: https://github.com/zhojyu/nedo
- Issue de licencia upstream: https://github.com/zhojyu/nedo/issues/3
- TinyNeDO: https://github.com/wrong-nebula/tinyNeDO
- VTO-Dataset: https://github.com/isantesteban/vto-dataset
- SMPL: https://smpl.is.tue.mpg.de
- Assets de ejemplo (nedo-examples.zip): https://www.dropbox.com/scl/fo/j3puihucujjhusfx2c032/AGu0QpQhrjpCZPbdRH5TAwk?rlkey=v2drpf47bvf4g9t86a9f67jxh&st=k2y2y1oq&dl=0
