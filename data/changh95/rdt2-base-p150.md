# changh95/rdt2-base-p150

## Resumen

`rdt2-base-p150` es un paquete de despliegue para Tenstorrent Blackhole del modelo robótico RDT2-FM (Robotics Diffusion Transformer 2), un VLA (vision-language-action) bimanual con entrada estéreo de 4,75 mil millones de parámetros. Lo publica el usuario `changh95` como port optimizado del modelo base de `robotics-diffusion-transformer`, e incluye un megakernel persistente de tres etapas, una imagen OCI y un servidor FastAPI para inferencia sobre chips Tenstorrent `p150` y QuietBox 2 `p300c`.

El modelo resuelve el problema de generar trayectorias de acción continuas para robots de doble brazo a partir de observaciones visuales estéreo y una instrucción en lenguaje natural. Para ello combina el vision tower de Qwen2.5-VL-7B, un backbone prefill de 14 capas derivado de RDT2-VQ y un experto de acciones de 14 capas con flow matching que predice pose relativa de 20 grados de libertad y estado de pinza.

Su relevancia radica en que demuestra inferencia robótica en hardware no GPU (Tenstorrent Blackhole) con latencia de extremo a extremo de unos 30 ms para 5 pasos de integración, una paridad de correlación de Pearson de 0,999989 frente a PyTorch FP32 y un kernel de trazas selladas que evita recaptura en tiempo de ejecución al variar el número de pasos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA modular de tres etapas: vision tower Qwen2.5-VL-7B + backbone prefill de 14 capas (Qwen2.5-VL) + experto de acciones de 14 capas con flow matching |
| Parámetros totales | 4,75 mil millones (modelo base RDT2-FM) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible; buckets de prompt compilados de 416, 448 y 512 tokens |
| Tipos de cuantización | `bfp8` en 8 bancos para el megakernel en Blackhole; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible en la información proporcionada (el repo ocupa 4,3 GB e incluye imagen OCI y código del megakernel) |

## Arquitectura y entrenamiento

La arquitectura es un VLA de tres módulos ejecutados como etapas persistentes con `ttnn.generic_op` sobre una rejilla Tensix de 11×10. La etapa 1 (`RDT2_VISION`) ejecuta el vision tower de Qwen2.5-VL-7B sobre cámaras estéreo de muñeca colocadas lado a lado a resolución 392×756, con 14,51 ms por inferencia. La etapa 2 (`RDT2_PREFIX`) es un prefill de 14 capas de Qwen2.5-VL-7B con `rpb=2` uniforme y buckets de 416, 448 y 512 tokens, en 12,42–13,00 ms. La etapa 3 (`RDT2_EXPERT`) es el experto de acciones de RDT con flow matching, anchura `H=1024`, que genera pose relativa de doble brazo de 20 DoF más pinza con `N=1..16` pasos Euler en tiempo de ejecución sin recaptura, en 4,34 ms con `N=5`.

El modelo base RDT2-FM combina el vision tower de Qwen2.5-VL-7B, un backbone de 14 capas tomado de RDT2-VQ y un experto de acciones de 14 capas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. La innovación técnica destacable en este port es el megakernel persistente de trazas selladas en Metal con anillos ELF de 5 RISC (102,9 / 82,9 / 88,9 KiB, todos por debajo de 128 KiB) y digest de kernel `bfcaea64e9168fe9`, que permite reproducir de forma bit-exacta 30 ejecuciones consecutivas de `b512` sin cuelgues.

## Capacidades

- Generación de trayectorias de acción robótica bimanual: pose relativa de doble brazo de 20 DoF y estado de pinza a partir de observaciones estéreo.
- Procesamiento visual estéreo con dos cámaras de muñeca en disposición side-by-side a 392×756.
- Condicionamiento por instrucción en lenguaje natural mediante el backbone Qwen2.5-VL.
- Generación de acciones con flow matching en 1 a 16 pasos Euler configurables en tiempo de ejecución.
- Inferencia de un solo chip Tenstorrent Blackhole con rejilla Tensix 11×10 y megakernel persistente.
- Servidor HTTP FastAPI con endpoints `/health`, `/info` y `/predict` para integración en bucles de control.
- Soporte de ejecución offline verificada en RISC-V (15/15 pruebas offline) y en silicio real Blackhole.
- Compatibilidad con el dataset de evaluación `BimanualUR5eExample` (tareas `pour_1`, `stack_2`, `fold_3`, `pour_4`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros idiomas.

## Casos de uso

- Evaluación de modelos robóticos VLA en hardware Tenstorrent: permite ejecutar RDT2-FM en un chip Blackhole `p150` o QuietBox 2 `p300c` con latencia de ~30 ms por paso de acción y comparar directamente contra la referencia PyTorch FP32 usando la métrica PCC.
- Investigación en manipulación bimanual con cámaras estéreo: el modelo consume dos vistas de muñeca a 392×756 y produce comandos de doble brazo de 20 DoF, lo que encaja con bancos de prueba tipo UR5e de dos brazos.
- Validación offline antes de despliegue en robot: la imagen OCI incluye una prueba de humo con 15/15 verificaciones offline en RISC-V y comprobaciones en vivo (`b416` en 32,40 ms, `b512` en 32,85 ms), útil en pipelines de CI para hardware no GPU.
- Bucle de control de baja latencia con número de pasos adaptativo: al variar `num_steps` de 1 a 16 sin recaptura, se puede reducir latencia (27,39 ms con `N=1`) o aumentar precisión de la trayectoria según la tarea.
- Reproducción de experimentos del paper arXiv:2602.03310: el paquete incluye los clips, el manifiesto y los datos de latencia sobre 600 cuadros del dataset `BimanualUR5eExample`, lo que facilita replicar resultados con paridad numérica casi exacta (PCC 0,999989).
- Integración en servidores de robótica mediante API HTTP: el servidor FastAPI expone `/predict` con un contrato documentado en `SERVING.md`, permitiendo conectar el modelo a un planificador de alto nivel sin recompilar el kernel.
- Empaquetado reproducible con contenedores OCI y caché de modelos: la imagen `tt-model/rdt2-base-p150:ba6372e6a82f` y las herramientas `tt-model-manager` simplifican el despliegue en clústeres con Blackhole.

## Benchmarks y rendimiento

Rendimiento medido en un chip Blackhole con rejilla Tensix 11×10 (model card del autor):

| Preset | Mediana de repetición | p10 | p90 | Ancho de banda efectivo de DRAM |
|---|---|---|---|---|
| `b416_n1` | 27,39 ms | 27,30 ms | 27,52 ms | 153,5 GB/s |
| `b416_n5` (por defecto) | 30,19 ms | 30,34 ms | 30,53 ms | 166,1 GB/s |
| `b416_n10` | 34,57 ms | 34,52 ms | 34,66 ms | 177,2 GB/s |
| `b448_n5` | 30,34 ms | no disponible | no disponible | no disponible |
| `b512_n5` | 30,75 ms (30/30 stress PASS) | no disponible | no disponible | no disponible |

Latencia por etapa y paridad numérica:

| Métrica | Valor |
|---|---|
| Etapa 1 (visión, 392×756) | 14,51 ms |
| Etapa 2 (prefill, buckets 416/448/512) | 12,42–13,00 ms |
| Etapa 3 (experto, `N=5`) | 4,34 ms |
| Latencia total (`N=5`) | 30,19 ms (`b416`), 30,34 ms (`b448`), 30,75 ms (`b512`) |
| Latencia mediana de trayectoria en vivo | 30,98 ms dev / 32,89 ms extremo a extremo |
| PCC medio frente a PyTorch FP32 | 0,999989 |
| PCC en vivo `b512` (471 tokens) | 0,999993 (error máximo de posición 2,81 mm, pinza 0,27 mm) |
| Estabilidad `b512` | 30/30 repeticiones consecutivas sin cuelgues, `bit_exact = True` |
| Prueba de humo en contenedor OCI, chip 3 | `b416` 32,40 ms, `b512` 32,85 ms, `N=10` 200 OK |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: un chip Tenstorrent Blackhole (`p150` o QuietBox 2 `p300c`) con rejilla Tensix 11×10; no requiere GPU NVIDIA.
- No cabe en GPU de consumo: el paquete está compilado específicamente para el backend `ttnn`/`tt-metal` de Tenstorrent y no se documenta ejecución en RTX, A100 ni H100.
- Memoria: el repositorio ocupa 4,3 GB; el despliegue usa `--mount type=bind,src=/dev/hugepages-1G,dst=/dev/hugepages-1G` y `-e TT_METAL_PINNED_MEMORY_CACHE_LIMIT_BYTES=0`.
- Opciones de despliegue: imagen OCI `tt-model/rdt2-base-p150:ba6372e6a82f` con `docker run` y dispositivo `/dev/tenstorrent/0`, o servidor FastAPI directo desde el repositorio `changh95/tt-lerobot` (`python code/server/app.py --port 20000`), más `tt-model serve changh95/rdt2-base-p150` vía `tt-model-manager`.
- Latencia y throughput: mediana de 27,39–34,57 ms según preset `b416_n1` a `b416_n10`, con p10 y p90 dentro de ±0,2 ms en los presets informados; ancho de banda efectivo de DRAM de 153,5 a 177,2 GB/s.
- Restricciones de recursos del kernel: anillos ELF de 5 RISC de 102,9 / 82,9 / 88,9 KiB, todos por debajo del límite de 128 KiB.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros modelos del mismo tipo en la información proporcionada. La única referencia numérica interna es la comparación contra la implementación PyTorch FP32 del propio RDT2-FM (PCC 0,999989), no frente a otros VLA.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rdt2-base-p150` | 4,75 B | no disponible (buckets 416–512 tokens) | 30,19 ms con `N=5` en Blackhole 11×10 | Apache 2.0 | Hugging Face y OCI |
| `robotics-diffusion-transformer/RDT2-FM` | 4,75 B | no disponible | referencia PyTorch FP32 | no disponible | Hugging Face |
| `robotics-diffusion-transformer/RDT2-VQ` | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El benchmark publicado es de bucle abierto sobre un dataset de robot real (evaluación cuadro a cuadro), no de bucle cerrado en simulación ni de despliegue robótico real en producción.
- Las métricas de latencia se han medido en un chip Blackhole y un entorno concreto (Chip 0 y Chip 3); no hay datos sobre escalado a múltiples chips ni sobre latencia bajo carga concurrente.
- La única precisión documentada es `bfp8` en el megakernel; no se detallan efectos de esa cuantización en tareas fuera del benchmark `BimanualUR5eExample`.
- El modelo base es un VLA entrenado para manipulación bimanual con UR5e y cámaras estéreo de muñeca; no está pensado para tareas de texto generalista ni para otros robots sin reentrenamiento o ajuste.
- No se documenta soporte multilingüe ni composición de idiomas del dataset de entrenamiento; la elección de idioma de las instrucciones no está verificada.
- Licencia Apache 2.0 en el paquete publicado; no se especifica en la información disponible la licencia del modelo base RDT2-FM ni de RDT2-VQ, por lo que conviene verificar los términos de los modelos subyacentes antes de uso comercial.
- Riesgo de alucinación y sesgos: no se documentan análisis de sesgo ni evaluación de robustez frente a entradas visuales atípicas o instrucciones fuera de distribución.
- El despliegue requiere drivers y entorno Tenstorrent (`tt-metal`, `ttnn`), imágenes OCI y montaje de hugepages de 1 GB; no es portable a hardware convencional sin portar las operaciones.
- El número de pasos de flow matching tiene; `N=1` baja la latencia a 27,39 ms pero no hay datos publicados de calidad de trayectoria para pasos bajos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changh95/rdt2-base-p150
- Modelo base RDT2-FM: https://huggingface.co/robotics-diffusion-transformer/RDT2-FM
- Modelo base RDT2-VQ: https://huggingface.co/robotics-diffusion-transformer/RDT2-VQ
- Paper: https://arxiv.org/abs/2602.03310
- Port y servidor: https://github.com/changh95/tt-lerobot
- Dataset de evaluación: https://huggingface.co/datasets/robotics-diffusion-transformer/BimanualUR5eExample
- Vídeo de demostración: https://huggingface.co/changh95/rdt2-base-p150/resolve/main/demo/rdt2_bimanual_ur5e_benchmark.mp4
- Póster de la demo: https://huggingface.co/changh95/rdt2-base-p150/resolve/main/demo/rdt2_bimanual_ur5e_benchmark_poster.png
- Documentación de demo: https://huggingface.co/changh95/rdt2-base-p150/blob/main/demo/README.md
- Manifiesto de demo: https://huggingface.co/changh95/rdt2-base-p150/blob/main/demo/manifest.json
- Contrato de servicio HTTP: https://huggingface.co/changh95/rdt2-base-p150/blob/main/SERVING.md
- Presets de rendimiento: https://huggingface.co/changh95/rdt2-base-p150/blob/main/PERF_PRESETS.md
- Manifiesto del kernel: https://huggingface.co/changh95/rdt2-base-p150/blob/main/tt_kernel_manifest.json
- Resultado de la prueba de humo: https://huggingface.co/changh95/rdt2-base-p150/blob/main/smoke_result.json
