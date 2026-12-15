# luobaigu/pi05-fast-train

## Resumen

`luobaigu/pi05-fast-train` es un paquete de entrenamiento (bundle) para ajuste fino supervisado (SFT) de parámetros completos del modelo Pi0.5, un modelo de visión-lenguaje-acción (VLA) orientado a robótica. Lo publica el usuario `luobaigu` en Hugging Face y no contiene un modelo original, sino un conjunto de scripts, pesos base, entorno y dependencias que aceleran el entrenamiento de Pi0.5 sobre datos propios.

El bundle incluye pesos base de `openpi_pytorch` en FP32 (`model.safetensors`, unos 12,49 GiB), un runtime Conda de Python 3.11 con PyTorch 2.7.1+cu128, el código fuente de RLinf para SFT y el tokenizador de PaliGemma. La aceleración se logra mediante FSDP con `SHARD_GRAD_OP` en 46 handles, checkpointing de activaciones desactivado, detección automática de `NCCL NVL` y compilación regional con `torch.compile` sobre `RMSNorm` y `FeedForward` con `emulate_precision_casts=True`.

Es relevante porque propone un flujo reproducible y de un solo paso para entrenar Pi0.5 en hardware modesto (se menciona una mejora de ~1,63x en 4xA6000 con el modo LoRA), eliminando la necesidad de Docker o permisos de root. El repositorio ocupa 17,5 GB y no dispone de licencia, idiomas ni métricas de benchmarks declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en Pi0.5 (vision-lenguaje-accion), pesos de `openpi_pytorch` en FP32 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos base en FP32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`, ~12,49 GiB) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna de Pi0.5 más allá de su naturaleza VLA y de su implementación en `openpi_pytorch`. El paquete está diseñado para SFT de parámetros completos con FSDP (`SHARD_GRAD_OP` repartido en 46 handles), sin checkpointing de activaciones, y con compilación regional de `RMSNorm` y `FeedForward` mediante `torch.compile` con `emulate_precision_casts=True`, lo que según el autor no introduce cambios semánticos. Se detecta automáticamente `NCCL NVL` para la comunicación entre GPUs.

Como alternativa, se ofrece un modo LoRA sobre las proyecciones de atención `q/k/v/o_proj` con `r=16`, `alpha=32`, `lr=2e-4` y `reduce_dtype=fp32`, que el autor reporta como ~1,63x más rápido en 4xA6000 y con menor consumo de VRAM. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; el código incluido es el de RLinf para SFT.

## Capacidades

- Entrenamiento y ajuste fino supervisado de un modelo VLA (visión-lenguaje-acción) para tareas robóticas.
- Ejecución de SFT de parámetros completos con FSDP o, alternativamente, con LoRA sobre atención.
- Compilación regional con `torch.compile` para acelerar `RMSNorm` y `FeedForward`.
- Detección automática de `NCCL NVL` para topologías multi-GPU.
- Flujo de arranque guiado por agente (Codex / Claude Code) a través de `SKILL.md`.
- Runtime relocatable de Python 3.11 + PyTorch 2.7.1+cu128 ejecutable sin Docker ni root.
- Tokenizador PaliGemma incluido en `assets/tokenizer/`.
- Capacidades de inferencia o de agente del modelo Pi0.5 subyacente: no disponibles en la información proporcionada.

## Casos de uso

- Ajuste fino de un VLA para manipulación robótica con datos propios: el bundle permite lanzar SFT de parámetros completos sobre un dataset local usando `skill/scripts/launch_train.sh` y el `SKILL.md` como guía, sin montar infraestructura adicional.
- Entrenamiento en clústeres multi-GPU sin Docker: el runtime Conda relocatable y la detección automática de `NCCL NVL` permiten ejecutar en máquinas bare-metal con 4xA6000 o similar, reduciendo la fricción de despliegue.
- Prototipado rápido con LoRA: para iterar sobre datasets pequeños o hardware limitado, el modo LoRA (`r=16, alpha=32, lr=2e-4`) reduce el coste de entrenamiento y el consumo de VRAM frente al ajuste completo.
- Integración en pipelines de RLinf: al incluir el código fuente de RLinf y sus dependencias de rendimiento, el bundle sirve como base para experimentos de SFT dentro de ese framework.
- Automatización del setup mediante agentes de código: `SKILL.md` está pensado para que Codex o Claude Code configuren el entorno y lancen el entrenamiento a partir de una instrucción en lenguaje natural.
- Reproducibilidad de experimentos: los pesos base en FP32 compatibles con `strict=True` y el tokenizador PaliGemma permiten reproducir exactamente el punto de partida del ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento declarado es la mejora de ~1,63x del modo LoRA frente al ajuste completo en 4xA6000, sin cifras absolutas de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los pesos base en FP32 ocupan ~12,49 GiB, por lo que el ajuste fino completo requiere bastante más memoria (estados de optimizador, gradientes y activaciones).
- GPU recomendadas: el autor cita 4xA6000 como referencia para el modo LoRA; no se especifican otras configuraciones.
- Cabe en GPU de consumo: no disponible; el bundle está orientado a entrenamiento multi-GPU, no a inferencia en consumer.
- Opciones de despliegue: el bundle no está pensado para servir el modelo; se ejecuta como entorno de entrenamiento (Conda + PyTorch 2.7.1+cu128) con FSDP. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; solo la mejora relativa de ~1,63x con LoRA en 4xA6000.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento de Pi0.5 frente a otras alternativas VLA.

## Limitaciones y advertencias

- No se declara licencia: el uso comercial de los pesos base de Pi0.5 y del código de RLinf queda sujeto a las licencias de sus proyectos originales, que no se detallan en este repositorio.
- No es un modelo listo para inferencia: es un bundle de entrenamiento; no se documentan capacidades de despliegue ni de servicio.
- No se especifican idiomas soportados ni longitud de contexto.
- No hay benchmarks ni métricas de calidad publicadas; el rendimiento real del modelo ajustado no está cuantificado.
- El modo LoRA y la compilación regional son optimizaciones del autor sin validación externa publicada; conviene verificar los resultados en el propio hardware.
- El repositorio ocupa 17,5 GB, lo que exige espacio en disco y ancho de banda considerables para su descarga.
- El flujo depende de `SKILL.md` y de scripts de arranque propios; cambios en el entorno (versiones de PyTorch/CUDA, topología NCCL) pueden romper la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/luobaigu/pi05-fast-train
- `SKILL.md`: https://huggingface.co/luobaigu/pi05-fast-train/resolve/main/SKILL.md
