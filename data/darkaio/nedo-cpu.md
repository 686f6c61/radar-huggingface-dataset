# darkaIO/nedo-cpu

## Resumen

NeDO (Neural Deformable Optimizer) es un solver neuronal para simulacion de telas y materiales deformables desarrollado por Jingyu Zhou, Chenyang Zhou, Junjie Cao, Miles Macklin y Anka He Chen. Sustituye el solver fisico tradicional por una red neuronal entrenada que aprende a resolver el problema de optimizacion implicito de la simulacion de telas, manteniendo las mismas garantias de estabilidad que un solver numerico clasico. Se publico junto con un paper en diciembre de 2026 y su implementacion de referencia esta pensada para GPU NVIDIA con CUDA 12.

El repositorio `darkaIO/nedo-cpu` es un port no oficial del codigo upstream (commit `5f9e94f`) que permite ejecutar los mismos modelos y el mismo solver en CPU sin GPU. No modifica los pesos ni las energias: solo sustituye las partes dependientes de dispositivo (el broad phase de colisiones basado en Triton, los kernels de Warp y el manejo de memoria fijada) por equivalentes en CPU. Los pesos no se incluyen en el repositorio y deben descargarse del repositorio original.

La relevancia de este port es practica: permite reproducir y comparar resultados de NeDO en maquinas sin GPU, algo util para validacion, docencia y entornos de CI. El coste es un rendimiento entre 45x y 100x inferior al de una RTX 4090, con una deriva por vertice de 7 mm de media y 41 mm en el percentil 99 respecto a la ejecucion en GPU, atribuida a la naturaleza caotica de la dinamica de telas y no al port.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | solver neuronal implicito (learned optimizer) sobre simulacion de telas, con kernels NVIDIA Warp y broad phase de colisiones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | fp32 (eager), bf16 (opt-in, aproximadamente 2x mas deriva), torch.compile por defecto |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 (codigo); los pesos upstream dependen de las licencias de SMPL y VTO-Dataset |
| Formato de pesos | checkpoint PyTorch (`.pt`), no incluido en el repositorio |

## Arquitectura y entrenamiento

NeDO reemplaza el paso de optimizacion de un solver de telas por una red neuronal que predice la actualizacion de las posiciones de los vertices, manteniendo las energias fisicas (estiramiento, flexion, colisiones) como parte del problema. El solver combina esta red con pasos de optimizacion implicita, de modo que la simulacion conserva propiedades de estabilidad y conservacion que un modelo puramente generativo no tendria. La implementacion usa NVIDIA Warp para los kernels de simulacion y Triton para el broad phase de colisiones en GPU.

El entrenamiento lo realizo el equipo upstream; los pesos de referencia (`2026-12-08.pt`) se entrenaron con datos que incluyen el modelo corporal SMPL y las mociones del VTO-Dataset. El port a CPU no reentrena ni modifica los pesos: solo cambia la ejecucion. Las modificaciones tecnicas del port incluyen un gemelo en CPU del broad phase (`nedo/collision/hash_cpu.py`), un reparto de lanzamientos de kernels Warp entre hilos (`nedo/cpu_parallel.py`), un parche que convierte las atomicas de Warp en atomicas reales (`tools/patch_warp_cpu_atomics.py`, solo Warp 1.18.0) y guardas de dispositivo en el solver y la configuracion.

## Capacidades

- Simulacion de telas y materiales deformables con un solver neuronal implicito.
- Ejecucion en CPU sin GPU, con seleccion automatica del camino CPU cuando no hay CUDA disponible.
- Control del numero de hilos de Warp en CPU mediante `NEDO_CPU_THREADS` (por defecto `min(cores, 16)`).
- Umbral configurable de filas por hilo antes de dividir un lanzamiento (`NEDO_CPU_MIN_ROWS`, por defecto 2048).
- Tres modos de red en CPU: `compile` (exacto y el mas rapido en modo exacto), `fp32` (eager) y `bf16` (mas rapido, aproximadamente el doble de deriva).
- Herramientas de validacion: `tools/check_cpu_parallel.py` (autocomprobacion de hilos) y `tools/compare_rollouts.py` (comparacion de rollouts contra la salida en GPU).
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Validacion de resultados sin GPU: ejecutar `infer.py` con la configuracion `rumba.yaml` en una maquina sin CUDA para comprobar que las metricas de calidad (estiramiento de aristas p99 de 1.14, cero penetraciones corporales) coinciden con la referencia en GPU.
- Integracion continua: incluir una simulacion corta en CPU en el pipeline de CI para detectar regresiones en el solver sin depender de runners con GPU.
- Docencia e investigacion: reproducir el paper y experimentar con las energias y el solver en portatiles o estaciones de trabajo sin GPU dedicada.
- Comparacion de modos numericos: medir la deriva introducida por `bf16` frente a `compile` en un mismo rollout usando `tools/compare_rollouts.py`, para decidir el compromiso entre velocidad y exactitud.
- Prototipado de configuraciones: probar nuevas configuraciones YAML de simulacion en CPU antes de lanzar la ejecucion definitiva en GPU.
- Despliegue en entornos restringidos: ejecutar simulaciones en servidores sin NVIDIA, como el Xeon E5-2683 v3 documentado, aceptando latencias de aproximadamente 875 ms por paso en modo serie.

## Benchmarks y rendimiento

| Hardware | rumba (1452 pasos) | two-layers (4040 pasos) |
|---|---|---|
| RTX 4090 (camino CUDA upstream, referencia) | 3,5 ms/paso (5,0 s) | 2,6 ms/paso (10,45 s) |
| Ryzen 7 7840HS, 8C/16T, en reposo | 158 ms/paso | ~330 ms/paso |
| Ryzen 7 7840HS con otra carga | 205-228 ms/paso (bf16: 153) | no disponible |
| Xeon E5-2683 v3 (WSL) | ~875 ms/paso en serie, ~940 con hilos | no disponible |

Exactitud frente a la ejecucion en GPU: el p99 de estiramiento de aristas es 1,14 en ambos casos, con cero penetraciones corporales y cero aristas defectuosas. La deriva por vertice respecto a la GPU es de 7 mm de media y 41 mm en el p99; dos ejecuciones en CPU difieren entre si 5,4 mm de media y 32 mm en el p99, por lo que la deriva procede de la dinamica caotica de la tela y no del port.

## Requisitos de hardware

- VRAM: no aplica en el camino CPU; en GPU se requiere una NVIDIA con CUDA 12 para el camino upstream.
- GPU recomendadas para la referencia: RTX 4090 (3,5 ms/paso en rumba); el repositorio upstream esta probado en Linux con GPU NVIDIA y CUDA 12.
- CPU: funciona en x86-64; probado en Ryzen 7 7840HS (8C/16T) y Xeon E5-2683 v3 bajo WSL. En CPUs de servidor antiguas el multihilo apenas ayuda y se recomienda `NEDO_CPU_THREADS=1`.
- Entorno de software: Python 3.12, `torch==2.14.1+cpu`, `warp-lang==1.18.0`, numpy 2.
- Despliegue: ejecucion directa con `infer.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 158 ms/paso en Ryzen 7 7840HS en reposo y ~875 ms/paso en Xeon E5-2683 v3 en serie.

## Comparativa con modelos similares

| Modelo | Tipo | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|
| NeDO (upstream) | solver neuronal de telas | GPU NVIDIA con CUDA 12 | Apache-2.0 (codigo) | repositorio GitHub `zhojyu/nedo` |
| NeDO en CPU (este port) | solver neuronal de telas | CPU x86-64 | Apache-2.0 (codigo) | Hugging Face `darkaIO/nedo-cpu` |
| Solver de telas clasico (p. ej. XPBD) | solver numerico | CPU o GPU | variable | multiple |

No se dispone de datos de benchmarks de alternativas en la informacion proporcionada para establecer una comparacion cuantitativa de calidad; la comparacion disponible es la del propio port frente a la ejecucion upstream en GPU, recogida en la seccion anterior.

## Limitaciones y advertencias

- Port no oficial: no esta afiliado ni respaldado por los autores de NeDO; los resultados deben validarse contra el upstream.
- Los pesos no se incluyen en el repositorio y deben descargarse del repositorio original en el commit `5f9e94f`.
- Los pesos upstream se entrenaron con SMPL y VTO-Dataset; SMPL tiene licencia solo para uso no comercial, por lo que el uso comercial de los pesos requiere revisar esas licencias.
- El parche de atomicas de Warp solo funciona con Warp 1.18.0 y debe aplicarse una vez por instalacion, limpiando despues la cache de kernels.
- Deriva respecto a la GPU de 7 mm de media y 41 mm en el p99 por vertice; el modo `bf16` aproximadamente duplica esa deriva.
- En CPUs de servidor antiguas el multihilo puede no aportar mejora e incluso empeorar la latencia.
- No es un modelo de lenguaje: no tiene capacidades de texto, codigo, vision, tool calling ni agentes; las filas correspondientes de la ficha no aplican.
- No se han publicado resultados de benchmarks de calidad fisica mas alla de las metricas de estiramiento, penetracion y deriva reportadas.

## Enlaces

- Hugging Face: https://huggingface.co/darkaIO/nedo-cpu
- Repositorio upstream: https://github.com/zhojyu/nedo
- Commit de referencia: `5f9e94f`
- Pagina del proyecto: https://zhoujingyu.com/nedo/
- Paper: https://zhoujingyu.com/nedo.pdf
- Video (YouTube): https://www.youtube.com/watch?v=L8yE6wU7ZVw
- Video (BiliBili): https://www.bilibili.com/video/BV1CiCwzBE62
- Hilo en X: https://x.com/AnkaHeChen/status/2129458926328639587
- NVIDIA Warp: https://github.com/NVIDIA/warp
- Integracion en Newton: https://github.com/newton-physics/newton-neural (PR #8)
- Dataset VTO: https://github.com/isantesteban/vto-dataset
- Modelo corporal SMPL: https://smpl.is.tue.mpg.de
