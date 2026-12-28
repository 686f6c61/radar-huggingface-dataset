# nekomario28/isaac-radeon-wmma-denoiser

## Resumen

`isaac-radeon-wmma-denoiser` es un denoiser neuronal en tiempo real para path tracing, developed por nekomario28 y pensado para ejecutarse en GPUs AMD Radeon bajo Vulkan (`VK_KHR_cooperative_matrix`). Se integra en el proyecto [isaac-radeon-bridge](https://github.com/nekomario28/isaac-radeon-bridge), que permite ejecutar sin modificar NVIDIA Isaac Sim 6.2.0 e Isaac Lab v3.0/v3.1 sobre Linux con GPUs Radeon, es decir, entornos de simulacion robotica que de otro modo dependen de CUDA y APIs propietarias de NVIDIA.

El modelo es extremadamente compacto: 816 parametros (1.632 bytes en FP16) distribuidos en un MLP de 3 capas de `16x16x16` con conexiones residuales y mezcla de kernels. No es un modelo de lenguaje ni un modelo generativo de imagen, sino un filtro neural que se aplica tras un pipeline clasico de denoising (5 pasadas Split-NRD À-Trous mas una piramide bilateral Wave32 de 4 escalas) para eliminar el ruido de imagenes renderizadas con pocas muestras por pixel (1-2 SPP) y aproximarlas a una referencia convergida a 128 SPP.

Su relevancia radica en que ofrece denoising neural en tiempo real sobre hardware AMD Radeon sin depender de OptiX ni de OIDN en CPU, con una alternativa en ALU para RDNA2 (GCN/RDNA2 sin cooperative matrix) con paridad de `0.055/255` RMSE. El objetivo practico es habilitar simulacion robotica y render en tiempo real en Radeon, un nicho tradicionalmente excluido del ecosistema Isaac/Omniverse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de 3 capas `16x16x16` FP16 con conexiones residuales y kernel-blending, ejecutado como cooperative matrix (WMMA) en shaders Vulkan |
| Parametros totales | 816 parametros (1.632 bytes en FP16) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No aplica (modelo de vision por pixel, no secuencial) |
| Tipos de cuantizacion | FP16 unicamente (pesos en `F16`) |
| Idiomas soportados | No aplica (denoiser de imagen) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (`model.safetensors`) y header C++ embebido (`neural_denoise_weights.hpp`) |

Tensores:

| Tensor | Shape | Dtype | Offset en `neural_denoise_weights.hpp` |
|---|---|---|---|
| `w1` | `[16, 16]` | `F16` | `[0..255]` |
| `b1` | `[16]` | `F16` | `[256..271]` |
| `w2` | `[16, 16]` | `F16` | `[272..527]` |
| `b2` | `[16]` | `F16` | `[528..543]` |
| `w3` | `[16, 16]` | `F16` | `[544..799]` |
| `b3` | `[16]` | `F16` | `[800..815]` |

## Arquitectura y entrenamiento

La red es un MLP residual de tres capas con dimension oculta 16 y dimension de entrada/salida 16, pensado para operar sobre features por pixel generadas por el pipeline de pre-filtrado (Split-NRD À-Trous de 5 pasadas y piramide bilateral Wave32 de 4 escalas). En RDNA3/RDNA4 se ejecuta mediante cooperative matrices FP16 (`shaders/radeon-pathtracer-neural-wmma.comp`); en RDNA2 existe un shader ALU equivalente (`shaders/radeon-pathtracer-neural-alu.comp`) con paridad de RMSE de `0.055/255` respecto a la version WMMA.

El entrenamiento se realizo en PyTorch ROCm, en regimen "clean-room" (sin binarios, cabeceras ni datasets propietarios de NVIDIA), sobre 3.265.240 pixeles de path tracing reales generados por `libradeon_pathtracer_engine.so` en una Radeon RX 7800 XT. Los datos cubren pares de baja calidad (1-2 SPP) frente a referencia convergida (128 SPP) e incluyen GI difusa, metales glossy, vidrio optico, color bleed y sombras duras. La funcion de perdida combina log-L1 perceptual con preservacion de gradiente de Sobel, lo que redujo el log-L1 de `0.0211` a `0.0176` sobre la linea base de Split-NRD en cascada. No se menciona uso de RLHF/DPO, al no ser un modelo de lenguaje.

## Capacidades

- Denoising neural de imagenes path-traced de baja cuenta de muestras (1-2 SPP) hacia calidad cercana a 128 SPP.
- Ejecucion en tiempo real en Vulkan con `VK_KHR_ray_query` y `VK_KHR_cooperative_matrix` (WMMA) en RDNA3/RDNA4.
- Fallback ALU compatible con RDNA2 con paridad numerica (`0.055/255` RMSE) frente a WMMA.
- Integracion directa como modo `denoiser_mode="neural-wmma"` en `RadeonPathTracerRendererCfg` de Isaac Lab (kitless).
- Soporte para escenas OpenUSD con materiales MDL (verificado con `full_warehouse.usd` de Omniverse, 3.471 materiales MDL y 131 texturas).
- Uso en pipelines de simulacion robotica con CUDA Graphs activados en Isaac Lab, sin depender de OIDN en CPU.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento simbolico ni capacidades multilingues.

## Casos de uso

- Render en tiempo real de escenas industriales OpenUSD en Radeon: el denoiser permite mantener calidad visual con 1-2 SPP y 4 rebotes, alcanzando `12,41 ms` (80,6 FPS) a 1080p con TAAU, adecuado para inspeccion visual de gemelos digitales.
- Simulacion robotica en Isaac Lab sobre Radeon: se usa como `denoiser_mode="neural-wmma"` en `RadeonPathTracerRendererCfg` para obtener imagenes limpias por frame sin ralentizar el entrenamiento de RL (hasta 302.811 steps/s en Cartpole con 8.192 entornos).
- Entrenamiento de politicas con observaciones visuales: al evitar OIDN en CPU y reducir el coste del denoising, permite alimentar al agente con renders de calidad controlada a alta frecuencia.
- Renderizado path-traced de granjas de robots: escenas con 16 Unitree Go2 y 16 Franka Panda en `full_warehouse.usd` a 54,8 FPS en RX 7800 XT, util para validacion de entornos multi-agente.
- Reentrenamiento con escenas propias: el repositorio incluye `train-radeon-neural-denoiser.py` para adaptar el denoiser a dominios visuales especificos (por ejemplo, materiales industriales propios).
- Integracion en visores y herramientas CAD que corran sobre Vulkan/RADV: los pesos pueden cargarse desde `model.safetensors` y ejecutarse con cooperative matrices sin dependencias CUDA.
- Prototipado de investigacion en denoising neural de bajo coste: con 816 parametros sirve como baseline reproducible y como caso de estudio de entrenamiento clean-room sobre ROCm.

## Benchmarks y rendimiento

Resultados medidos por el autor en AMD Radeon RX 7800 XT (Linux):

| Metrica | Resultado | Contexto |
|---|---|---|
| 1080p 4-bounce con TAAU + WMMA | `12,41 ms` (80,6 FPS) | `0,67x -> 1080p`, 2,67x mas rapido que À-Trous 5 pasadas nativo a 1080p |
| Paridad WMMA vs ALU RDNA2 | `0,055 / 255` RMSE | Shaders `neural-wmma` y `neural-alu` |
| Calidad vs ground truth 256 SPP | `lap8` de 2,39 a 0,96 (-60%) | Metrica de blotch de baja frecuencia; vidrio `lap=0,56` |
| Escena `full_warehouse.usd` (3.471 MDL) | 54,8 FPS a 1047x580 | Modo `realtime` en RX 7800 XT |
| PhysX 5 GPU (110.4.4) | 485/485 kernels, 17/17 gates PASS | Regresion sobre `isaac-radeon-bridge` |
| Isaac Lab RL con CUDA Graphs | Hasta 302.811 steps/s | 8.192 entornos en Cartpole |
| Reduccion de log-L1 en entrenamiento | `0,0211 -> 0,0176` | Sobre baseline Split-NRD en cascada |

No se han publicado resultados de benchmarks en la informacion disponible para metricas de ML clasicas (MMLU, HumanEval, GSM8K u otras), ya que el modelo no es de proposito general.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 1.632 bytes en FP16; el requisito real de memoria viene del pipeline de path tracing y del framebuffer, no del denoiser. No hay cifra publicada de VRAM total del pipeline.
- GPU recomendadas: AMD Radeon RX 7800 XT (RDNA3, `gfx1101`) y Radeon 8060S (Strix Halo / RDNA3.5, `gfx1151`) verificadas; RDNA2 soportado mediante el shader ALU.
- Cabe en GPU consumer: si, en Radeon consumer con soporte Vulkan `VK_KHR_cooperative_matrix` (RDNA3/4) o mediante el fallback ALU (RDNA2).
- Opciones de despliegue: shaders Vulkan integrados en `isaac-radeon-bridge` sobre Mesa RADV; no esta pensado para vLLM, llama.cpp, Ollama ni TGI (no es un LLM).
- Latencia y throughput estimados: `12,41 ms` por frame a 1080p con TAAU en RX 7800 XT; 54,8 FPS en `full_warehouse.usd` a 1047x580.
- Entrenamiento: PyTorch ROCm sobre una Radeon RX 7800 XT; no se especifican otros requisitos de memoria durante el reentrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Hardware objetivo | Integracion | Licencia | Estado |
|---|---|---|---|---|---|
| `isaac-radeon-wmma-denoiser` | 816 (1.632 bytes FP16) | AMD Radeon RDNA2/RDNA3/RDNA3.5 con Vulkan | `isaac-radeon-bridge`, Isaac Sim/Isaac Lab en Linux | Apache-2.0 | Publicado en HF y GitHub |
| NVIDIA OptiX denoiser | No disponible | GPUs NVIDIA (RT/CUDA) | OptiX, Omniverse, Isaac NVIDIA nativo | Propietaria | No soportado en este proyecto |
| Intel Open Image Denoise (OIDN) | No disponible | CPU y GPUs con SYCL/Vulkan | Libreria independiente, sin integracion Isaac | Apache-2.0 / MIT segun version | Usado como referencia de calidad en el proyecto |

No hay disponibles cifras comparativas directas de RMSE o FPS entre estos modelos en el material proporcionado.

## Limitaciones y advertencias

- Alcance restringido al pipeline Vulkan `VK_KHR_ray_query` + `VK_KHR_cooperative_matrix` dentro de `isaac-radeon-bridge` con Mesa RADV en Linux; no es un denoiser generico utilizable fuera de ese entorno.
- No soporta ni "spoofea" APIs propietarias de NVIDIA (OptiX, `omni.hydra.rtx`, DLSS, TensorRT, NVENC, CUDA VMM); cualquier flujo que dependa de ellas fallara.
- Verificado solo en RX 7800 XT y Radeon 8060S; el comportamiento en otras Radeon no esta garantizado y depende de los reportes de comunidad.
- El modelo esta entrenado sobre datos sinteticos generados por su propio motor de path tracing; puede degradarse en dominios visuales muy distintos (por ejemplo, iluminacion no fisica o materiales fuera de los cubiertos).
- Entrenamiento con 1-2 SPP hacia 128 SPP: en escenas con ruido estructural distinto (causticas complejas, volumetria no representada) el sesgo puede aparecer como suavizado excesivo.
- Licencia Apache-2.0 permite uso comercial, pero la dependencia de Isaac Sim/Isaac Lab implica respetar tambien la licencia de NVIDIA para esos productos.
- No hay garantia de soporte a largo plazo ni de compatibilidad con versiones futuras de Isaac Sim fuera de 6.2.0 y Isaac Lab v3.0/v3.1.
- Comunidad y adopcion minimas: 0 descargas y 0 likes en el momento de la ficha; el proyecto depende de un unico autor y de un repositorio de GitHub externo.

## Enlaces

- Hugging Face: https://huggingface.co/nekomario28/isaac-radeon-wmma-denoiser
- Repositorio GitHub: https://github.com/nekomario28/isaac-radeon-bridge
- Benchmarks y metodologia: https://github.com/nekomario28/isaac-radeon-bridge/blob/main/docs/BENCHMARKS_AND_METHODOLOGY.md
- Guia de Isaac Lab en Radeon: https://github.com/nekomario28/isaac-radeon-bridge/blob/main/docs/ISAACLAB_ON_RADEON.md
- Matriz de compatibilidad de hardware: https://github.com/nekomario28/isaac-radeon-bridge/blob/main/docs/HARDWARE_COMPATIBILITY_MATRIX.md
- Reporte de hardware (issues): https://github.com/nekomario28/isaac-radeon-bridge/issues/new?template=hardware_report.yml
