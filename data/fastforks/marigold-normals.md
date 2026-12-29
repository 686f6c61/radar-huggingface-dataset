# fastforks/marigold-normals

## Resumen

`fastforks/marigold-normals` es un repositorio de tipo *model card* (no aloja pesos) que empaqueta y verifica dos variantes del modelo Marigold normals, desarrollado originalmente por el grupo PRS-ETH (Ke et al., 2023 y 2025). Marigold normals aborda la estimación de mapas de normales de superficie a partir de una única imagen RGB mediante difusión: un UNet de Stable Diffusion 2 afinado para desruidar un latente de normales condicionado por el latente de la imagen (variante v1-1) o destilado a un único paso LCM (variante v0.1).

El modelo resuelve un problema clásico de visión por computador — inferir la orientación 3D de la superficie en cada píxel a partir de una sola fotografía — y lo hace aprovechando el prior visual de Stable Diffusion 2 en lugar de enfoques puramente discriminativos. Es relevante porque combina la calidad de un modelo generativo de difusión con opciones de despliegue ligeras (backend portable, kernels propios, compilación con `torch.compile` y TensorRT), llegando a ~109 ms por inferencia a 994x1482 píxeles.

Este repositorio en concreto actúa como capa de distribución: descarga los pesos de los autores, los valida frente a SHA-256 registrados en `card.toml` y expone una API unificada. La salida es `result.normals`, un tensor `[B, H, W, 3]` de vectores unitarios en el sistema de cámara (x derecha, y abajo, z hacia delante).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion derivado de Stable Diffusion 2 (v1-1); destilado LCM a un paso (v0-1) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada H x W >= 1, redimensionada o rellenada internamente) |
| Tipos de cuantizacion | No disponible (pesos originales en safetensors fp16 para v1-1; safetensors para v0-1) |
| Idiomas soportados | No aplica (modelo de visión, sin componente textual) |
| Licencia | openrail++ (código Apache-2.0; pesos v0-1 Apache-2.0, pesos v1-1 LicenseRef-CreativeML-OpenRAIL-PlusPlus-M) |
| Formato de pesos | safetensors (UNet + VAE) |
| Tarea (pipeline) | depth-estimation / normales de superficie |
| Backends | portable y kernels (kernel-libs) |
| Entrada | Una imagen RGB |
| Salida | `result.normals` `[B, H, W, 3]`, vectores unitarios en marco de cámara |
| Tier | experimental |

## Arquitectura y entrenamiento

Marigold normals parte de un UNet de Stable Diffusion 2 fine-tuneado para una tarea de desruido condicionado: el modelo recibe el latente de una imagen RGB como condición y aprende a desruidar un latente correspondiente a un mapa de normales de superficie. La variante v1-1 mantiene el proceso de difusión completo (múltiples pasos), mientras que v0-1 ha sido destilada con Latent Consistency Model (LCM) para generar en un único paso, lo que reduce drásticamente la latencia manteniendo resultados cercanos en los tiempos de inferencia medidos (~109 ms en ambos con el backend de kernels a 994x1482).

El entrenamiento se apoya en los pesos originales de Stable Diffusion 2 (subconjuntos de LAION-5B) y se afina sobre datos sintéticos —Hypersim, Virtual KITTI 2 y otros conjuntos sintéticos según el artículo de Marigold (arXiv 2505.09358)— para obtener la variante v0-1, que se destila posteriormente con LCM. La dependencia de datos sintéticos es una decisión habitual en este dominio para disponer de normales de superficie *ground truth* precisas, ya que es costoso anotarlas en imágenes reales.

La API expuesta por este repositorio permite además compilar el grafo (`torch.compile`) y exportar a ONNX/TensorRT, con una preparación de 64,5 s para `compile` y 182 s para la construcción de motor TensorRT. Según la documentación del repo, no está previsto usar el campo `intrinsics` en los modelos solo-normales: no se toma ni se requiere.

## Capacidades

- Estimación de mapas de normales de superficie (normals) a partir de una única imagen RGB.
- Devuelve normales en marco de cámara como vectores unitarios (`[B, H, W, 3]`).
- Soporta dos modos de inferencia: difusión completa (v1-1) o un solo paso LCM (v0-1).
- Admite entradas de tamaño arbitrario H x W >= 1, con redimensionado o relleno interno.
- Ejecución vía dos backends: `portable` (PyTorch) y `kernels` (kernel-libs de fastforks), este último con hasta 2,6x de aceleración respecto al original.
- Compilación con `torch.compile` y exportación a TensorRT fp16.
- No ofrece generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo exclusivamente de visión.
- No ofrece mapas de profundidad directos en esta ficha: la salida es únicamente normales (`kind = none`), aunque el *pipeline* declarado en Hugging Face sea `depth-estimation`.

## Casos de uso

- **Reconstrucción 3D a partir de una imagen**: las normales por píxel son la base para integrar una superficie en un algoritmo de reconstrucción o alimentar un *baseline* de *structure from motion* en un solo fotograma, útil en escaneado con móvil cuando no hay fotogrametría disponible.
- **Mejora de iluminación y *relighting* en edición de imagen**: un pipeline de retoque puede usar las normales estimadas para ponderar la iluminación virtual y aplicar sombreado sobre la superficie sin necesidad de un modelo 3D.
- **Realce de detalles en *rasterizado* o *texturizado***: en un flujo de *asset* 3D, las normales inferidas permiten generar *normal maps* automáticos para texturas a partir de fotografías planas, reduciendo trabajo manual en herramientas como Blender.
- **Preprocesado en tuberías de visión por computador**: como fase previa a tareas de *segmentation* o detección de superficies con datos limitados, aprovechando que Marigold no requiere entrenamiento propio y da resultados listos en < 1 s por imagen.
- **Automatización de visión en robótica o inspección**: para robots dotados de una cámara RGB, estimar normales por fotograma permite inferir la orientación de superficies en tiempo real (109 ms por fotograma a 994x1482 con backend `kernels`) y decidir agarres o trayectorias.
- **Generación aumentada en AR/VR desde una sola vista**: insertar un objeto virtual sobre una superficie requiere estimar su plano y orientación; Marigold normals puede alimentar ese proceso en tiempo de carga sin necesidad de sensores de profundidad dedicados.
- **Investigación en modelos de difusión para visión**: como referencia reproducible para comparar métodos de estimación de normales y estudiar el efecto de la destilación LCM frente a la difusión completa, ya que se publican hashes y medidas de memoria/latencia.

## Benchmarks y rendimiento

Las cifras publicadas en la model card corresponden a medidas de tiempo y memoria, no a métricas de calidad numéricas (MMLU, HumanEval, GSM8K, etc.) que no proceden en esta tarea.

| Modelo | Entrada | Tiempo portable | Tiempo kernels | Aceleración kernels vs original | Memoria pico portable (MiB, alloc/reserved) |
|---|---|---|---|---|---|
| `marigold-normals-lcm-v0-1` | 994x1482 | 273 ms | 109 ms | 2,6x | 2646 / 2940 |
| `marigold-normals-v1-1` | 994x1482 | 273 ms | 108 ms | 2,6x | 2646 / 2940 |

| Modelo | Carga (s): original / portable / kernels | Primera llamada (s): original / portable / kernels |
|---|---|---|
| `marigold-normals-lcm-v0-1` | 6,02 / 0,93 / 1,12 | 2,86 / 0,60 / 0,32 |
| `marigold-normals-v1-1` | 8,30 / 0,67 / 0,85 | 0,89 / 0,60 / 0,32 |

| Modelo | Compile | TensorRT fp16 | Preparación compile | ONNX + motor | Memoria pico TRT (MiB, alloc/reserved) |
|---|---|---|---|---|---|
| `marigold-normals-lcm-v0-1` | 223 ms | 109 ms | 64,5 s | 182 s | 4220 / 4250 |

No se han publicado resultados de benchmarks (por ejemplo, error angular medio en SNU, NYUv2 o métricas equivalentes) en la información proporcionada. Las cifras anteriores son de latencia y memoria, no de calidad de las normales.

## Requisitos de hardware

- **VRAM estimada**: para entrada 994x1482, la memoria pico asignada en el backend portable es de 2646 MiB y reservada 2940 MiB; con el backend de kernels baja a 2220/2408 MiB. Con TensorRT fp16 sube a 4220/4250 MiB (motor + PyTorch).
- **Entradas grandes**: en una RTX 5060 Ti 16 GB, la model card reporta 3000x4000 píxeles con 3,0 GiB asignados / 3,8 GiB reservados (v0-1) y 2,8 GiB / 3,5 GiB (v1-1) en backend portable fp16.
- **GPU recomendadas**: cualquier GPU NVIDIA con al menos ~4 GiB de VRAM libre para el modo portable; las pruebas publicadas se han realizado sobre una RTX 5060 Ti 16 GB. No se facilitan resultados sobre A100, H100 o RTX 4090.
- **Cabe en GPU de consumo**: sí, la RTX 5060 Ti 16 GB es la referencia publicada. Con entradas inferiores a la máxima probada cabe en GPUs de rango medio con 8 GB o más, aunque el dato no está confirmado en la información disponible.
- **Opciones de despliegue**: paquete Python `fastforks` (librería declarada), con backends `portable` y `kernels`; exportación a ONNX y TensorRT; `torch.compile`; código original en Hugging Face `diffusers` (commit `086bf95`). Para la vía de difusión original existe un *pipeline* de `diffusers`. vLLM, llama.cpp y Ollama no aplican (modelo de visión, no de texto).
- **Latencia y throughput**: a 994x1482, 109 ms por inferencia con backend `kernels`, 273 ms con portable y 223 ms con `torch.compile`; arranque de 0,67-1,12 s y primera llamada de 0,32-0,60 s según backend. No se ha publicado throughput en imágenes por segundo con lotes grandes.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables con métricas de calidad o de memoria que permitan una comparativa cuantitativa fiables. La model card cita otros modelos en su repositorio hermano de profundidad (por ejemplo `da3metric-large`, `depth-pro`, `unidepth-v2-vitl14`), pero esos modelos devuelven mapas de profundidad, no normales, y no se ofrecen aquí sus métricas ni sus pesos. La comparativa rigurosa queda por tanto:

| Modelo | Tipo de salida | Parametros | Contexto | Rendimiento publicado en la card | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| fastforks/marigold-normals-lcm-v0-1 | Normales superficiales | No disponible | N/A | 109 ms a 994x1482 (kernels) | Apache-2.0 (pesos) / openrail++ | Hugging Face (repo `prs-eth`) |
| fastforks/marigold-normals-v1-1 | Normales superficiales | No disponible | N/A | 108 ms a 994x1482 (kernels) | OpenRAIL++-M | Hugging Face (repo `prs-eth`) |
| Alternativas de estimación de normales monocular | No disponible | No disponible | N/A | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Licencia**: aunque el repositorio declara `openrail++`, los pesos de `marigold-normals-v1-1` usan `LicenseRef-CreativeML-OpenRAIL-PlusPlus-M`, lo que impone restricciones de uso (Attachment A de Stable Diffusion 2) que deben heredarse en cualquier redistribución. La variante v0-1 declara Apache-2.0 en sus pesos, pero, según el propio autor, el código original es Apache-2.0 y las restricciones OpenRAIL++-M aplican a los pesos derivados de SD 2. Revisar el texto exacto antes de un uso comercial.
- **Sesgos de dominio**: el afinado se ha realizado sobre conjuntos sintéticos (Hypersim, Virtual KITTI 2 y otros), por lo que el rendimiento en escenas reales fuera de las distribuciones de esos sintéticos no está garantizado ni se reportan métricas que lo cuantifiquen.
- **Ausencia de métricas de calidad**: la model card no publica error angular medio ni métricas cuantitativas de exactitud, solo latencia y memoria. No se puede afirmar objetivamente la calidad de las normales devueltas.
- **Alucinación geométrica**: al ser un modelo de difusión, puede generar normales plausibles pero inconsistentes con la estructura real en regiones ambiguas o con poca textura; en reconstrucción 3D esto puede producir superficies irreales. Conviene añadir verificación geométrica y, si es posible, otra vista.
- **Sin profundidad absoluta**: la salida son normales, no una distancia métrica; no sustituye a un modelo de profundidad si la aplicación necesita metros.
- **Repositorio huésped sin pesos**: `fastforks/marigold-normals` no aloja los pesos; depende de descargas externas de `prs-eth` y de la verificación SHA-256 en `card.toml`. La disponibilidad del repositorio depende de los enlaces originales.
- **Compatibilidad del backend**: los kernels propios (`kernels`) exigen el paquete `fastforks/kernel-libs` y entorno CUDA/PyTorch concretos; el backend portable es la opción más portátil pero más lenta.
- **Tier experimental**: el propio repositorio etiqueta el modelo como experimental y de uso de investigación; no hay garantías de estabilidad de API ni de soporte a largo plazo.
- **Idiomas y texto**: no aplica, no es un modelo lingüístico; no procesa prompt ni texto.

## Enlaces

- Repositorio principal: https://huggingface.co/fastforks/marigold-normals
- Repositorio de pesos v0-1 (autores): https://huggingface.co/prs-eth/marigold-normals-lcm-v0-1
- Repositorio de pesos v1-1 (autores): https://huggingface.co/prs-eth/marigold-normals-v1-1
- Código fastforks: https://github.com/kleinicke/fastforks
- Hashes completos (`card.toml`): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/depth/models/marigold_normals/card.toml
- Kernels backend: https://huggingface.co/fastforks/kernel-libs
- Código original (diffusers, commit 086bf95): https://github.com/huggingface/diffusers
- Artículo Marigold (arXiv 2505.09358): referencia citada en la model card
- Licencia de pesos de Stable Diffusion 2 (OpenRAIL++-M, Attachment A): https://huggingface.co/stabilityai/stable-diffusion-2/blob/main/LICENSE-MODEL
- Evidencia de licencia v0-1 (README de prs-eth): https://huggingface.co/prs-eth/marigold-normals-lcm-v0-1/blob/28214f06633a6a73088b569d1d068c3e48ea7902/README.md
