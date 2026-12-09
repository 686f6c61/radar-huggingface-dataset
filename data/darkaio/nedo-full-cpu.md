# darkaIO/nedo-full-cpu

## Resumen

nedo-full-cpu es un port no oficial del simulador de tela NeDO que ejecuta los modelos y el solver originales de upstream íntegramente en CPU, sin necesidad de GPU. Lo publica el usuario darkaIO en Hugging Face y redistribuye sin cambios los checkpoints oficiales del proyecto NeDO (commit `5f9e94f`). El modelo resuelve un problema concreto: el simulador NeDO original exige CUDA y una GPU NVIDIA, lo que limita su uso en entornos de investigación sin acelerador. Este port sustituye únicamente las partes dependientes del dispositivo (kernel de colisión, atomics de Warp, gestión de memoria fijada) y mantiene idénticos los pesos, las energías y los pasos del solver.

No se trata de un modelo de lenguaje ni de un transformer generativo: es un simulador físico de tela basado en un optimizador aprendido (learned optimizer) que predice actualizaciones de posición de vértices para resolver restricciones de cloth en tiempo de simulación. La arquitectura combina una red neuronal que propone pasos con un solver de energías físicas, implementado sobre PyTorch y NVIDIA Warp. El repositorio incluye dos checkpoints (`2026-12-05.pt` y `2026-12-08.pt`), un runtime WebAssembly para ejecutarlo en navegador y herramientas de comparación contra la salida de GPU.

Es relevante ahora porque demuestra que un simulador de tela con optimizador aprendido puede ejecutarse en hardware de consumo y en el navegador con una deriva numérica acotada (7 mm de media, 41 mm en p99 frente a la referencia CUDA), lo que abre la puerta a demos interactivas y a investigación reproducible sin GPU. La licencia del código es Apache-2.0, pero los pesos y los datos de ejemplo son de uso exclusivamente no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Simulador de tela con learned optimizer: red neuronal (PyTorch) acoplada a un solver de energías físicas sobre NVIDIA Warp |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | fp32 (eager), bf16 (opt-in, aproximadamente 2x mas deriva), `torch.compile` por defecto (exacto) |
| Idiomas soportados | no aplica |
| Licencia | Codigo Apache-2.0; pesos y datos de ejemplo solo para investigacion no comercial |
| Formato de pesos | Checkpoints PyTorch (`.pt`): `checkpoints/2026-12-05.pt` y `checkpoints/2026-12-08.pt` |
| Hardware objetivo | CPU x86-64 (probado en Linux con Python 3.12, `torch==2.14.1+cpu`, `warp-lang==1.18.0`) |
| Runtime adicional | WebAssembly (SIMD, hasta 8 hilos) para navegador |
| Dependencias clave | PyTorch, NVIDIA Warp 1.18.0, pyvista, imageio-ffmpeg |

## Arquitectura y entrenamiento

El sistema es un simulador de tela que combina un optimizador aprendido con un solver físico. La red neuronal predice actualizaciones sobre el estado de la malla de tela, y el solver aplica pasos sobre energías físicas (estiramiento, flexión, colisión) para mantener las restricciones. El port mantiene sin cambios los pesos, las energías y los pasos del solver originales; solo se reemplazan los componentes dependientes de CUDA: un gemelo en CPU del broad phase de colisión basado en Triton (`nedo/collision/hash_cpu.py`), un reparto de lanzamientos de kernels Warp entre hilos (`nedo/cpu_parallel.py`) y un parche que convierte los atomics de Warp en atomics reales en CPU (`tools/patch_warp_cpu_atomics.py`, solo compatible con Warp 1.18.0).

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni si hubo RLHF o DPO, porque no es un modelo de lenguaje y la model card no detalla el proceso de entrenamiento. Sí se indica el origen de los datos: las mociones de entrenamiento provienen de VTO-Dataset, que a su vez usa AMASS (licencia de investigación no comercial), y los cuerpos de ejemplo se convierten desde SMPL. La innovación técnica del port es la paralelización de kernels Warp en CPU mediante hilos (Warp 1.18 los ejecuta en serie de forma nativa) y el modo de red `torch.compile` por defecto, que es exacto y el más rápido en precisión completa.

## Capacidades

- Simulación de tela (cloth simulation) con resolución de colisiones y restricciones de estiramiento y flexión.
- Ejecución íntegra en CPU, sin GPU, con selección automática del dispositivo y forzado mediante `NEDO_DEVICE=cpu`.
- Paralelización multihilo de kernels Warp en CPU, configurable con `NEDO_CPU_THREADS` (por defecto `min(cores, 16)`) y umbral de reparto `NEDO_CPU_MIN_ROWS` (2048 filas por defecto).
- Modos de red: `compile` (exacto, más rápido en precisión completa), `fp32` eager y `bf16` (más rápido, aproximadamente el doble de deriva).
- Ejecución en navegador mediante WebAssembly con SIMD y hasta 8 hilos (un hilo en páginas sin aislamiento cross-origin).
- Renderizado de resultados con pyvista e imageio-ffmpeg (`render.py`).
- Escenas incluidas sin descargas adicionales: `sphere`, `beam-mass-ratio` y `beam-stiffness-ratio`; escenas de prendas (rumba, two-layers, basketball, etc.) requieren los assets de ejemplo de upstream.
- Herramientas de verificación: `tools/check_cpu_parallel.py` (autocomprobación de hilos) y `tools/compare_rollouts.py` (comparación de rollouts contra la salida de GPU).

## Casos de uso

- Investigación en simulación física sin GPU: laboratorios con estaciones de trabajo CPU pueden reproducir los experimentos de NeDO sin adquirir hardware NVIDIA, usando los mismos checkpoints y solver.
- Demos interactivas en navegador: el build WebAssembly permite simular tela en tiempo real en el navegador del usuario sin servidor ni GPU, adecuado para divulgación y prototipos de producto.
- Validación de ports y reproducibilidad: `tools/compare_rollouts.py` permite comparar la salida de CPU contra la referencia CUDA y cuantificar la deriva (7 mm media, 41 mm p99), útil para auditar portes a otros backends.
- Docencia de simulación numérica: las escenas `sphere` y `beam-*` se generan en código y no requieren assets externos, lo que facilita montar prácticas reproducibles sobre optimizadores aprendidos y solvers de restricciones.
- Pruebas de regresión en CI sin acelerador: el modo `torch.compile` exacto y la autocomprobación de hilos permiten integrar la simulación en pipelines de integración continua sobre runners CPU.
- Prototipado de efectos de vestuario: las escenas de prendas (rumba, two-layers, basketball) permiten evaluar el comportamiento de la tela en configuraciones realistas antes de escalar a producción con GPU.

## Benchmarks y rendimiento

Resultados medidos el 2026-12-09 con el checkpoint `2026-12-08.pt`:

| Hardware | rumba (1452 pasos) | two-layers (4040 pasos) |
|---|---|---|
| RTX 4090 (ruta CUDA de upstream, referencia) | 3.5 ms/paso (5.0 s) | 2.6 ms/paso (10.45 s) |
| Ryzen 7 7840HS, 8C/16T, en reposo | 158 ms/paso | ~330 ms/paso |
| Ryzen 7 7840HS con otra carga | 205–228 ms/paso (bf16: 153) | no disponible |
| Xeon E5-2683 v3 (WSL) | ~875 ms/paso en serie, ~940 con hilos | no disponible |

Precisión frente a la ejecución en GPU: el p99 de estiramiento de aristas es 1.14 en ambas, con cero penetraciones del cuerpo y cero aristas defectuosas en ambas. La deriva por vértice respecto a GPU es de 7 mm de media y 41 mm en p99; dos ejecuciones en CPU difieren entre sí de forma similar (5.4 mm / 32 mm), lo que indica que la deriva procede de la dinámica caótica de la tela y no del port.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el port está diseñado para ejecutarse sin GPU.
- GPU recomendadas: no requiere GPU. La referencia de velocidad es una RTX 4090 con la ruta CUDA de upstream (3.5 ms/paso en rumba).
- CPU probadas: Ryzen 7 7840HS (8C/16T) a 158 ms/paso en reposo y Xeon E5-2683 v3 a ~875 ms/paso en serie. En CPUs de servidor antiguas el multihilo apenas ayuda; se recomienda `NEDO_CPU_THREADS=1`.
- Cabe en hardware de consumo: sí, cualquier CPU x86-64 con Python 3.12; también en navegador vía WebAssembly.
- Opciones de despliegue: ejecución local con PyTorch CPU y NVIDIA Warp 1.18.0, y runtime WebAssembly en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: entre 158 y 940 ms/paso según CPU y carga; el modo bf16 reduce el tiempo (153 ms/paso frente a 205–228 en la misma máquina) a costa de aproximadamente el doble de deriva.

## Comparativa con modelos similares

| Modelo | Enfoque | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|
| nedo-full-cpu (este) | Port CPU del simulador NeDO completo, pesos sin cambios | CPU x86-64, WebAssembly | Codigo Apache-2.0; pesos solo investigación no comercial | Hugging Face y demo en darka.io/nedo |
| NeDO (upstream) | Simulador de tela original con learned optimizer | GPU NVIDIA con CUDA | Código Apache-2.0; pesos solo investigación no comercial | GitHub zhojyu/nedo |
| TinyNeDO | Versión reducida reentrenada, en tiempo real | WebGPU en navegador | no disponible | GitHub wrong-nebula/tinyNeDO |

No se dispone de datos de benchmarks comparativos entre estas tres implementaciones más allá de los tiempos de paso recogidos en la sección anterior.

## Limitaciones y advertencias

- Los pesos y los datos de ejemplo son de uso exclusivamente no comercial e investigación: las mociones provienen de VTO-Dataset (AMASS) y los cuerpos de SMPL, y los autores de NeDO así lo indican en el issue zhojyu/nedo#3. El repositorio no concede derechos más allá de los de upstream.
- El parche de atomics (`tools/patch_warp_cpu_atomics.py`) solo es compatible con Warp 1.18.0; otras versiones pueden romper la ejecución multihilo.
- En CPUs de servidor antiguas el multihilo no aporta mejora e incluso puede degradar el rendimiento (~875 ms/paso en serie frente a ~940 con hilos en el Xeon E5-2683 v3).
- El modo bf16 introduce aproximadamente el doble de deriva numérica que el modo exacto; para resultados reproducibles debe usarse `NEDO_CPU_NET=compile`.
- Las escenas de prendas requieren descargar assets de ejemplo externos (nedo-examples.zip) y descomprimirlos en `../nedo-examples/`; sin ellos solo funcionan las escenas generadas en código.
- La deriva frente a GPU (7 mm media, 41 mm p99) es inherente a la dinámica caótica de la tela y no debe interpretarse como un defecto del port, pero implica que los resultados no son idénticos bit a bit a la referencia CUDA.
- Es un port no oficial, no afiliado ni respaldado por los autores de NeDO; el mantenimiento y la compatibilidad con futuras versiones de upstream no están garantizados.
- No se dispone de información sobre sesgos, alucinación o limitaciones de idioma porque no es un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darkaIO/nedo-full-cpu
- Demo en navegador: https://darka.io/nedo/
- Repositorio upstream de NeDO: https://github.com/zhojyu/nedo
- Commit de referencia de upstream: `5f9e94f`
- TinyNeDO (versión reducida para WebGPU): https://github.com/wrong-nebula/tinyNeDO
- Issue sobre licencia de pesos y datos: https://github.com/zhojyu/nedo/issues/3
- VTO-Dataset: https://github.com/isantesteban/vto-dataset
- SMPL: https://smpl.is.tue.mpg.de
- Assets de ejemplo (nedo-examples.zip): https://www.dropbox.com/scl/fo/j3puihucujjhusfx2c032/AGu0QpQhrjpCZPbdRH5TAwk?rlkey=v2drpf47bvf4g9t86a9f67jxh&st=k2y2y1oq&dl=0
