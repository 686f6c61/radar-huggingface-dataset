# fastforks/marigold-normals

## Resumen

`fastforks/marigold-normals` es una ficha de catálogo (model card sin pesos) publicada por el proyecto fastforks para el modelo `marigold-normals-lcm-v0-1`, un modelo de estimación de normales de superficie por difusión desarrollado originalmente por Ke et al. (ETH Zurich / prs-eth). Se trata de un UNet de Stable Diffusion 2 afinado para eliminar ruido de una latente de normales condicionada por la latente de la imagen, destilado con Latent Consistency Model a un único paso de inferencia.

El modelo resuelve la tarea de predicción de normales superficiales (mapas de vectores unitarios en el marco de cámara: x derecha, y abajo, z hacia delante) a partir de una única imagen RGB. Su relevancia práctica radica en que la destilación LCM reduce el coste de muestreo de decenas de pasos a uno solo, lo que permite inferencia de aproximadamente 167 ms por imagen 994x1482 en una GPU de consumo (RTX 5060 Ti 16 GB) con el backend `kernels`.

Esta ficha describe el envoltorio de fastforks (código Apache-2.0, tier experimental, backends `portable` y `kernels`), no el repositorio de pesos original de prs-eth. La arquitectura subyacente es un UNet de difusión con VAE y codificador de texto (componentes heredados de Stable Diffusion 2), sin parámetros totales publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusión (Stable Diffusion 2) con VAE y text encoder; destilación LCM a un paso |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen; cualquier H x W >= 1, redimensionada o con padding dentro del modelo) |
| Tipos de cuantizacion | no disponible (se documenta fp16 y fp32; no se enumeran formatos cuantizados) |
| Idiomas soportados | no disponible (modelo de visión, no de texto) |
| Licencia | openrail++ en la ficha; pesos Apache-2.0 con restricciones OpenRAIL++-M de Stable Diffusion 2 (Attachment A) |
| Formato de pesos | safetensors (`unet/diffusion_pytorch_model.safetensors`, `vae/diffusion_pytorch_model.safetensors`, `text_encoder/model.safetensors`) |
| Modelo base | `prs-eth/marigold-normals-lcm-v0-1` |
| Pipeline | depth-estimation |
| Salida | `result.normals` con forma `[B, H, W, 3]` (vectores unitarios, marco de cámara) |
| Backends | `portable`, `kernels` |
| Libreria | fastforks |

## Arquitectura y entrenamiento

El modelo es un UNet de difusión derivado de Stable Diffusion 2, afinado para denoizar una latente de normales condicionada por la latente de la imagen de entrada. Sobre esa base se aplica destilación LCM (Latent Consistency Model) que colapsa el proceso de muestreo a un solo paso (variante v0.1). La salida no es profundidad, sino un mapa de normales: la ficha indica que los modelos "normals-only" devuelven `result.normals` como vectores unitarios en el marco de cámara (x derecha, y abajo, z hacia delante).

Según la evidencia de licencia recogida en la ficha, los pesos parten de Stable Diffusion 2 (subconjuntos de LAION-5B) y se afinan sobre los datasets sintéticos Hypersim, Virtual KITTI 2 y otros conjuntos sintéticos según el paper de Marigold (arXiv 2505.09358), seguido de la destilación LCM. No se detallan en la información disponible el número de tokens de imagen, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (en un modelo de difusión de visión no son el mecanismo habitual).

La innovación técnica destacable es doble: por un lado, la formulación de normales superficiales como problema de difusión condicionada; por otro, la destilación a un paso LCM, que reduce drásticamente la latencia frente a los muestreos multi-paso. El envoltorio fastforks añade verificación de integridad por SHA-256 de los pesos del autor y un backend `kernels` optimizado que, según las cifras publicadas, acelera la inferencia 1,7x frente al código original y 1,6x frente al backend `portable`.

## Capacidades

- Estimación de normales de superficie a partir de una única imagen RGB (monocular).
- Salida de vectores unitarios por píxel en marco de cámara (`[B, H, W, 3]`).
- Inferencia en un solo paso de difusión gracias a la destilación LCM.
- Acepta entradas de cualquier tamaño H x W >= 1, con redimensionado o padding interno; probado hasta 3000x4000 en fp16.
- Verificación de integridad de pesos mediante SHA-256 en el flujo de descarga de fastforks.
- Dos backends de ejecución: `portable` (PyTorch) y `kernels` (kernels optimizados del proyecto).
- Compatibilidad con `torch.compile` y exportación a TensorRT/ONNX según los benchmarks publicados.
- No dispone de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de regresión densa.
- No es un modelo de profundidad: la ficha clasifica la tarea como "depth" a efectos de pipeline, pero el campo `kind` es `none` y la salida son normales, no mapas de profundidad.

## Casos de uso

- Reconstrucción 3D y fotogrametría: las normales por píxel alimentan etapas de integración de superficie o de refinamiento de mallas; el modelo es adecuado porque produce normales densas en un solo paso, lo que permite procesar secuencias de imágenes a velocidad interactiva (167 ms por imagen 994x1482 con el backend `kernels`).
- Realce de iluminación y renderizado diferido en pipelines de visión por computador: las normales se usan para estimar sombreado, reiluminación o efectos de post-procesado; la salida en marco de cámara simplifica la integración con motores gráficos.
- Aumento de datos sintéticos para entrenamiento de modelos 3D: al aceptar entradas de hasta 3000x4000 y cualquier relación de aspecto, se puede generar supervisión de normales a alta resolución sobre renders propios.
- Control de calidad en inspección industrial: la estimación de orientación de superficie permite detectar abolladuras, inclinaciones o deformaciones en piezas; la latencia de un solo paso facilita el procesado en línea.
- Robótica y navegación: las normales de suelo, paredes y obstáculos complementan mapas de profundidad en tareas de percepción; el modelo no requiere intrínsecos ni calibración de cámara.
- Edición y composición de imágenes: las normales sirven como guía para transferencia de estilo, relighting o inserción de objetos con coherencia geométrica.
- Investigación en visión monocular: como referencia reproducible con verificación SHA-256 de pesos y comparativa de backends (`portable`, `kernels`, `torch.compile`, TensorRT) para estudiar el compromiso latencia/memoria.

## Benchmarks y rendimiento

Los datos disponibles son de velocidad y memoria (RTX 5060 Ti 16 GB, sm_120), no de precisión numérica completa (la tabla de accuracy aparece truncada en la información proporcionada).

| Metrica | Original fp32 | Original (fp16) | Portable | Kernels | TensorRT (fp16) |
|---|---|---|---|---|---|
| Tiempo inferencia 994x1482 (ms) | no disponible | 280 | 272 | 167 | 109 |
| Memoria pico asignada (MiB) | no disponible | 3441 | 2792 | 2361 | 4220 (engine + torch) |
| Memoria pico reservada (MiB) | no disponible | 3640 | 2960 | 2500 | 4250 (engine + torch) |
| Carga del modelo (s) | no disponible | 6,02 | 4,11 | 8,22 | no disponible |
| Primera llamada (s) | no disponible | 2,86 | 0,62 | 0,47 | no disponible |
| Aceleracion vs original | 1,0x | 1,0x | no disponible | 1,7x | no disponible |
| Aceleracion vs portable | no disponible | no disponible | 1,0x | 1,6x | no disponible |

Datos adicionales de `torch.compile` y TensorRT para 994x1482: `portable` 272 ms, `compile` 223 ms (preparacion en frio 64,5 s), TensorRT 109 ms (construccion ONNX + engine 182 s), `kernels` 167 ms. Memoria pico asignada/reservada: `portable` 2792/2960 MiB, `compile` 2348/2436 MiB, `kernels` 2361/2500 MiB, TensorRT 4220/4250 MiB.

Entrada máxima probada en `portable` fp16: 3000x4000 con 3,0 GiB de memoria pico asignada y 3,8 GiB reservada.

La tabla de accuracy sobre datasets públicos (error angular medio de normales, siguiendo el protocolo de evaluacion de Marigold) aparece truncada en la informacion disponible; no se han podido extraer cifras numericas de precision. No se han publicado resultados de benchmarks de precision completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (994x1482, fp16): 2,3-3,0 GiB de asignacion pico segun backend (`kernels` 2361 MiB, `portable` 2792 MiB, original 3441 MiB).
- VRAM estimada para entrada 3000x4000 (fp16, `portable`): 3,0 GiB asignados, 3,8 GiB reservados.
- GPU utilizada en los benchmarks: RTX 5060 Ti 16 GB (sm_120).
- Cabe en GPU de consumo: si, con al menos 4-6 GB de VRAM libres para resoluciones medias; con TensorRT el pico sube a unos 4,2 GiB por el motor y el runtime de torch.
- Opciones de despliegue: PyTorch (`portable`), backend `kernels` de fastforks, `torch.compile`, exportacion a ONNX y TensorRT. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de vision).
- Latencia: 167 ms (kernels), 272 ms (portable), 223 ms (compile), 109 ms (TensorRT) para 994x1482; primera llamada 0,47-0,62 s en portable/kernels.
- Throughput: no disponible explicitamente; a partir de la latencia de 167 ms por imagen se puede estimar del orden de 6 imagenes por segundo en una RTX 5060 Ti 16 GB con el backend `kernels` (estimacion derivada, no publicada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `marigold-normals-lcm-v0-1` (fastforks) | no disponible | imagen H x W >= 1, probado hasta 3000x4000 | normales `[B,H,W,3]` | openrail++ / pesos Apache-2.0 con restricciones OpenRAIL++-M | ficha fastforks + pesos en prs-eth |
| `marigold-normals` (prs-eth, sin LCM) | no disponible | imagen | normales | Apache-2.0 (con restricciones SD2) | Hugging Face prs-eth |
| `marigold-depth-lcm-v0-1` (prs-eth) | no disponible | imagen | profundidad afín-invariante | Apache-2.0 (con restricciones SD2) | Hugging Face prs-eth |
| Modelos de profundidad metricos citados (`metric3d-vit-large`, `da3metric-large`) | no disponible | imagen + intrínsecos K | profundidad metrico en metros | no disponible | referenciados en la ficha fastforks |

La comparativa se limita a la informacion disponible; no se dispone de cifras de precision comparativas para establecer rankings numericos.

## Limitaciones y advertencias

- La ficha es solo una model card: no aloja pesos. fastforks descarga los pesos del autor y los verifica por SHA-256; sin acceso a los repositorios de prs-eth el modelo no es utilizable.
- Tier experimental segun la propia ficha; no se recomienda como dependencia de produccion sin validacion propia.
- La tarea declarada en el pipeline es "depth", pero la salida real son normales (`kind` = `none`); integrar el modelo esperando mapas de profundidad en metros producira resultados incorrectos.
- Restricciones de licencia: los pesos derivan de Stable Diffusion 2 y les aplican las restricciones de uso de CreativeML OpenRAIL++-M (Attachment A) ademas de los terminos Apache-2.0; el uso comercial esta permitido segun la tabla de variantes, pero debe revisarse el texto completo de las restricciones antes de cualquier despliegue.
- Riesgo de alucinacion geometrica: como modelo de difusion, puede generar normales plausibles pero inconsistentes en regiones ambiguas, texturas repetitivas u oclusiones; no hay datos de error angular publicados en la informacion disponible para cuantificarlo.
- Sesgos de dominio: el afinado se realizo sobre datasets sinteticos (Hypersim, Virtual KITTI 2 y otros), por lo que la generalizacion a escenas reales fuera de esos dominios no esta documentada en la informacion disponible.
- Sin soporte multilingue ni de texto: no es un modelo de lenguaje y no acepta prompts ni instrucciones.
- La precision de los benchmarks de accuracy no esta disponible en la informacion proporcionada (tabla truncada); no debe asumirse un nivel de error angular concreto.
- El backend `kernels` tiene una carga inicial mas lenta (8,22 s frente a 4,11 s de `portable`) y la compilacion en frio de `torch.compile` tarda 64,5 s; TensorRT requiere 182 s de construccion de ONNX y engine.
- La estimacion de throughput (6 imagenes/s) es derivada de la latencia publicada y no un dato oficial.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/fastforks/marigold-normals
- Repositorio de pesos originales: https://huggingface.co/prs-eth/marigold-normals-lcm-v0-1
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels de fastforks: https://huggingface.co/fastforks/kernels
- `card.toml` con hashes SHA-256 completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/depth/models/marigold_normals/card.toml
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Codigo original (diffusers, commit 086bf95): https://github.com/huggingface/diffusers
- Paper de Marigold: https://arxiv.org/abs/2505.09358
- Licencia de Stable Diffusion 2 (restricciones OpenRAIL++-M): https://huggingface.co/stabilityai/stable-diffusion-2/blob/main/LICENSE-MODEL
- Evidencia de licencia del modelo base: https://huggingface.co/prs-eth/marigold-normals-lcm-v0-1/blob/28214f06633a6a73088b569d1d068c3e48ea7902/README.md
