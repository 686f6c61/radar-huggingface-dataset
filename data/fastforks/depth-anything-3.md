# fastforks/depth-anything-3

## Resumen

Depth Anything 3 (DA3) es una familia de modelos de estimación de profundidad monocular y multivista desarrollada por ByteDance, publicada en 2025 (Lin et al.). La arquitectura combina un backbone DINOv2 ViT con cabezales tipo DPT para predecir mapas de profundidad a partir de una o varias imágenes RGB, con variantes que van desde profundidad relativa hasta profundidad métrica en metros con calibración de cámara.

El repositorio `fastforks/depth-anything-3` no es un paquete de pesos: es una tarjeta de modelo que actúa como índice de las siete variantes oficiales (Small, Base, Large 1.1, Giant 1.1, Mono-Large, Metric-Large y Nested Giant-Large 1.1), descargando los pesos de los repositorios del autor y verificándolos mediante SHA-256. Es relevante ahora porque unifica en una sola interfaz tareas que antes requerían modelos distintos (profundidad relativa, métrica, multi-vista con intrínsecos de cámara y mapas de confianza), con salidas adicionales de máscara de cielo e intrínsecos estimados.

La disponibilidad comercial es desigual: las variantes Small, Base, Mono-Large y Metric-Large son Apache-2.0, mientras que Large 1.1, Giant 1.1 y Nested Giant-Large 1.1 se distribuyen bajo CC-BY-NC-4.0 y no admiten uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer DINOv2 con cabezales DPT para predicción de profundidad |
| Parametros totales | No disponible de forma explícita; varía por variante (Small, Base, Large, Giant) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de entrada de imagen flexible: cualquier resolución H x W >= 1 (Small, Base) o >= 8 (resto), con parche ViT de 14 píxeles |
| Tipos de cuantizacion | fp16 verificado en pruebas; no se documentan otros formatos |
| Idiomas soportados | No disponible (modelo de visión, no de lenguaje) |
| Licencia | Mixta por variante: Apache-2.0 (Small, Base, Mono-Large, Metric-Large) y CC-BY-NC-4.0 (Large 1.1, Giant 1.1, Nested Giant-Large 1.1); código Apache-2.0 |
| Formato de pesos | safetensors (alojados en los repositorios del autor, no en este repo) |

## Arquitectura y entrenamiento

Cada variante está formada por un backbone ViT preentrenado estilo DINOv2 con un parche de 14 píxeles y cabezales DPT que reconstruyen un mapa de profundidad de la resolución deseada. El modelo acepta una imagen RGB (o, en las variantes any-view, múltiples vistas) y ofrece salidas de profundidad, confianza, intrínsecos de cámara, máscara y máscara de cielo. El campo `kind` de la salida determina la semántica numérica: `metric` (metros), `scale_invariant`, `affine_invariant`, `affine_invariant_log` o `affine_invariant_inverse` (profundidad relativa sin escala absoluta).

Según la tarjeta, el entrenamiento se realizó con datos académicos públicos y con entrenamiento profesor-alumno sobre datos sintéticos y reales multivista. Las variantes métricas que dependen de la distancia focal requieren pasar los intrínsecos de cámara `model(image, intrinsics=K)` con una matriz K de 3x3 en píxeles de la imagen de entrada; en `da3metric-large` la conversión es metros = salida x focal / 300, y sin `intrinsics=` se asume una focal de 300 píxeles, lo que produce errores en cámaras reales. Otras familiares comparables (UniDepth v2, UniK3D, Depth Pro, MoGe) estiman la cámara ellos mismos; Zoedepth-NK y las variantes relativas incluida `da3mono-large` no aceptan intrínsecos.

El repositorio fastforks actúa como capa de orquestación: soporta backends `portable` y `kernels` (con kernels en `fastforks/kernel-libs`) y verifica integridad con SHA-256 de los pesos originales. El código original corresponde a ByteDance-Seed en el commit `3d835ec`.

## Capacidades

- Estimación de profundidad monocular relativa (escala y desplazamiento desconocidos) con las variantes Mono y relativas.
- Estimación de profundidad métrica en metros con `da3metric-large` y la variante Nested Giant-Large 1.1 alineada a métrica, proporcionando intrínsecos de cámara cuando se requiera.
- Profundidad multi-vista ("any-view") con predicción de intrínsecos y extrínsecos en las variantes Small, Base, Large y Giant.
- Salidas auxiliares: mapa de profundidad, mapa de confianza, intrínsecos, máscara y máscara de cielo.
- Soporte de resolución de entrada flexible hasta pruebas reales de 3000x4000 píxeles en fp16.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, tool calling, agentes ni multilingüismo textual.

## Casos de uso

- Reconstrucción 3D de escenas a partir de una o varias fotos: usar `da3-base` o `da3-large-1.1` con varias vistas para obtener profundidad coherente junto con intrínsecos y extrínsecos, y alimentar una tubería de fotogrametría o NeRF/3DGS.
- Realidad aumentada en móvil: `da3-small` (0,5 GiB de pico en 3000x4000, fp16) ofrece profundidad a baja latencia y cabe en GPUs de consumo, útil para superponer objetos con oclusión correcta.
- Robótica y conducción autónoma: `da3metric-large` con intrínsecos de la cámara entrega profundidad en metros utilizable para planificación de trayectorias y evasión de obstáculos, a condición de pasar la focal real.
- Segmentación asistida y edición fotográfica: la máscara de cielo y el mapa de profundidad permiten separar primer plano y fondo o reemplazar cielos de forma semiautomática.
- Efectos de desenfoque de profundidad (bokeh sintético) en postproducción: la salida relativa de `da3mono-large` o `da3-small` es suficiente para generar mapas de desenfoque por píxel sin necesidad de calibración métrica.
- Inspección de interiores y modelos digitales de edificios: `da3nested-giant-large-1.1` combina la precisión de Giant con alineación métrica para mediciones aproximadas en escaneos de viviendas, con la advertencia de licencia no comercial.
- Dataset sintético para entrenamiento: usar las variantes relativas como etiquetador automático de vídeo o imágenes sin calibrar para preentrenar otros modelos de profundidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pruebas realizadas en una RTX 5060 Ti de 16 GB, fp16, backend `portable`, con imágenes de 3000x4000 píxeles:
  - `da3-small`: 0,5 GiB de pico asignado, 0,8 GiB reservado.
  - `da3-base`: 0,7 GiB de pico, 1,1 GiB reservado.
  - `da3-large-1.1`, `da3metric-large`, `da3mono-large`: 1,9 GiB de pico, ~2,1-2,2 GiB reservado.
  - `da3-giant-1.1`: 5,1 GiB de pico, 5,4 GiB reservado.
- Con estas cifras, todas las variantes caben en GPUs de consumo con 8-16 GB (RTX 3060 12 GB, RTX 4070, RTX 4090, RTX 5060 Ti), incluso a resoluciones 4K; las variantes Small y Base caben en GPUs de 4 GB.
- GPUs de datacenter (A100, H100) no son necesarias salvo para lotes grandes o vídeo en tiempo real; la memoria declarada por instancia es baja.
- Opciones de despliegue: backend `portable` (PyTorch CUDA) y backend `kernels` de fastforks; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, por ser un modelo de visión y no de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Profundidad métrica | Multi-vista | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DA3 Small / Base | ViT DINOv2 + DPT | No (relativa) | Sí (any-view) | Apache-2.0 | Pesos en HF (depth-anything) |
| DA3 Metric-Large | ViT + DPT | Sí (requiere intrínsecos) | No documentado | Apache-2.0 | Pesos en HF |
| DA3 Giant-1.1 / Nested Giant-Large 1.1 | ViT + DPT | Nested sí, Giant relativa | Sí | CC-BY-NC-4.0 | Pesos en HF, solo no comercial |
| UniDepth v2 ViTL14 | ViT | Sí, estima la cámara | No | No disponible | Mencionado en la tarjeta |
| UniK3D ViTL | ViT | Sí, estima la cámara | No | No disponible | Mencionado en la tarjeta |
| Depth Pro | ViT | Sí, estima la cámara | No | No disponible | Mencionado en la tarjeta |
| MoGe | ViT | Sí, estima la cámara | No | No disponible | Mencionado en la tarjeta |
| ZoeDepth-NK | ViT | Relativa | No | No disponible | Mencionado en la tarjeta |

La ventaja diferencial de DA3 frente a los modelos de la tabla es el soporte multi-vista con predicción de intrínsecos y extrínsecos, además de salidas de confianza y máscara de cielo; su desventaja es que la profundidad métrica exige pasar los intrínsecos manualmente y que las variantes grandes no son de uso comercial.

## Limitaciones y advertencias

- Licencia mixta: `da3-large-1.1`, `da3-giant-1.1` y `da3nested-giant-large-1.1` son CC-BY-NC-4.0 y no permiten uso comercial; las variantes Apache-2.0 (Mono, Metric, Small, Base) tienen términos de datos de entrenamiento sin verificar, según nota de la propia tarjeta.
- Discrepancia documentada en la licencia de `DA3-LARGE-1.1`: su tarjeta de Hugging Face indica Apache 2.0, mientras que la tabla del repositorio oficial indica CC BY-NC 4.0; la tarjeta de fastforks registra la tabla (no comercial).
- En las variantes métricas que dependen de la focal, no pasar `intrinsics=` provoca asumir 300 píxeles de focal y produce medidas erróneas en cámaras reales.
- Las variantes relativas devuelven mapas sin escala absoluta; no deben usarse para medición directa sin calibración posterior.
- El repositorio no contiene pesos: sin acceso a los repositorios del autor o al backend fastforks, la tarjeta por sí sola no permite inferencia.
- La model card original es de uso en investigación según sus propias advertencias; conviene revisar los términos antes de cualquier otro uso.
- Riesgo de alucinación geométrica en superficies reflectantes, transparentes o sin textura, habitual en modelos de profundidad monocular; no se documentan métricas de error en la información disponible.
- No se documentan sesgos por idioma o demografía porque el modelo no procesa texto; sí puede heredar sesgos de los datos visuales académicos empleados en el entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/depth-anything-3
- Código de fastforks: https://github.com/kleinicke/fastforks
- Tarjeta de variantes y hashes: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/depth/models/depth_anything_3/card.toml
- Kernels de fastforks: https://huggingface.co/fastforks/kernel-libs
- Código original (ByteDance-Seed, commit 3d835ec): https://github.com/ByteDance-Seed/Depth-Anything-3
- Licencia original: https://github.com/ByteDance-Seed/Depth-Anything-3/blob/main/README.md
- Pesos DA3-SMALL: https://huggingface.co/depth-anything/DA3-SMALL
- Pesos DA3-BASE: https://huggingface.co/depth-anything/DA3-BASE
- Pesos DA3-LARGE-1.1: https://huggingface.co/depth-anything/DA3-LARGE-1.1
- Pesos DA3-GIANT-1.1: https://huggingface.co/depth-anything/DA3-GIANT-1.1
- Pesos DA3METRIC-LARGE: https://huggingface.co/depth-anything/DA3METRIC-LARGE
- Pesos DA3MONO-LARGE: https://huggingface.co/depth-anything/DA3MONO-LARGE
- Pesos DA3NESTED-GIANT-LARGE-1.1: https://huggingface.co/depth-anything/DA3NESTED-GIANT-LARGE-1.1
